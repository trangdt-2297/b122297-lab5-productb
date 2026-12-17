"""Tạo file cập nhật Project (SWP, giờ, người, Sprint, Status) + dữ liệu giả lập Sprint 1 từ plans/reports/swp/plan.json.

  python3 -I tools/build_project_updates.py     -> plans/reports/swp/project-updates.json, sim-sprint1.json

Giả lập Sprint 1 (không phải số liệu thật): báo cáo chốt cuối ngày làm việc thứ 7/10 (cutoff = 44,8 giờ trên trục của từng người).
 - Xong: kết thúc kế hoạch <= cutoff; trừ 2 issue "trễ" chọn cố định (xem SLIP) -> In progress
 - In review: kết thúc kế hoạch trong (cutoff-9, cutoff] giờ và không trễ
 - In progress: đang làm dở qua cutoff; Blocked: 1 issue chờ trả lời làm rõ spec; còn lại Ready
 - Sprint 2: Ready; Sprint 3-6: Backlog có Iteration; sau đó: Backlog không Iteration (lập lịch cuốn chiếu)
"""
import json, yaml, glob, datetime

CAP, CUT = 64.0, 44.8
SLIP = {"E14-03", "E14-07"}     # 2 issue nằm trên đường găng của chuỗi E14 (E14-07 chỉ còn dư 2,5 giờ trong Sprint 1): luôn In progress ở thời điểm chốt
BLOCKED = {"E14-10"}            # chờ trả lời E16-01 (kiểu số lượng int/numeric) trước khi chốt cột
plan = json.load(open("plans/reports/swp/plan.json"))
meta, parent_of, epic_of = {}, {}, {}
for f in sorted(glob.glob("backlog/E[0-9][0-9]-*.yaml")):
    if "mapping" in f:
        continue
    d = yaml.safe_load(open(f))
    for i in d["issues"]:
        parent_of[i["key"]] = i.get("parent") or d["epic"]["id"]
        epic_of[i["key"]] = d["epic"]["id"]

upd, sim = {}, {}
for k, v in plan.items():
    owner = v["owner"]
    u = {"SWP": v["swp"], "Giờ ước lượng": v["hours"], "Người phụ trách (giả định)": owner}
    s = v["sprint"]
    if s <= 6:
        u["Iteration"] = f"Sprint {s}"
    if s == 1:
        st = "Ready"
        if k in BLOCKED: st = "Blocked"
        elif k in SLIP: st = "In progress"
        elif v["end"] <= CUT - 9: st = "Done"
        elif v["end"] <= CUT: st = "In review"
        elif v["start"] < CUT: st = "In progress"
        u["Status"] = st
        day = None
        if st == "Done":
            day = max(1, min(7, int(-(-v["end"] // 6.4))))
        sim[k] = dict(status=st, hours=v["hours"], swp=v["swp"], day_done=day, owner=owner, planned_day=min(10, int(-(-v["end"] // 6.4))))
    else:
        u["Status"] = "Ready" if s == 2 else "Backlog"
    upd[k] = u

# gộp lên issue cha và epic (tổng thuần của con; Status epic: In progress nếu có con đã chạy)
def chain(k):
    while k in parent_of:
        k = parent_of[k]; yield k
for key in list(plan):
    for anc in chain(key):
        a = upd.setdefault(anc, {"SWP": 0, "Giờ ước lượng": 0})
        a["SWP"] += plan[key]["swp"]; a["Giờ ước lượng"] += plan[key]["hours"]
for anc, a in upd.items():
    if anc not in plan:
        kids = [k for k in plan if anc in chain(k)]
        started = any(upd[k].get("Status") in ("Done", "In review", "In progress", "Blocked") for k in kids)
        a["Status"] = "In progress" if started else "Backlog"
json.dump(upd, open("plans/reports/swp/project-updates.json", "w"), ensure_ascii=False, indent=1)
json.dump(sim, open("plans/reports/swp/sim-sprint1.json", "w"), ensure_ascii=False, indent=1)
import collections
print(collections.Counter(v["status"] for v in sim.values()))
print("epic:", {k: (a["SWP"], a["Giờ ước lượng"]) for k, a in upd.items() if k.startswith("E") and "-" not in k})
