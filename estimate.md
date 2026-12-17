# Estimate — LAB-5

## 1. Báo cáo HTML của skill

Đường dẫn: [`reports/sun-estimate-report.html`](reports/sun-estimate-report.html). Skill `sun-estimate` (Scope × Complexity → Standard Work Point) đọc 338 issue từ Project, chấm xong, chọn 5 đại diện cho tôi duyệt, rồi xuất một file HTML tự chứa. Tôi tải file này về từ repo để mở (không cần mạng).

## 2. Issue skill chọn để duyệt

Skill chọn tối đa 5 issue đại diện theo quy tắc cố định (nhỏ nhất, trung vị thấp, lớn nhất, ngoại lệ, tin cậy thấp nhất). Tôi duyệt từng issue, hai vòng: mức độ khó rồi điểm cụ thể.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| #38 [F002] Hàm validate-beef-individual-id (ALG-021), mã bò 10 số không đệm | S1 × C1 → 1 SWP (single-component; routine) | 1 SWP (giữ nguyên) | Chọn làm đại diện vì: nhỏ nhất lô. Tôi duyệt hai vòng (mức độ rồi điểm cụ thể) và đồng ý với skill. Lý do của skill: Một hàm thuần: trim, đổi toàn góc, regex 10 số, trả mã lỗi; quy tắc rõ, không đệm 0. |
| #184 [F008] API master logger (devices): tạo/sửa có duyệt, hiệu lực không chồng, dải khớp khu | S3 × C2 → 5 SWP (multi-component; stateful) | 5 SWP (giữ nguyên) | Chọn làm đại diện vì: trung vị thấp. Tôi duyệt hai vòng (mức độ rồi điểm cụ thể) và đồng ý với skill. Lý do của skill: API GET/POST/PATCH logger-devices: hiệu lực không chồng, temp_band khớp zone, maker-checker; ràng buộc nhiều nhưng ở một lớp API. |
| #166 [F007] publish_route (A8): khóa DRIVER, lý do từ v2, POST publish và test song song | S8 × C3 → 16 SWP (cross-layer; stateful, concurrency, operational-safety) | 16 SWP (giữ nguyên) | Chọn làm đại diện vì: lớn nhất lô. Tôi duyệt hai vòng (mức độ rồi điểm cụ thể) và đồng ý với skill. Lý do của skill: publish_route: advisory lock theo tài xế, idempotency, expected_rev, lý do từ v2 ở API và DB, MapFreshnessGuard, ETag; test song song trên DB thật; gom 7 sub-issue. |
| #26 [F001] Duyệt dùng chung: decide_approval A18, trả lại A19, rút A20, danh sách A17 | S8 × C3 → 16 SWP (multi-component, cross-layer; stateful, concurrency) | 16 SWP (giữ nguyên) | Chọn làm đại diện vì: ngoại lệ so với nhóm. Tôi duyệt hai vòng (mức độ rồi điểm cụ thể) và đồng ý với skill. Lý do của skill: Gộp 4 phần: decide_approval (khóa FOR UPDATE, MFA, maker-checker, dispatch 6 handler), reject, cancel, danh sách A17 và bộ test tích hợp SC-001/002/003/007, US101, đua duyệt/rút. |
| #208 [F008] [INFERRED] Màn SCR038 hàng đợi thiếu ghi chép HACCP và sổ vệ sinh/khách | S3 × C1 → 4 SWP (multi-component; routine) | 4 SWP (giữ nguyên) | Chọn làm đại diện vì: độ tin cậy thấp nhất. Tôi duyệt hai vòng (mức độ rồi điểm cụ thể) và đồng ý với skill. Lý do của skill: Màn SCR038: hàng đợi mục thiếu, xử lý từng mục kèm note/file, form ghi vệ sinh/khách; chưa có spec màn riêng, theo A16/A17, cần wireframe. |

Nhận xét: cả 5 đại diện tôi đều giữ nguyên, nên không có luật hiệu chỉnh nào lan sang issue khác (trạng thái hiệu chỉnh: `accepted`). Điều này nghĩa là lần duyệt chỉ kiểm được 5 điểm; 333 issue còn lại dựa vào độ nhất quán của 5 worker chấm. Độ tin cậy: 243 cao, 81 trung bình, 14 thấp (12 trong số này là việc tài liệu/đào tạo, skill xếp vào nhóm Unknown nên bắt buộc để độ tin cậy thấp).

## 3. Quy ước SWP → giờ

**Cách chọn:** hệ số tuyến tính cố định cộng một hệ số rủi ro nhỏ cho đúng hai nhóm ràng buộc, không bảng tra theo từng khoảng. Lý do chọn: dễ kiểm tra, dễ giải thích cho khách, và độ khó đã nằm trong SWP nên không nhân thêm lần nữa.

Quy tắc áp dụng thống nhất cho mọi issue lá:

1. **1 SWP = 2,0 giờ**: mốc đo bằng issue nhỏ nhất (#38, 1 SWP: một hàm thuần, có test, có review ≈ 2 giờ).
2. **Hệ số rủi ro 1,15** cho issue có ràng buộc `driver-hours-2024` và `offline-pod`; mọi issue khác nhân 1,0. Hai nhóm này là nhóm LAB-1 xếp rủi ro cao (dự phòng 30% so với trung bình 20%) mà SWP chưa bao hết (luật pháp có thể đổi, kiểm thử trên thiết bị thật).
3. Làm tròn **lên 0,5 giờ**.
4. **Không cộng dự phòng riêng** vào từng issue. Dự phòng để cấp dự án, nên cột giờ này nhỏ hơn số của LAB-1 (có dự phòng 15–30%).
5. Epic và issue cha = **tổng thuần** giờ và SWP của con.
6. Giờ là giờ làm của người nhận việc, gồm code, test của issue và chờ review; không gồm họp.

Ví dụ: #166 = 16 SWP × 2,0 × 1,15 = 36,8 → 37,0 giờ. #38 = 1 × 2,0 = 2,0 giờ. #184 = 5 × 2,0 = 10,0 giờ.

Lưu ý trung thực: tổng giờ (4003.5) gần như bằng tổng ngày công khối phát triển của LAB-1 (500,3 ngày × 8 giờ). Khi chọn hệ số 2,0 tôi đã biết tổng của LAB-1, nên sự trùng khớp này không phải kiểm chứng độc lập; chỉ nên xem hai con số là cùng bậc độ lớn.

## 4. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 E01 F001 Master & phiên bản quy tắc | 21 | 121 | 247.0 |  |
| #2 E02 F002 Nhập hàng & kiểm hàng | 18 | 86 | 172.0 |  |
| #3 E03 F003 Tồn kho & trạng thái lô | 12 | 64 | 128.0 |  |
| #4 E04 F004 Đơn hàng & phân bổ theo quy tắc hạn dùng | 27 | 126 | 252.0 |  |
| #5 E05 F005 Bốc xếp & xuất hàng | 18 | 88 | 176.0 |  |
| #6 E06 F006 Giao hàng & POD | 26 | 130 | 291.0 | 20 issue offline-POD hệ số 1,15 |
| #7 E07 F007 Lập tuyến & kiểm tra giờ lái | 44 | 277 | 622.5 | Epic ràng buộc chính: giờ lái 改善基準告示; 35 issue hệ số 1,15 |
| #8 E08 F008 Giám sát nhiệt độ, 逸脱 & hồ sơ HACCP | 29 | 181 | 362.0 |  |
| #9 E09 F009 Truy xuất nguồn gốc & thu hồi | 19 | 120 | 240.0 |  |
| #10 E10 F010 Báo cáo & audit export | 6 | 31 | 62.0 | Chưa có detail design — độ tin cậy thấp |
| #11 E11 F011 Tích hợp hệ thống ngoài | 14 | 81 | 165.0 | Một phần chưa có detail design |
| #12 E12 F012 Nền tảng: OIDC/MFA, RBAC + RLS, event log, mã hóa, observability, lưu trữ, FE nền và hạ tầng AWS | 24 | 153 | 307.0 | Một phần chưa có detail design |
| #13 E13 F013 Migration dữ liệu | 15 | 84 | 168.0 | Chưa có detail design — độ tin cậy thấp |
| #14 E14 Schema migration và xử lý 51 điểm lệch prototype | 30 | 234 | 472.5 | Theo 51 điểm lệch prototype ↔ thiết kế |
| #15 E15 Kiểm thử hệ thống, UAT, cutover và bàn giao | 21 | 133 | 270.0 | Test hệ thống/UAT/chuyển đổi; test từng BL đã nằm trong issue feature |
| #346 E16 Làm rõ spec LAB-4 trước khi làm | 14 | 33 | 68.5 | Việc của BrSE; không phải phát triển |
| **Tổng** | 338 | 1942 | 4003.5 | ≈ 500 ngày công (8 giờ/ngày). Không cộng thêm dòng epic/issue cha trên Project (đã là tổng của con) |

## 5. So với estimate LAB-1

LAB-1 tính bằng ngày công (1 ngày = 8 giờ) và đã gồm dự phòng 15/20/30% theo mức rủi ro; LAB-5 tính bằng giờ và chưa gồm dự phòng. Bảng đổi cột LAB-5 sang ngày công để so. Chỉ so được các hạng mục có đối ứng; phân tích/thiết kế (176,6), chuyển giao (69,4) và quản lý dự án (206,9) của LAB-1 không có trong backlog LAB-5.

| Phần | LAB-1 (ngày công) | LAB-5 (ngày công) | Chênh | Vì sao |
|---|---|---|---|---|
| E01 ↔ F01 | 40.6 | 30.9 | -9.7 | LAB-4 chốt bảng handler và phiên bản luật; phần duyệt dùng chung gộp một issue lớn (#26). Chênh âm chủ yếu do bỏ dự phòng 15–30% của LAB-1. |
| E02 ↔ F02 | 35.1 | 21.5 | -13.6 | Bỏ dự phòng 20–30% của LAB-1; test gộp vào issue code. PREMISE S-03..S-06 thêm nhánh rút/sửa lô nhưng ít tốn công. |
| E03 ↔ F03 | 34.1 | 16.0 | -18.1 | LAB-4 đã có bảng luật chuyển trạng thái nên bớt bất định. PREMISE S-04, S-06. |
| E04 ↔ F04 | 60.7 | 31.5 | -29.2 | LAB-1 để dự phòng 30% vì chưa có thuật toán phân bổ; LAB-4 đã chốt (ALG-xxx, ADR-0007) nên bớt bất định. PREMISE S-01, S-10. |
| E05 ↔ F05 | 22.2 | 22.0 | -0.2 | Gần bằng LAB-1 dù bỏ dự phòng, vì PREMISE S-07 thêm việc ở kiểm bốc 2 bước. |
| E06 ↔ F06 | 36.0 | 36.4 | +0.4 | Gần bằng LAB-1; phần offline có hệ số 1,15 bù lại bỏ dự phòng. PREMISE S-08, A-19. |
| E07 ↔ F07 | 58.3 | 77.8 | +19.5 | Tăng: tách riêng từng luật giờ lái, cổng publish, bộ so khớp TS↔SQL, sổ giờ làm (đúng yêu cầu đề); cộng thêm hệ số 1,15. PREMISE S-11, S-12, A-07, A-09, A-10, S-17. |
| E08 ↔ F08 | 38.7 | 45.2 | +6.5 | Tăng dù bỏ dự phòng: PREMISE S-05, S-13, S-16 thêm job nhập logger và giao dịch riêng cho 逸脱 ZONE_MISMATCH. |
| E09 ↔ F09 | 26.8 | 30.0 | +3.2 | Tăng nhẹ dù bỏ dự phòng: PREMISE S-14 đổi mô hình bảng recall_case_lots (D-09). |
| E10 ↔ F10 | 34.4 | 7.8 | -26.6 | Giảm mạnh và **chưa đáng tin**: F010 chưa có detail design LAB-4 (nhãn no-detail-design), chỉ có 6 issue theo mức RFP; cần chấm lại sau khi có thiết kế. PREMISE S-15. |
| E11 ↔ F11 | 18.9 | 20.6 | +1.7 | Gần bằng LAB-1; F011 chưa có detail design nên giữ mức RFP. PREMISE S-13, S-16. |
| E12 ↔ Nền tảng & hạ tầng | 77.1 | 38.4 | -38.7 | Giảm: LAB-1 gom hạ tầng, CI/CD, bảo mật, vận hành; LAB-5 chỉ phân rã phần LAB-4 đã có ADR. Phần vận hành/giám sát ngoài ADR chưa có issue, cần kiểm lại. PREMISE A-12, A-14..A-18. |
| E13 ↔ F13 | 51.0 | 21.0 | -30.0 | Giảm mạnh và **chưa đáng tin**: F013 chưa có detail design; migration chưa biết khối lượng dữ liệu thật. PREMISE A-20. |
| E15 ↔ Kiểm thử hệ thống & phi chức năng | 115.1 | 33.8 | -81.3 | Giảm mạnh: LAB-5 đã tính test cho từng BL trong issue của feature (quy tắc gộp test vào code); E15 chỉ còn test hệ thống, UAT, chuyển đổi. LAB-1 còn gồm cả môi trường, kiểm thử phi chức năng và hỗ trợ khách. PREMISE A-14, A-16, A-22. |
| E14 (mới) | — (nằm rải trong các hạng mục LAB-1) | 59.1 | +59.1 | Migration schema và 51 chỗ lệch prototype ↔ thiết kế; LAB-1 chưa biết trước. PREMISE S-09, S-14, S-16..S-18, A-14, A-21. |
| E16 (mới) | — | 8.6 | +8.6 | Việc làm rõ 14 chỗ hở của spec (BrSE/thiết kế); phát sinh từ chính bước phân rã. |

Tổng các hạng mục có đối ứng: LAB-1 649.0, LAB-5 432.8 ngày công. Phần lớn chênh âm nằm ở E15, E12, E13, E10 là chỗ LAB-4 chưa thiết kế sâu hoặc LAB-1 gom rộng; riêng E07 tăng vì đề yêu cầu tách giờ lái. Chưa dùng chênh này để kết luận LAB-1 dư hay LAB-5 thiếu.
