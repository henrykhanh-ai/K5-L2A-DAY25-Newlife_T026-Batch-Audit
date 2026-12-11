# Báo cáo lỗi model · Nhóm Newlife_T026

<!-- P3, 11/12 ~19:15. Các ô [CHỜ …] chờ: lo4 sau sửa và vòng 3 lo4 (P4); audit_log.csv (P2); bảng class × khoảng cách cho 5 lô (P4). -->

## 1. Tóm tắt

Script cảnh báo 4/6 lô (lo6 L-Z, lo4 L-SIZE, lo1 L-XY, lo2 L-SIZE). Nhóm đã mở 27 box (sổ P2: 27/40 lượt). Sau khi mở box, hai lô được xác nhận lỗi cả lô:
- **lo6 L-Z:** đáy box cả lô bị nâng khoảng 0,44 m. Đã sửa `dz −0,44` cho cả 3 class. Sau sửa, Car và Cyclist hết cờ, vòng 3 đạt 2/2 (1 Car, 1 Cyclist; P1 xác nhận). Pedestrian (5 box) cũng đã sửa nhưng vẫn lệch +0,43 m, nên lô vẫn bị cờ L-Z.
- **lo4 L-SIZE** (P1 chốt): Car nhỏ đồng loạt. Quyết định sửa riêng Car; P4 chưa có kết quả sửa.

Hai cảnh báo còn lại không thành lỗi cả lô: lo2 là cảnh báo nhầm (L-NONE); lo1 không xác nhận L-XY nhưng lô để Hold vì box ma. lo3 và lo5 là L-NONE.

Lỗi model xuyên lô quan trọng nhất là **box ma trên vật đứng yên**: 4 box E6 đã xác nhận ở lo1 và lo5, thêm 4 box nghi vấn ở lo3 và lo4 (chưa tính). Cờ E6 của script không bắt được box nào trong 4 box này. Ngoài ra, model vẽ Car ngắn hơn kích thước chuẩn ở mọi lô.

## 2. Lỗi theo class × khoảng cách × batch

Ba loại số dưới đây khác nhau, không cộng lẫn:
- **Cờ script:** box bị quy tắc tự động gắn cờ. Đây chưa phải lỗi.
- **Lỗi xác nhận:** người mở box thấy lỗi và P1 đã chốt.
- **Nghi vấn:** người mở box nghi có lỗi nhưng chưa đủ bằng chứng. Không có mã lỗi chính thức, không tính vào lỗi.

**2a. Cờ script theo class × khoảng cách** (lo5, P3 tính lại từ `data/lo5/prelabel.json` và `flags.csv`). 5 lô còn lại chưa có: [CHỜ P4 chạy trên máy chung, có cột class].

| Batch | Class | Mã | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---:|---:|---:|---|
| lo5 | Car | E2 | 8/29 (28 %) | 13/36 (36 %) | 15/58 (26 %) | flags.csv + prelabel.json lo5 |
| lo5 | Car | E6 | 0/29 (0 %) | 8/36 (22 %) | 2/58 (3 %) | flags.csv + prelabel.json lo5 |
| lo5 | Cyclist | E2 | 3/4 (75 %) | 9/24 (38 %) | 6/21 (29 %) | flags.csv + prelabel.json lo5 |
| lo5 | Pedestrian | E2 | 2/2 (100 %) | 3/6 (50 %) | 2/2 (100 %) | flags.csv + prelabel.json lo5 |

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

**2c. Box có cờ script theo lô × khoảng cách.** Nguồn: `thongke_loi_theo_khoangcach.csv` của P4, chạy trên máy chung. P3 đã kiểm file này:
- Schema 5 cột (`lot, band, total_boxes, flagged_boxes, flag_rate`), 24 dòng = 6 lô × 4 dải.
- Tổng từng lô khớp số box có cờ không trùng trong `flags.csv`. Một box bị nhiều cờ chỉ đếm một lần: 456 box, trong khi `flags.csv` có 516 dòng.
- `flag_rate` làm tròn 3 chữ số, khớp `flagged/total` ở cả 24 dòng.
- Tính lại lo5 từ prelabel ra khớp từng ô.
- **File không có cột class.**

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

**2d. Lỗi xác nhận và nghi vấn từ 27 box đã mở.** Đây là số đếm trên mẫu nhỏ, có chọn lọc (lo4, lo6 mở các box mà script nghi). **Không phải tỉ lệ lỗi của lô hay của dataset.**

| Lô | Người mở (vòng) | Box mở | Lỗi xác nhận | Nghi vấn (không tính) | OK / khác |
|---|---|---:|---|---|---|
| lo1 | P2 (V2) | 4 | E6 ×2 (p39/612, p21/785), E7 ×1 (p3/732) | – | p27/900: tin đầu báo E6, kết luận cuối không có [CHỜ `audit_log.csv`] |
| lo2 | P2 (V2) | 4 | E3 ×1 (p12), E7 ×1 (p23) | – | OK 2 (p10, p11) |
| lo3 | P3 (V2) | 4 | 0 | 3: p13/874 nghi E6, p6/681 nghi E6, p18/432 nghi E4 hoặc E6 | OK hướng 1 (p15/594) |
| lo4 | P3 (V2) | 4 | E3 ×3 Car (p5/8, p28/989, p31/394, thuộc L-SIZE), E2 ×1 (p28/989) | 1: p14/37 Cyclist nghi E6 | – |
| lo5 | P4 (V2) | 4 | E1 ×1 (p5/333), E6 ×2 (p22/717, p16/408) | – | OK 1 (p3/508) |
| lo6 | P1 (V2) 5 + P2 (V3) 2 | 7 | V2: 5/5 đáy hở (Car 3, Cyclist 2, thuộc L-Z) | – | V3 sau sửa: 2/2 đạt (s04f47 p6 Car, s01f43 p7 Cyclist; đáy sát mặt đường, hở < 0,3 m; P1 xác nhận) |
| **Cộng** | | **27** | lỗi lẻ: E1 1, E2 1, E3 1, E6 4, E7 2; lỗi lô: L-SIZE lo4 (3 box E3), L-Z lo6 (5 box) | 4 | |

`audit_log.csv` (P2) chưa có trên nhánh nào của repo và không có trên máy P3. Các số trong bảng lấy từ kết quả các thành viên gửi và từ kết luận của P1. Tổng 27 box khớp sổ lượt P2 báo (27/40) [CHỜ đối chiếu từng dòng].

**2e. Trước và sau sửa (6 lô).** Nguồn: `batch_report.json` (trước sửa), `batch_report_sau_sua.json` và `fix_log.csv` trên nhánh P4 `quan/day25-data-qc` (commit `168d7d8`), P3 đối chiếu chỉ đọc.

| Lô | Cờ trước | Quyết định (P1) | Đã sửa | Cờ sau | Vòng 3 | Còn lại |
|---|---|---|---|---|---|---|
| lo1 | L-XY | Hold, không sửa | không | L-XY (không đổi) | không mở | box ma chưa mở trong lô |
| lo2 | L-SIZE | L-NONE (cảnh báo nhầm), không sửa | không | L-SIZE (vẫn cờ nhầm) | không mở | E3 p12, E7 p23 lỗi lẻ |
| lo3 | L-NONE | L-NONE, không sửa | không | L-NONE | không mở | 3 box nghi vấn |
| lo4 | L-SIZE | L-SIZE, sửa Car `--scale-l 1.141 --scale-w 1.168 --scale-h 1.174 --keep-base` | **chưa có kết quả** (chưa có `lo4_fixed.json`, `fix_log.csv` chưa có dòng lo4) | L-SIZE (file sau sửa vẫn là lo4 gốc) | [CHỜ P4 kiểm 2 Car] | E2 p28 (`--keep-base` không sửa); Cyclist p14 nghi vấn |
| lo5 | L-NONE | L-NONE, không sửa | không | L-NONE | không mở | E1, 2 E6 lỗi lẻ |
| lo6 | L-Z | `dz −0,44` Car, Cyclist, Pedestrian | **có**, `lo6_fixed.json`, 192 → 192 box, cả 3 class | **L-Z vẫn còn** (do Pedestrian) | **đạt 2/2** (Car p6 s04f47, Cyclist p7 s01f43; P1 xác nhận); không có box Pedestrian | Pedestrian đã sửa nhưng còn +0,43 m; ≈ 10/56 Cyclist sát đất có thể bị hạ chìm |

lo6, chỉ số trước → sau sửa:

| Chỉ số | Car | Cyclist | Pedestrian |
|---|---|---|---|
| Đáy − mặt đất (median, m) | +0,52 → **+0,08** | +0,55 → **+0,11** | +0,873 → +0,433 (n = 5, đã sửa, vẫn lệch, vẫn cờ) |
| Đáy so với mốc README (m) | +0,51 → +0,07 | +0,67 → +0,23 | +0,61 → +0,17 |
| Số box sửa | 128 | 59 | 5 |
| Vòng 3 | p6 s04f47: đạt | p7 s01f43: đạt | không kiểm |

Thay đổi khác do sửa:
- **Cờ cả lô lo6:** E2 70,3 % → 37,0 %; E6 4,2 % → 3,1 % (hạ box làm thay đổi số điểm rơi vào box).
- **Các lô không sửa:** không lô nào đổi cờ, số box giữ nguyên. Chỉ cột "median các lô khác" thay đổi, vì lo6 nằm trong phép so chéo. Đây là thay đổi dự kiến.

Trạng thái: lo6 đã quyết định, đã sửa cả 3 class, đã nghiệm thu cho Car và Cyclist (script hết cờ, vòng 3 đạt 2/2, P1 xác nhận). Pedestrian đã sửa nhưng **chưa đạt**: còn lệch +0,43 m, vòng 3 không có box Pedestrian nên không dùng kết quả vòng 3 cho class này. lo4 đã quyết định sửa, nhưng **chưa sửa và chưa nghiệm thu**.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo6 | **Quy trình** xuất lô: cả lô bị nâng độ cao, không phải model (các lô khác cùng model không lệch) | Đáy − mặt đất Car +0,52 m, Cyclist +0,55 m, các lô khác +0,08/+0,12 → hai class cùng chênh +0,44 m. Đáy so với mốc README (không dùng LiDAR) Car +0,51 m. P1 mở 5/5 box đều hở đáy. Sau `dz −0,44`, Car và Cyclist về mức các lô khác, vòng 3 đạt 2/2 (2e) |
| lo4 | **Quy trình** xuất lô: hệ số kích thước sai, chỉ lo4 lệch (P1 chốt L-SIZE) | Car dài/rộng/cao bằng 0,80/0,83/0,82 lần điển hình, các lô khác 0,91/0,96/0,96. Các lô khác lớn hơn lo4 ×1,141/×1,168/×1,174 (khoảng 14–17 %). 0 % Car trong Bảng 4.3 (lô khác 57 %). Mở box: 3/3 Car E3, 2/3 tràn điểm 4 cạnh (có hạn chế, xem `script_note.md` mục 2). Cyclist p14 không co |
| lo1, lo5 (+ nghi vấn lo3, lo4) | **Model:** box ma trên vật đứng yên, xuất hiện xuyên lô (P1 kết luận) | Xem đoạn dưới bảng |
| lo2 | Không có lỗi cả lô (cảnh báo nhầm) | Chỉ chiều cao Cyclist lệch (0,87 so với 1,03), chiều rộng lại lớn hơn. Mở box: 1/3 Cyclist E3 |
| lo3 | Không có lỗi cả lô thấy được (L-NONE) | 0/4 E1 xác nhận, 1/4 đúng hướng, 3/4 chưa xác định; không đạt 3/4 cho L-YAW. **0/4 E1 không có nghĩa 4 box đúng hướng** |
| cả 6 | **Model:** hồi quy kích thước Car thiên ngắn (TK-2) | Car dài = 0,91 × 4,42 m (median 5 lô không bị L-SIZE); chỉ 51–69 % Car trong Bảng 4.3 |
| lo1, lo2 | **Model:** lỗi lẻ tâm Cyclist lệch (TK-8) | Mỗi lô 1/4 box mở E7; không lặp cả lô |

Theo README, chỉ gọi là lỗi model khi lệch giống nhau ở nhiều lô; lệch riêng một lô là lỗi lô.

**Box ma xuyên lô (nhóm lỗi model chính, theo kết luận P1).**

| Lô | E6 xác nhận | Nghi vấn (không tính) | Vật bị đặt box (theo người mở) | Script có cờ E6? |
|---|---|---|---|---|
| lo1 | 2: p39/612, p21/785 (TK-3) | – | cây, bụi | chưa kiểm được (thiếu frame) |
| lo5 | 2: s02f33 p22/717 Cyclist (TK-6), s04f13 p16/408 Car (TK-7) | – | chưa ghi | **không** (p22 chỉ có cờ E2, p16 không cờ) |
| lo3 | 0 | 3: s03f45 p13/874 (E6?), s05f24 p6/681 (E6?), s05f24 p18/432 (E4 hoặc E6?) | chưa ghi | **không** (p13 chỉ có cờ E2) |
| lo4 | 0 | 1: s04f07 p14/37 Cyclist (E6?) | chưa ghi | **không** |
| **Cộng** | **4** | **4** (p18 có thể là E4, không phải E6) | | 0/6 box biết frame có cờ E6 |

Nhận xét:
- **Lỗi xuất hiện ở nhiều lô.** Box ma có mặt ở 2 lô đã xác nhận và 2 lô có nghi vấn, cả ở lô script cảnh báo (lo1, lo4) lẫn lô L-NONE (lo3, lo5). Vì vậy đây không phải lỗi của riêng một lô.
- **Loại vật bị đặt box mới rõ ở lo1.** Người mở ghi cây hoặc bụi. Các lô còn lại chưa ghi loại vật. Mẫu hình "cây, bụi, hàng rào, vật ven đường" là nhận định của P1; bằng chứng hiện có chỉ đủ cho cây và bụi ở lo1.
- **Script không bắt được.** Cờ E6 chỉ dành cho box dưới 5 điểm LiDAR. Box ma đặt lên vật thật đứng yên có nhiều điểm nên lọt.
- **Chưa đủ bằng chứng cho nguyên nhân sâu hơn.** Báo cáo không kết luận box ma do thiếu dữ liệu train hay do kiến trúc model.

**Phiếu lỗi ↔ nhóm P1 gợi ý.** Số hiệu phiếu giữ nguyên để truy vết. Mỗi lỗi của một box chỉ nằm ở một phiếu.

| Nhóm P1 | Phiếu | Box tính trong phiếu |
|---|---|---|
| E6 box ma trên vật đứng yên, nhiều lô | TK-3 (lo1), TK-6, TK-7 (lo5) | 2 + 1 + 1 = 4 E6 |
| L-SIZE Car co kích thước lo4 | TK-4 | lỗi lô; 3 box E3 đã mở |
| L-Z đáy box nâng lo6 | TK-1 | lỗi lô; 5 box đã mở ở V2 |
| E7 Cyclist lệch tâm lo1 p3, lo2 p23 | TK-8 (mới) | 2 E7 |
| E2 p28 (P1 bổ sung) | TK-9 (mới) | 1 E2. Box này cũng có E3 nhưng E3 tính ở TK-4: một box, hai mã lỗi, không đếm trùng mã |
| E1 lo5 (giữ) | TK-5 | 1 E1 |
| (ngoài gợi ý) Car ngắn, lỗi chung model | TK-2 | thống kê, không đếm box mở |

Các box nghi vấn ở lo3 và lo4 không có phiếu. Lỗi E3 p12 ở lo2 đã xác nhận nhưng chưa có phiếu riêng (P1 không yêu cầu).

## 4. So với Day 24

Day 24, nhóm kiểm lỗi người gán trên từng box. Day 25 kiểm lỗi lặp cả lô của pre-label. Ba điểm yếu của Day 24 lặp lại ở đây:

1. **Ngược đầu–đuôi không đo được bằng hình học.** Day 24: quy tắc E1 của nhóm bắt 0/7 box ngược đầu, vì hướng tính theo trục điểm có chu kỳ 180°. Day 25: nhánh PCA của L-YAW cũng có chu kỳ 180°. Phép so hướng tương đối không đổi khi cả lô cùng lật. Nhóm bù bằng mở box xem camera: lo5 (P4) tìm thấy 1 box ngược chiều mà script không báo. Ở lo3 (P3), 3/4 box không kết luận được hướng, nên kiểm bằng mắt cũng không chắc khi box khó nhìn, giống Day 24.
2. **Box ma có điểm lọt qua quy tắc đếm điểm.** Day 24: quy tắc E6 bỏ lọt 70/71 box ma (cây, bồn hoa, hàng rào có ≥ 5 điểm). Day 25: 4 box ma xác nhận ở 2 lô (lo1, lo5), 4 nghi vấn ở 2 lô khác. Không box nào biết frame có cờ E6 của script. Đây là cùng một giới hạn, nay thấy xuyên lô.
3. **Tâm lệch do LiDAR chỉ thấy mặt gần.** Day 24: 134 cờ lệch tâm, 0 khớp khi mở. Day 25: độ trải lệch tâm của Car là 1,49–2,49 m ở mọi lô, nên quy tắc L-XY chỉ dùng được cho Cyclist. Ở lo1, cờ L-XY Cyclist khi mở chỉ có 1/4 box E7. Cùng lý do, điểm tràn ở lo4 p31 không đo được chiều dài thật.

## 5. Chưa xem

- **lo4 sau sửa và vòng 3 lo4:** chưa có kết quả [CHỜ P4].
- **lo6 Pedestrian:** đã sửa `dz −0,44` (+0,873 → +0,433 m) nhưng vẫn lệch; n = 5, chưa mở box Pedestrian để biết phần còn lại là lỗi hay nhiễu. ≈ 10/56 Cyclist vốn sát đất có thể bị hạ chìm 0,44 m; chưa mở kiểm.
- **4 box nghi vấn** (lo3 p13, p6, p18; lo4 p14): chưa đủ bằng chứng, không mở thêm (giới hạn lượt). Chưa ghi loại vật bị đặt box ở lo3, lo4, lo5.
- **lo1 p27/900:** không có trong kết luận cuối [CHỜ `audit_log.csv`].
- **Cờ script theo class × khoảng cách** cho lo1–lo4 và lo6: máy P3 chỉ có data lo5 [CHỜ P4].
- **Lật 180° cả lô** ở các lô không mở box kiểm hướng; yaw lệch đều ở các lô có độ trải PCA > 20° (5/6 lô).
- **Truck, Bus:** dưới 5 box hoặc chỉ có ở một lô, không so chéo được.
- **E4 sai class, E5 thiếu box:** script không đo; chỉ thấy khi QC (T6).
