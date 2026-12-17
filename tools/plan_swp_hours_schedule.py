"""Quy đổi SWP -> giờ, phân người (giả định) và xếp Sprint cho từng issue. Ghi plans/reports/swp/plan.json.

Quy ước giờ (xem estimate.md): giờ = SWP x 2,0 x hệ số rủi ro, làm tròn 0,5 giờ.
  hệ số 1,15 cho ràng buộc driver-hours-2024 và offline-pod; 1,0 cho phần còn lại (độ khó đã nằm trong SWP).
Xếp lịch: danh sách theo thứ tự phụ thuộc (topo), mỗi người 64 giờ hiệu dụng/Sprint (10 ngày x 6,4 giờ).
"""
import glob, json, math, re, yaml

SWP_H, CAP = 2.0, 64.0
UPLIFT = {"driver-hours-2024": 1.15, "offline-pod": 1.15}
TEAM = {"BE": [f"BE-{i}" for i in range(1, 6)], "FE": ["FE-1", "FE-2"], "QA": ["QA-1", "QA-2"], "INFRA": ["INFRA-1"],
        "BRSE": ["BrSE-1"], "DESIGN": ["BrSE-1"]}
EPIC_ORDER = ["E16", "E14", "E01", "E12", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09", "E10", "E11", "E13", "E15"]

MAP = json.load(open("backlog/issue-map.json"))
num2key = {v["number"]: k for k, v in MAP.items() if not k.startswith("_")}
final = json.load(open("plans/reports/swp/payload-final.json"))
swp = {num2key[int(i["issueRef"].split("#")[1])]: i["finalSWP"] for i in final["issues"]}

meta = {}
for f in sorted(glob.glob("backlog/E[0-9][0-9]-*.yaml")):
    if "mapping" in f:
        continue
    d = yaml.safe_load(open(f))
    for i in d["issues"]:
        meta[i["key"]] = dict(epic=d["epic"]["id"], role=i["role"], dep=i.get("depends_on") or [], con=i.get("constraint", "none"),
                              parent=i.get("parent"))

def hours(k):
    return math.ceil(swp[k] * SWP_H * UPLIFT.get(meta[k]["con"], 1.0) * 2 - 1e-9) / 2

leaf = [k for k in meta if k in swp]
order, seen = [], set()
def visit(k, stack=()):
    if k in seen or k not in meta or k in stack:
        return
    for d in meta[k]["dep"]:
        visit(d, stack + (k,))
    seen.add(k); order.append(k)
for k in sorted(leaf, key=lambda k: (EPIC_ORDER.index(meta[k]["epic"]), k)):
    visit(k)
order = [k for k in order if k in swp]

free = {p: 0.0 for ps in TEAM.values() for p in ps}
finish, plan = {}, {}
for k in order:
    h = hours(k)
    pool = TEAM[meta[k]["role"]]
    ready = max([finish[d] for d in meta[k]["dep"] if d in finish] + [0.0])
    p = min(pool, key=lambda x: max(free[x], ready))
    start = max(free[p], ready)
    end = start + h
    free[p] = finish[k] = end
    plan[k] = dict(swp=swp[k], hours=h, owner=p, start=round(start, 1), end=round(end, 1),
                   sprint=int((end - 1e-9) // CAP) + 1, epic=meta[k]["epic"], con=meta[k]["con"], role=meta[k]["role"])
json.dump(plan, open("plans/reports/swp/plan.json", "w"), ensure_ascii=False, indent=1)

import collections
print("issue", len(plan), "SWP", sum(v["swp"] for v in plan.values()), "giờ", sum(v["hours"] for v in plan.values()))
print("theo Sprint:", sorted(collections.Counter(v["sprint"] for v in plan.values()).items()))
print("giờ theo Sprint:", sorted(((s, sum(v["hours"] for v in plan.values() if v["sprint"] == s)) for s in {v["sprint"] for v in plan.values()})))
print("tải:", {p: round(t) for p, t in free.items()})
