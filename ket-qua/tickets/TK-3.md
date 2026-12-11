# TK-3 · Box ma trên cây và bụi ở lo1

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** 3/4 box mở ở lo1 vòng 2 là box ma đặt trên cây hoặc bụi cây, không có vật thật (2 Cyclist, 1 Car); lo1 là lô duy nhất có cờ E6 ở Cyclist (4/69, các lô khác 0).
- **Bằng chứng:** `audit_log.csv` lo1 vòng 2 (P2): 3 dòng E6 nang, ghi chú "chỉ là cây" (p39, p21) và "bụi cây, không phải xe Car" (p27). p39 và p21 được xem lại lúc 17:14 theo yêu cầu P1 (không tính thêm lượt): khung Top và camera không có người đạp xe trong hay sát box. Box thứ tư p3 (pp_id 732) là E7, ghi ở TK-8. Script không gắn cờ E6 cho box nào trong 3 box này (p21, p27 chỉ có cờ E2), vì cờ E6 chỉ bắt box dưới 5 điểm. Cờ E6 cả lô lo1 8,2 %, cao nhất 6 lô (`batch_report.json` `ti_le_E`).
- **Ví dụ:** lo1 s05f39 p39 (pp_id 612, Cyclist); s03f21 p21 (pp_id 785, Cyclist); s01f29 p27 (pp_id 900, Car).
- **Liên quan:** cùng nhóm lỗi model "box ma trên vật đứng yên, nhiều lô" với TK-6, TK-7 (lo5): tổng 5 box ma xác nhận (3 ở phiếu này, 2 ở lo5); tổng hợp xuyên lô ở `model_defect_report.md` mục 3. Mỗi box chỉ đếm ở một phiếu; 4 box nghi vấn ở lo3, lo4 không tính.
- **Tác động:** 3 box mở; box ma tính là dương tính giả; nếu lặp cả lô thì làm sai cả cờ L-XY của Cyclist lo1 (box đặt lên thực vật lấy điểm lá cây khi đo tâm).
- **Đề nghị:** đội model thêm mẫu âm thực vật (cây, bụi) cho class Cyclist/Car; tăng ngưỡng điểm tối thiểu cho box gần thực vật.
- **Đã làm:** không sửa, lô Hold (P1 chốt, nguyên nhân model). Box ma chưa mở trong lô vẫn còn.
