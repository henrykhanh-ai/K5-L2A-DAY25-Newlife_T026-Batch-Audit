# TK-5 · Box Car lo5 ngược chiều xe, script không cảnh báo

- **Mã:** TK-5
- **Batch:** lo5
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** E1
- **Hiện tượng:** 1 box Car cách xe thu 3,3 m quay ngược chiều xe (lệch yaw > 90°); trong 2 box xét được hướng ở mẫu vòng 2 của lo5, 1 box ngược. Script ra L-NONE.
- **Bằng chứng:** `audit_log.csv` lo5 vòng 2 (P4 quan sát camera): s01f40 p5 E1 nang; s04f13 p3 OK. `batch_report.json` lo5: nhánh PCA không đánh giá được (độ trải yaw − trục điểm của Car 24,3° > 20°), Car ngược đa số xe lân cận 17 % (lô khác 15 %, ngưỡng 50 %).
- **Ví dụ:** lo5 s01f40 p5 (pp_id 333), Car 4,29 × 1,74 × 1,46 m.
- **Tác động:** lỗi lẻ; P1 chốt lo5 L-NONE (1/4 box ngược, không lặp cả lô). Box ngược hướng làm sai hướng di chuyển nếu dùng nguyên trạng.
- **Đề nghị:** đội model thêm ràng buộc phân biệt đầu–đuôi (theo ảnh camera hoặc hướng làn); hình học điểm LiDAR chỉ cho trục, không cho đầu xe.
- **Đã làm:** không sửa (P1 chốt lo5 L-NONE, không sửa, không mở vòng 3).
