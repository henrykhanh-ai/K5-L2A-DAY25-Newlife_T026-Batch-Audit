# TK-7 · Box ma Car ở lo5 s04f13

- **Mã:** TK-7
- **Batch:** lo5
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** box Car cách xe thu 42,1 m không có vật thật (box ma).
- **Bằng chứng:** `audit_log.csv` lo5 vòng 2 (P4): s04f13 p16 E6 nang; cùng frame, box s04f13 p3 (pp_id 508) là xe thật, OK.
- **Ví dụ:** lo5 s04f13 p16 (pp_id 408), Car 4,47 × 1,86 × 1,73 m.
- **Tác động:** dương tính giả lẻ ở xa (> 40 m), nơi điểm LiDAR thưa.
- **Đề nghị:** cùng nguyên nhân gốc với TK-3 (model tạo box ma); kiểm độ tin cậy và số điểm tối thiểu cho box Car ở xa.
- **Đã làm:** không xoá (P1 chốt lo5 L-NONE, không sửa).
