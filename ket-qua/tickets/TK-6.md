# TK-6 · Box ma Cyclist ở lo5 s02f33

- **Mã:** TK-6
- **Batch:** lo5
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** box Cyclist cách xe thu 21,3 m không có vật thật (box ma); độ tin cậy model 0,27.
- **Bằng chứng:** `audit_log.csv` lo5 vòng 2 (P4): s02f33 p22 E6 nang; script không gắn cờ E6 cho box này vì cờ E6 chỉ bắt box dưới 5 điểm.
- **Ví dụ:** lo5 s02f33 p22 (pp_id 717), Cyclist 1,77 × 0,63 × 1,78 m.
- **Tác động:** dương tính giả lẻ; 2/4 box mở ở lo5 là box ma nhưng P1 chốt chưa đạt mức kết luận lỗi cả lô.
- **Đề nghị:** cùng nguyên nhân gốc với TK-3 (model tạo box ma); thêm mẫu âm và ngưỡng độ tin cậy cho Cyclist.
- **Đã làm:** không xoá (P1 chốt lo5 L-NONE, không sửa).
