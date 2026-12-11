# Ghi chú script · Nhóm Newlife_T026

Script `src/batch_checks.py` (P1 viết, P3 review và thêm test). Số liệu từ `ket-qua/batch_report.json` (6 lô). Ngưỡng là hằng số đầu script, trùng `ket-qua/audit_plan.md` mục 2. P3 chạy lại độc lập lo5: khớp 21/21 chỉ số, 74/74 cờ box; năm lô còn lại mới đối chiếu số trong JSON.

1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào:

   Bốn quy tắc theo từng class có ≥ 5 box (trong 50 m). Một lô chỉ bị cảnh báo khi đủ ba điều kiện: median vượt ngưỡng, IQR nhỏ (lỗi lặp đều, không phải vài box lẻ), và lệch so với median cùng chỉ số ở các lô còn lại (cần ≥ 2 lô khác có class đó; lệch giống nhau ở mọi lô là lỗi của model, không phải lỗi lô). So sánh là "lớn hơn hẳn": đúng bằng ngưỡng thì không cảnh báo.

   | Mã | Chỉ số | Ngưỡng / IQR tối đa / lệch chéo | Lô bị cảnh báo: số đo (median các lô khác) |
   |---|---|---|---|
   | L-Z | median(đáy box `z − h/2` − mặt đất `ctx.ground_z`) | 0,25 m / 0,40 m / 0,25 m | lo6: Car +0,52 (+0,08), IQR 0,33, n = 117; Pedestrian +0,87 (+0,13), IQR 0,24, n = 5 |
   | L-SIZE | median dài, rộng, cao ÷ kích thước điển hình; tỉ lệ box trong Bảng 4.3 | ±10 % / 0,25 / 0,10; trong bảng < 60 % và thấp hơn lô khác 20 điểm % | lo4: Car 0,80 / 0,83 / 0,82 (0,91 / 0,96 / 0,96), trong bảng 0 % (57 %), n = 135; lo2: Cyclist cao 0,87 (1,03), IQR 0,12, n = 30 |
   | L-XY | median(tâm điểm LiDAR − tâm box) theo x, y; box nới 1 m, bỏ điểm sát đất | 0,30 m / 0,50 m / 0,30 m | lo1: Cyclist (−0,03; +0,36) so với (+0,09; +0,03), IQR 0,43, n = 69 |
   | L-YAW | (a) yaw − trục PCA của điểm, chu kỳ 180°; (b) Cyclist ngược > 135° với Car gần nhất 8 m; (c) Car ngược đa số Car 10 m | (a) 15° / 20° / 15°; (b), (c) tỉ lệ > 50 % và cao hơn lô khác 30 điểm % | không lô nào |

   - Số trong ngoặc là median của cùng chỉ số ở các lô còn lại (`median_cac_lo_khac`), không phải IQR. "30 điểm %" là hiệu hai tỉ lệ (85 % so với 50 % là +35 điểm), không phải 30 % tương đối.
   - Kích thước điển hình: Car 4,42 × 1,80 × 1,55 m (README); class khác lấy điểm giữa Bảng 4.3, nên Cyclist, Pedestrian luôn "vượt ±10 %" và chỉ IQR cùng lệch chéo quyết định.
   - Phép sửa gợi ý: `suggested_fix` đưa về mốc README, `suggested_fix_theo_lo_khac` đưa về mức các lô khác. RUBRIC lấy mốc là bản đã gỡ lỗi cả lô nhưng còn sai số tự nhiên của model, nên dùng `theo_lo_khac` (lo4 Car hệ số dài 1,141 thay vì 1,249; lo6 Car dz −0,44 thay vì −0,52). Tham số cuối chọn sau khi mở box.
   - Kiểm chứng: `python -m pytest -q` → 108 passed, cả trong bản sao repo không có `data/` (40 test mới chỉ dùng dữ liệu giả sinh trong code, seed cố định). 11 test của P1 (`tests/test_batch_rules.py`, 6 lô giả: dz +0,5, scale 1,2, dx 0,6, dyaw 30° bắt đúng mã; lô sạch, lô 2 box lỗi lẻ, cùng lệch ở cả 6 lô, IQR rộng đều không cảnh báo) và 40 test P3 thêm (`tests/test_batch_rules_edge.py`: biên ngưỡng, class 4/5 box, thiếu lô đối chiếu, 30 điểm %, lật 180° theo class, NaN, kích thước ≤ 0, lô rỗng, chạy lại cho cùng kết quả). 57 test còn lại thuộc công cụ có sẵn của repo.

2. Cảnh báo nhầm đã thấy (batch nào, vì sao):

3. Thứ script không bắt được và cách nhóm bù bằng cách mở box:

   - **Lật 180° cả lô.** PCA chỉ biết trục (mod 180°); (b), (c) so hướng giữa các box nên không đổi khi mọi box cùng lật. Lật một class thì (b) thấy, nếu lô có ≥ 5 Cyclist có Car trong 8 m. Bù theo `audit_plan.md` mục 3–4: mỗi lô script không cảnh báo mở 4 box ngẫu nhiên ở vòng 2 (seed `Newlife_T026`, ưu tiên Car, Cyclist ≥ 30 điểm), xem đầu–đuôi trên camera.
   - **Nhánh PCA của L-YAW gần như không chạy trên dữ liệu thật.** IQR (yaw − trục PCA) ở các lô là 19–29°, ngưỡng 20°, chỉ lo2 qua; một lệch yaw đều ở lô khác sẽ ra L-NONE (có test tái lập). Nhánh (b), (c) vẫn chạy. Bù bằng box ngẫu nhiên như trên và đọc median `yaw_pca_*` kể cả khi không có cờ.
   - **IQR L-Z từng quá chặt.** Ngưỡng 0,20 làm sót lo6 (IQR Car 0,33; các lô khác 0,12–0,43) nên nới lên 0,40 (tab Quyết định 11:40); đổi lại dễ báo nhầm hơn, và lo1 Car (IQR 0,43) vẫn mù L-Z. Cyclist có IQR 0,19–0,70 nên L-Z gần như chỉ bắt trên Car (lo6 Cyclist lệch +0,44 so với lô khác, như Car, nhưng không bị cờ vì IQR 0,70).
   - **L-XY mù với Car.** IQR Car 1,49–2,49 m vì LiDAR chỉ thấy mặt gần, tâm điểm lệch về phía cảm biến mỗi xe một hướng; chỉ Cyclist bắt được lệch vị trí. Box nới 1 m có thể lấy điểm vật bên cạnh, nên lo1 cần mở box trước khi sửa.
   - **L-Z phụ thuộc mặt đất cục bộ.** `ground_z` là phân vị 5 của vành 4 m quanh box; đường dốc, lề, vỉa hè làm lệch. Kiểm chéo bằng `lech_ref_car` (đáy box so với đáy tham chiếu README `REF_BASE`, không dùng LiDAR): lo6 +0,51, khớp dz +0,52.
   - **Class ít box hoặc chỉ có ở một lô** (Truck n = 8 chỉ ở lo2) không so chéo được nên không bao giờ bị cờ.
   - **Lỗi lẻ không thuộc quy tắc lô:** box ma E6, thiếu box E5, sai class E4. Ghi phiếu lỗi. L-NONE nghĩa là không thấy lỗi lặp cả lô, không phải lô sạch.

Tái lập: `$env:PYTHONUTF8 = "1"; python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` (máy giữ đủ 6 lô); `python -m pytest -q`.
