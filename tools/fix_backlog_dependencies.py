"""Sửa phụ thuộc trong backlog/*.yaml sau khi gộp issue.

Làm 3 việc:
1. Cắt cạnh phụ thuộc làm vòng (danh sách CUT, chiều đúng: khung/nền được phụ thuộc).
2. Bỏ key tự trỏ vào chính nó trong dòng "Phụ thuộc" của body.
3. Thêm vào depends_on những key có trong body nhưng thiếu ở trường, trừ khi tạo vòng.
Cuối cùng kiểm lại: không còn vòng, không tự phụ thuộc, key tồn tại.
"""
import glob, re, sys, yaml

CUT = [("E01-09", "E01-10"), ("E01-11", "E01-12"), ("E01-14", "E01-15"), ("E02-08", "E02-10"),
       ("E05-03", "E05-04"), ("E05-03", "E05-05"), ("E05-03", "E05-06"), ("E05-03", "E05-07"),
       ("E06-06", "E06-07")]

def str_presenter(dumper, data):
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)
yaml.add_representer(str, str_presenter)

files = [f for f in sorted(glob.glob("backlog/E[0-9][0-9]-*.yaml")) if "mapping" not in f]
docs = {f: yaml.safe_load(open(f)) for f in files}
allk = {i["key"]: i for d in docs.values() for i in d["issues"]}

def has_path(src, dst, seen=None):
    seen = seen or set()
    if src == dst: return True
    seen.add(src)
    return any(n not in seen and has_path(n, dst, seen) for n in allk[src].get("depends_on") or [])

for a, b in CUT:
    deps = allk[a].get("depends_on") or []
    if b in deps: deps.remove(b)

added = []
for k, i in allk.items():
    m = re.search(r"\*\*Phụ thuộc:\*\*(.*)", i["body"])
    if not m: continue
    line = m.group(1)
    new = re.sub(r",?\s*\b%s\b" % re.escape(k), "", line)
    i["body"] = i["body"].replace(line, new.lstrip(", ").join([" ", ""]) if new.strip() else " (không)", 1) if new != line else i["body"]
    for r in dict.fromkeys(re.findall(r"E\d\d-\d\d", new)):
        if r != k and r in allk and r not in (i.get("depends_on") or []) and not has_path(r, k):
            i.setdefault("depends_on", []).append(r); added.append((k, r))

for f, d in docs.items():
    with open(f, "w") as fh:
        yaml.dump(d, fh, allow_unicode=True, sort_keys=False, width=100)

# kiểm lại
bad = []
for k, i in allk.items():
    for d in i.get("depends_on") or []:
        if d == k or d not in allk: bad.append((k, d))
state = {}
def dfs(u):
    state[u] = 1
    for v in allk[u].get("depends_on") or []:
        if state.get(v) == 1: bad.append(("cycle", u, v))
        elif v not in state: dfs(v)
    state[u] = 2
sys.setrecursionlimit(10000)
for k in allk:
    if k not in state: dfs(k)
self_body = [k for k, i in allk.items() if (m := re.search(r"\*\*Phụ thuộc:\*\*(.*)", i["body"])) and k in re.findall(r"E\d\d-\d\d", m.group(1))]
print("issues:", len(allk), "| added deps:", added, "| problems:", bad, "| body self-ref:", self_body)
sys.exit(1 if bad or self_body else 0)
