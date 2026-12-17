"""Đưa backlog/*.yaml lên GitHub: nhãn, issue epic, issue con, liên kết sub-issue.

Chạy lại được (idempotent): trạng thái ghi ở backlog/issue-map.json; issue đã tạo thì bỏ qua.
Số issue tính trước: epic #1..#15, issue theo thứ tự (epic, key) từ #16, nên bản thân body
có thể ghi sẵn liên kết #N. Nếu số thật khác số dự tính thì dừng lại.

Dùng:  python3 -I tools/publish_issues_to_github.py OWNER/REPO [--limit N]
Cần `gh` đã đăng nhập với quyền repo.
"""
import glob, json, os, re, subprocess, sys, time
import yaml

REPO = sys.argv[1]
LIMIT = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
MAP_FILE = "backlog/issue-map.json"
COLORS = {"epic": "5319e7", "layer": "0e8a16", "role": "1d76db", "constraint": "d93f0b",
          "feature": "c5def5", "release": "fbca04"}


def gh(*args, stdin=None):
    """Gọi gh, thử lại khi bị giới hạn tốc độ."""
    for attempt in range(6):
        p = subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout
        err = p.stderr + p.stdout
        if any(s in err.lower() for s in ("rate limit", "secondary", "abuse", "retry", "timeout", "tls", "connection", "eof", "502", "503", "504")):
            wait = 30 * (attempt + 1)
            print(f"  giới hạn tốc độ, chờ {wait}s ...", flush=True)
            time.sleep(wait)
            continue
        raise RuntimeError(f"gh {' '.join(args[:3])} lỗi: {err[:300]}")
    raise RuntimeError("quá số lần thử")


def load():
    epics, issues = [], []
    for f in sorted(glob.glob("backlog/E[0-9][0-9]-*.yaml")):
        if "mapping" in f:
            continue
        d = yaml.safe_load(open(f))
        epics.append(d["epic"])
        for i in d["issues"]:
            i["epic"] = d["epic"]["id"]
            issues.append(i)
    return epics, issues


def labels_of(i):
    out = {"release:R1.0", f"epic:{i['epic']}", f"layer:{i['layer']}", f"role:{i['role'].lower()}"}
    if i.get("constraint", "none") != "none":
        out.add(f"constraint:{i['constraint']}")
    for l in i.get("labels", []):
        if l.split(":")[0] in ("feature",) or l == "no-detail-design":
            out.add(l)
    return sorted(out)


def compose(i, num_of):
    swap = lambda t: re.sub(r"\bE\d\d-\d\d\b", lambda m: f"#{num_of[m.group(0)]}" if m.group(0) in num_of else m.group(0), t)
    parts = [swap(i["body"].strip()), "", "**Tiêu chí chấp nhận**"]
    parts += [f"- [ ] {swap(a)}" for a in i["acceptance"]]
    if i.get("constraint", "none") != "none":
        parts += ["", f"**Ràng buộc đặc thù:** `{i['constraint']}`", f"**Vì sao tách riêng:** {swap(i.get('why_separate', ''))}"]
    refs = ", ".join(i.get("spec_refs", []))
    parts += ["", f"**Spec LAB-4:** {refs}" if refs else "", f"**Mã backlog:** `{i['key']}`"]
    return "\n".join(parts).strip()


def main():
    epics, issues = load()
    issues.sort(key=lambda i: (i["epic"], i["key"]))
    state = json.load(open(MAP_FILE)) if os.path.exists(MAP_FILE) else {}
    # số issue: key đã tạo lấy số thật; key mới nối tiếp theo thứ tự (epic trước, issue sau)
    num_of = {k: v["number"] for k, v in state.items() if not k.startswith("_")}
    nxt = max(num_of.values(), default=0) + 1
    for k in [e["id"] for e in epics] + [i["key"] for i in issues]:
        if k not in num_of:
            num_of[k] = nxt
            nxt += 1

    # nhãn
    need = {"epic"}
    for i in issues:
        need.update(labels_of(i))
    for e in epics:
        need.add(f"epic:{e['id']}")
    for l in sorted(need):
        gh("label", "create", l, "--repo", REPO, "--force", "--color", COLORS.get(l.split(":")[0], "ededed"))
    print(f"nhãn: {len(need)}", flush=True)

    created = 0
    def make(key, title, body, labels, expected):
        nonlocal created
        if key in state:
            return
        if LIMIT is not None and created >= LIMIT:
            return
        args = ["api", f"repos/{REPO}/issues", "-f", f"title={title}", "-f", f"body={body}"]
        for l in labels:
            args += ["-f", f"labels[]={l}"]
        r = json.loads(gh(*args))
        if r["number"] != expected:
            json.dump(state, open(MAP_FILE, "w"), ensure_ascii=False, indent=1)
            sys.exit(f"số issue lệch: {key} mong {expected}, thật {r['number']}")
        state[key] = {"number": r["number"], "id": r["id"], "node_id": r["node_id"]}
        created += 1
        json.dump(state, open(MAP_FILE, "w"), ensure_ascii=False, indent=1)
        time.sleep(1.1)
        if created % 25 == 0:
            print(f"  đã tạo {created}", flush=True)

    for e in epics:
        body = (f"**Epic {e['id']}** · release {e.get('release', 'R1.0')}\n\n{e['summary'].strip()}\n\n"
                f"**Spec LAB-4:** {', '.join(e.get('spec_refs', []))}\n\n"
                "Các issue thuộc epic này nằm ở mục *Sub-issues* bên dưới.")
        make(e["id"], f"[EPIC {e['id']}] {e['title']}", body, ["epic", f"epic:{e['id']}", "release:R1.0"], num_of[e["id"]])
    for i in issues:
        make(i["key"], i["title"], compose(i, num_of), labels_of(i), num_of[i["key"]])
    print(f"tạo xong: {len(state)} issue", flush=True)

    # liên kết sub-issue: issue có parent -> gắn vào parent, còn lại gắn vào epic
    linked = state.setdefault("_linked", [])
    todo = [(i["key"], i["parent"] or i["epic"]) for i in issues if i["key"] in state]
    n = 0
    for child, parent in todo:
        if child in linked:
            continue
        try:
            gh("api", "-X", "POST", f"repos/{REPO}/issues/{state[parent]['number']}/sub_issues",
               "-F", f"sub_issue_id={state[child]['id']}")
        except RuntimeError as ex:
            if "only have one parent" not in str(ex) and "duplicate sub-issues" not in str(ex):
                json.dump(state, open(MAP_FILE, "w"), ensure_ascii=False, indent=1)
                raise
        linked.append(child)
        n += 1
        if n % 25 == 0:
            json.dump(state, open(MAP_FILE, "w"), ensure_ascii=False, indent=1)
            print(f"  đã liên kết {n}", flush=True)
        time.sleep(0.8)
    json.dump(state, open(MAP_FILE, "w"), ensure_ascii=False, indent=1)
    print(f"liên kết xong: {len(linked)} sub-issue", flush=True)


main()
