# Review log LAB-5 (PL) — nguồn cho AI-report

- Đợt 1 (4 agent song song theo nhóm epic, cùng một hợp đồng breakdown): 574 issue (535 issue lá), 84 gap. Phủ action/BL đủ, trừ ngoại lệ ghi trong `unmapped` (R1.1, schema giao E14).
- PL phát hiện: quá mịn. 80 issue lá chỉ riêng E07; nhiều issue dưới mức tối thiểu 0,5 ngày của chính hợp đồng (agent tách TS và SQL của cùng một luật thành 2 issue; tách test khỏi code). Nếu giữ nguyên: 535 mục phải chấm SWP, board dài, nhiều mục dưới độ hạt. Quyết: gộp còn ~350, riêng E07 giữ mỗi luật giờ lái một issue (đề bài yêu cầu tách riêng) nhưng gộp TS+SQL của cùng luật.
- Nguyên nhân gốc (bài học prompt): hợp đồng ghi "nhỏ hơn 0,5 ngày thì gộp" nhưng không có cách đo; agent đo bằng cảm giác. Lần sau: đưa ví dụ cụ thể "những gì nên gộp".
- Cả 4 agent báo thiếu ở epic khác: `depends_on` chỉ trỏ trong epic (vì lúc viết chưa có key epic khác). Sau gộp sẽ nối bằng script.
- Rào cản vận hành: token `gh` chưa có quyền `project` → không tạo được Project; phải nhờ người dùng chạy `gh auth refresh -s project`. Repo người dùng đưa là repo LAB-2 private (chứa prototype) → đề xuất giữ repo mới `b122297-lab5-productb`.
