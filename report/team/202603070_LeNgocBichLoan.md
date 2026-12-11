# Báo cáo cá nhân · Day 25 · 202603070 · Lê Ngọc Bích Loan · P3 (AI Engineer)

Nhóm Newlife_T026. Phần được giao trong `TEAM.md`:
- `src/batch_checks.py`, `batch_report.json`, `script_note.md`;
- `model_defect_report.md` và các phiếu lỗi `TK-*`;
- T1 (đo mốc pre-label);
- T4: vòng 1 đọc báo cáo lo5, vòng 2 mở box lo3 và lo4, vòng 3 lo1 và lo2;
- T6: QC 15 box.

## 1. Tiến độ và bằng chứng

| Chặng | Trạng thái | Bằng chứng |
|---|---|---|
| T1 · đo mốc pre-label | Đã nộp báo cáo theo phương án P1 phê duyệt: PR #9, P1 merge (`4fe18fc`). **Phần đo công sửa chưa thực hiện được:** chưa nhận frame Day 24 và CSV v1, đã hỏi coach lúc 15:40, đến giờ khoá chưa có phản hồi. Phần "3 box tin / không tin" lấy từ box đã mở ở T4 | `ket-qua/prelabel_report.md` |
| T3 · script đo cả lô | Xong, P1 nghiệm thu. P1 viết bản đầu script (PR #1, `0eb5979`). Tôi review, thêm 40 test biên và viết `script_note.md` (`2488ac3`). Tôi không sửa logic hay ngưỡng. Trên main sau merge (`d1f62a8`): **108/108 test PASS**, checkpoint plan và script đạt | PR #1, `tests/test_batch_rules_edge.py`, `ket-qua/script_note.md` |
| T4 · mở box | Xong: tôi mở **8/8** box vòng 2 (lo3 4, lo4 4), xem qua màn hình chủ máy P2. Ngân sách cả nhóm **30/40** lượt | `ket-qua/audit_log.csv` (P2 ghi) |
| T5 · báo cáo lỗi model | Xong, P1 nghiệm thu. PR #5 merge; PR #8 (bổ sung theo review) merge. Lúc nghiệm thu có **9 phiếu** (TK-1..TK-9), sau đó bổ sung **TK-10** (box ma trên xe ego) | `ket-qua/model_defect_report.md`, `ket-qua/tickets/` |
| T6 · QC 15 box của P3 | Xem đủ **15/15** box. Bản cuối: **OK 5, E6 nang 9, E3 chinh 1**. Bản gửi lần 1 có p16 = E2 chinh (OK 5, E6 8, E2 1, E3 1), P1 xác nhận hợp lệ. Bản cập nhật (sau kiểm lại p16) đã gửi lại P1. T6 cả nhóm và quyết định lô do P1 tổng hợp | File giao P1: `qc_P3.csv` (15 dòng trong `ket-qua/qc.csv`) |
| T7 · công bố đáp án | Chưa có kết quả của Coach trong báo cáo này | – |
| T8 · phản biện, slide | Đã chuẩn bị câu trả lời có số cho phần script, lo2, lo4, lo6, p16. Slide `present.pdf` do nhóm làm (P2) | – |

## 2. Việc đã làm

**T3.**
- Review PR #1: 1 review, 3 comment theo dòng.
- Thêm 40 test biên: biên ngưỡng `>`/`<=`; class có 4/5/6 box; thiếu lô đối chiếu; lật 180°; NaN, kích thước ≤ 0; lô rỗng; chạy hai lần cho cùng kết quả; điểm mù PCA. Expected tính tay từ `audit_plan.md`.
- Kiểm chứng trong bản sao không có `data/`: 108/108 PASS.
- Tái lập lo5 trên máy tôi: khớp 21/21 chỉ số và 74/74 cờ box. 5 lô còn lại chỉ đối chiếu số.

**T4 · vòng 2 lo4** (4 lượt):
- 3/3 Car E3, dài 3,52–3,54 m (< 3,8 m); 2/3 Car có điểm tràn đủ 4 cạnh. p28 còn đáy lún 0,35 m (E2, TK-9).
- Cyclist đối chứng p14 không co kích thước, nghi box ma, chưa xác nhận.
- P1 chốt `L-SIZE`, sửa riêng Car. P1 nêu kết luận dựa trên tổng hợp mở box và thống kê liên lô, vì điểm tràn có hạn chế.

**T4 · vòng 2 lo3** (4 lượt):
- Kiểm đầu–đuôi 4 Car: 0/4 ngược đầu xác nhận, 1/4 đúng hướng (p15), 3/4 chưa xác định. Không đạt 3/4 nên không `L-YAW`.
- P1 chốt L-NONE. Tôi không ghi các nghi ngờ thành lỗi.

**T5** (`model_defect_report.md`):
- **Nội dung báo cáo:** cờ script theo class × lô, lô × khoảng cách; lỗi xác nhận và nghi vấn trên 30 box đã mở; bảng trước/sau sửa 6 lô; nguyên nhân gốc; so với Day 24.
- **Đối chiếu:** tôi kiểm `audit_log.csv` của P2, `fix_log.csv`, `batch_report_sau_sua.json` và bảng khoảng cách của P4 trước khi đưa số vào báo cáo.
- **Bổ sung theo review P1 (PR #8):**
  - ghi đúng người mở box sau sửa;
  - đồng bộ cột `fixed` của p28 với sổ P2: E3 và E2 đều `N`, p5 và p31 là `Y` (nghiệm thu cấp lô);
  - thêm TK-10: lo3 p14 xác nhận, p8 nghi vấn, 32 box ứng viên có tâm cách gốc < 3 m.

**T6.** P1 giao 15 box: lo3 6 box (xem cùng P2 trên task gốc), lo5 9 box (trên máy tôi), đều là bản pre-label gốc.

| Lô | OK | E6 nang | E3 chinh |
|---|---:|---:|---:|
| lo3 | 4 | 1 (p14, box ma trên xe ego) | 1 (p3, box cao hơn xe ≈ 21–24 %) |
| lo5 | 1 | 8 | – |

- Ở lo5, hai box trùng (s04f58 p15, p18) tạm xếp E6 theo thống nhất nhóm, vì README không có mã riêng cho box trùng.
- Box nghi vấn ngoài mẫu tôi chỉ ghi lại, không thêm vào QC.

## 3. Phát hiện kỹ thuật và hạn chế của script

1. **Script bỏ sót box ma.**
   - Cờ E6 chỉ bật khi box có dưới 5 điểm LiDAR. Box ma đặt lên cây, bụi, hàng rào có nhiều điểm nên lọt: **0/5** box ma xác nhận ở T4 bị cờ E6.
   - Ở QC T6, box ma lo5 s01f40 p20 có 101 điểm. 32 box gần xe ego không box nào bị cờ E6.
   - Script đo được "box rỗng", không đo được "box có điểm nhưng không phải vật giao thông".
2. **Cảnh báo nhầm ở lo2 `L-SIZE` Cyclist.**
   - Chỉ chiều cao thấp (0,87 so với 1,03 lần điển hình), chiều rộng lại lớn hơn ×1,13; n = 30.
   - Mở 3 Cyclist: 1 E3, 1 E7, 1 OK. P1 chốt L-NONE.
   - Ngưỡng theo một chiều dễ báo nhầm khi class có ít box.
3. **Nhánh PCA của `L-YAW` gần như không dùng được trên dữ liệu thật.**
   - IQR (yaw − trục PCA) ở 6 lô là 19–29°, ngưỡng 20°.
   - Một test lệch yaw đều +30° không bị cờ. Đây là nguy cơ âm tính giả.
4. **L-NONE không có nghĩa là lô sạch.** Ví dụ lo5: script ra L-NONE, nhưng mở box vẫn thấy E1 và E6 lẻ.

## 4. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa đo được | Không có frame Day 24 và CSV v1 do coach chỉ định | Khi có đầu vào: tạo pre-label, sửa 10 box, chạy 3 lệnh `cost` |
| Lô của tôi ở vòng 1 (lo5) | L-NONE: không thấy lỗi lặp cả lô trên các chỉ số đo được | L-Z Car +0,14 m (lô khác +0,08); Car l/w/h 0,93/0,97/0,97 (lô khác 0,91/0,96/0,96); Pedestrian +0,49 nhưng IQR 0,89, tức trải rộng chứ không lệch cả lô | Lật 180° không đo được (IQR PCA Car 24,3°), nên mở box ngẫu nhiên ở vòng 2 |
| Lô của tôi ở vòng 2 (lo3, lo4) | lo4 `L-SIZE` Car; lo3 không `L-YAW` | lo4: 3/3 Car dài 3,52–3,54 m, 2/3 tràn điểm 4 cạnh. lo3: chỉ 1/4 box kết luận được hướng | lo4: P4 sửa Car, vòng 3 đạt 2/2. lo3: 3 box nghi vấn chưa xem thêm |
| Lô của tôi ở vòng 3 (lo1, lo2) | Không mở box | lo1 Hold không sửa, lo2 L-NONE: không có bản sửa để xác minh | Không |
| Một cảnh báo của script mà tôi cho là nhầm | lo2 `L-SIZE` Cyclist | Chỉ chiều cao thấp, chiều rộng lớn hơn; mở 3 Cyclist chỉ 1 E3 | Đã ghi vào `script_note.md` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo3 s05f12 p3 Car (QC T6): E3 chinh | Số trên file nhãn bình thường (4,39 × 1,75 × 1,46 m, trong Bảng 4.3, script không cờ). Nhưng đỉnh box dư 35–38 cm, xe thật cao ≈ 1,20 m | So box với đám điểm của chính vật, không dừng ở "trong Bảng 4.3" |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- **Đổi kết luận lo5 s04f13 p16 ở QC T6.**
  - Lần đầu tôi ghi E2 chinh vì thấy một chiếc SUV trùng khung box trên camera.
  - Kiểm lại bằng BEV và khoảng cách LiDAR thì chiếc SUV là p20 (pp_id 913, cách 12,5 m, 1 005 điểm). p16 ở 42 m chỉ có 44 điểm của góc hàng rào tôn.
  - Hai box gần cùng phương vị nên hình chiếu chồng nhau. Tôi đổi sang E6 nang, trùng kết quả T4 của P4.
- **Còn phân vân:** hai box trùng p15, p18 nên ghi E6 hay cần một quy ước riêng.

## 5. Bài học cá nhân

- **Test độc lập:** test do người viết script tự viết chỉ kiểm những trường hợp tác giả đã nghĩ tới. Test biên viết độc lập mới lộ ra điểm mù như IQR của PCA. Khi một test của tôi giả định sai, tôi thiết kế lại dữ liệu chứ không sửa expected để ép PASS.
- **Đối chiếu nhiều góc nhìn:** không kết luận chỉ từ hình chiếu camera 2D. Camera mất độ sâu, nên hai vật ở khoảng cách khác nhau có thể trông chồng lên nhau. QC phải đối chiếu BEV, góc nhìn ngang và khoảng cách LiDAR. Khi hai người thấy khác nhau, kiểm định danh (pp_id, khoảng cách) trước khi bàn mã lỗi.
- **Chỉ số đạt chưa đủ:** kích thước trong Bảng 4.3, score cao hay script không cờ đều chưa đủ để nói box đúng. Hai trong ba box ma ở T4 mà tôi dẫn trong báo cáo T1 có kích thước hợp lệ.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Theo em, lỗi cả lô là lỗi lặp lại có hệ thống trên cùng một class và có sự khác biệt rõ so với các lô khác của cùng model. Lỗi một box chỉ là sai sót riêng lẻ, chưa đủ để kết luận cả lô bị lỗi.

   Ví dụ, lo4 có `L-SIZE` vì chiều dài Car chỉ bằng 0,801 lần kích thước điển hình, trong khi các lô khác là 0,914. Trước sửa, 0/135 Car lo4 đạt kích thước theo Bảng 4.3, trong khi ở các lô khác khoảng 57% Car đạt. Có thể kiểm tra trong `batch_report.json`, tại các trường `size_*_car` và `inside_4_3_car`.

   Ngược lại, lo2 chỉ có 1/3 Cyclist được mở xác nhận lỗi E3, chưa đủ ngưỡng 2/3 của nhóm để kết luận lỗi cả lô.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Em sẽ giữ phép sửa khi các chỉ số được cải thiện và việc kiểm tra những box chưa từng mở cho thấy phép sửa có hiệu quả. Nếu kết quả xấu đi hoặc phát sinh lỗi mới nghiêm trọng thì cần xem xét hoàn tác.

   Ở lo4, tỷ lệ Car đạt Bảng 4.3 tăng từ 0% lên 54,8% sau sửa. Nhóm kiểm tra hai box mới là p17 tại s05f09 và p9 tại s02f27 trên bản đã sửa, kết quả đạt 2/2.

   Tuy nhiên, p28 vẫn có chiều rộng 1,64 m và đáy bị lún. Vì vậy, em chỉ kết luận phép sửa có cải thiện, không khẳng định toàn bộ Car đã đạt.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Em sẽ kiểm tra hết 7 box và chọn Hold vì không đủ số mẫu QC theo quy định: mỗi lô cần tối thiểu 8 box QC. Nhóm giữ Hold đến lúc nộp. Nhóm ghi `qc_shortfall` và `root_cause` trong `diagnosis.json`, đồng thời ghi seed và lý do chọn Hold trong `decision.md`. Không tự chuyển sang Release khi chưa đủ bằng chứng.
