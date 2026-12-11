# Kế hoạch kiểm định · Nhóm Newlife_T026

Nhóm 4 người, mã vai P1–P4. Script đo cả lô: `src/batch_checks.py` (P3). Mọi ngưỡng dưới đây là hằng số ở đầu file đó; đổi ngưỡng thì đổi cả hai nơi và ghi ở mục 5.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Quy tắc chung để gọi một lô là lỗi cả lô trên một class có ≥ 5 box: chỉ số **vượt ngưỡng**, **IQR nhỏ** (lỗi lặp đều, không phải vài box lẻ), và **lệch so với median của 5 lô còn lại** quá ngưỡng chéo (lệch giống nhau ở mọi lô là lỗi của model, không phải lỗi lô).

- H1 (L-Z): Có lô mà box của cả một class bị nâng hoặc hạ đều so với mặt đất. Bác bỏ nếu mọi lô có |median(đáy box − mặt đất)| ≤ 0,25 m, hoặc IQR > 0,40 m, hoặc lệch so với median các lô khác ≤ 0,25 m.
- H2 (L-SIZE): Có lô mà box của cả một class bị co hoặc giãn cùng một hệ số. Bác bỏ nếu mọi lô có median l, w, h chia kích thước điển hình nằm trong 1 ± 0,10 và tỉ lệ box trong Bảng 4.3 ≥ 60%, hoặc lệch so với các lô khác ≤ 0,10 (tỉ lệ) / ≤ 20 điểm phần trăm (Bảng 4.3).
- H3 (L-XY): Có lô mà box của cả một class bị dịch cùng một vector trên mặt bằng. Bác bỏ nếu độ dài median (tâm điểm LiDAR − tâm box) ≤ 0,30 m, hoặc IQR > 0,50 m, hoặc lệch so với vector median các lô khác ≤ 0,30 m.
- H4 (L-YAW): Có lô mà yaw của cả một class bị xoay cùng một góc. Bác bỏ nếu |median(yaw − trục PCA của điểm)| mod 180° ≤ 15°, hoặc IQR > 20°, hoặc lệch so với các lô khác ≤ 15°; và tỉ lệ Cyclist ngược hướng Car gần nhất (8 m) cùng tỉ lệ Car ngược đa số xe lân cận (10 m) đều ≤ 50% hoặc không cao hơn các lô khác quá 30 điểm phần trăm.
- H5 (lỗi lẻ không phải lỗi lô): Box ma, thiếu box, vài box lệch là lỗi lẻ. Một lô chỉ có lỗi lẻ được Release và ghi phiếu lỗi. Bác bỏ (tức là lỗi lô) nếu cùng một mã E lặp trên > 30% mẫu QC của lô, **và** lỗi đó cùng class, cùng hướng lệch, **và** các lô khác không bị. Nếu lô khác cũng bị y như vậy thì đó là lỗi của model (ghi báo cáo lỗi model, lô vẫn Release).

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Truck, Bus, Cyclist, Pedestrian | đáy tham chiếu trong README (`REF_BASE`) | chỉ ghi làm bằng chứng phụ (`lech_ref_*`) |
| Trung vị (đáy box − mặt đất `ctx.ground_z`), bỏ box không có mặt đất | mọi class ≥ 5 box | 0 và median 5 lô khác | > 0,25 m; IQR ≤ 0,40 m; lệch chéo > 0,25 m |
| Trung vị l, w, h ÷ kích thước điển hình (Car 4,42 × 1,80 × 1,55; class khác lấy điểm giữa Bảng 4.3) | mọi class ≥ 5 box | 1 và median 5 lô khác | lệch > 10%; IQR ≤ 0,25; lệch chéo > 0,10 |
| Tỉ lệ box nằm trong Bảng 4.3 | mọi class ≥ 5 box | median 5 lô khác | < 60%; IQR tỉ lệ ≤ 0,25; thấp hơn lô khác > 0,20 |
| Median (tâm điểm − tâm box) theo x, y; box nới 1 m, bỏ điểm thấp hơn mặt đất + 0,2 m, box ≥ 10 điểm | mọi class ≥ 5 box, trừ Pedestrian | 0 và vector median 5 lô khác | > 0,30 m; IQR ≤ 0,50 m; lệch chéo > 0,30 m |
| Median (yaw − trục PCA của điểm) mod 180°, box ≥ 30 điểm | mọi class ≥ 5 box, trừ Pedestrian | 0 và median 5 lô khác | > 15°; IQR ≤ 20°; lệch chéo > 15° |
| Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | Cyclist | median 5 lô khác | > 50%; cao hơn lô khác > 30 điểm % |
| Tỉ lệ Car lệch yaw > 135° so với đa số xe lân cận trong 10 m | Car | median 5 lô khác | > 50%; cao hơn lô khác > 30 điểm % |
| Tỉ lệ box bị cảnh báo theo mã E2, E3, E6 | cả lô | các lô khác | chỉ ghi làm bằng chứng phụ |

Script ghi kèm `suggested_fix` (dz, dx, dy, dyaw, scale) theo hai cách: so với mốc chuẩn và so với median các lô khác. Người kiểm chọn tham số sau khi mở box; không áp tự động.

Giới hạn đã biết: lật 180° cả lô không đo được (PCA chỉ biết trục; so hướng giữa các box không đổi khi mọi box cùng lật). Bù bằng mở box ngẫu nhiên ở các lô script không cảnh báo (mục 3).

## 3. Ngân sách 40 lần mở box

Khi lập kế hoạch nhóm chưa biết lô nào hỏng, nên chia đều theo từng lô, giữ một quỹ dự phòng chung để dồn vào lô script cảnh báo.

| Batch | T1 đã mở | Vòng 2 (mở và sửa) | Vòng 3 (xác minh) | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | | 6 |
| lo2 | 0 | 4 | 2 | | 6 |
| lo3 | 0 | 4 | 2 | | 6 |
| lo4 | 0 | 4 | 2 | | 6 |
| lo5 | 0 | 4 | 2 | | 6 |
| lo6 | 0 | 4 | 2 | | 6 |
| Quỹ dự phòng chung | 0 | | | 4 | 4 |
| **Cộng** | 0 | 24 | 12 | 4 | **40** |

T1 đo trên một frame Day 24, không thuộc 6 lô hôm nay nên chưa tốn lượt; nếu T1 có mở box của 6 lô thì trừ vào quỹ dự phòng chung và ghi ở mục 5.

Cách rút box (vòng 2, 4 lượt mỗi lô):
- Lô script cảnh báo: 3 box đại diện gần median của đúng chỉ số bị cảnh báo, mỗi box một frame khác nhau (ghi `frame:pN` từ `batch_report.json`) và 1 box ở class có nhiều box hơn để loại báo nhầm.
- Lô script không cảnh báo: 4 box ngẫu nhiên có seed = mã nhóm (`Newlife_T026`), ưu tiên Car và Cyclist ≥ 30 điểm, để kiểm đầu–đuôi (lật 180°) và lỗi script không đo.
- Vòng 3: mở lại 2 box khác với box đã mở ở vòng 2 để xác minh sau sửa. Lô không sửa thì vòng 3 chỉ mở khi quỹ dự phòng còn.
- Quỹ dự phòng chỉ dùng khi cảnh báo mơ hồ (IQR sát ngưỡng hoặc n < 30) hoặc bằng chứng còn mâu thuẫn; mỗi lần dùng ghi lý do ở cột `note` của `audit_log.csv`.
- Chia theo kết quả script là dự kiến. Sau khi có `batch_report.json` cuối cùng, nếu muốn dồn lượt từ lô sạch sang lô cảnh báo thì mỗi lô giữ tối thiểu 2 lượt, tổng vẫn ≤ 40, và ghi dòng "thay đổi" ở mục 5.
- P2 giữ `audit_log.csv` và đếm lượt; ai mở box phải báo P2 ngay, ghi `opened=Y` với mã vai ở cột `reviewer`. Khi còn ≤ 5 lượt thì dừng, họp nhóm chọn lô cần nhất.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa 3 box (4 nếu cảnh báo mơ hồ), xem góc nhìn bên và camera để xác nhận trước khi sửa cả batch.
- Coi batch không có lỗi hàng loạt khi script không cảnh báo và 4 box ngẫu nhiên không cùng một mã E; vẫn mở ngẫu nhiên 4 box để tránh bỏ sót.
- Kết luận là lỗi hàng loạt khi script cảnh báo (đủ ba điều kiện ở mục 1) **và** ít nhất 2/3 box mở ra thấy cùng lỗi, cùng hướng, cỡ khớp `suggested_fix`. Chỉ 1/3 box khớp thì Hold, ghi nguyên nhân gốc.
- Script không cảnh báo nhưng ≥ 2/3 box ngẫu nhiên (hoặc ≥ 2/3 box mở thêm) cùng một lỗi, cùng class, cùng hướng, mà script không đo được (ví dụ lật 180°): vẫn kết luận lỗi hàng loạt nếu đối chiếu thêm ít nhất 2 ảnh camera cho thấy đúng lỗi đó; ghi rõ trong `script_note.md` là script bỏ sót. Chỉ 1/3 thì Hold.
- Cảnh báo dựa trên một class ít box hoặc một lô có cảnh khác các lô còn lại (ví dụ nhiều Truck, Bus) dễ là báo nhầm: xác nhận bằng box ở class có nhiều box hơn trước khi kết luận.
- Sau sửa: chạy lại `python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json`; lô phải hết cảnh báo và 2 box xác minh đạt, nếu không thì hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- Thay đổi 11/12 16:10 (P1): lo6 vòng 2 dùng 5 lượt thay vì 4. Box đối chứng Cyclist #4 đổi từ pp_id 739 sang 918 vì 739 có đáy sát mặt đất (+0,01 m, thuộc 10/56 Cyclist không bị nâng), không đại diện cho lô. Box 918 đứng trên mặt cao ~0,3 m (nghi vỉa hè) nên dùng thêm 1 lượt quỹ dự phòng chung cho Cyclist thứ 2, pp_id 864 (s05f41:p4). Kết quả: cả 918 và 864 đều hở ≈ 1/3 chiều cao box, đúng L-Z. Quỹ dự phòng chung còn 3/4; vòng 3 của lo6 vẫn 2 lượt. Tổng đã mở 5/40.
- Thay đổi 11/12 19:45 (P2): lượt dự phòng mở Pedestrian pp_id 578 (lo6 · s01f43 · p1) do P2 mở thay P1, xem trên bản đã sửa để kiểm đáy box sau khi hạ 0,44 m. Dự phòng chung còn 2/4. Lo6 vòng 3 có 3 lượt: p6 s04f47, p7 s01f43 và p1 s01f43.
