# TK-8 · Box Cyclist lệch tâm khỏi xe ở lo1 và lo2

- **Mã:** TK-8
- **Batch:** lo1, lo2
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E7
- **Hiện tượng:** 2 box Cyclist mở ở vòng 2 có tâm lệch khỏi người và xe đạp quá 0,3 m, mỗi lô 1 box; lỗi lẻ, không lặp cả lô.
- **Bằng chứng:** `audit_log.csv` vòng 2 (P2): lo1 p3 E7 chinh, "đám điểm dồn về cạnh dưới của box, tâm box lệch khoảng 0,3 m", camera không thấy rõ người đạp xe; 1/4 box mở ở lo1. lo2 p23 E7 chinh, "đám điểm nằm ra ngoài cạnh trên và bên phải box, tâm lệch khoảng 0,45 m"; 1/4 box mở ở lo2. Script không gắn cờ cho cả hai box. Script gắn L-XY Cyclist cho lo1 (median lệch (−0,03; +0,36) m, các lô khác (+0,09; +0,03) m), nhưng trong 4 box mở chỉ p3 lệch tâm, nên P1 không xác nhận L-XY. lo2 không có cờ L-XY.
- **Ví dụ:** lo1 s04f15 p3 (pp_id 732, Cyclist); lo2 s01f44 p23 (Cyclist; `audit_log.csv` không ghi pp_id cho box này; box thứ 23 của frame, CVAT Object ID 47 theo P2; không tự điền pp_id).
- **Tác động:** 2 box; tâm lệch làm sai vị trí và khoảng cách tới vật thể nếu Release nguyên trạng. Lỗi lẻ, lô lo1 Hold (vì box ma, TK-3), lo2 L-NONE.
- **Đề nghị:** đội model kiểm độ lệch tâm của Cyclist so với đám điểm (LiDAR chỉ thấy mặt gần, nên tâm box hay bị kéo về phía cảm biến hoặc phía xa).
- **Đã làm:** không sửa (lo1 Hold, lo2 L-NONE, P1 chốt không sửa).
