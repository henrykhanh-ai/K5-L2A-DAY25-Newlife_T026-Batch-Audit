# Báo cáo lỗi model · Nhóm Newlife_T026

<!-- P3, 11/12 ~20:55. Bản khóa. Nguồn: audit_log.csv (P2, an/audit-log 03d415f; cột `fixed` lo4 theo 54c350b, PR #7); fix_log.csv, batch_report_sau_sua.json, lo4_fixed.json, lo6_fixed.json (P4, quan/day25-data-qc bef1666). Bổ sung sau nghiệm thu T5: box ma trên xe ego từ QC T6 (P3 xem; P1 đối chiếu số liệu), TK-10. -->

## 1. Tóm tắt

Script cảnh báo 4/6 lô (lo6 L-Z, lo4 L-SIZE, lo1 L-XY, lo2 L-SIZE). Nhóm đã mở 30 box (`audit_log.csv`: 30/40 lượt, vòng 2 25 lượt, vòng 3 5 lượt; dự phòng dùng 2/4). Sau khi mở box, hai lô được xác nhận lỗi cả lô:
- **lo6 L-Z:** đáy box cả lô bị nâng khoảng 0,44 m. Đã sửa `dz −0,44` cho cả 3 class. Sau sửa, Car và Cyclist hết cờ, vòng 3 đạt 2/2 (1 Car, 1 Cyclist; P2 mở trên bản đã sửa, P1 chốt). Pedestrian (5 box) cũng đã sửa, median +0,873 → +0,433 m, nên script vẫn cờ L-Z. Box Pedestrian pp_id 578 mở bằng lượt dự phòng: khe hở khoảng 0,1–0,3 m, không còn hở rõ, độ tin cậy vừa; P2 mở trên bản đã sửa, P1 chốt đạt. Tổng kiểm sau sửa 3/3 đạt. **P1 chốt Release, không sửa thêm.**
- **lo4 L-SIZE** (P1 chốt): Car nhỏ đồng loạt cả ba chiều. Đã sửa riêng 135 box Car (scale 1,141 / 1,168 / 1,174, giữ đáy). Script sau sửa: L-NONE, kích thước Car về mức các lô khác, 54,8 % Car nằm trong Bảng 4.3 (trước sửa 0 %). Vòng 3 lo4 đạt 2/2 (P4). Còn lại: 61/135 Car vẫn ngoài Bảng 4.3, và p28 chưa khắc phục: sau sửa vẫn rộng 1,64 m < 1,7 m (E3), đáy lún E2 còn nguyên vì sửa giữ đáy.

Hai cảnh báo còn lại không thành lỗi cả lô, và script sau sửa **vẫn báo cờ** ở hai lô này vì không sửa (đúng dự kiến): lo2 script báo L-SIZE nhưng mở box xác nhận cảnh báo nhầm, P1 kết luận L-NONE; lo1 script báo L-XY, không xác nhận, P1 để Hold vì box ma. lo3 và lo5 là L-NONE. Như vậy, sau sửa script còn cờ ở 3 lô, nhưng kết luận của người khác: lo1 Hold, lo2 L-NONE (cảnh báo nhầm), lo6 Release.

Lỗi model xuyên lô quan trọng nhất là **box ma trên vật đứng yên**: 5 box E6 đã xác nhận (lo1 3, lo5 2), thêm 4 box nghi vấn ở lo3 và lo4 (không tính, không cộng vào 5). Cờ E6 của script không bắt được box nào trong 5 box đã xác nhận. Ngoài ra, model vẽ Car ngắn hơn kích thước chuẩn ở mọi lô.

## 2. Lỗi theo class × khoảng cách × batch

Ba loại số dưới đây khác nhau, không cộng lẫn:
- **Cờ script:** box bị quy tắc tự động gắn cờ. Đây chưa phải lỗi.
- **Lỗi xác nhận:** người mở box thấy lỗi và P1 đã chốt.
- **Nghi vấn:** người mở box nghi có lỗi nhưng chưa đủ bằng chứng. Không có mã lỗi chính thức, không tính vào lỗi.

**2a. Box có cờ script theo class × khoảng cách × lô (trước sửa).** Nguồn: `thongke_class_khoangcach_lo.csv` của P4, chạy trên máy chung. Khoảng cách tính theo tâm box. P3 đã kiểm file này:
- **Schema:** 6 cột (`lot, class, band, total_boxes, flagged_boxes, flag_rate`), 69 dòng.
- **Khóa:** mỗi tổ hợp lô × class × dải chỉ có một dòng. 11 tổ hợp không có dòng vì lô đó không có box của class đó ở dải đó (không có dòng nào 0 box).
- **Làm tròn:** `flag_rate` làm tròn 3 chữ số, khớp `flagged/total` ở cả 69 dòng.
- **Khớp với file theo lô:** cộng theo lô × dải khớp đúng 24 ô của `thongke_loi_theo_khoangcach.csv` (456/1 092).
- **Khớp với `flags.csv`:** số box có cờ theo class × lô khớp đúng số box không trùng trong `flags.csv`, bản tạo từ `batch_report.json` **trước sửa**. Vì vậy đây là thống kê trước sửa (lo4 Car 65 và lo6 Car 93 box có cờ là số trước sửa).
- **Kiểm độc lập:** tính lại lo5 từ `data/lo5/prelabel.json` ra khớp 12/12 ô.

Ô in đậm: tỉ lệ cờ ≥ 60 % với ít nhất 10 box. Ô ít hơn 10 box chỉ để tham khảo, không kết luận.

| Lô | Class | 0–10 m | 10–20 m | 20–30 m | ≥ 30 m | Cả lô |
|---|---|---:|---:|---:|---:|---:|
| lo1 | Car | 6/14 (43 %) | 7/29 (24 %) | 19/41 (46 %) | 24/58 (41 %) | 56/142 (39 %) |
| lo1 | Cyclist | 1/2 (50 %) | **16/21 (76 %)** | **13/21 (62 %)** | 8/25 (32 %) | 38/69 (55 %) |
| lo1 | Pedestrian | – | 0/2 (0 %) | 2/2 (100 %) | 4/5 (80 %) | 6/9 (67 %) |
| lo2 | Car | 1/8 (13 %) | 1/16 (6 %) | 2/10 (20 %) | 4/48 (8 %) | 8/82 (10 %) |
| lo2 | Cyclist | 0/2 (0 %) | 1/6 (17 %) | 4/11 (36 %) | 4/15 (27 %) | 9/34 (26 %) |
| lo2 | Pedestrian | – | 1/6 (17 %) | 0/2 (0 %) | 1/6 (17 %) | 2/14 (14 %) |
| lo2 | Truck | 0/3 (0 %) | – | 1/3 (33 %) | 0/5 (0 %) | 1/11 (9 %) |
| lo2 | Bus | – | – | – | 1/4 (25 %) | 1/4 (25 %) |
| lo3 | Car | 1/19 (5 %) | 5/28 (18 %) | 4/27 (15 %) | 23/64 (36 %) | 33/138 (24 %) |
| lo3 | Cyclist | 1/2 (50 %) | 5/11 (45 %) | 3/11 (27 %) | 6/14 (43 %) | 15/38 (39 %) |
| lo3 | Pedestrian | – | 0/1 (0 %) | 1/2 (50 %) | 2/4 (50 %) | 3/7 (43 %) |
| lo4 | Car | **10/13 (77 %)** | 14/34 (41 %) | 17/32 (53 %) | 24/56 (43 %) | 65/135 (48 %) |
| lo4 | Cyclist | – | 5/7 (71 %) | **8/13 (62 %)** | 1/10 (10 %) | 14/30 (47 %) |
| lo4 | Pedestrian | – | – | 0/2 (0 %) | 2/3 (67 %) | 2/5 (40 %) |
| lo5 | Car | 4/15 (27 %) | 7/25 (28 %) | 14/25 (56 %) | 16/58 (28 %) | 41/123 (33 %) |
| lo5 | Cyclist | 0/1 (0 %) | 4/7 (57 %) | 8/20 (40 %) | 6/21 (29 %) | 18/49 (37 %) |
| lo5 | Pedestrian | 1/1 (100 %) | 2/2 (100 %) | 2/5 (40 %) | 2/2 (100 %) | 7/10 (70 %) |
| lo6 | Car | **18/20 (90 %)** | **25/31 (81 %)** | 18/32 (56 %) | **32/45 (71 %)** | 93/128 (73 %) |
| lo6 | Cyclist | 2/2 (100 %) | **16/16 (100 %)** | **16/22 (73 %)** | 6/19 (32 %) | 40/59 (68 %) |
| lo6 | Pedestrian | – | 1/1 (100 %) | 1/2 (50 %) | 2/2 (100 %) | 4/5 (80 %) |

Gộp 6 lô theo class:

| Class | 0–10 m | 10–20 m | 20–30 m | ≥ 30 m | Cả 6 lô |
|---|---:|---:|---:|---:|---:|
| Car | 40/89 (45 %) | 59/163 (36 %) | 74/167 (44 %) | 123/329 (37 %) | 296/748 (40 %) |
| Cyclist | 4/9 (44 %) | 47/68 (69 %) | 52/98 (53 %) | 31/104 (30 %) | 134/279 (48 %) |
| Pedestrian | 1/1 (100 %) | 4/12 (33 %) | 6/15 (40 %) | 13/22 (59 %) | 24/50 (48 %) |
| Truck | 0/3 (0 %) | – | 1/3 (33 %) | 0/5 (0 %) | 1/11 (9 %) |
| Bus | – | – | – | 1/4 (25 %) | 1/4 (25 %) |
| Car, 4 lô không có lỗi cả lô (lo1, lo2, lo3, lo5) | 12/56 (21 %) | 20/98 (20 %) | 39/103 (38 %) | 67/228 (29 %) | 138/485 (28 %) |
| Cyclist, 4 lô không có lỗi cả lô (lo1, lo2, lo3, lo5) | 2/7 (29 %) | 26/45 (58 %) | 28/63 (44 %) | 24/75 (32 %) | 80/190 (42 %) |

Đọc bảng:
- **Nhóm cờ cao đều nằm ở lô có lỗi cả lô đã xác nhận.**
  - lo6 Car 0–20 m: 18/20 và 25/31 box có cờ; lo6 Cyclist 10–30 m: 16/16 và 16/22 box có cờ. Đây là đáy bị nâng (L-Z).
  - lo4 Car 0–10 m: 10/13 box có cờ. Đây là kích thước co (L-SIZE).
- **Các nhóm cờ cao khác không thuộc lỗi cả lô đã xác nhận.**
  - lo1 Cyclist 10–30 m: 16/21 và 13/21 box có cờ. lo1 là lô có box ma và có cờ E6 Cyclist (2b).
  - lo4 Cyclist 20–30 m: 8/13 box có cờ. Cyclist lo4 không bị co kích thước (P1); cờ Cyclist lo4 chủ yếu là E2 (14/30, 2b), mức tương đương các lô khác.
- **4 lô không có lỗi cả lô:** cờ Car 20–21 % ở dưới 20 m, 38 % ở 20–30 m, 29 % ở ≥ 30 m. Không tăng đều theo khoảng cách.
- **Class ít box:** Pedestrian (5–14 box mỗi lô), Truck, Bus quá ít box, không kết luận theo ô.
- **Dải ≥ 30 m bị kéo thấp:** dải này gồm cả box ngoài 50 m mà script không gắn cờ (xem 2c).

**2b. Cờ script theo class × lô** (mọi khoảng cách trong 50 m; `flags.csv`, số box từ `batch_report.json` trước sửa):

| Class | Mã | lo1 | lo2 | lo3 | lo4 | lo5 | lo6 |
|---|---|---:|---:|---:|---:|---:|---:|
| Car | E2 | 50/141 (35 %) | 7/61 (11 %) | 30/138 (22 %) | 36/135 (27 %) | 36/123 (29 %) | **91/128 (71 %)** |
| Car | E3 | 1/141 (1 %) | 1/61 (2 %) | 1/138 (1 %) | **48/135 (36 %)** | 0/123 (0 %) | 0/128 (0 %) |
| Car | E6 | 12/141 (9 %) | 0/61 (0 %) | 4/138 (3 %) | 9/135 (7 %) | 10/123 (8 %) | 8/128 (6 %) |
| Cyclist | E2 | 35/69 (51 %) | 5/30 (17 %) | 15/38 (39 %) | 14/30 (47 %) | 18/49 (37 %) | **40/59 (68 %)** |
| Cyclist | E3 | 0/69 | **8/30 (27 %)** | 0/38 | 0/30 | 0/49 | 0/59 |
| Cyclist | E6 | **4/69 (6 %)** | 0/30 | 0/38 | 0/30 | 0/49 | 0/59 |
| Pedestrian | E2 | 5/9 | 2/13 | 2/7 | 2/5 | 7/10 | 4/5 |

Các ô in đậm trùng lô script cảnh báo. Pedestrian chỉ có 5–13 box mỗi lô nên tỉ lệ dao động mạnh, không kết luận theo lô.

**2c. Box có cờ script theo lô × khoảng cách (trước sửa).** Nguồn: `thongke_loi_theo_khoangcach.csv` của P4. P3 đã kiểm file này:
- **Schema:** 5 cột, 24 dòng = 6 lô × 4 dải.
- **Không đếm trùng:** một box bị nhiều cờ chỉ đếm một lần, nên có 456 box có cờ trong khi `flags.csv` có 516 dòng.
- **Làm tròn:** `flag_rate` khớp ở cả 24 dòng.
- **Khớp file class:** bảng này bằng đúng tổng của bảng 2a.

Mẫu số ở 2a, 2c gồm cả box ngoài 50 m. Ở 2b, mẫu số chỉ gồm box trong 50 m. Ví dụ lo2 Car: 82 box ở 2a, 61 box ở 2b.

| Lô | 0–10 m | 10–20 m | 20–30 m | ≥ 30 m | Cả lô |
|---|---:|---:|---:|---:|---:|
| lo1 | 7/16 (44 %) | 23/52 (44 %) | 34/64 (53 %) | 36/88 (41 %) | 100/220 (45 %) |
| lo2 | 1/13 (8 %) | 3/28 (11 %) | 7/26 (27 %) | 10/78 (13 %) | 21/145 (14 %) |
| lo3 | 2/21 (10 %) | 10/40 (25 %) | 8/40 (20 %) | 31/82 (38 %) | 51/183 (28 %) |
| lo4 | 10/13 (77 %) | 19/41 (46 %) | 25/47 (53 %) | 27/69 (39 %) | 81/170 (48 %) |
| lo5 | 5/17 (29 %) | 13/34 (38 %) | 24/50 (48 %) | 24/81 (30 %) | 66/182 (36 %) |
| lo6 | 20/22 (91 %) | 42/48 (88 %) | 35/56 (63 %) | 40/66 (61 %) | 137/192 (71 %) |
| Cộng | 45/102 (44 %) | 110/243 (45 %) | 133/283 (47 %) | 168/464 (36 %) | 456/1 092 (41,8 %) |

Đọc bảng:
- **Mẫu số khác phạm vi cờ.** Mẫu số của P4 gồm cả box ngoài 50 m (tổng 1 092 box), trong khi script chỉ gắn cờ box trong 50 m (1 060 box). Vì vậy dải ≥ 30 m bị kéo thấp, rõ nhất ở lo2. Tính trong 50 m: 456/1 060 = 43,0 %.
- **Không có xu hướng chung theo khoảng cách.** Tỉ lệ cờ không tăng đều theo khoảng cách ở mọi lô. lo6 cao ở mọi dải vì lỗi L-Z cả lô.
- **Ô gần có ít box.** Dải 0–10 m chỉ có 13–22 box mỗi lô, nên tỉ lệ dao động mạnh (ví dụ lo4 77 % = 10/13).

**2d. Lỗi xác nhận và nghi vấn trên 30 box đã mở.** Nguồn: `audit_log.csv` của P2 (nhánh `an/audit-log`, PR #6, commit `03d415f`; bản P2 gửi qua Downloads trùng checksum), P3 đối chiếu chỉ đọc.
- **Sổ:** 31 dòng, 30 lượt mở (`opened = Y`), 30 box khác nhau. Dòng còn lại là lỗi E2 thứ hai của lo4 p28, `opened = N`, không tính thêm lượt. Lượt xem lại lo1 p39, p21 lúc 17:14 không tính thêm lượt.
- **Lượt:** vòng 2 có 25 lượt (P1 5, P2 8, P3 8, P4 4); vòng 3 có 5 lượt (P2 3 ở lo6, P4 2 ở lo4). Tổng **30/40, còn 10**; dự phòng dùng 2/4, còn 2 (đã dùng cho lo6 p4 và lo6 Ped p1).

Đây là mẫu có chủ đích: lo4, lo6 mở các box script nghi; lo3, lo5 mở để kiểm hướng. **Không phải tỉ lệ lỗi của lô hay của dataset.**

| Lô | Người mở (vòng) | Box mở | Lỗi xác nhận | Nghi vấn (không tính) | OK |
|---|---|---:|---|---|---|
| lo1 | P2 (V2) | 4 | E6 ×3: s05f39 p39/612, s03f21 p21/785 (Cyclist, trên cây), s01f29 p27/900 (Car, trên bụi cây); E7 ×1: s04f15 p3/732 Cyclist | – | – |
| lo2 | P2 (V2) | 4 | E3 ×1: s03f33 p12 Cyclist; E7 ×1: s01f44 p23 Cyclist (lệch ≈ 0,45 m) | – | 2: s05f28 p10, s01f05 p11 |
| lo3 | P3 (V2) | 4 | 0 | 3: s03f45 p13/874 nghi E6, s05f24 p6/681 nghi E6, s05f24 p18/432 nghi E4 hoặc E6 | 1: s03f45 p15/594 (đúng hướng) |
| lo4 | P3 (V2) | 4 | E3 ×3 Car (s02f27 p5/8, s03f52 p28/989, s02f06 p31/394, thuộc L-SIZE); E2 ×1 (p28/989, cùng box, cùng lượt) | 1: s04f07 p14/37 Cyclist nghi E6 | – |
| lo5 | P4 (V2) | 4 | E1 ×1: s01f40 p5/333; E6 ×2: s02f33 p22/717, s04f13 p16/408 | – | 1: s04f13 p3/508 |
| lo6 | P1 (V2) | 5 | E2 ×5 thuộc L-Z: Car s02f34 p7/253, s01f43 p12/857, s03f57 p16/261; Cyclist s01f56 p6/918, s05f41 p4/864 | – | – |
| lo6 | P2 (V3, sau sửa) | 3 | – | – | 3/3 đạt: s04f47 p6/48 Car, s01f43 p7/620 Cyclist, s01f43 p1/578 Pedestrian (dự phòng) |
| lo4 | P4 (V3, sau sửa) | 2 | – | – | 2/2 đạt: s05f09 p17/915 Car, s02f27 p9/324 Car |

Vòng 2 (25 box, trước sửa):

| Nhóm | Số box | Tỉ lệ trên 25 box đã mở |
|---|---:|---:|
| Có ít nhất một lỗi xác nhận | 17 | 68 % |
| Nghi vấn, chưa có mã lỗi | 4 | 16 % |
| OK theo nội dung kiểm | 4 | 16 % |

Ghi nhận lỗi vòng 2 theo mã: E1 1, E2 6 (lo6 5 + lo4 p28), E3 4 (lo4 3 + lo2 p12), E6 5, E7 2. Tổng **18 ghi nhận trên 17 box**, vì lo4 p28 có cả E2 và E3. Mức: `nang` 6 (E1, E6), `chinh` 12 (E2, E3, E7).

Cột `fixed` trong `audit_log.csv` theo quy ước của P2: `Y` = đã sửa và đã xác minh ở vòng 3; `N` = chưa sửa hoặc chưa xác minh sau sửa.
- 5 dòng E2 lo6 và 2 dòng E3 lo4 (p5, p31) ghi `Y`: lô đã sửa và vòng 3 của lô đạt; với p5, p31 đây là nghiệm thu cấp lô (box không mở lại, số sau sửa nằm trong Bảng 4.3).
- Hai dòng của p28 ghi `N`: E3 vì box không mở lại và sau sửa vẫn rộng 1,64 m < 1,7 m; E2 vì `--keep-base` không sửa đáy lún 0,35 m (TK-9).
- Ghi chú của P3: `Y` của p5, p31 xác nhận theo lô, không phải từng box được mở lại. Vòng 3 lo4 mở p17 và p9, không mở p5, p28, p31. p28 rộng 1,64 m nằm trong mức nới 15 % của script nhưng ngoài Bảng 4.3, nên sổ giữ E3 `N`.

Vòng 3 (sau sửa): **5/5 đạt** (lo6 3/3, lo4 2/2). Đây là mẫu 5 box sau sửa, không phải kết luận cho toàn bộ box đã sửa (lo4 135 Car, lo6 192 box).

Các box vòng 2 được chọn theo cờ script hoặc để kiểm một giả thuyết, nên 68 % không phải tỉ lệ lỗi của dataset.

**2e. Trước và sau sửa (6 lô).** Nguồn: `batch_report.json` (trước sửa); `batch_report_sau_sua.json`, `fix_log.csv`, `lo4_fixed.json`, `lo6_fixed.json` trên nhánh P4 `quan/day25-data-qc`, commit `bef1666` (PR #4; đầu PR hiện là `4dd7fe4`, chỉ thêm `qc.csv` của T6, các file trên không đổi). Từ `e8bc0e0` (bản gửi qua Downloads) đến `bef1666`, P4 chỉ sửa `fix_log.csv`: đổi tên thật sang mã vai và điền `rechecked`. `batch_report_sau_sua.json`, `lo4_fixed.json`, `lo6_fixed.json` giữ nguyên. P3 đối chiếu chỉ đọc. `fix_log.csv` có 4 dòng, `rechecked` khớp 5 dòng vòng 3 trong `audit_log.csv`:
- lo6 Car, Cyclist: `p6 s04f47, p7 s01f43`.
- lo6 Pedestrian: thêm `p1 s01f43`.
- lo4 Car: `p17 s05f09, p9 s02f27`.

| Lô | Cờ trước | Quyết định (P1) | Đã sửa | Cờ sau | Vòng 3 | Còn lại |
|---|---|---|---|---|---|---|
| lo1 | L-XY | Hold, không sửa | không | L-XY (cờ dự kiến, lô không sửa) | không mở | box ma chưa mở trong lô; E6 ×3, E7 ×1 lỗi lẻ |
| lo2 | L-SIZE | L-NONE (audit xác nhận cảnh báo nhầm cấp lô), không sửa | không | L-SIZE (cờ nhầm còn nguyên, dự kiến) | không mở | E3 p12, E7 p23 lỗi lẻ đã xác nhận, giữ |
| lo3 | L-NONE | L-NONE, không sửa | không | L-NONE | không mở | 3 box nghi vấn |
| lo4 | L-SIZE | L-SIZE, sửa Car `--scale-l 1.141 --scale-w 1.168 --scale-h 1.174 --keep-base` | **có**, `lo4_fixed.json`, 170 → 170 box, chỉ 135 Car | **L-NONE** | **đạt 2/2** (s05f09 p17, s02f27 p9; P4) | 45 % Car vẫn ngoài Bảng 4.3; E2 p28 (`--keep-base` không sửa); Cyclist p14 nghi vấn |
| lo5 | L-NONE | L-NONE, không sửa | không | L-NONE | không mở | E1, 2 E6 lỗi lẻ |
| lo6 | L-Z | `dz −0,44` Car, Cyclist, Pedestrian | **có**, `lo6_fixed.json`, 192 → 192 box, cả 3 class | **L-Z vẫn còn** (do 5 box Pedestrian); P1 chốt **Release**, không sửa thêm | **đạt 3/3**: Car p6 s04f47, Cyclist p7 s01f43, Pedestrian p1 s01f43 (pp_id 578, dự phòng); P1 xác nhận | Pedestrian median còn +0,433 m; chỉ 1/5 Pedestrian được mở; ≈ 10/56 Cyclist sát đất có thể bị hạ chìm |

lo6, chỉ số trước → sau sửa (bản cuối, `batch_report_sau_sua.json` commit `bef1666`):

| Chỉ số | Car | Cyclist | Pedestrian |
|---|---|---|---|
| Đáy − mặt đất (median, m) | +0,52 → **+0,08** | +0,55 → **+0,11** | +0,873 → +0,433 (n = 5, đã sửa, vẫn lệch, vẫn cờ) |
| Đáy so với mốc README (m) | +0,51 → +0,07 | +0,67 → +0,23 | +0,61 → +0,17 |
| Số box sửa | 128 | 59 | 5 |
| Kiểm sau sửa | p6 s04f47 (pp_id 48): đạt | p7 s01f43 (pp_id 620): đạt | p1 s01f43 (pp_id 578): đạt, khe hở ≈ 0,1–0,3 m, độ tin cậy vừa (không có điểm sát chân); 1/5 box |

lo4, chỉ số trước → sau sửa (`batch_report_sau_sua.json`):

| Chỉ số Car (n = 135) | Trước | Sau | Các lô khác |
|---|---:|---:|---:|
| Dài / điển hình (median) | 0,801 | **0,914** | 0,914 |
| Rộng / điển hình | 0,826 | **0,964** | 0,965 |
| Cao / điển hình | 0,822 | **0,965** | 0,965 |
| Car trong Bảng 4.3 | 0 % (0/135) | **54,8 % (74/135)** | 57,5 % |
| Đáy Car (median, m) | −1,699 | −1,699 (giữ đáy) | |
| Cờ E3 cả lô | 28,8 % | 1,2 % | |

Cyclist lo4 (n = 30) không đổi (dài 0,746, rộng 0,685, cao 1,041; 96,7 % trong Bảng 4.3), đúng quyết định không sửa Cyclist.

P3 kiểm 3 box Car đã mở trong `lo4_fixed.json`: số đo sau sửa bằng số đo trước nhân hệ số, đáy giữ nguyên.

| Box | Trước sửa (m) | Sau sửa (m) | Trong Bảng 4.3? |
|---|---|---|---|
| s02f27 p5 | 3,54 × 1,54 × 1,38 | 4,04 × 1,80 × 1,62 | có |
| s02f06 p31 | 3,52 × 1,57 × 1,31 | 4,01 × 1,83 × 1,53 | có |
| s03f52 p28 | 3,54 × 1,41 × 1,30 | 4,04 × 1,64 × 1,53 | **không**: rộng 1,64 < 1,7 m; đáy vẫn −2,58 m (E2, TK-9) |

Sau sửa, kích thước là kết quả của phép nhân hệ số. 61/135 Car (45 %) vẫn ngoài Bảng 4.3. Chưa có ai mở box xem kích thước mới có khớp xe thật hay không.

Thay đổi khác do sửa:
- **Cờ cả lô lo6:** E2 70,3 % → 37,0 %; E6 4,2 % → 3,1 % (hạ box làm thay đổi số điểm rơi vào box).
- **Cờ cả lô lo4:** E2 30,6 % → 31,8 %; E6 5,3 % → 1,8 % (box lớn hơn chứa thêm điểm).
- **Các lô không sửa:** không lô nào đổi cờ, số box giữ nguyên (lo1 L-XY, lo2 L-SIZE, lo3 L-NONE, lo5 L-NONE). Chỉ cột "median các lô khác" thay đổi, vì lo6 nằm trong phép so chéo. Đây là thay đổi dự kiến.
- **Cờ script khác kết luận cuối:** sau sửa, script vẫn báo lo1 L-XY, lo2 L-SIZE, lo6 L-Z. Kết luận cuối là của người: lo1 Hold (không sửa); lo2 L-NONE (cảnh báo nhầm cấp lô, không sửa; giữ lỗi lẻ E3 p12, E7 p23); lo6 Release (P1 chốt sau khi kiểm 3/3 đạt, cờ còn do 5 box Pedestrian). Cờ ở lo1, lo2 không phải lỗi của quy trình sửa. Nhóm không đổi ngưỡng để làm mất các cờ này.

Trạng thái lo6 (đã khóa):
- Đã quyết định sửa, đã sửa cả 3 class.
- Car và Cyclist: script hết cờ, vòng 3 đạt 2/2.
- Pedestrian: median còn +0,433 m nên script vẫn cờ L-Z. Kiểm bổ sung 1 box (pp_id 578) đạt, độ tin cậy vừa. **4/5 box Pedestrian chưa được mở**, nên không kết luận cả 5 đạt guideline.
- P1 chốt **Release, không sửa thêm**. Cờ L-Z còn lại là cờ script; kết luận cuối là của P1.

Trạng thái lo4: đã quyết định sửa, **đã sửa Car**, script hết cờ cấp lô (L-NONE), vòng 3 đạt 2/2 (P4). Không kết luận cả 135 box đạt guideline: 61/135 Car vẫn ngoài Bảng 4.3, và E2 p28 chưa khắc phục.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo6 | **Quy trình** xuất lô: cả lô bị nâng độ cao, không phải model (các lô khác cùng model không lệch) | Đáy − mặt đất Car +0,52 m, Cyclist +0,55 m, các lô khác +0,08/+0,12 → hai class cùng chênh +0,44 m. Đáy so với mốc README (không dùng LiDAR) Car +0,51 m. P1 mở 5/5 box đều hở đáy. Sau `dz −0,44`, Car và Cyclist về mức các lô khác; kiểm sau sửa 3/3 đạt; P1 Release (2e) |
| lo4 | **Quy trình** xuất lô: hệ số kích thước sai, chỉ lo4 lệch (P1 chốt L-SIZE) | Car dài/rộng/cao bằng 0,80/0,83/0,82 lần điển hình, các lô khác 0,91/0,96/0,96. Các lô khác lớn hơn lo4 ×1,141/×1,168/×1,174 (khoảng 14–17 %). 0 % Car trong Bảng 4.3 (lô khác 57 %). Mở box: 3/3 Car E3, 2/3 tràn điểm 4 cạnh (có hạn chế, xem `script_note.md` mục 3). Cyclist p14 không co. Sau khi nhân hệ số, Car về 0,914/0,964/0,965, bằng các lô khác; vòng 3 đạt 2/2 (2e) |
| lo1, lo5 (+ nghi vấn lo3, lo4) | **Model:** box ma trên vật đứng yên, xuất hiện xuyên lô (P1 kết luận) | Xem đoạn dưới bảng |
| lo2 | Không có lỗi cả lô (cảnh báo nhầm) | Chỉ chiều cao Cyclist lệch (0,87 so với 1,03), chiều rộng lại lớn hơn. Mở 3 Cyclist: 1 E3 (p12, box dài 2,39 m so với vật ≈ 1,3 m), 1 E7, 1 OK; Car đối chứng OK |
| lo3 | Không có lỗi cả lô thấy được (L-NONE) | 0/4 E1 xác nhận, 1/4 đúng hướng, 3/4 chưa xác định; không đạt 3/4 cho L-YAW. **0/4 E1 không có nghĩa 4 box đúng hướng** |
| cả 6 | **Model:** hồi quy kích thước Car thiên ngắn (TK-2) | Car dài = 0,91 × 4,42 m (median 5 lô không bị L-SIZE); chỉ 51–69 % Car trong Bảng 4.3 |
| cả 6 | **Model:** box ma trên xe thu dữ liệu (ego), phát hiện ở QC T6 (TK-10) | lo3: 1 box xác nhận (p14), 1 box nghi vấn (p8); 32 box có tâm cách gốc < 3 m ở cả 6 lô là ứng viên (đã gồm p14, p8), chưa mở. Xem đoạn "Box ma trên xe ego" |
| lo1, lo2 | **Model:** lỗi lẻ tâm Cyclist lệch (TK-8) | Mỗi lô 1/4 box mở E7 (lo1 ≈ 0,3 m, lo2 ≈ 0,45 m); không lặp cả lô |

Theo README, chỉ gọi là lỗi model khi lệch giống nhau ở nhiều lô; lệch riêng một lô là lỗi lô.

**Box ma xuyên lô (nhóm lỗi model chính, theo kết luận P1).**

| Lô | E6 xác nhận | Nghi vấn (không tính) | Vật dưới box (ghi chú người mở trong `audit_log.csv`) | Script có cờ E6? |
|---|---|---|---|---|
| lo1 | 3: s05f39 p39/612 Cyclist, s03f21 p21/785 Cyclist (TK-3), s01f29 p27/900 Car (TK-3) | – | cây (p39, p21), bụi cây (p27) | **không** (p21, p27 chỉ có cờ E2; p39 không cờ) |
| lo5 | 2: s02f33 p22/717 Cyclist (TK-6), s04f13 p16/408 Car (TK-7) | – | "không có vật thật", không ghi loại vật | **không** (p22 chỉ có cờ E2; p16 không cờ) |
| lo3 | 0 | 3: s03f45 p13/874 (nghi E6), s05f24 p6/681 (nghi E6), s05f24 p18/432 (nghi E4 hoặc E6) | nghi: hàng cây hoặc bụi rậm (p13); hàng rào hoặc bảng biển (p6); trùng nhóm người trên vỉa hè (p18) | **không** (p13 chỉ có cờ E2) |
| lo4 | 0 | 1: s04f07 p14/37 Cyclist (nghi E6) | nghi: giống hàng rào; chưa kiểm calibration | **không** |
| **Cộng** | **5** | **4** (p18 có thể là E4, không phải E6) | | **0/5** box ma xác nhận có cờ E6 |

5 box xác nhận và 4 box nghi vấn là hai nhóm riêng, không cộng thành 9.

Nhận xét:
- **Lỗi xuất hiện ở nhiều lô.** Box ma đã xác nhận ở 2 lô (lo1, lo5) và có nghi vấn ở 2 lô khác (lo3, lo4). Có cả ở lô script cảnh báo (lo1, lo4) lẫn lô L-NONE (lo3, lo5). Vì vậy đây không phải lỗi của riêng một lô.
- **Vật đứng yên ven đường.** Trong 5 box xác nhận, 3 box có ghi loại vật: cây ×2, bụi cây ×1. 2 box ở lo5 chỉ ghi "không có vật thật". Các box nghi vấn được ghi là hàng cây, bụi rậm, hàng rào, bảng biển. Như vậy mẫu hình "cây, bụi, hàng rào, vật ven đường" (P1) mới được xác nhận cho cây và bụi; hàng rào và bảng biển mới ở mức nghi vấn.
- **Script không bắt được.** Cờ E6 chỉ dành cho box dưới 5 điểm LiDAR. Box ma đặt lên vật thật đứng yên có nhiều điểm nên lọt: 0/5.
- **Chưa đủ bằng chứng cho nguyên nhân sâu hơn.** Báo cáo không kết luận box ma do thiếu dữ liệu train hay do kiến trúc model.

**Box ma trên xe ego (bổ sung sau nghiệm thu T5, phát hiện ở QC T6).** Đây là kiểu box ma khác với box ma trên vật ven đường ở trên: box Car đặt lên chính xe thu dữ liệu, tâm gần gốc tọa độ LiDAR.

- **Đã xác nhận (1 box):** lo3 s01f33 p14 Car (pp_id 186, Object ID 10135), E6 nang, do P3 xác nhận khi QC T6 (nằm trong mẫu `qc.csv`). Không có Car độc lập ở vị trí box.
- **Nghi vấn (1 box):** lo3 s01f33 p8 Car (pp_id 342, Object ID 10129), nghi E6. P3 thấy dấu hiệu khi xem cùng frame nhưng chưa kết luận; ngoài mẫu QC nên không thêm vào `qc.csv`.
- **Vai trò P1:** chỉ đối chiếu số liệu (tâm p14 cách gốc 0,9 m, p8 cách gốc 1,2 m, thống kê 32 box bên dưới), không trực tiếp xem hai box. Script không cờ p14, p8.
- **Ứng viên (thống kê P1, P3 đối chiếu lại trên file nhãn):** số box có tâm cách gốc < 3 m.

| Lô | lo1 | lo2 | lo3 | lo4 | lo5 | lo6 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|
| Box tâm < 3 m | 7 | 1 | 7 | 5 | 5 | 7 | **32** |

- 32 box gồm 31 Car, 1 Truck (lo2), có cả p14 và p8. Không box nào đã mở ở T4. Script không cờ E6 box nào (16 box có cờ E2, 5 box có cờ E3).
- **Đọc số liệu:** lô nào cũng có box gần gốc, nên đây là dấu hiệu lỗi model xuyên cả 6 lô. Tuy vậy, chỉ p14 là box ma đã xác nhận, p8 là nghi vấn. Kết luận: 1 xác nhận + 1 nghi vấn + nhóm 32 ứng viên gần gốc; p14 và p8 nằm trong 32, không cộng thành 34. 30 box còn lại **không** được gọi là box ma.
- **Không cộng dồn:** p14 và p8 không cộng vào 5 E6 vòng 2 của T4 và không tính vào 40 lượt audit (T6 là đợt QC riêng). lo3 vẫn Release theo P1.
- **Không sửa tự động:** nhóm không áp quy tắc xoá mọi box có tâm < 3 m, vì có thể xoá nhầm vật thật ở sát xe.
- **Đề nghị cho đội model:** xem xét cơ chế loại điểm phản xạ của xe ego và vùng hình học thân xe quanh cảm biến. Kiểm chứng trên mẫu có vật thật ở gần cảm biến. Chưa có bằng chứng để kết luận nguyên nhân nằm ở dữ liệu huấn luyện.

**Phiếu lỗi ↔ nhóm P1 gợi ý.** Số hiệu phiếu giữ nguyên để truy vết. Mỗi lỗi của một box chỉ nằm ở một phiếu.

| Nhóm P1 | Phiếu | Box tính trong phiếu |
|---|---|---|
| E6 box ma trên vật đứng yên, nhiều lô | TK-3 (lo1), TK-6, TK-7 (lo5) | 3 + 1 + 1 = 5 E6 |
| L-SIZE Car co kích thước lo4 | TK-4 | lỗi lô; 3 box E3 đã mở |
| L-Z đáy box nâng lo6 | TK-1 | lỗi lô; 5 box mở ở V2 (E2), 3 box kiểm sau sửa |
| E7 Cyclist lệch tâm lo1 p3, lo2 p23 | TK-8 (mới) | 2 E7 |
| E2 p28 (P1 bổ sung) | TK-9 (mới) | 1 E2. Box này cũng có E3 nhưng E3 tính ở TK-4: một box, hai mã lỗi, không đếm trùng mã |
| E1 lo5 (giữ) | TK-5 | 1 E1 |
| E6 box ma trên xe ego (P1 yêu cầu bổ sung sau T6) | TK-10 (mới) | 1 E6 xác nhận (lo3 p14, P3 khi QC T6) + 1 nghi vấn (lo3 p8); không cộng vào 5 E6 của T4. 32 box gần gốc (đã gồm p14, p8) là ứng viên, không đếm |
| (ngoài gợi ý) Car ngắn, lỗi chung model | TK-2 | thống kê, không đếm box mở |

Các box nghi vấn ở lo3 và lo4 không có phiếu. Lỗi E3 p12 ở lo2 đã xác nhận nhưng chưa có phiếu riêng (P1 không yêu cầu).

## 4. So với Day 24

Day 24, nhóm kiểm lỗi người gán trên từng box. Day 25 kiểm lỗi lặp cả lô của pre-label. Ba điểm yếu của Day 24 lặp lại ở đây:

1. **Ngược đầu–đuôi không đo được bằng hình học.** Day 24: quy tắc E1 của nhóm bắt 0/7 box ngược đầu, vì hướng tính theo trục điểm có chu kỳ 180°. Day 25: nhánh PCA của L-YAW cũng có chu kỳ 180°. Phép so hướng tương đối không đổi khi cả lô cùng lật. Nhóm bù bằng mở box xem camera: lo5 (P4) tìm thấy 1 box ngược chiều mà script không báo. Ở lo3 (P3), 3/4 box không kết luận được hướng, nên kiểm bằng mắt cũng không chắc khi box khó nhìn, giống Day 24.
2. **Box ma có điểm lọt qua quy tắc đếm điểm.** Day 24: quy tắc E6 bỏ lọt 70/71 box ma (cây, bồn hoa, hàng rào có ≥ 5 điểm). Day 25: 5 box ma xác nhận ở 2 lô (lo1, lo5), 4 nghi vấn ở 2 lô khác; script cờ E6 cho 0/5 box ma xác nhận. Đây là cùng một giới hạn, nay thấy xuyên lô.
3. **Tâm lệch do LiDAR chỉ thấy mặt gần.** Day 24: 134 cờ lệch tâm, 0 khớp khi mở. Day 25: độ trải lệch tâm của Car là 1,49–2,49 m ở mọi lô, nên quy tắc L-XY chỉ dùng được cho Cyclist. Ở lo1, cờ L-XY Cyclist khi mở chỉ có 1/4 box E7. Cùng lý do, điểm tràn ở lo4 p31 không đo được chiều dài thật.

## 5. Chưa xem

- **lo4 sau sửa:** vòng 3 chỉ mở 2/135 Car (đạt). 61/135 Car vẫn ngoài Bảng 4.3; các box này chưa mở để xem kích thước mới có khớp xe thật không. p28 chưa mở lại sau sửa (rộng 1,64 m, đáy vẫn lún).
- **lo6 Pedestrian:** đã sửa `dz −0,44` (+0,873 → +0,433 m); mới mở 1/5 box (pp_id 578, đạt, độ tin cậy vừa). 4 box còn lại chưa xem; P1 chốt Release. ≈ 10/56 Cyclist vốn sát đất có thể bị hạ chìm 0,44 m; chưa mở kiểm.
- **4 box nghi vấn** (lo3 p13, p6, p18; lo4 p14): chưa đủ bằng chứng, không mở thêm (giới hạn lượt). Loại vật dưới 2 box ma lo5 chưa ghi.
- **Cờ script theo class × khoảng cách sau sửa:** bảng 2a là trước sửa. Chưa có bảng tương ứng cho lo4, lo6 sau sửa (chỉ có tỉ lệ cờ cả lô ở 2e).
- **Lật 180° cả lô** ở các lô không mở box kiểm hướng; yaw lệch đều ở các lô có độ trải PCA > 20° (5/6 lô).
- **Truck, Bus:** dưới 5 box hoặc chỉ có ở một lô, không so chéo được.
- **E4 sai class, E5 thiếu box:** script không đo; chỉ thấy khi QC (T6).
