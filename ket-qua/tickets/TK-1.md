# TK-1 · Đáy box cả lô lo6 cao hơn mặt đường ≈ 0,44 m

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** median (đáy box − mặt đất) Car +0,52 m (n = 117, độ trải 0,33) và Cyclist +0,55 m (n = 56), trong khi các lô khác là +0,08 m và +0,12 m: cả hai class cùng cao hơn +0,44 m.
- **Bằng chứng:** `batch_report.json` lo6 `dz_car`, `dz_cyclist`; đáy Car so với mốc README +0,51 m (không phụ thuộc LiDAR); cờ E2 Car 91/128 (71 %), lô khác 11–35 %; P1 mở 3 box Car và 2 box Cyclist (pp_id 918, 864) ở vòng 2, đều thấy đáy box hở trên mặt đường (`audit_plan.md` mục 5, `audit_log.csv` lo6).
- **Ví dụ:** lo6 s05f41 p4 (pp_id 864, Cyclist); lo6 s01f56 p6 (pp_id 918, Cyclist).
- **Tác động:** 128 Car và 59 Cyclist trong 50 m; Release nguyên trạng thì gần như mọi box Car/Cyclist có đáy lệch mặt đất, sai khi dùng độ cao box.
- **Đề nghị:** kiểm bước xuất lô (gốc toạ độ z hoặc chiều cao cảm biến) của lô này; so median đáy box với mặt đường trước khi giao lô.
- **Đã làm:**
  - *Quyết định sửa:* P1 chốt `dz −0,44` cho Car, Cyclist; Pedestrian áp cùng `dz` theo chốt P1 17:01 (`fix_log.csv`).
  - *Đã sửa (P4):* `lo6_fixed.json`, 192 box (không đổi số box): Car 128, Cyclist 59, Pedestrian 5. Median đáy Car −1,23 → −1,67 m, Cyclist −0,89 → −1,33 m, Pedestrian −0,85 → −1,29 m.
  - *Kiểm sau sửa — **tạm thời, chưa khóa** (`batch_report_sau_sua.json` commit `e8bc0e0`, P3 đối chiếu):* đáy − mặt đất Car +0,52 → +0,08 m, Cyclist +0,55 → +0,11 m (bằng các lô khác, hết cờ); lệch so với mốc README Car +0,51 → +0,07 m; tỉ lệ cờ E2 cả lô 70,3 % → 37,0 %. Pedestrian đã sửa `dz −0,44`: +0,873 → +0,433 m, **vẫn lệch** (lô khác ≈ +0,13), nên **lô vẫn bị cờ L-Z**.
  - *Vòng 3 (P2 kiểm, P1 xác nhận đạt):* s04f47 p6 Car và s01f43 p7 Cyclist, đáy sát mặt đường, khoảng hở < 0,3 m → **đạt 2/2** (khớp cột `rechecked` của `fix_log.csv`). Vòng 3 không có box Pedestrian.
  - *Còn lại:* Pedestrian đã sửa nhưng còn lệch +0,433 m (n = 5; kết quả vòng 3 của Car/Cyclist không áp cho Pedestrian). P1 đang kiểm box Ped 578 bằng lượt dự phòng; nếu đáy còn hở, P4 sửa bổ sung Pedestrian và chạy lại báo cáo [CHỜ kết quả Ped 578, `batch_report_sau_sua.json` và `fix_log.csv` bản cuối]; ≈ 10/56 Cyclist vốn sát đất có thể bị hạ chìm 0,44 m sau sửa (chưa mở box kiểm).
