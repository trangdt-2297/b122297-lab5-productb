# LAB-5 Breakdown Contract (đọc TRƯỚC khi viết bất kỳ file backlog nào)

"Hợp đồng chung" cho mọi agent break task. Brief riêng của bạn mâu thuẫn với file này thì file này thắng.

## 0. Mục tiêu
Từ bộ thiết kế LAB-4 (Product B, kho lạnh 3 dải nhiệt), break thành backlog **epic → issue → sub-issue** để đưa lên GitHub Project thật. Backlog này là release **R1.0** (56 feature P0). Feature P1 (R1.1) không thành issue, chỉ ghi vào danh sách "phần spec chưa thành issue".

**Bạn KHÔNG ước lượng** (không ghi SWP, giờ, size, "nhỏ/lớn"). SWP sẽ do skill chấm rồi người review. Nhiệm vụ của bạn: chia task đủ rõ, đủ nhỏ, để skill chấm có căn cứ.

## 1. Nguồn đầu vào (chỉ đọc)
- LAB-4 specs: `~/LAB-Study/LAB-4/specs/` (gốc). Đọc `generated/feature-list.md`, `generated/screen-list.md`, `generated/behavior-logic.md`, `generated/traceability-matrix.md` để định hướng, rồi đọc `features/<F>/functional-spec.md` + `technical-spec.md` và `screens/SCR*/spec.md` của epic mình.
- ADR: `decisions/`. DB: `database/data-dictionary.md`, `database/prototype-vs-design.md` (GAP-###).
- PREMISE LAB-4: `specs/PREMISE.md`.
- LAB-1 WBS: `~/LAB-Study/LAB-1/data/wbs-tasks.yaml` (chỉ để biết LAB-1 từng chia thế nào; không copy số ước lượng).
- Prototype LAB-2: `~/LAB-Study/LAB-2/` (chỉ để biết phần đã có: GAP và phần "as-built").
- Không đọc `.env*`.

## 2. Cấp bậc
- **Epic** = một function (F001…F013) hoặc nhóm xuyên suốt (E14 Schema migration/prototype gap, E15 Kiểm thử–UAT–cutover).
- **Issue** = một mảnh giá trị kiểm chứng độc lập (một action API + màn hình tương ứng, hoặc một cụm rule). Đây là đơn vị được chấm SWP.
- **Sub-issue** = chỉ tách khi issue vượt độ hạt (xem §3). Sub-issue cũng được chấm SWP. Issue cha có sub-issue thì cha không tự chấm (tổng của con).

## 3. Độ hạt
- Issue lá làm được trong khoảng **0,5–3 ngày** cho một người. Nhỏ hơn 0,5 ngày thì gộp vào issue gần nhất. Lớn hơn 3 ngày thì tách sub-issue.
- Tách sub-issue theo **lớp việc có thể giao cho người khác nhau** (DB/migration · API/logic · UI · Test) hoặc theo **nhánh rule độc lập** (ví dụ từng luật giờ lái).
- Tách ngay khi: (a) có >1 nhánh rule nghiệp vụ độc lập cần test riêng; (b) chạm cả DB + API + UI và mỗi lớp >1 ngày; (c) có phụ thuộc ngoài (ERP, IdP, bản đồ).
- Mỗi issue phải trả lời được: *xong thì ai kiểm và kiểm bằng gì?* Không có câu trả lời → quá mơ hồ, viết lại.
- Mỗi action trong Action Index của technical spec phải nằm trong ít nhất một issue (ghi mã action). Mỗi BL của epic phải nằm trong ít nhất một issue (ghi mã BL). Không phủ thì ghi vào `unmapped`.

## 4. Định nghĩa xong (DoD) — áp cho mọi issue, không lặp lại trong từng issue
1. Code đã merge vào nhánh chính sau khi review.
2. Có test cho từng BL/validation ghi trong issue (unit hoặc test DB function); path lỗi chính có test.
3. Đáp ứng từng dòng "Tiêu chí chấp nhận" của issue; message/mã lỗi khớp spec.
4. Không còn TODO/stub giả lập; migration có script đi và script lùi (ADR-0011).
5. Tài liệu API/màn hình cập nhật nếu lệch spec, và ghi vào PREMISE nếu đổi thiết kế.
Issue có thêm DoD riêng thì ghi trong "Tiêu chí chấp nhận".

## 5. Ràng buộc đặc thù của Product B — phải tách riêng
**Giới hạn giờ lái xe tải từ 2024 (改善基準告示)** — module F007, ADR-0008, `rule_versions` kind DRIVER (F001):
- Mỗi luật kiểm tra là **một issue/sub-issue riêng** (拘束 ngày, số ngày >14h/tuần, 休息, 連続運転 ≤4h và 中断, trung bình 2 ngày, 2 tuần, 284h/tháng, 3.300h/năm), không gộp thành "làm checker".
- Gate publish (`check_driver_hours_hard` trong `publish_route`), parity test TS↔SQL, sổ giờ làm (`driver_work_logs`), `driver_daily_totals`, kiểm thực tế sau chuyến, version luật DRIVER, màn SCR028/029/033 — mỗi cụm là issue riêng.
- Gắn label `constraint:driver-hours-2024` cho mọi issue thuộc nhóm này (kể cả của F001/F005 nếu thật sự chịu ràng buộc).
- Ghi trong issue: nguồn luật (BL, FR-SCH-*), và lý do tách riêng.
Các ràng buộc khác (không bắt buộc tách epic riêng nhưng gắn label): `constraint:expiry-rules` (賞味/消費, 日付逆転, 1/3–1/2), `constraint:temp-zones`, `constraint:offline-pod`, `constraint:traceability-legal` (gạo, bò).

## 6. Sơ đồ file đầu ra (mỗi agent tạo file riêng, không sửa file của agent khác)
Thư mục: `~/LAB-Study/LAB-5/backlog/`. Tên file: `E<nn>-<slug>.yaml`, một file một epic, và một file `<tên-agent>-gaps.yaml`.

### 6.1 Epic file
```yaml
epic:
  id: E07
  title: "F007 Lập tuyến & kiểm tra giờ lái (改善基準告示)"
  spec_refs: [F007, ADR-0008]
  release: R1.0
  summary: "1–3 câu"
issues:
  - key: E07-01              # E<nn>-<số hai chữ số>, duy nhất toàn repo
    parent: null             # key của issue cha nếu là sub-issue
    title: "[F007] ... (ngắn, <90 ký tự, động từ đầu)"
    layer: api|db|ui|test|infra|doc|mixed
    role: BE|FE|QA|INFRA|BRSE|DESIGN
    labels: [layer:api, role:be, constraint:driver-hours-2024]
    spec_refs: [F007-A07, BL135, SCR028, PERM070, table:route_checks, GAP-021]
    depends_on: [E07-01]     # key khác
    body: |                  # Markdown, tiếng Việt + thuật ngữ JP, theo mẫu §7
      ...
    acceptance:              # checklist, 3–8 dòng, kiểm chứng được
      - "..."
    constraint: "driver-hours-2024 | offline-pod | expiry-rules | temp-zones | traceability-legal | none"
    why_separate: "chỉ điền khi constraint != none: vì sao tách riêng"
unmapped:                    # phần spec của epic này KHÔNG thành issue
  - spec: "F007 FT07-04 chèn điểm nghỉ tự động"
    reason: "R1.1 (PREMISE §1)"
```

### 6.2 Gaps file
```yaml
gaps:
  - spec: "F007 technical-spec A12"
    gap: "mô tả chỗ hở/mâu thuẫn tìm thấy KHI BREAK (ví dụ spec không nói X, hoặc A và B mâu thuẫn)"
    evidence: "đường dẫn:dòng hoặc mã BL"
    handling: "fix-design|assumption|clarify-issue|leave-open"
    proposal: "đề xuất cụ thể (giả định/ sửa thiết kế gì); nếu clarify-issue thì tiêu đề issue làm rõ"
```
Chỉ ghi gap **thật sự phát hiện khi break** (ví dụ: không viết nổi tiêu chí chấp nhận vì spec mơ hồ; hai spec khác nhau về thứ tự; thiếu lỗi/validation; thiếu phụ thuộc). Không ghi lại các điểm mở đã có sẵn trong LAB-4 trừ khi nó chặn việc chia task.

## 7. Mẫu body issue
```
**Mục tiêu:** 1–2 câu: làm xong thì hệ thống làm được gì.
**Phạm vi:** những gì có / không có (nếu cần).
**Spec:** liên kết bằng mã (F007-A07, BL135, SCR028, ...). Không chép nguyên văn spec.
**Ghi chú kỹ thuật:** hàm DB/endpoint/bảng liên quan; thứ tự khóa (ADR-0003 §2.7) nếu có.
**Phụ thuộc:** issue khác.
```
Tiêu chí chấp nhận nằm ở trường `acceptance`, không lặp trong body.

## 8. Quy tắc cứng
- **Ngôn ngữ:** tiếng Việt tự nhiên, ngắn gọn; giữ thuật ngữ JP (賞味期限, 消費期限, 日付逆転禁止, 改善基準告示, 拘束時間, 休息期間, 逸脱, 保留…).
- **Công khai:** repo và Project sẽ **public**. Gọi khách là "Khách hàng A". Không ghi chi phí, đơn giá, ¥, URL môi trường/deploy/Supabase/repo, email, key. **Không chép nội dung RFP**; chỉ dẫn mã yêu cầu (FR-…, BR-…). Không chép nguyên văn spec LAB-4 dài; dẫn bằng mã.
- **Không bịa:** mọi rule/mã phải có trong spec; chỗ suy luận ghi `[INFERRED]`.
- **Không ước lượng** (xem §0).
- **Bẫy nghiệp vụ** phải đúng: chỉ 消費期限 là hard stop (賞味期限 chỉ cảnh báo + xác nhận); 日付逆転禁止 so với dòng giao đã chấp nhận gần nhất của cùng cặp khách–SKU; 1/3–1/2 là 商慣行, không mặc định 1/3; ngưỡng nhiệt là chính sách công ty; giờ lái là luật và là cổng cứng khi publish; truy xuất bắt buộc luật chỉ gạo và bò; mã bò 9 số không đệm.
- Không đọc `.env*`.

## 9. Báo cáo cuối của agent (≤25 dòng)
- file đã tạo, số issue / sub-issue theo epic;
- số action và BL được phủ / không phủ (và vì sao);
- số gap ghi vào gaps file;
- 3 issue mà bạn thấy khó chia nhất và vì sao;
- Status: DONE | DONE_WITH_CONCERNS | BLOCKED.
