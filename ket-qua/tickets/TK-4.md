# TK-4 · Box Car lo4 nhỏ đều trên cả ba chiều

- **Mã:** TK-4
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** mở
- **Quyết định P1:** L-SIZE, sửa riêng class Car; không sửa Cyclist.
- **Kiểu:** L-SIZE
- **Hiện tượng:** median Car dài/rộng/cao = 0,80/0,83/0,82 lần kích thước điển hình, 5 lô khác 0,91/0,96/0,96; 0/135 box Car nằm trong Bảng 4.3 (lô khác 57 %).
- **Bằng chứng:** `batch_report.json` lo4 `size_*_car`, `inside_4_3_car` (n = 135); cờ E3 Car 48/135 (36 %), lô khác ≤ 2 %. Vòng 2 (P3, xem qua màn hình chủ máy P2): s02f27 p5 (pp_id 8) Car dài 3,54 m, E3 chinh; không thấy điểm tràn ở cạnh sau, trái, phải, nóc; cạnh trước không rõ; đáy sát đất. s03f52 p28 (pp_id 989) và s02f06 p31 (pp_id 394): E3 chinh, điểm xe tràn ra ngoài cả 4 cạnh box; p28 còn đáy lún 0,35 m dưới mặt đường (E2). Tổng: 3/3 Car E3, 2/3 tràn đủ 4 cạnh. Cyclist đối chứng s04f07 p14 (pp_id 37): không thấy co kích thước; nghi box ma, chưa xác nhận (không tính lỗi); đáy lún 0,28 m (dưới ngưỡng). Hạn chế bằng chứng tràn điểm: p28 bị bụi cây che, sát tường, có thể lẫn điểm ngoại cảnh; p31 cạnh sau chỉ 1 điểm tràn, LiDAR chủ yếu thấy mặt trước nên không đo được chiều dài thật. P1 kết luận L-SIZE dựa trên tổng hợp bằng chứng mở box và thống kê liên lô (Car lo4 nhỏ đồng loạt, các lô khác lớn hơn ×1,141 dài, ×1,168 rộng, ×1,174 cao, tức khoảng 14–17 %), không chỉ dựa vào điểm tràn.
- **Ví dụ:** lo4 s02f27 p5 (pp_id 8), Car 3,54 × 1,54 × 1,38 m; lo4 s03f52 (pp_id 989), 3,54 × 1,41 × 1,30 m; lo4 s02f06 (pp_id 394), 3,52 × 1,57 × 1,31 m.
- **Tác động:** 135 box Car trong 50 m; cả ba box mở đều dài < 3,8 m, ngoài Bảng 4.3, hai box nhỏ hơn hẳn đám điểm của xe. Giữ đáy khi sửa (`--keep-base`) không sửa lỗi đáy lún của p28 (E2, phiếu riêng TK-9).
- **Đề nghị:** kiểm hệ số kích thước ở bước xuất lô này.
- **Đã làm:**
  - *Quyết định sửa (P1):* `--class Car --scale-l 1.141 --scale-w 1.168 --scale-h 1.174 --keep-base`, P4 thực hiện.
  - *Đã sửa (P4):* `lo4_fixed.json`, 170 box (không đổi), chỉ 135 Car được nhân hệ số; Cyclist, Pedestrian giữ nguyên; `fix_log.csv` dòng lo4 Car, n = 135, tỉ lệ dài 0,801 → 0,914.
  - *Kiểm sau sửa (`batch_report_sau_sua.json`, P3 đối chiếu):* lô **L-NONE**. Car dài/rộng/cao 0,801/0,826/0,822 → 0,914/0,964/0,965 lần điển hình (lô khác 0,914/0,965/0,965); Car trong Bảng 4.3 0/135 → 74/135 (54,8 %, lô khác 57,5 %); median đáy Car −1,699 m trước và sau (giữ đáy); cờ E3 cả lô 28,8 % → 1,2 %. 3 box đã mở: p5 4,04 × 1,80 × 1,62 m và p31 4,01 × 1,83 × 1,53 m nằm trong Bảng 4.3; p28 4,04 × 1,64 × 1,53 m vẫn hẹp hơn 1,7 m và đáy vẫn lún (TK-9).
  - *Nghiệm thu:* vòng 3 (P4, `audit_log.csv` P2 commit `03d415f`): s05f09 p17 (pp_id 915) và s02f27 p9 (pp_id 324), Car, xem trên `lo4_fixed.json` → **đạt 2/2**; `rechecked` = "p17 s05f09, p9 s02f27" trong `fix_log.csv` (commit `bef1666`). Sau sửa hai box này 4,02 × 1,78 × 1,50 m và 4,04 × 1,74 × 1,48 m, nằm trong Bảng 4.3. Sổ audit (P2, commit `54c350b`, PR #7) ghi `fixed = Y` cho dòng E3 p5, p31 (nghiệm thu cấp lô, box không mở lại; số sau sửa nằm trong Bảng 4.3) và `fixed = N` cho dòng E3 p28 (không mở lại, sau sửa vẫn rộng 1,64 m < 1,7 m).
  - *Còn lại:* 61/135 Car (45 %) vẫn ngoài Bảng 4.3, mức tương đương các lô khác (lỗi chung của model, TK-2); p28 vẫn rộng 1,64 m và đáy lún (TK-9). Hai box vòng 3 đạt không có nghĩa cả 135 box đạt guideline.
