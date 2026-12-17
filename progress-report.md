# Báo cáo tiến độ — Sprint 1 (giả lập)

> **Số liệu giả lập.** Dự án chưa chạy thật. Trạng thái suy ra từ kế hoạch xếp Sprint (xem [estimate.md](estimate.md) mục 3 và PREMISE A-23..A-28): issue xong nếu kết thúc kế hoạch trước mốc chốt, 1 issue giả định bị chặn chờ làm rõ spec. Trạng thái ghi trên cột Status của Project; các issue GitHub tương ứng vẫn để mở.

## 1. Iteration

**Sprint 1**, 2027-01-04 → 2027-01-15 (10 ngày làm việc). Báo cáo chốt **cuối ngày làm việc 7 (2027-01-12)**. Sprint 1 gồm 25 issue, 113 SWP, 229.0 giờ, của epic E16 (làm rõ spec), E14 (migration schema) và E12 (nền tảng). Project: https://github.com/users/trangdt-2297/projects/1.

## 2. Trạng thái

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 14 | 46 | Đã xong theo kế hoạch đến hết ngày 7 |
| In review | 1 | 6 | Chờ review; chưa tính vào burndown |
| In progress | 5 | 37 | Đang làm, qua mốc chốt; #295 và #299 nằm trên đường găng |
| Blocked | 1 | 6 | #302 chờ trả lời #347 (kiểu số lượng) |
| Ready | 4 | 18 | Chưa bắt đầu, đến lượt trong ngày 8–10 |
| **Tổng Sprint 1** | 25 | 113 | 229.0 giờ kế hoạch |

Hoàn thành: 93.5/229.0 giờ (41%) sau 7/10 ngày; theo kế hoạch phải đạt 105.5 giờ.

## 3. Burndown

![Burndown Sprint 1](reports/burndown-sprint1.png)

| Ngày | Lý tưởng (giờ còn lại) | Theo kế hoạch | Thực tế (giả lập) |
|---|---|---|---|
| 0 | 229.0 | 229.0 | 229.0 |
| 1 | 206.1 | 225.0 | 225.0 |
| 2 | 183.2 | 195.5 | 195.5 |
| 3 | 160.3 | 191.5 | 191.5 |
| 4 | 137.4 | 183.5 | 183.5 |
| 5 | 114.5 | 139.5 | 139.5 |
| 6 | 91.6 | 135.5 | 135.5 |
| 7 | 68.7 | 123.5 | 135.5 |

Giờ còn lại tính theo giờ ước lượng của issue ở trạng thái Done; issue đang làm hoặc đang review chưa được tính.

**Giải thích độ lệch.** Đường thực tế sát đường kế hoạch đến ngày 6, rồi chậm 12.0 giờ ở ngày 7: một issue 12 giờ kế hoạch xong ngày 7 đang chờ review (#274) nên chưa tính Done. Đường kế hoạch cũng lệch đường lý tưởng vì việc Sprint 1 dồn về cuối: các issue E14 (20 giờ mỗi cái) kết thúc ở ngày 8–10, trong khi nửa đầu Sprint chủ yếu là việc làm rõ spec ngắn của E16. Đây là hình dạng thường thấy khi phụ thuộc chuỗi; không phải năng suất giảm.

## 4. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng mốc | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Chuỗi migration schema (E14) trễ làm kéo theo Sprint 2 | #295, #299 (đang làm); phụ thuộc: #300, #305, #310, #314, #316–#317, #326 | #299 chỉ còn dư 2,5 giờ trong Sprint 1. Trễ 1 ngày thì 7 issue của Sprint 2–3 không bắt đầu đúng hạn; mốc 'schema xong' của Sprint 1 (2027-01-15) lùi | Theo dõi hằng ngày; BE-1 hỗ trợ BE-3 phần SQL của #299 nếu đến ngày 9 chưa xong. Nếu vẫn trễ, dời #300 sang Sprint 3 | BE-1 và BE-3 báo tiến độ 2027-01-14; trưởng nhóm quyết định dời #300 vào 2027-01-15 |
| Chờ khách trả lời kiểu số lượng (int hay numeric) làm tắc cột schema | #302 (Blocked), #347; phụ thuộc: #248, #280, #310–#311, #319 | 5 issue phụ thuộc (Sprint 11, 11, 2, 2, 3); làm sai kiểu thì phải sửa migration sau khi dữ liệu đã nạp | Gửi câu hỏi #347 cho Khách hàng A kèm phương án mặc định (giữ int, PREMISE D-02); nếu đến hạn chưa có trả lời thì chốt phương án mặc định và ghi vào PREMISE | BrSE-1 gửi 2027-01-13; hạn chốt 2027-01-15 |
| BrSE-1 kín lịch Sprint 1, mọi việc làm rõ spec đều qua một người | #357, #358, #359 (chưa xong) | BrSE-1 có 61.5/64 giờ ở Sprint 1; chỉ cần một câu hỏi của khách kéo dài là các issue chờ làm rõ trễ theo (#347, #348, #349 đã xong, còn lại chưa) | Đưa các issue loại DESIGN của E16 sang BE-1 (người đã nắm schema); BrSE-1 chỉ giữ phần làm việc với khách | Trưởng nhóm, trước buổi lập kế hoạch Sprint 2 (2027-01-18) |
| Sprint 1 chỉ dùng 33% công suất, đội chờ việc | Sprint 1: 229/704 giờ | Số velocity Sprint 1 thấp làm sai mốc dự báo; FE-1, FE-2, QA-1, QA-2, BE-4 chưa có việc vì mọi issue của họ phụ thuộc E14/E16 | Thêm issue chuẩn bị không phụ thuộc: thiết kế test (QA), dựng khung FE theo wireframe; không dùng velocity Sprint 1 để dự báo | Trưởng nhóm, lập kế hoạch Sprint 2 (2027-01-18) |
| Epic giờ lái (E07) dồn vào Sprint 6–9, sát cổng UAT | E07: 44 issue, Sprint 6–9 | Epic ràng buộc chính nên rủi ro cao: bộ so khớp TS↔SQL và cổng publish phụ thuộc E14. Trễ E14 ở Sprint 1–2 lan thẳng vào E07 | Giữ #299, #300 trong Sprint 1–2; chạy sớm bộ so khớp TS↔SQL trên fixture ngay khi có hai luật đầu | BE-2, BE-3; kiểm điểm ở Sprint 4 (2027-02-15) |
| Ước lượng E10, E12, E13 thiếu căn cứ thiết kế | Các issue nhãn no-detail-design (59 issue) | Sai số có thể lớn (E10 chỉ 7,8 ngày so với 34,4 ngày của LAB-1); ảnh hưởng mốc cuối nhưng chưa ảnh hưởng Sprint 1 | Làm detail design F010–F013 trước Sprint 5 rồi chấm lại SWP | BrSE-1 và BE-4, hạn 2027-03-01 |
