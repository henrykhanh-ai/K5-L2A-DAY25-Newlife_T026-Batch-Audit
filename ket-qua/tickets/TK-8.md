# TK-8 · Box Cyclist lệch tâm khỏi xe ở lo1 và lo2

- **Mã:** TK-8
- **Batch:** lo1, lo2
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E7
- **Hiện tượng:** 2 box Cyclist mở ở vòng 2 có tâm lệch khỏi người và xe đạp quá 0,3 m, mỗi lô 1 box; lỗi lẻ, không lặp cả lô.
- **Bằng chứng:** P2 mở box vòng 2 (kết luận cuối P1): lo1 p3 (pp_id 732) E7 chinh, 1/4 box mở ở lo1; lo2 p23 E7 chinh, 1/4 box mở ở lo2. Script gắn L-XY Cyclist cho lo1 (median lệch (−0,03; +0,36) m, các lô khác (+0,09; +0,03) m), nhưng trong 4 box mở chỉ p3 lệch tâm, nên P1 không xác nhận L-XY. lo2 không có cờ L-XY. Độ lệch đo được và hướng lệch của từng box [CHỜ `audit_log.csv`].
- **Ví dụ:** lo1 p3 (pp_id 732), lo2 p23 [CHỜ frame và pp_id từ `audit_log.csv`; pN lặp ở nhiều frame nên không tự suy].
- **Tác động:** 2 box; tâm lệch làm sai vị trí và khoảng cách tới vật thể nếu Release nguyên trạng. Lỗi lẻ, lô lo1 Hold (vì box ma, TK-3), lo2 L-NONE.
- **Đề nghị:** đội model kiểm độ lệch tâm của Cyclist so với đám điểm (LiDAR chỉ thấy mặt gần, nên tâm box hay bị kéo về phía cảm biến hoặc phía xa).
- **Đã làm:** không sửa (lo1 Hold, lo2 L-NONE, P1 chốt không sửa).
