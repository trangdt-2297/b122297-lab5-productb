"""Gộp kết quả chấm của 5 lô worker thành payload sun-estimate, rồi kiểm tra bằng `sun_estimate.py validate`.
  python3 tools/swp_merge_payload.py
Đọc plans/reports/swp/{selection-out,batch-00N-output}.json, ghi plans/reports/swp/payload.json.
"""
import glob, json, datetime
D = "plans/reports/swp/"
sel = json.load(open(D + "selection-out.json"))
asm = {}
for f in sorted(glob.glob(D + "batch-00?-output.json")):
    for a in json.load(open(f))["assessments"]:
        assert a["issueRef"] not in asm, a["issueRef"]
        asm[a["issueRef"]] = a
CAL = {"isRepresentative": False, "selectionReasons": [], "approvedScope": None, "approvedComplexity": None, "issueSpecific": False,
       "matchedRuleId": None, "scopeBandDelta": 0, "complexityBandDelta": 0, "saturated": False, "status": "unchanged"}
KEEP = ("primaryDiscipline", "workType", "scopeSignature", "complexitySignature", "initialScope", "initialComplexity", "initialSWP",
        "confidence", "evidenceStatus", "rationale", "assumptions", "gaps", "supportingEvidence", "splitRecommended", "splitReason")
issues = []
for c in sel["selectedIssues"]:
    a = asm[c["issueRef"]]
    r = dict(c)
    r.update({k: a[k] for k in KEEP})
    if r["primaryDiscipline"] == "Unknown":  # hợp đồng skill: Unknown (vd. tài liệu/đào tạo) bắt buộc confidence=low
        r["confidence"] = "low"
    r.update(finalScope=a["initialScope"], finalComplexity=a["initialComplexity"], finalSWP=a["initialSWP"], calibration=dict(CAL))
    issues.append(r)
missing = {c["issueRef"] for c in sel["selectedIssues"]} ^ set(asm)
assert not missing, missing
parents = [{k: p[k] for k in ("sourceType", "issueRef", "url", "title", "labels", "issueType", "state", "status", "sprints",
                              "milestones", "project", "period", "parentRef", "provenance")} for p in sel["selectedParents"]]
payload = {"schemaVersion": "2.0", "scoringModel": "standard-work-point", "scoringModelVersion": "swp-matrix-v2",
           "run": {"sourceFamily": "github", "sourceLabel": "b122297-lab5-productb Project #1",
                   "sourceUrl": "https://github.com/users/trangdt-2297/projects/1", "project": "b122297-lab5-productb", "period": None,
                   "generatedAt": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), "calibrationStatus": "pending",
                   "selection": sel["selection"]},
           "issues": issues, "parents": parents, "representatives": [], "corrections": [], "calibrationRules": [], "caveats": []}
json.dump(payload, open(D + "payload.json", "w"), ensure_ascii=False)
print(len(issues), "issue,", len(parents), "parent")
