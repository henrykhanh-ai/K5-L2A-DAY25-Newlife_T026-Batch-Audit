# Báo cáo cá nhân · Day 25 · 202603055 · Nguyễn Duy Khánh · P1 (Project Lead)

Nhóm Newlife_T026. Phần được giao trong `TEAM.md`:
- điều phối, luật quyết định, QC lead;
- `decision.md`, `diagnosis.json`, `root_cause`;
- review PR, gắn tag `lock-d25` và `submit-d25`, `group_report.md`;
- T4: vòng 1 đọc báo cáo lo1, lo2; vòng 2 mở box và sửa lo6; vòng 3 xác minh lo5.

## 1. Tiến độ và bằng chứng

| Chặng | Trạng thái | Bằng chứng |
|---|---|---|
| T1 · đo mốc pre-label | Chưa đo được: không có frame Day 24 và CSV v1, coach chưa phản hồi. Tôi duyệt phương án nộp báo cáo ghi rõ "chưa đo", không điền số giả; P3 viết, tôi review và merge (PR #9) | `ket-qua/prelabel_report.md` |
| T3 · script đo cả lô | Viết bản đầu `src/batch_checks.py` (PR #1, commit `0eb5979`); P3 review, thêm test biên. Nghiệm thu trên main: 108/108 test PASS | `src/batch_checks.py`, `ket-qua/batch_report.json` |
| T4 · vòng 1 (lo1, lo2) | Đọc báo cáo script, chọn box cần mở cho vòng 2 | `ket-qua/audit_plan.md` |
| T4 · vòng 2 (lo6) | Mở **5** box (4 theo kế hoạch + 1 dự phòng, ghi ở mục 5 `audit_plan.md`, commit `893e663`): **5/5 E2**. Chốt `L-Z` cả 3 class, đề nghị sửa `dz -0.44` | `ket-qua/audit_log.csv` (5 dòng P1) |
| T4 · vòng 3 (lo5) | Không mở: lo5 không có bản sửa để xác minh | – |
| T5 · báo cáo lỗi model | Review hai PR của P3 (#5, #8), yêu cầu ghi đúng người mở box và không ghi "đã xác nhận" khi chỉ có số đo | `ket-qua/model_defect_report.md` |
| T6 · QC 60 box | Rút mẫu `random.seed("Newlife_T026")`, chia QC cho P2 (30), P3 (15), P4 (15); kiểm định danh và `lot_sha256` từng phần rồi gộp | `ket-qua/qc.csv` |
| T6–T7 · quyết định | Viết `decision.md`, `diagnosis.json`; gắn tag `lock-d25` ở commit `6b2b1a6` | `ket-qua/decision.md`, `ket-qua/diagnosis.json` |
| Review và merge | Review và merge các PR của nhóm (#1–#11); với PR có số liệu, chạy lại số trước khi merge | lịch sử PR trên GitHub |

## 2. Việc đã làm

**Vòng 1 · lo1, lo2.**
- lo1: script báo `L-XY` Cyclist, lệch tâm median 0,36 m (IQR 0,43, n = 69), các lô khác 0,09 m. Car lệch 0,53 m nhưng IQR 1,60 nên không cờ. Tôi đề nghị mở Cyclist ở vòng 2.
- lo2: script báo `L-SIZE` Car và Cyclist. Cyclist chỉ thấp (0,87 so với 1,03 lần điển hình) còn rộng lại lớn hơn ×1,13, n = 30: tôi ghi là nghi cảnh báo nhầm, cần mở box.

**Vòng 2 · lo6** (5 lượt):

| Box | Class | Đáy cách mặt đất |
|---|---|---|
| s02f34 p7 (pp 253) | Car | 0,44 m |
| s01f43 p12 (pp 857) | Car | 0,48 m |
| s03f57 p16 (pp 261) | Car | 0,51 m |
| s01f56 p6 (pp 918) | Cyclist | hở khoảng 1/3 box |
| s05f41 p4 (pp 864) | Cyclist | 0,41 m |

- Đổi box đối chứng Cyclist từ pp 739 sang pp 918 vì pp 739 có đáy sát đất (+0,01 m, thuộc 10/56 Cyclist không bị nâng), không đại diện cho lô. Thay đổi ghi ở mục 5 `audit_plan.md`.
- Số liệu cả lô: đáy − mặt đất (median) Car +0,52 m (n = 117), Cyclist +0,55 m (n = 56), các lô khác +0,08/+0,12 m. Chốt `L-Z` cả 3 class, sửa `dz -0.44` cho 192 box.
- Sau sửa: Car +0,08 m (hết cờ), Cyclist +0,11 m. Pedestrian còn +0,43 m với n = 5 nên script vẫn cờ. Vòng 3 do P2 mở 3 box trên bản sửa: 3/3 đạt.

**T6 · QC.** Mỗi phần QC tôi kiểm khớp box với mẫu rút, khớp `lot_sha256`, rồi đo số điểm LiDAR trong từng box E6 để đối chiếu với ghi chú. Phần P2: 7 box E6 đều khớp số đo (0–19 điểm, hoặc 225 điểm trên bụi cây). Phần P4 ở lo4: 8 box E6 nhưng chỉ 1 box gần trống (2 điểm), 3 box có 115–252 điểm, chấm bằng ảnh chiếu có AI hỗ trợ và chưa xem lại trong CVAT. Tôi không coi đó là bằng chứng đủ để kết luận.

**Quyết định cuối (theo bảng README):**

| Lô | Quyết định | Lý do chính |
|---|---|---|
| lo1 | Hold, model | L-XY chỉ 1/3 Cyclist mở xác nhận, 2 box còn lại là box ma |
| lo2 | Release | mở 4 box: 0/4 lỗi kích thước cả lô |
| lo3 | Release | 0/4 E1, script không cờ |
| lo4 | Hold, model | L-SIZE đã sửa và đạt vòng 3, nhưng QC P4 mâu thuẫn với số đo, chưa ai xem lại |
| lo5 | Hold, model | E6 8/9 (5 chắc chắn) cao hơn các lô đã xem lại (8–33 %), nhưng mẫu 9 box, box ma có ở cả 6 lô |
| lo6 | Release, quy trình | L-Z đã sửa, Car và Cyclist về ngang các lô khác |

`qc_sample.py` gợi ý Rework cho lo1, lo4, lo5, lo6 vì một mã lặp > 30 %. Tôi không theo gợi ý này vì đó là gợi ý, còn quyết định theo bảng README; lý do từng lô ghi trong `decision.md`.

## 3. Phát hiện kỹ thuật và hạn chế

1. **Sửa dời đáy cả lô làm lún các box vốn đúng.** Sau khi khoá bài, tôi đo lại `lo6_fixed.json`: số box có đáy lún dưới mặt đất quá 0,3 m tăng từ **1/178** (trước sửa) lên **22/178** (Car 14/117, Cyclist 7/56, Pedestrian 1/5). Đây là những box vốn không bị nâng (ví dụ pp 739) bị hạ thêm 0,44 m. Median của lô vẫn đạt nên script không thấy. Đúng ra phải chỉ hạ các box có đáy cao hơn mặt đất. Tôi ghi lại ở đây, không sửa phán quyết sau khoá.
2. **Gợi ý của script QC dễ đẩy sang Rework.** Ngưỡng "một mã lặp > 30 %" trên mẫu 8–12 box chỉ cần 3–4 box là vượt. Box ma là lỗi model có ở cả 6 lô nên gần như lô nào cũng chạm ngưỡng.
3. **QC phải đối chiếu số đo với ghi chú.** Khi ghi chú nói "LiDAR gần như trống" mà box có 115–252 điểm, phải xem lại trước khi tính vào quyết định lô.

## 4. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa đo được | Không có frame Day 24 và CSV v1 do coach chỉ định | Khi có đầu vào: chạy 3 lệnh `cost` |
| Lô của tôi ở vòng 1 (lo1, lo2) | lo1 nghi `L-XY` Cyclist; lo2 nghi cảnh báo `L-SIZE` nhầm | lo1 Cyclist lệch tâm 0,36 m so với 0,09 m (IQR 0,43); lo2 Cyclist thấp nhưng rộng hơn | Mở box ở vòng 2 (P2): lo1 chỉ 1/3 xác nhận → Hold; lo2 0/4 → L-NONE |
| Lô của tôi ở vòng 2 (lo6) | `L-Z` cả 3 class | Car +0,52 m, Cyclist +0,55 m so với +0,08/+0,12; mở 5/5 E2 | Sửa `dz -0.44`; vòng 3 đạt 3/3. Sau khoá thấy 22 box bị lún (mục 3) |
| Lô của tôi ở vòng 3 (lo5) | Không mở | lo5 không có bản sửa | QC T6: E6 8/9 → Hold |
| Một cảnh báo của script mà tôi cho là nhầm | lo2 `L-SIZE` | Chỉ một chiều lệch, chiều kia ngược lại; n = 30 | Mở 4 box: không có lỗi kích thước cả lô |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không gặp trong 5 box tôi mở: cả 5 sai ngay từ đầu | – | Ngược lại, pp 739 tôi bỏ khỏi mẫu vì đáy đúng, lại chính là loại box bị lệnh sửa làm lún |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- **Đổi lo4 và lo5 từ Release sang Hold** sau QC T6. Với lo5, nghiêng về Rework như P3 đề xuất là có lý vì tỉ lệ E6 cao nhất, nhưng mẫu 9 box và 3 box còn tạm nên tôi chọn Hold.
- **Còn phân vân lo6 Release**: tôi kiểm vòng 3 trên box vốn bị nâng, chưa kiểm box vốn đúng. Nếu kiểm cả nhóm đó thì đã thấy lỗi lún trước khi khoá.

## 5. Bài học cá nhân

- **Sửa theo nhóm, không theo median.** Lỗi cả lô không có nghĩa mọi box đều lỗi: 10/56 Cyclist lo6 không bị nâng. Phép sửa phải nhắm đúng các box lệch, và vòng xác minh phải gồm cả box vốn đúng.
- **Số đo trước, kết luận sau.** Mỗi lần tôi viết số mà chưa đối chiếu file thật đều phải sửa lại (ví dụ số điểm của 8 box E6 lo4 khi chưa có file P4).
- **Gợi ý tự động không thay luật.** Script QC và AI chiếu ảnh giúp ưu tiên chỗ cần xem; kết luận cần người mở box.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi cả lô là cùng một độ lệch lặp lại trên phần lớn box của một class và tách rõ khỏi các lô khác của cùng model. Lỗi một box chỉ xảy ra ở box đó, median của lô vẫn bình thường.

   Ví dụ lo6 `L-Z`: đáy − mặt đất (median) Car +0,52 m (n = 117), Cyclist +0,55 m (n = 56), các lô khác +0,08/+0,12 m; mở 5 box thì 5/5 hở đáy 0,41–0,51 m. Kiểm lại bằng `ket-qua/batch_report.json` (lo6) và 5 dòng P1 trong `audit_log.csv`. Ngược lại lo4 p28 lún đáy 0,35 m nhưng median đáy lo4 bình thường, nên đó là lỗi một box.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Giữ khi chỉ số cả lô về ngang các lô khác, box chưa từng mở cũng đạt, và phép sửa không tạo lỗi mới. Hoàn tác hoặc sửa lại khi xuất hiện lỗi mới ở những box vốn đúng.

   lo6 sau `dz -0.44`: Car +0,52 → +0,08 m, Cyclist +0,55 → +0,11 m; vòng 3 mở 3 box mới trên bản sửa, 3/3 đạt. Nhưng box lún > 0,3 m tăng từ 1 lên 22/178. Cách xác minh tôi sẽ làm lần sau: rút box từ nhóm vốn đúng (như pp 739) và kiểm đáy sau sửa. Thấy lún thì sửa lại chỉ cho box có đáy hở.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Xem hết 7 box, lệnh rút mẫu bù từ lô khác cho đủ 60. Lô đó chọn **Hold** và giữ Hold đến lúc nộp, kể cả khi 7 box đều đạt. Ghi `qc_shortfall` trong `diagnosis.json` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") kèm `root_cause`, và ghi số box thực tế cùng lý do trong `decision.md`.
