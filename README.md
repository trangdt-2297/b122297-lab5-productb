# LAB-5 — Break task, GitHub Project và báo cáo tiến độ

- **Dự án:** Product B — hệ thống quản lý kho lạnh 3 dải nhiệt (Khách hàng A)
- **Mã học viên:** b122297
- **Đề:** Product B (có ràng buộc giờ làm tài xế theo 改善基準告示, áp dụng từ 2024)

## 1. Tổng quan

- **Đầu vào:** bộ thiết kế LAB-4 nộp ngày 2026-12-16 (`specs/`: 13 function, 9 feature có detail design F001–F009, 11 ADR, 56 bảng). Bộ thiết kế này không nằm trong repo (có phần suy ra từ RFP); backlog dẫn về LAB-4 bằng mã (F007, BL135, ADR-0008, SCR033…).
- **PREMISE đổi so với LAB-4:** có. 18 chỗ sửa/bổ sung thiết kế, 28 giả định, 13 quyết định. Xem [PREMISE.md](PREMISE.md). Các file trong LAB-4 không bị sửa; thay đổi nằm ở backlog và PREMISE này.
- **Số epic:** 16 (15 epic theo function/hạng mục kỹ thuật + 1 epic E16 làm rõ spec). **344 issue**, trong đó 338 issue lá được chấm SWP; 6 mục là issue cha gộp từ sub-issue.
- **Tổng ước lượng:** 1942 SWP, 4003.5 giờ (≈ 500 ngày công), xem [estimate.md](estimate.md).
- **Sprint giả lập:** Sprint 1 (2027-01-04 → 2027-01-15), chốt số liệu cuối ngày làm việc thứ 7 (2027-01-12). Số liệu tiến độ là **giả lập** theo kế hoạch, không phải dự án thật. Xem [progress-report.md](progress-report.md).

## 2. Liên kết

| Mục | Liên kết |
|---|---|
| Repo (công khai) | https://github.com/trangdt-2297/b122297-lab5-productb |
| GitHub Project (công khai) | https://github.com/users/trangdt-2297/projects/1 |
| Báo cáo HTML của skill chấm SWP | [reports/sun-estimate-report.html](https://github.com/trangdt-2297/b122297-lab5-productb/blob/main/reports/sun-estimate-report.html) (tải về rồi mở; file tự chứa, không cần mạng) |
| Biểu đồ burndown Sprint 1 | [reports/burndown-sprint1.png](https://github.com/trangdt-2297/b122297-lab5-productb/blob/main/reports/burndown-sprint1.png) |

Ghi chú: repo, issue, file báo cáo và Project đều **mở được khi không đăng nhập** (kiểm tra ngày 2026-12-17 bằng truy cập không kèm token, đều trả 200; trang Project hiển thị tiêu đề "LAB-5 Product B — Backlog R1.0"). Chưa thử trong cửa sổ ẩn danh của trình duyệt thật; nếu thầy/cô thấy lỗi, nhờ báo để tôi kiểm lại. File HTML cần tải về để xem giao diện, vì GitHub chỉ hiện mã nguồn.

## 3. Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| README.md | Tổng quan, liên kết, bảng Spec → epic (file này) |
| PREMISE.md | Thay đổi spec so với LAB-4, giả định, quyết định |
| task-breakdown.md | Nguyên tắc chia, DoD, Spec → issue, ràng buộc tách riêng, chỗ hở của spec |
| estimate.md | Kết quả skill chấm SWP, quy đổi giờ, tổng theo epic, so với LAB-1 |
| progress-report.md | Báo cáo tiến độ Sprint 1 (giả lập): trạng thái, burndown, rủi ro trễ |
| AI-report.md | Cách dùng AI, cách duyệt, điểm yếu |
| reports/ | Báo cáo HTML của skill sun-estimate và biểu đồ burndown |
| backlog/ | Dữ liệu backlog dạng YAML (16 epic, issue, tiêu chí chấp nhận, phụ thuộc), danh sách chỗ hở, ánh xạ key → số issue |
| tools/ | Script tự viết: tạo issue, đồng bộ Project, gộp kết quả SWP, quy đổi giờ và xếp Sprint, dựng bản giả lập |
| plans/ | Hợp đồng chia task cho agent, nhật ký duyệt, bản nháp PREMISE, dữ liệu trung gian của lần chấm SWP |

Không có thư mục `skills/`: không dùng skill tự viết hay tự sửa.

## 4. Spec → epic

| Spec | Epic #số — tên | Ghi chú (ràng buộc) |
|---|---|---|
| F001, SCR004, SCR010, ADR-0003, ADR-0004, ADR-0006, ADR-0009 | #1 E01 F001 Master & phiên bản quy tắc (rule_versions, hợp đồng khách–SKU, duyệt maker-checker) | expiry-rules (7 issue), driver-hours-2024 (4 issue), temp-zones (2 issue) |
| F002, SCR012, ADR-0003, ADR-0004, ADR-0006, ADR-0009 | #2 E02 F002 Nhập hàng & kiểm hàng (SCR012 trên HT), tạo lô, duyệt đổi loại hạn, sửa thuộc tính lô | temp-zones (4 issue), traceability-legal (4 issue), expiry-rules (4 issue) |
| F003, SCR018, ADR-0003, ADR-0004, ADR-0009 | #3 E03 F003 Tồn kho & trạng thái lô (SCR018), bảng luật chuyển trạng thái, di chuyển lô | temp-zones (7 issue), expiry-rules (1 issue) |
| F004, ADR-0007, ADR-0003, ADR-0006, ADR-0009, SCR021, SCR022, SCR023, SCR024 | #4 E04 F004 Đơn hàng & phân bổ theo quy tắc hạn dùng (engine loại trừ 6 bước) | expiry-rules (13 issue), traceability-legal (1 issue), temp-zones (1 issue) |
| F005, SCR026, ADR-0003, ADR-0005, ADR-0007 | #5 E05 F005 Bốc xếp & xuất hàng (kiểm bốc 2 bước, 出荷確定, 積込取消 trên máy cầm tay) | expiry-rules (5 issue), temp-zones (4 issue) |
| F006, SCR032, ADR-0005, ADR-0003, ADR-0009 | #6 E06 F006 Giao hàng & POD (PWA tài xế, offline có mã hóa, chứng cứ có hash và version) | offline-pod (20 issue), temp-zones (3 issue) |
| F007, ADR-0008, ADR-0006, ADR-0003 | #7 E07 F007 Lập tuyến & kiểm tra giờ lái (改善基準告示) | driver-hours-2024 (35 issue) |
| F008, ADR-0003, ADR-0006, ADR-0009 | #8 E08 F008 Giám sát nhiệt độ, 逸脱 & hồ sơ HACCP | temp-zones (17 issue), expiry-rules (1 issue) |
| F009, ADR-0003, ADR-0009 | #9 E09 F009 Truy xuất nguồn gốc & thu hồi | traceability-legal (6 issue) |
| F010, FT10-03, FT10-04, SCR044, ADR-0010 | #10 E10 F010 Báo cáo & audit export (P0: FT10-03, FT10-04) | không có ràng buộc đặc thù; có issue chưa có detail design LAB-4 (nhãn no-detail-design) |
| F011, FT11-01, FT11-02, FT11-03, FT11-04, FT11-05, ADR-0010, ADR-0004, ADR-0002 | #11 E11 F011 Tích hợp hệ thống ngoài (ERP, IdP, bản đồ, mail relay, logger CSV, archive) | driver-hours-2024 (1 issue), temp-zones (1 issue); có issue chưa có detail design LAB-4 (nhãn no-detail-design) |
| F012, FT12-01, FT12-02, FT12-03, FT12-04, FT12-05, FT12-06, ADR-0001, ADR-0002, ADR-0004, ADR-0009 | #12 E12 F012 Nền tảng: OIDC/MFA, RBAC + RLS, event log, mã hóa, observability, lưu trữ, FE nền và hạ tầng AWS | offline-pod (1 issue); có issue chưa có detail design LAB-4 (nhãn no-detail-design) |
| F013, FT13-01, FT13-02, FT13-03, ADR-0011, ADR-0010, DR-MIG-01, S4-01 | #13 E13 F013 Migration dữ liệu (lineage từng dòng, profiling, mapping, đối soát, rehearsal) | expiry-rules (3 issue), temp-zones (1 issue), traceability-legal (1 issue); có issue chưa có detail design LAB-4 (nhãn no-detail-design) |
| ADR-0011, database/prototype-vs-design, GAP-001..GAP-051, data-dictionary | #14 E14 Schema migration và xử lý 51 điểm lệch prototype (GAP-001..051) | expiry-rules (3 issue), temp-zones (3 issue), driver-hours-2024 (2 issue), traceability-legal (2 issue) |
| ADR-0011, ADR-0001, ADR-0002, NFR-PERF-01, NFR-PERF-02, NFR-BCP-01, NFR-AVL-01, NFR-ACC-01, NFR-SEC-01, ACC-FUN-01, ACC-DATE-01, ACC-SCH-01, ACC-TEMP-01, ACC-TRC-01, ACC-NFR-01, ACC-MIG-01, ACC-GO-01, S4-02, S5-01 | #15 E15 Kiểm thử hệ thống, UAT, cutover và bàn giao | traceability-legal (2 issue), expiry-rules (1 issue), driver-hours-2024 (1 issue), temp-zones (1 issue), offline-pod (1 issue) |
| PREMISE, gaps-final | #346 E16 Làm rõ spec LAB-4 trước khi làm | driver-hours-2024 (2 issue), traceability-legal (1 issue), offline-pod (1 issue) |
