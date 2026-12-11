# Báo cáo cá nhân · Day 25 · 202603094 · Nguyễn Thị Thúy An · P2 (PO/PM)

Nhóm Newlife_T026. Phần được giao trong `TEAM.md`:
- `audit_plan.md`, `audit_log.csv` và đếm 40 lượt, `TEAM.md`;
- nhắc giờ, đổi vòng, tên tệp, slide `present.pdf`;
- T4: vòng 1 đọc báo cáo lo3 và lo4, vòng 2 mở box lo1 và lo2, vòng 3 lo6;
- T6: QC 30 box (xem box cùng P1).

## 1. Tiến độ và bằng chứng

| Chặng | Trạng thái | Bằng chứng |
|---|---|---|
| T2 · kế hoạch | Xong trước hạn 15:00. Năm giả thuyết H1–H5, mỗi giả thuyết có cách bác bỏ; chia 40 lượt: mỗi lô 4 (vòng 2) + 2 (vòng 3), quỹ dự phòng 4. Hai thay đổi sau khóa ghi ở mục 5 (16:10 của P1, 19:45 của tôi) | `ket-qua/audit_plan.md` |
| T4 · sổ mở box | Xong. Tôi giữ sổ duy nhất, mọi người báo kết quả cho tôi ghi. Tổng **30/40** lượt (vòng 2: 25, vòng 3: 5), quỹ dự phòng dùng 2/4, 7 box `fixed = Y`. PR #6, #7 (P1 merge) | `ket-qua/audit_log.csv` |
| T4 · mở box của tôi | Vòng 2: 8 lượt (lo1 4, lo2 4). Vòng 3: 3 lượt lo6 (1 lượt từ quỹ dự phòng) | `audit_log.csv`, cột `reviewer = P2` |
| T6 · QC 30 box | Xem đủ **30/30** box (lo1 12, lo2 10, lo6 8 trên bản đã sửa). Bản gửi P1: **OK 14, E6 nang 7, E3 8, E7 chinh 1**. P1 chuẩn hoá 2 dòng E3 tôi ghi `nhe` thành `chinh` theo quy ước nhóm | 30 dòng `reviewer = P2` trong `ket-qua/qc.csv` |
| T7 · công bố đáp án | Chưa có kết quả của Coach trong báo cáo này | – |
| T8 · phản biện, slide | Đang làm slide `present.pdf` (5 slide): slide 1–3, 5 đã có số liệu; slide 4 chờ đáp án T7 và phản biện. Nộp ở `submit-d25` | `ket-qua/present.pdf` (nộp sau T8) |

## 2. Việc đã làm

**T2 · kế hoạch.**
- Quy tắc chung cho lỗi cả lô: vượt ngưỡng, IQR nhỏ, và lệch so với median 5 lô còn lại. Kết luận lỗi lô khi ≥ 2/3 box mở cùng lỗi, cùng hướng.
- Ghi rõ giới hạn: lật 180° cả lô script không đo được, nên mỗi lô không có cảnh báo vẫn mở 4 box ngẫu nhiên (seed `Newlife_T026`).

**T4 · sổ và ngân sách.**
- Mỗi lần mở một dòng `opened = Y`. Lỗi thứ hai trên cùng box ghi dòng riêng với `opened = N` để không đếm trùng (lo4 p28: E3 và E2).
- Tách `fixed = Y` cấp lô và cấp box: p5, p31 lo4 là `Y` vì lô nghiệm thu ở vòng 3 (p17, p9 đạt); p28 là `N` vì không mở lại và sau sửa vẫn rộng 1,64 m (PR #7).

**T4 · vòng 2 lo1** (4 lượt):
- p3 s04f15 (pp_id 732): Cyclist lệch tâm, E7 chinh.
- p39 s05f39 (pp_id 612), p21 s03f21 (pp_id 785): Cyclist gán lên cây, E6 nang. p27 s01f29 (pp_id 900): Car gán lên bụi cây, E6 nang.
- Chỉ 1/4 lệch tâm, nên cờ L-XY Cyclist không được xác nhận. P1 chốt Hold, không sửa, nguyên nhân `model`.

**T4 · vòng 2 lo2** (4 lượt):
- p12: E3 chinh (chiều cao thấp, đề xuất ≈ 1,5 m). p23: E7 chinh (tâm lệch ≈ 0,45 m). p10, p11: chỉ đề xuất chỉnh nhỏ, không ghi mã.
- Chỉ 1/3 Cyclist sai chiều cao, nên L-SIZE Cyclist là cảnh báo nhầm. P1 chốt L-NONE.

**T4 · vòng 3 lo6** (3 lượt, trên bản sửa `dz −0,44`):
- Car p6 s04f47 (pp_id 48), Cyclist p7 s01f43 (pp_id 620): đáy sát mặt đất, đạt.
- Pedestrian p1 s01f43 (pp_id 578, quỹ dự phòng): đáy −1,18 m, mặt đất −1,31 đến −1,46 m, khe hở 0,13–0,28 m < 0,3 m, đạt. Mới mở 1/5 Pedestrian nên không kết luận cả 5 đạt.

**T6 · QC 30 box.** Đo số điểm LiDAR trong box của cả 30 box để chọn box đáng nghi, rồi xem camera trên CVAT.

| Lô | OK | E6 nang | E3 | E7 chinh |
|---|---:|---:|---:|---:|
| lo1 | 6 | 4 (p10, p37, p7, p14) | 2 (p23, p34) | – |
| lo2 | 5 | 1 (p21) | 3 (p5, p24, p12 Cyclist) | 1 (p23) |
| lo6 | 3 | 2 (p17, p15) | 3 (p30, p21, s05f41 p12) | – |

- E3 ghi theo đúng chuẩn đã áp cho lo4 p28: Car dưới Bảng 4.3 là E3.
- lo6 s05f41 p12 bị xe bus che, camera không xác nhận được. LiDAR vẫn có 42 điểm trải từ đáy lên 1,38 m nên tôi không ghi E6, chỉ ghi E3.

## 3. Phát hiện kỹ thuật và hạn chế

1. **Độ tin của model và số điểm không nói box có đặt lên vật thật.** lo1 s01f29 p10 có độ tin 0,94 và 166 điểm trong box, nhưng là box ma trên bụi cây. Cờ E6 của script chỉ bắt box dưới 5 điểm, nên không thấy những box này.
2. **Sửa cả lô chỉ sửa lỗi lặp.** lo6 sau `dz −0,44` có đáy đúng, nhưng QC vẫn thấy 2/8 box ma (s03f57 p15 chỉ 1 điểm ở 17 m; s04f47 p17 gán lên hàng rào). Phép dời đáy không tạo, cũng không xóa box ma.
3. **Nghiệm thu cấp lô khác xác minh từng box.** Tôi từng ghi p28 lo4 là "đã xác minh đạt ở vòng 3" dù vòng 3 không mở p28. P3 phát hiện khi đối chiếu, tôi sửa lại trong PR #7.
4. **Box ở xa ít điểm là bình thường, box ở gần ít điểm mới đáng nghi.** Tôi so số điểm với một box cùng class ở cùng khoảng cách (median số điểm × khoảng cách² của cả lô) thay vì một ngưỡng cố định.

## 4. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Tôi không đo T1 (P3 phụ trách). T1 không mở box của 6 lô nên không tốn lượt | Kế hoạch ghi "T1 đã mở: 0" ở mọi lô | Không |
| Lô của tôi ở vòng 1 (lo3, lo4) | lo4 nghi `L-SIZE` Car; lo3 không có lỗi lô | lo4: Car dài/rộng/cao 0,80 / 0,83 / 0,82 lần điển hình (lô khác 0,91 / 0,96 / 0,96), 0 % trong Bảng 4.3 (lô khác 57 %), n = 135. lo3: script L-NONE | lo4 mở 3 Car gần median; lo3 mở 4 box ngẫu nhiên kiểm lật 180° |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1 không phải `L-XY`, Hold; lo2 `L-SIZE` là cảnh báo nhầm, L-NONE | lo1: 1/4 lệch tâm, 3/4 box ma trên cây, bụi. lo2: 1/3 Cyclist thấp, chiều rộng lại lớn hơn lô khác ×1,13 | Box ma ghi phiếu lỗi model; không sửa lo1, lo2 |
| Lô của tôi ở vòng 3 (lo6) | Giữ phép sửa `dz −0,44` | 3/3 box mở trên bản sửa có đáy sát mặt đất (Pedestrian hở 0,13–0,28 m) | Pedestrian mới mở 1/5 |
| Một cảnh báo của script mà tôi cho là nhầm | lo1 `L-XY` Cyclist | Lệch tâm (−0,03; +0,36) m, nhưng box mở phần lớn là box ma đặt lên cây: điểm lá cây trong vùng nới 1 m kéo lệch tâm | Cần quy tắc riêng cho box ma có điểm |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 s01f29 p10 (QC T6): E6 nang | Độ tin 0,94, 166 điểm, kích thước trong Bảng 4.3, nhìn số tưởng là xe thật. Trên CVAT có khối điểm dày nằm ngoài box, camera cho thấy bụi cây | Xem camera trước khi tin số |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- **Đã đổi:** lo4 p28 E3 từ `fixed = Y` về `N`. Tôi đã suy kết quả của box từ việc cả lô đạt ở vòng 3, trong khi p28 không được mở lại và vẫn rộng 1,64 m, dưới 1,7 m của Bảng 4.3.
- **Còn phân vân:** mức E3 cho xe nhỏ hơn Bảng 4.3 chỉ khoảng 1 % (lo1 p34 rộng 1,68 m). Tôi ghi `nhe`, P1 chuẩn hoá thành `chinh`. Một ngưỡng dung sai cho E3 sẽ giúp QC giữa các người xem đồng đều hơn.

## 5. Bài học cá nhân

- **Sổ chỉ đúng khi mỗi dòng có bằng chứng của chính box đó.** Khi giữ sổ chung, tôi không được suy kết quả của một box từ kết quả của box khác hoặc của cả lô.
- **Lệnh của trưởng nhóm cũng cần đối chiếu số liệu.** Khi số liệu mâu thuẫn với lệnh (p28 vẫn 1,64 m), tôi nêu số, sửa sổ và báo lại để P1 xác nhận, thay vì ghi theo lệnh.
- **Không tin "model tự tin" hay "script hết cờ".** Kiểm vật thật trên camera trước, rồi mới kiểm kích thước, hướng, đáy.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi cả lô là cùng một lỗi, cùng class, cùng hướng, lặp trên hầu hết box của lô và khác rõ các lô khác của cùng model. Lỗi một box chỉ là sai sót lẻ, không sửa được bằng một phép biến đổi chung.

   Ví dụ lo6 có `L-Z`: median (đáy box − mặt đất) của Car là **+0,52 m**, IQR 0,33, n = 117, trong khi median các lô khác là **+0,08 m**; mở 5 box ở vòng 2 thì 5/5 hở đáy cùng chiều. Có thể kiểm tra trong `batch_report.json` (lô lo6, chỉ số `dz_car`) và `audit_log.csv`.

   Ngược lại, lo1 bị cờ `L-XY` nhưng mở 4 box chỉ 1 box lệch tâm, 3 box là box ma ở các chỗ khác nhau. Đó là lỗi lẻ, nên lo1 không sửa cả lô.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Giữ khi chỉ số cả lô về ngang các lô khác **và** box chưa từng mở cũng đạt trên bản sửa. Hoàn tác nếu box xác minh xấu đi, ví dụ lún xuống dưới mặt đường, hoặc chỉ số lệch sang phía ngược lại.

   Ở lo6, sau `dz −0,44`, median khe hở đáy của Car giảm từ **+0,52 m xuống +0,08 m**, Cyclist còn +0,11 m (`batch_report_sau_sua.json`). Tôi xác minh trên 3 box **khác** các box đã mở ở vòng 2: Car p6 s04f47, Cyclist p7 s01f43, Pedestrian pp_id 578. Cả 3 có đáy sát mặt đất, Pedestrian hở 0,13–0,28 m, nên giữ phép sửa.

   Script hết cờ chỉ chứng minh phép tính đã chạy. Box nào không mở lại thì không ghi là đã xác minh (bài học lo4 p28).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Chọn **Hold**, vì mỗi lô cần tối thiểu 8 box QC. Lệnh rút mẫu lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60. Nhóm vẫn xem hết 7 box, giữ Hold đến lúc nộp và không tự chuyển sang Release. Nhóm ghi `qc_shortfall` (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) và `root_cause` vào `ket-qua/diagnosis.json`, đồng thời ghi seed và lý do chọn Hold trong `ket-qua/decision.md`.
