# AI-report — LAB-5

## 1. Công cụ AI và cách viết prompt theo từng việc

**Công cụ.** Claude Code (mô hình Sonnet 5.5 trong phiên này) với: skill `tkm:sun-estimate` (chấm SWP), `tkm:confidence` (tag độ tin cậy), `gh` CLI (tạo repo, issue, Project), agent con `general-purpose` chạy song song. Không có skill tự viết hay tự sửa.

**Chia task.** Tôi không đưa spec cho agent rồi bảo "chia task". Tôi viết một *hợp đồng* ([plans/lab5-breakdown-contract.md](plans/lab5-breakdown-contract.md)) và giao 4 agent chạy song song theo nhóm epic. Hợp đồng gồm: phân cấp epic/issue/sub-issue, độ hạt (0,5–3 ngày, gộp nếu nhỏ hơn), mỗi action và mỗi BL phải nằm trong ít nhất một issue (nếu không thì ghi `unmapped` kèm lý do), DoD, luật giờ lái tách riêng từng luật, nhãn ràng buộc, schema YAML đầu ra, và quy định tuyệt đối không ước lượng giờ ở bước này. Đầu ra là YAML để script kiểm tra được.

**Chấm SWP.** Skill `sun-estimate` làm theo quy trình cố định: lấy 338 issue từ Project bằng truy vấn GraphQL chỉ đọc (có chạy kiểm tra chính sách trước), chọn phạm vi bằng script, chia 5 lô (67–68 issue), mỗi lô một agent chấm. Prompt cho mỗi lô chỉ nêu: file đầu vào, 3 file rubric của skill cần đọc, file đầu ra, yêu cầu "mỗi issue đúng một assessment, SWP = ô trong ma trận, chỉ dùng enum trong rubric, rationale ngắn dẫn bằng chứng từ nội dung issue". Sau đó script của skill kiểm tra, chọn 5 đại diện, tôi duyệt.

**Quy đổi giờ.** Tôi tự đặt quy ước ([estimate.md](estimate.md) mục 3) rồi cho script [tools/plan_swp_hours_schedule.py](tools/plan_swp_hours_schedule.py) áp dụng, nên mọi issue cùng một luật, không để AI đoán giờ từng issue.

**Báo cáo tiến độ.** Script [tools/build_project_updates.py](tools/build_project_updates.py) dựng trạng thái giả lập từ kế hoạch xếp Sprint theo quy tắc cố định (ghi trong chính script). AI viết phần giải thích và rủi ro từ số liệu script in ra; tôi ghi rõ báo cáo là giả lập.

**Ghi SWP lên Project.** Skill chỉ đọc, không ghi lại. Tôi viết [tools/sync_github_project.py](tools/sync_github_project.py): thêm issue vào Project, rồi ghi các trường SWP, Giờ ước lượng, Người phụ trách (giả định), Iteration, Status, Epic, Ràng buộc bằng GraphQL (`updateProjectV2ItemFieldValue`, 15 thay đổi mỗi request, chạy lại được). Quan hệ epic/issue/sub-issue dùng API sub-issues của GitHub.

## 2. Cách duyệt đầu ra của AI và lỗi tìm được

**Các bước duyệt (tôi làm).**
1. Sau mỗi đợt agent chia task: chạy script kiểm tra độ phủ (mọi action/BL có issue chưa), vòng phụ thuộc, tự phụ thuộc, key không tồn tại; đếm issue theo epic/vai/ràng buộc.
2. Đọc mẫu thủ công: epic E07 (giờ lái) và vài issue của các epic khác.
3. Duyệt SWP: script của skill kiểm tra cấu trúc; tôi duyệt 5 đại diện hai vòng.
4. Quét bảo mật trước khi đẩy lên repo công khai: tên khách, chi phí, URL môi trường, khóa, dữ liệu cá nhân.
5. Kiểm tra từ bên ngoài: repo và Project mở được khi không đăng nhập.

**Lỗi tìm được và cách sửa.**

| Lỗi | Phát hiện bằng | Sửa |
|---|---|---|
| Chia quá mịn: lần đầu 574 issue, nhiều issue dưới 0,5 ngày (tách TS và SQL của cùng một luật, tách test khỏi code) | Đếm và đọc mẫu E07 | Chạy lại 4 agent với quy tắc gộp cụ thể → 344 issue. Gốc lỗi: hợp đồng ghi "nhỏ thì gộp" mà không có cách đo |
| Agent báo "không có vòng phụ thuộc" nhưng thật sự có 9 vòng, 14 tự phụ thuộc, 7 chỗ thân issue lệch trường | Script kiểm tra | [tools/fix_backlog_dependencies.py](tools/fix_backlog_dependencies.py) cắt cạnh gây vòng; bài học: kiểm bằng script, không tin lời agent |
| `depends_on` chỉ trỏ trong epic (agent lúc viết chưa biết key epic khác) | Đọc kết quả | Script thêm được 4 phụ thuộc chéo từ thân issue; vẫn còn thiếu ở một số chỗ (xem mục 3) |
| `gh` thiếu quyền `project` nên không tạo được Project | Lỗi API | Người dùng chạy `gh auth refresh -s project` |
| Gắn sub-issue dừng ở 301/330 vì lỗi mạng (TLS timeout) và lần chạy lại báo lỗi 422 do đã gắn rồi | Log script | Thêm thử lại khi lỗi mạng; coi 422 "đã có" là thành công |
| Thêm issue vào Project lỗi "Content already exists" khi chạy lại | Log | Lấy item có sẵn trước khi thêm |
| Agent loại `sun-estimate-worker` báo BLOCKED: không có công cụ đọc/ghi file nên không đọc được đầu vào | Báo cáo 5 agent | Chạy lại bằng agent `general-purpose` có Read/Write, đọc file lô (xem mục 3) |
| Skill từ chối 12 issue tài liệu vì loại Unknown phải có độ tin cậy thấp | `validate` | Script gộp đặt `low` cho Unknown theo đúng hợp đồng |
| Skill chỉ ghi HTML vào thư mục tên `reports/` | Lỗi render | Đặt báo cáo ở `reports/` trong repo |

## 3. Điểm đặc biệt: độ tin cậy, điểm yếu, nên cải thiện gì

**Độ tin cậy.**
- Cao: độ phủ spec → issue, đồ thị phụ thuộc, tính nhất quán của SWP (skill kiểm bằng ma trận), mọi con số trong báo cáo đều do script in ra.
- Trung bình: 338 điểm SWP do AI chấm, tôi chỉ duyệt 5 đại diện và đồng ý cả 5; chưa đối chiếu với dữ liệu thật của đội.
- Thấp: ước lượng cho F010–F013 (chưa có detail design), quy đổi giờ (một hệ số 2,0 giờ/SWP lấy từ một issue nhỏ nhất), toàn bộ số liệu Sprint 1 (giả lập).

**Điểm yếu cần nói thẳng.**
- Chạy worker bằng agent `general-purpose` thay vì worker không công cụ của skill, nên bảo đảm cách ly yếu hơn thiết kế của skill. Tôi chấp nhận vì đầu vào là văn bản tự viết, công khai, không có nội dung lạ; kết quả vẫn qua `validate` của skill.
- Cả 5 đại diện được giữ nguyên nên bước hiệu chỉnh không tạo tác dụng; nếu skill lệch hệ thống thì tôi không bắt được.
- Còn sót: `depends_on` chéo epic còn thiếu; 35 BL không có nguồn; một số thân issue gộp đọc như danh sách ghép; #353/08/09 trùng ý với #244, #284, #305, #323 (chưa hợp nhất).
- Hệ số 1,15 và việc không cộng dự phòng riêng là lựa chọn của tôi, chưa được kiểm chứng.
- Sprint 1 dùng 33% công suất vì xếp lịch tự động theo phụ thuộc; một người lập kế hoạch thật sẽ thêm việc chuẩn bị.
- Quyết định D-02 (kiểu số lượng int hay numeric) là suy luận [INFERRED], chờ khách trả lời.

**Nếu làm thật, tôi sẽ cải thiện.**
- Viết hợp đồng chia task kèm ví dụ cụ thể "đây là issue quá mịn, đây là gộp đúng" ngay từ đầu để tránh làm lại 574 → 344.
- Cho skill chấm lô nhỏ hơn và duyệt nhiều đại diện hơn (10–15) ở các epic rủi ro (E07, E06).
- Làm detail design F010–F013 trước khi chấm.
- Có dữ liệu giờ thực tế của một Sprint đầu để hiệu chỉnh hệ số quy đổi.
- Giới hạn của lần làm này: thời gian và token. Toàn bộ chạy trong vài phiên; 5 worker chấm song song mỗi lô khoảng 68 issue, rẻ hơn chấm từng issue; không có vòng chấm độc lập thứ hai để so.
