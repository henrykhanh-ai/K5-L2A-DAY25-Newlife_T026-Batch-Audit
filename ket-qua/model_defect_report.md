# Báo cáo lỗi model · Nhóm Newlife_T026

<!-- BẢN NHÁP P3, 11/12 18:10. Các ô [CHỜ …] điền khi có batch_report_sau_sua.json, P1 chốt lo4, bảng class × khoảng cách cho 5 lô. -->

## 1. Tóm tắt

Script cảnh báo 4/6 lô: lo6 L-Z, lo4 L-SIZE, lo1 L-XY, lo2 L-SIZE. Sau khi mở box ở vòng 2: **lo6 xác nhận L-Z** (P1: Car 3/3, Cyclist 2/2 đáy hở ≈ 1/3 chiều cao box), đã sửa `dz −0,44` cho Car và Cyclist (`fix_log.csv`); **lo2 là cảnh báo nhầm**, kết luận L-NONE (1/3 Cyclist E3); **lo1** không xác nhận L-XY: mở 4 box thấy box ma (E6) trên cây hoặc bụi và 1 box tâm lệch (E7); P1 chốt Hold, không sửa, nguyên nhân model; **lo5** L-NONE, không sửa (P1 chốt): 4 box mở ngẫu nhiên (P4) có 1 E1 và 2 E6 lỗi lẻ mà script không báo; **lo4** mở 3 Car + 1 Cyclist (P3): 3/3 Car E3, 2/3 Car điểm tràn đủ 4 cạnh, đạt mức 2/3 theo quan sát [CHỜ P1 chốt L-SIZE và tham số sửa]; **lo3** (script L-NONE) mở 4 Car kiểm đầu–đuôi (P3): 0/4 E1 xác nhận, 1/4 đúng hướng, 3/4 chưa xác định (nghi box ma hoặc sai class, chưa đủ bằng chứng) → không đạt 3/4, không L-YAW, lô giữ L-NONE. Ngoài lỗi theo lô, model có hai sai lệch chung ở cả 6 lô: Car ngắn hơn kích thước chuẩn (median ≈ 0,91 × 4,42 m) và tỉ lệ cờ đáy lệch mặt đất E2 cao (11–35 % Car ở 5 lô không bị nâng).

## 2. Lỗi theo class × khoảng cách × batch

Số ở ô = số box có cờ / số box của class trong 50 m (tỉ lệ). Đây là cờ tự động của script (E2 đáy lệch mặt đất > 0,3 m, E3 kích thước, E6 quá ít điểm), **chưa phải lỗi đã xác minh**. Nguồn: `ket-qua/flags.csv` và số box từ `ket-qua/batch_report.json` (bản trước sửa).

**2a. Theo khoảng cách** (lo5, P3 tính lại từ `data/lo5/prelabel.json`; 5 lô còn lại [CHỜ máy chung chạy `defect_table.py`]):

| Batch | Class | Mã | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---:|---:|---:|---|
| lo5 | Car | E2 | 8/29 (28 %) | 13/36 (36 %) | 15/58 (26 %) | flags.csv + prelabel.json lo5 |
| lo5 | Car | E6 | 0/29 (0 %) | 8/36 (22 %) | 2/58 (3 %) | flags.csv + prelabel.json lo5 |
| lo5 | Cyclist | E2 | 3/4 (75 %) | 9/24 (38 %) | 6/21 (29 %) | flags.csv + prelabel.json lo5 |
| lo5 | Pedestrian | E2 | 2/2 (100 %) | 3/6 (50 %) | 2/2 (100 %) | flags.csv + prelabel.json lo5 |

**2b. Theo lô** (mọi khoảng cách trong 50 m):

| Class | Mã | lo1 | lo2 | lo3 | lo4 | lo5 | lo6 |
|---|---|---:|---:|---:|---:|---:|---:|
| Car | E2 | 50/141 (35 %) | 7/61 (11 %) | 30/138 (22 %) | 36/135 (27 %) | 36/123 (29 %) | **91/128 (71 %)** |
| Car | E3 | 1/141 (1 %) | 1/61 (2 %) | 1/138 (1 %) | **48/135 (36 %)** | 0/123 (0 %) | 0/128 (0 %) |
| Car | E6 | 12/141 (9 %) | 0/61 (0 %) | 4/138 (3 %) | 9/135 (7 %) | 10/123 (8 %) | 8/128 (6 %) |
| Cyclist | E2 | 35/69 (51 %) | 5/30 (17 %) | 15/38 (39 %) | 14/30 (47 %) | 18/49 (37 %) | **40/59 (68 %)** |
| Cyclist | E3 | 0/69 | **8/30 (27 %)** | 0/38 | 0/30 | 0/49 | 0/59 |
| Cyclist | E6 | **4/69 (6 %)** | 0/30 | 0/38 | 0/30 | 0/49 | 0/59 |
| Pedestrian | E2 | 5/9 | 2/13 | 2/7 | 2/5 | 7/10 | 4/5 |

Đọc: các ô in đậm trùng lô script cảnh báo. lo1 là lô duy nhất có cờ E6 ở Cyclist và có tỉ lệ E6 Car cao nhất (9 %); vòng 2 xác nhận box ma ở lo1 (class của box chưa đối chiếu). Pedestrian có 5–13 box mỗi lô nên tỉ lệ dao động mạnh, không kết luận theo lô.

**2c. Box bị gắn cờ theo khoảng cách** (nguồn: `thongke_loi_theo_khoangcach.csv` của P4, máy chung; P3 kiểm: tổng từng lô và cột tỉ lệ khớp, tính lại lo5 từ prelabel khớp từng ô). Một box bị nhiều cờ chỉ đếm một lần (456 box có cờ, `flags.csv` có 516 dòng). File không có cột class.

| Lô | 0–10 m | 10–20 m | 20–30 m | ≥ 30 m | Cả lô |
|---|---:|---:|---:|---:|---:|
| lo1 | 7/16 (44 %) | 23/52 (44 %) | 34/64 (53 %) | 36/88 (41 %) | 100/220 (45 %) |
| lo2 | 1/13 (8 %) | 3/28 (11 %) | 7/26 (27 %) | 10/78 (13 %) | 21/145 (14 %) |
| lo3 | 2/21 (10 %) | 10/40 (25 %) | 8/40 (20 %) | 31/82 (38 %) | 51/183 (28 %) |
| lo4 | 10/13 (77 %) | 19/41 (46 %) | 25/47 (53 %) | 27/69 (39 %) | 81/170 (48 %) |
| lo5 | 5/17 (29 %) | 13/34 (38 %) | 24/50 (48 %) | 24/81 (30 %) | 66/182 (36 %) |
| lo6 | 20/22 (91 %) | 42/48 (88 %) | 35/56 (63 %) | 40/66 (61 %) | 137/192 (71 %) |
| Cộng | 45/102 (44 %) | 110/243 (45 %) | 133/283 (47 %) | 168/464 (36 %) | 456/1 092 (41,8 %) |

Lưu ý mẫu số: tổng box của P4 gồm cả box ngoài 50 m (lo1 220 so với 219 trong 50 m, lo2 145 so với 114), trong khi script chỉ gắn cờ box trong 50 m; nên ô ≥ 30 m của lo2 (13 %) bị kéo thấp. Trong 50 m: 456/1 060 = 43,0 %. Đây là tỉ lệ cờ tự động, không phải tỉ lệ lỗi thật. Không thấy xu hướng tăng đều theo khoảng cách ở mọi lô; lo6 cao ở mọi dải vì lỗi L-Z cả lô. Ô 0–10 m chỉ 13–22 box/lô nên dao động mạnh (lo4 77 % = 10/13). [CHỜ tách theo class cho 5 lô ngoài lo5; hiện bảng class × khoảng cách chỉ có lo5 ở 2a, class × lô ở 2b.]

[CHỜ] Cột sau sửa (`batch_report_sau_sua.json`) cho lo6, và lo1/lo4 nếu sửa.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo6 | Quy trình xuất lô: cả lô bị nâng độ cao, không phải model (các lô khác cùng model không lệch) | Đáy box − mặt đất: Car +0,52 m, Cyclist +0,55 m, lô khác +0,08 / +0,12 → cùng chênh +0,44 m ở hai class; đáy so với mốc README (không dùng LiDAR) Car +0,51 m; P1 mở Car 3/3, Cyclist 2/2 đều hở đáy (`audit_plan.md` mục 5) |
| lo2 | Không có lỗi cả lô (cảnh báo nhầm) | Chỉ chiều cao Cyclist lệch (0,87 so với 1,03), chiều rộng lại lớn hơn; mở box 1/3 Cyclist E3 |
| lo1 | Model: tạo box ma trên thực vật (P1 chốt; lô Hold, không sửa) | Vòng 2: p39 (pp_id 612), p21 (pp_id 785) E6 trên cây/bụi, p3 (pp_id 732) E7 [p27 (pp_id 900) E6 chờ đối chiếu audit_log]; cờ E6 Cyclist chỉ có ở lo1 (4/69); script L-XY Cyclist (−0,03; +0,36) m so với (+0,09; +0,03) |
| lo5 | Model: box ma và box ngược chiều lẻ; lô L-NONE, không sửa (P1 chốt) | Vòng 2 (P4) 4 box ngẫu nhiên: s01f40 p5 E1, s02f33 p22 E6, s04f13 p16 E6, s04f13 p3 OK |
| lo4 | Quy trình xuất lô (hệ số kích thước sai), không phải model: chỉ lo4 lệch [CHỜ P1 chốt] | Vòng 2: 3/3 Car E3, 2/3 tràn đủ 4 cạnh (p28, p31);  Car dài/rộng/cao 0,80/0,83/0,82 lần điển hình, lô khác 0,91/0,96/0,96; 0 % Car trong Bảng 4.3 (lô khác 57 %); cờ E3 Car 36 % (lô khác ≤ 2 %) |
| cả 6 | Model: hồi quy kích thước Car thiên ngắn | Car dài = 0,91 × 4,42 m (median 5 lô không bị cài L-SIZE); chỉ 51–69 % Car trong Bảng 4.3 |

Chỉ gọi là lỗi model khi lệch giống nhau ở các lô; lệch riêng một lô là lỗi lô (README).

## 4. So với Day 24

Day 24 nhóm kiểm lỗi người gán trên từng box; Day 25 là lỗi lặp cả lô của pre-label. Hai điểm yếu Day 24 lặp lại ở đây:

1. **Ngược đầu–đuôi không đo được bằng hình học.** Day 24: quy tắc E1 của nhóm bắt 0/7 box ngược đầu vì hướng tính theo trục điểm (chu kỳ 180°). Day 25: nhánh PCA của L-YAW cũng chu kỳ 180°, và so hướng tương đối không đổi khi cả lô lật → nhóm bù bằng mở box xem camera: lo5 (P4) tìm thấy 1 box ngược chiều mà script không báo; lo3 (P3) mở 4 Car: 0 E1 xác nhận nhưng 3/4 không kết luận được hướng → kiểm hướng bằng mắt cũng không chắc khi box khó nhìn, giống Day 24.
2. **Box ma có điểm lọt qua quy tắc đếm điểm.** Day 24: E6 bỏ lọt 70/71 (cây, bồn hoa, hàng rào có ≥ 5 điểm). Day 25: cờ E6 của script chỉ 0–9 %/lô, trong khi P2 mở 4 box lo1 xác nhận 2 box ma trên cây/bụi (box ma có nhiều điểm, script chỉ cờ box < 5 điểm) → cùng giới hạn.
3. **Tâm lệch do LiDAR chỉ thấy mặt gần.** Day 24: 134 cờ lệch tâm, 0 khớp khi mở. Day 25: độ trải lệch tâm của Car 1,49–2,49 m ở mọi lô, nên quy tắc L-XY chỉ dùng được cho Cyclist.

## 5. Chưa xem

- lo3: 3/4 Car mở ở vòng 2 chưa xác định (p13, p6 nghi box ma; p18 nghi sai class hoặc box ma); chưa đủ bằng chứng nên không ghi lỗi, không lập phiếu. Script L-NONE không kiểm class và box ma có điểm.
- lo4 Cyclist p14: nghi box ma, chưa đủ bằng chứng; đáy lún 0,28 m (dưới ngưỡng).
- Lật 180° cả lô ở các lô không mở box ngẫu nhiên; yaw lệch đều ở lô có độ trải PCA > 20° (5/6 lô).
- Truck, Bus: dưới 5 box hoặc chỉ có ở một lô, không so chéo được.
- E4 sai class, E5 thiếu box: script không đo; chỉ thấy khi QC.
- lo6 sau sửa: ≈ 10/56 Cyclist vốn đã sát đất (`audit_plan.md` mục 5) có thể bị hạ chìm 0,44 m; Pedestrian (n = 5) chưa sửa [CHỜ vòng 3 lo6].
- Bảng 2a (class × khoảng cách) cho lo1–lo4, lo6 [CHỜ máy chung chạy theo class; CSV hiện có của P4 chỉ theo lô].
