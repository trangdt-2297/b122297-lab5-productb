"""Đồng bộ issue vào GitHub Project và ghi giá trị trường theo lô.

  python3 -I tools/sync_github_project.py add      # thêm mọi issue vào Project, ghi Epic + Ràng buộc + Status=Backlog
  python3 -I tools/sync_github_project.py apply FILE.json
        FILE.json: {"E07-13": {"SWP": 8, "Giờ ước lượng": 24, "Status": "Done", "Iteration": "Sprint 1",
                               "Người phụ trách (giả định)": "BE-4"}, ...}

Chạy lại được. Trạng thái ghi ở backlog/project-items.json. Mỗi request GraphQL gộp tối đa 15 thay đổi.
"""
import glob, json, os, subprocess, sys, time
import yaml

OWNER, NUMBER = "trangdt-2297", 1
ITEMS_FILE = "backlog/project-items.json"
MAP = json.load(open("backlog/issue-map.json"))


def gql(query, partial=False, **vars):
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in vars.items():
        args += ["-F", f"{k}={v}"]
    for attempt in range(6):
        p = subprocess.run(args, capture_output=True, text=True)
        if p.returncode == 0:
            return json.loads(p.stdout)
        if partial and "already exists" in (p.stderr + p.stdout):
            try:
                return json.loads(p.stdout[p.stdout.index("{"):])  # lô có mục đã tồn tại: giữ phần thành công
            except ValueError:
                pass
        if any(s in (p.stderr + p.stdout).lower() for s in ("rate limit", "secondary", "abuse")):
            time.sleep(30 * (attempt + 1))
            continue
        raise RuntimeError(p.stderr[:400] + p.stdout[:400])
    raise RuntimeError("quá số lần thử")


def project():
    q = """query($o:String!,$n:Int!){ user(login:$o){ projectV2(number:$n){ id fields(first:40){ nodes{
      ... on ProjectV2Field{ id name dataType }
      ... on ProjectV2SingleSelectField{ id name dataType options{ id name } }
      ... on ProjectV2IterationField{ id name dataType configuration{ iterations{ id title } } } } } } } }"""
    p = gql(q, o=OWNER, n=NUMBER)["data"]["user"]["projectV2"]
    return p["id"], {f["name"]: f for f in p["fields"]["nodes"] if f}


def value_of(field, v):
    t = field["dataType"]
    if t == "NUMBER":
        return f"{{number: {float(v)}}}"
    if t == "TEXT":
        return "{text: %s}" % json.dumps(str(v), ensure_ascii=False)
    if t == "SINGLE_SELECT":
        o = next(o["id"] for o in field["options"] if o["name"] == v)
        return f'{{singleSelectOptionId: "{o}"}}'
    if t == "ITERATION":
        o = next(o["id"] for o in field["configuration"]["iterations"] if o["title"] == v)
        return f'{{iterationId: "{o}"}}'
    raise ValueError(t)


def run_batches(muts):
    for n in range(0, len(muts), 15):
        chunk = muts[n:n + 15]
        body = "\n".join(f"m{k}: {m}" for k, m in enumerate(chunk))
        gql("mutation{ %s }" % body)
        time.sleep(0.5)
        print(f"  {min(n + 15, len(muts))}/{len(muts)}", flush=True)


def add_all():
    pid, fields = project()
    items = json.load(open(ITEMS_FILE)) if os.path.exists(ITEMS_FILE) else {}
    meta = {}
    for f in sorted(glob.glob("backlog/E[0-9][0-9]-*.yaml")):
        if "mapping" in f:
            continue
        d = yaml.safe_load(open(f))
        meta[d["epic"]["id"]] = {"epic": d["epic"]["id"], "constraint": "none"}
        for i in d["issues"]:
            meta[i["key"]] = {"epic": d["epic"]["id"], "constraint": i.get("constraint", "none")}
    # item có thể đã nằm sẵn trong Project (thêm tay hoặc chạy dở): lấy id có sẵn trước, chỉ thêm phần còn thiếu
    by_num, cursor = {}, None
    while True:
        r = gql("""query($o:String!,$n:Int!,$c:String){ user(login:$o){ projectV2(number:$n){ items(first:100, after:$c){
          pageInfo{ hasNextPage endCursor } nodes{ id content{ ... on Issue{ number } } } } } } }""",
                o=OWNER, n=NUMBER, **({"c": cursor} if cursor else {}))["data"]["user"]["projectV2"]["items"]
        for it in r["nodes"]:
            if it["content"] and "number" in it["content"]:
                by_num[it["content"]["number"]] = it["id"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        cursor = r["pageInfo"]["endCursor"]
    for k in meta:
        if k in MAP and MAP[k]["number"] in by_num:
            items[k] = by_num[MAP[k]["number"]]
    json.dump(items, open(ITEMS_FILE, "w"), indent=1)
    print(f"  đã có sẵn {len(items)} item", flush=True)
    todo = [k for k in meta if k in MAP and k not in items]
    for n in range(0, len(todo), 15):
        chunk = todo[n:n + 15]
        body = "\n".join(
            f'a{j}: addProjectV2ItemById(input:{{projectId:"{pid}", contentId:"{MAP[k]["node_id"]}"}}){{ item{{ id }} }}'
            for j, k in enumerate(chunk))
        r = gql("mutation{ %s }" % body, partial=True)["data"]
        for j, k in enumerate(chunk):
            if r.get(f"a{j}"):
                items[k] = r[f"a{j}"]["item"]["id"]
        json.dump(items, open(ITEMS_FILE, "w"), indent=1)
        print(f"  thêm {len(items)} item", flush=True)
        time.sleep(0.5)
    if any(k not in items for k in meta if k in MAP):
        print("  còn thiếu item, chạy lại để lấy id:", sum(1 for k in meta if k in MAP and k not in items))
        return
    updates = {k: {"Epic": meta[k]["epic"], "Ràng buộc": meta[k]["constraint"], "Status": "Backlog"} for k in items}
    apply(updates, pid, fields, items)


def apply(updates, pid=None, fields=None, items=None):
    if pid is None:
        pid, fields = project()
        items = json.load(open(ITEMS_FILE))
    muts = []
    for key, vals in updates.items():
        for fname, v in vals.items():
            if v is None:
                continue
            f = fields[fname]
            muts.append(f'updateProjectV2ItemFieldValue(input:{{projectId:"{pid}", itemId:"{items[key]}", '
                        f'fieldId:"{f["id"]}", value:{value_of(f, v)}}}){{ clientMutationId }}')
    run_batches(muts)


if __name__ == "__main__":
    if sys.argv[1] == "add":
        add_all()
    elif sys.argv[1] == "apply":
        apply(json.load(open(sys.argv[2])))
