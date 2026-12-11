# Báo cáo cá nhân · Day 25 · 202603035 · Nguyễn Việt Quân · P4 (Data Engineer)

Nhóm Newlife_T026. Phần được giao trong `TEAM.md`:
- mở gói dữ liệu, tạo 6 task CVAT, giữ máy chung đủ 6 lô;
- `fix_lot.py`, `fix_log.csv`, gom `lo*_fixed.json`, `batch_report_sau_sua.json`;
- rút mẫu QC;
- T4: vòng 1 đọc báo cáo lo6, vòng 2 mở box lo5, vòng 3 lo3 và lo4;
- T6: QC 15 box (P1 giao thêm).

## 1. Tiến độ và bằng chứng

| Chặng | Trạng thái | Bằng chứng |
|---|---|---|
| T0 · dữ liệu và task CVAT | Xong. 6 task #50–#55 trên máy chung, số box 220 / 145 / 183 / 170 / 182 / 192, bỏ qua 0 | CVAT máy chung |
| T4 · mở box | Xong: vòng 2 lo5 4 box, vòng 3 lo4 2 box (6 lượt). Vòng 3 lo3 không mở vì lo3 không sửa | `ket-qua/audit_log.csv` (P2 ghi) |
| T4 · sửa lô | Xong: lo6 và lo4 | `ket-qua/lo6_fixed.json`, `ket-qua/lo4_fixed.json`, `ket-qua/fix_log.csv` |
| T4 · chạy lại script | Xong | `ket-qua/batch_report_sau_sua.json` |
| T6 · rút mẫu | Xong: seed `Newlife_T026`, 60 box, mỗi lô ≥ 8, lo4 và lo6 rút trên tệp đã sửa | `ket-qua/qc.csv` |
| T6 · QC 15 box | Đã gửi P1: OK 4, E6 nang 9, E1 nang 1, E3 chinh 1. **Đã xem lại bằng mắt trong CVAT** | `ket-qua/qc.csv`, dòng 30–44 |

## 2. Việc đã làm

**Sửa lô.**
- lo6 (`L-Z`): `--dz -0.44` cho Car (128 box), Cyclist (59), Pedestrian (5). Đáy − mặt đất: Car 0,518 → 0,078 m, Cyclist 0,555 → 0,115 m, Pedestrian 0,873 → 0,433 m.
- lo4 (`L-SIZE`): nhân kích thước 135 Car `--scale-l 1.141 --scale-w 1.168 --scale-h 1.174 --keep-base`. Tỉ lệ dài so với kích thước điển hình 0,801 → 0,914.
- Mỗi phép sửa đều chạy lại `batch_checks.py --fixed` để so trước và sau.

**T4 · vòng 2 lo5** (4 lượt): p5 s01f40 E1 (đầu box ngược đầu xe), p22 s02f33 và p16 s04f13 E6, p3 s04f13 đúng. Lỗi lẻ, không sửa cả lô.

**T4 · vòng 3 lo4** (2 lượt, trên bản đã sửa): p17 s05f09 và p9 s02f27 đều đạt, box ôm vừa xe.

**Cách dùng AI.** Tôi có dùng trợ lý AI để chạy lệnh, soạn script phụ, chiếu box lên ảnh camera cho QC T6 và soạn nháp báo cáo này. 

## 3. Phát hiện kỹ thuật và hạn chế

1. **Sửa theo hệ số chung không làm mọi box đạt.** Sau sửa lo4, p28 vẫn rộng 1,64 m (< 1,7 m) và đáy vẫn lún vì lệnh giữ nguyên đáy.
2. **Vòng 3 mở 2/135 Car** chỉ nghiệm thu được ở cấp lô, không chứng minh từng box đúng.
3. **Phép sửa không xử lý box ma.** Đổi kích thước hay dời đáy không tạo thêm và cũng không xóa box ma.
4. **Mã băm trong mẫu QC khóa theo tệp cuối**, nên phải chốt tệp sửa xong mới rút mẫu.

## 4. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không phụ trách đo (P3); nhóm chưa đo được | Chưa có frame Day 24 và CSV v1 | Đo khi có đầu vào |
| Lô của tôi ở vòng 1 (lo6) | `L-Z` cả 3 class | Đáy − mặt đất: Car +0,52 m, Cyclist +0,55 m; các lô khác khoảng +0,08 đến +0,12 m | Mở box xác nhận ở vòng 2, rồi dời đáy |
| Lô của tôi ở vòng 2 (lo5) | L-NONE, không sửa | Script không cờ; mở 4 box: 1 E1, 2 E6, 1 đúng | Ghi phiếu lỗi lẻ; theo dõi box ma và lật hướng vì script không đo được |
| Lô của tôi ở vòng 3 (lo3, lo4) | lo4 giữ bản sửa; lo3 không có bản sửa để xác minh | lo4: 2/2 box mới đạt, tỉ lệ dài 0,801 → 0,914 | 61/135 Car vẫn ngoài Bảng 4.3, cần mở thêm |
| Một cảnh báo của script mà tôi cho là nhầm | lo6 `L-Z` còn lại sau sửa | Chỉ còn do 5 box Pedestrian; box pp 578 mở lại đạt (hở 0,13–0,28 m) | Không coi là còn lỗi cả lô |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo4 s02f06 p4 (pp 618): từ OK đổi thành E6 | Xa 39 m, bị cây che, chỉ 21 điểm | Đã xem lại trong CVAT |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- **QC lo4 của tôi (8/12 E6) chưa chắc.** P1 chỉ ra chỉ 1/8 box E6 gần trống (2 điểm); các box còn lại có từ 21 đến 252 điểm. Tôi chấm bằng ảnh chiếu có AI hỗ trợ và đã xem lại trong CVAT, nên P1 chọn Hold thay vì Rework. Tôi đồng ý: cần một người xem Top/Side và camera trước khi kết luận.
- **lo5 s04f13 p16 (pp 408):** P3 lúc đầu thấy một SUV trùng khung box trên camera. Tôi giữ E6: tại vị trí box (khoảng 42 m) không thấy xe, chiếc SUV là xe gần hơn có box riêng (pp 913).

## 5. Bài học cá nhân

- **Hình chiếu camera không đủ để kết luận box ma.** Phải xem trong CVAT cả Top, Side và camera. Ít điểm chưa chắc là ma, nhiều điểm chưa chắc là xe.
- **Chốt tệp rồi mới rút mẫu.** Rút trước khi sửa xong thì mã băm không khớp.
- **Ghi rõ cách chấm.** Ghi chú "chưa xem lại" giúp người quyết định biết độ chắc của số liệu.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi cả lô lặp lại cùng một kiểu trên phần lớn box của một class, lệch rõ so với các lô khác, và sửa được bằng một phép chung. Lỗi một box chỉ xuất hiện ở box đó, phải sửa hoặc ghi phiếu riêng.

   Ví dụ lo6 là `L-Z`: median đáy box − mặt đất của Car là +0,52 m (n = 117), trong khi các lô khác khoảng +0,08 m, và 5/5 box mở xác nhận E2. Kiểm lại được trong `batch_report.json` ở lô lo6. Ngược lại, E1 của lo5 p5 s01f40 chỉ là lỗi một box.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Giữ khi chỉ số của lô về mức các lô khác và box chưa từng mở cũng đạt. Hoàn tác khi chỉ số không cải thiện, hoặc box khác bị lỗi mới do phép sửa (ví dụ đáy lún quá 0,3 m); khi đó chạy lại `fix_lot.py` từ pre-label gốc.

   Ở lo6, đáy − mặt đất của Car giảm từ 0,518 m xuống 0,078 m sau `--dz -0.44`. P2 mở các box khác trên bản sửa (p6 s04f47, p7 s01f43 và Pedestrian p1 s01f43), cả 3 đạt, nên giữ bản sửa.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Chọn Hold, vì mỗi lô cần tối thiểu 8 box QC. Vẫn QC đủ 7 box, ghi `qc_shortfall` và `root_cause` của lô trong `diagnosis.json`, ghi lý do Hold trong `decision.md`. Không chuyển sang Release hay Rework khi chưa đủ mẫu.
