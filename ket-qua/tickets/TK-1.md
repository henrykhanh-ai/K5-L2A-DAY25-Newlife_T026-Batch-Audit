# TK-1 · Đáy box cả lô lo6 cao hơn mặt đường ≈ 0,44 m

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** median (đáy box − mặt đất) Car +0,52 m (n = 117, độ trải 0,33) và Cyclist +0,55 m (n = 56), trong khi các lô khác là +0,08 m và +0,12 m: cả hai class cùng cao hơn +0,44 m.
- **Bằng chứng:** `batch_report.json` lo6 `dz_car`, `dz_cyclist`; đáy Car so với mốc README +0,51 m (không phụ thuộc LiDAR); cờ E2 Car 91/128 (71 %), lô khác 11–35 %; P1 mở 5 box ở vòng 2, đều E2 chinh, đáy hở 0,41–0,51 m hoặc khoảng 1/3 box (`audit_log.csv`): Car s02f34 p7 (pp_id 253), s01f43 p12 (857), s03f57 p16 (261); Cyclist s01f56 p6 (918), s05f41 p4 (864, lượt dự phòng).
- **Ví dụ:** lo6 s05f41 p4 (pp_id 864, Cyclist); lo6 s01f56 p6 (pp_id 918, Cyclist).
- **Tác động:** 128 Car và 59 Cyclist trong 50 m; Release nguyên trạng thì gần như mọi box Car/Cyclist có đáy lệch mặt đất, sai khi dùng độ cao box.
- **Đề nghị:** kiểm bước xuất lô (gốc toạ độ z hoặc chiều cao cảm biến) của lô này; so median đáy box với mặt đường trước khi giao lô.
- **Đã làm:**
  - *Quyết định sửa:* P1 chốt `dz −0,44` cho Car, Cyclist; Pedestrian áp cùng `dz` theo chốt P1 17:01 (`fix_log.csv`).
  - *Đã sửa (P4):* `lo6_fixed.json`, 192 box (không đổi số box): Car 128, Cyclist 59, Pedestrian 5. Median đáy Car −1,23 → −1,67 m, Cyclist −0,89 → −1,33 m, Pedestrian −0,85 → −1,29 m.
  - *Kiểm sau sửa — bản cuối (`batch_report_sau_sua.json` commit `bef1666`, P3 đối chiếu):* đáy − mặt đất Car +0,52 → +0,08 m, Cyclist +0,55 → +0,11 m (bằng các lô khác, hết cờ); lệch so với mốc README Car +0,51 → +0,07 m; tỉ lệ cờ E2 cả lô 70,3 % → 37,0 %. Pedestrian đã sửa `dz −0,44`: +0,873 → +0,433 m, **vẫn lệch** (lô khác ≈ +0,13), nên **lô vẫn bị cờ L-Z**.
  - *Kiểm sau sửa bằng mở box (P2, `audit_log.csv` vòng 3; P1 xác nhận):* s04f47 p6 (pp_id 48) Car và s01f43 p7 (pp_id 620) Cyclist đáy sát mặt đường, khe hở < 0,3 m → đạt 2/2. Kiểm bổ sung bằng lượt dự phòng, P2 mở thay P1: s01f43 p1 (pp_id 578) Pedestrian, khe hở ≈ 0,1–0,3 m, không còn hở rõ, độ tin cậy vừa vì không có điểm sát chân người → đạt. **Tổng 3/3 đạt**; cột `rechecked` trong `fix_log.csv` (commit `bef1666`) ghi đủ cả 3 box (dòng Pedestrian thêm p1 s01f43).
  - *Quyết định cuối (P1):* **Release, không sửa thêm.** Script vẫn cờ L-Z do 5 box Pedestrian; đây là cờ tự động, kết luận cuối là của P1.
  - *Còn lại:* Pedestrian median còn +0,433 m; mới mở 1/5 box Pedestrian, 4 box còn lại chưa xem, nên không kết luận cả 5 đạt guideline; ≈ 10/56 Cyclist vốn sát đất có thể bị hạ chìm 0,44 m sau sửa (chưa mở box kiểm).
