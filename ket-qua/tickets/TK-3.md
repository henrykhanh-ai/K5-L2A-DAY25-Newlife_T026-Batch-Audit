# TK-3 · Box ma trên cây và bụi ở lo1

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** box mở ở vòng 2 có box không có vật thật, đặt trên cây hoặc bụi (2 box đã chốt, 1 box chờ đối chiếu); lo1 là lô duy nhất có cờ E6 ở Cyclist (4/69, các lô khác 0).
- **Bằng chứng:** kết quả mở box lo1 vòng 2 của P2 (chưa đối chiếu từng dòng với `audit_log.csv`): p39 (pp_id 612), p21 (pp_id 785) E6 nang; p3 (pp_id 732) E7 chinh (kết luận cuối P1, phiếu TK-8). p27 (pp_id 900) báo E6 ở thông báo đầu, không có trong kết luận cuối [CHỜ đối chiếu audit_log]. Cờ E6 cả lô lo1 8,2 %, cao nhất 6 lô (`batch_report.json` `ti_le_E`); cờ E6 của script chỉ bắt box < 5 điểm nên box ma trên thực vật lọt.
- **Ví dụ:** lo1 p39 (pp_id 612), p21 (pp_id 785) [CHỜ frame từ audit_log].
- **Liên quan:** cùng nhóm lỗi model "box ma trên vật đứng yên, nhiều lô" với TK-6, TK-7 (lo5); tổng hợp xuyên lô ở `model_defect_report.md` mục 3. Mỗi box chỉ đếm ở một phiếu; box nghi vấn ở lo3, lo4 không tính.
- **Tác động:** box ma tính là dương tính giả; nếu lặp cả lô thì làm sai cả cờ L-XY của Cyclist lo1 (box đặt lên thực vật lấy điểm lá cây khi đo tâm).
- **Đề nghị:** đội model thêm mẫu âm thực vật (cây, bụi) cho class Cyclist/Car; tăng ngưỡng điểm tối thiểu cho box gần thực vật.
- **Đã làm:** không sửa, lô Hold (P1 chốt, nguyên nhân model). Box ma chưa mở trong lô vẫn còn.
