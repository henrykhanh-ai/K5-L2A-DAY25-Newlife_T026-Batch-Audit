# Pre-label có tiết kiệm công không · Nhóm Newlife_T026

> **Phép đo T1 chưa thực hiện được.** P1 đã cho phép nộp báo cáo này ở trạng thái chưa đo. Bảng công sửa không có số nào được điền thay. Phần "3 box tôi tin / không tin" lấy từ các box đã mở ở T4 trong `audit_log.csv`, không phải từ frame T1.

Frame Day 24 đã đo: Chưa đo được: chưa nhận frame Day 24 và CSV v1; đã hỏi coach lúc 15:40, đến giờ khoá chưa có phản hồi · bản CSV sau khi sửa: không có · lệnh: `python scripts/prelabel.py cost …` chưa chạy

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| pre-label → Day 24 v1 | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| bản bạn sửa → Day 24 v1 | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |

Vẽ mới toàn bộ tốn 1 × số box. Sửa pre-label tiết kiệm được: chưa đo được (không có frame T1 và CSV v1 để so).

Một lỗi `checks.py` bắt được: chưa chạy trên frame T1 · Một lỗi nó bỏ sót: chưa chạy trên frame T1. (Ở 6 lô hôm nay, script nhóm `batch_checks.py` bỏ sót cả 5 box ma đã xác nhận ở T4, xem bảng dưới và `model_defect_report.md` mục 3.)

## 3 box tôi tin

Box đã mở ở vòng 2 T4, sổ ghi OK (`audit_log.csv` trên main). "Điểm" là số điểm LiDAR trong box, P3 đếm bằng hàm `points_in` của `src/batch_checks.py`. pp_score lấy từ `prelabel.json`; "–" là file không có giá trị.

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| lo3 s03f45 | p15 (pp_id 594) | Car | 0,970 | P3 mở ở T4, sổ ghi OK: "hướng xe và hướng cuboid cùng chiều". Chỉ hướng được xác minh khi mở. Số đo: 4,17 × 1,77 × 1,46 m (trong Bảng 4.3), cách cảm biến 11,1 m, 1 091 điểm, script không cờ |
| lo5 s04f13 | p3 (pp_id 508) | Car | – | P4 mở ở T4, sổ ghi OK "Box đúng". Số đo: 4,13 × 1,73 × 1,48 m (trong Bảng 4.3), cách cảm biến 38,7 m, script không cờ |
| lo2 s01f05 | p11 (pp_id –) | Car | – | P2 mở ở T4 (đối chứng Car), sổ ghi OK: "điểm thưa nhưng bám sát viền box"; chiều dài 4,4 m hơi ngắn so với vật, lệch 4,5 %, dưới ngưỡng lỗi 15 %. 37 điểm, cách cảm biến 45,9 m, script không cờ |

## 3 box tôi không tin

Box ma (E6 nang) đã xác nhận ở vòng 2 T4. Cả ba đều **không** bị cờ E6 của script.

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| lo1 s05f39 | p39 (pp_id 612) | Cyclist | – | P2 mở ở T4: E6 nang, "không có người đạp xe, chỉ là cây"; P2 xem lại lúc 17:14 (khung Top và camera), giữ E6. Kích thước 2,02 × 0,62 × 1,82 m vẫn nằm trong Bảng 4.3, box có 52 điểm, script không cờ |
| lo1 s01f29 | p27 (pp_id 900) | Car | 0,335 | P2 mở ở T4: E6 nang, "đó là bụi cây, không phải xe Car". Box có 62 điểm, nên cờ E6 (dưới 5 điểm) không bật; script chỉ cờ E2 |
| lo5 s04f13 | p16 (pp_id 408) | Car | – | P4 mở ở T4: E6 nang, "không có vật thật". Kích thước 4,47 × 1,86 × 1,73 m trong Bảng 4.3, 44 điểm, script không cờ. Ở QC T6, P3 kiểm lại bằng BEV và camera và đồng ý E6: SUV thật là p20 (pp_id 913) ở 12,5 m, còn p16 ở 42 m nằm trên góc hàng rào. Hình chiếu camera của hai box gần chồng nhau |

Tôi tin model ở **box có vật thật xác nhận được bằng cả camera và LiDAR: có cụm điểm tách biệt của chính vật, đúng class, kích thước và hướng khớp vật**. Bằng chứng là 3 box OK ở trên. Ví dụ lo3 p15 có 1 091 điểm ở 11,1 m, hướng đúng. Mẫu chỉ là các box đã mở ở T4, không đại diện chất lượng toàn dataset.

Tôi **kiểm tra lại** box ở vật đứng yên ven đường (cây, bụi, hàng rào), nhất là Cyclist, và box có hình chiếu camera chồng với vật khác. Kích thước hợp lệ, score hay việc script không cảnh báo chưa đủ để kết luận box đúng:
- Cờ E6 của script bỏ sót **5/5** box ma đã xác nhận ở T4, vì box ma đặt lên vật thật đứng yên có nhiều điểm (44–62 điểm ở ba box trên).
- Hai trong ba box ma trên có kích thước nằm trong Bảng 4.3.

Bài học từ p16: camera 2D có thể làm hai vật ở khoảng cách khác nhau trông chồng lên nhau. Phải đối chiếu thêm BEV và khoảng cách LiDAR.
