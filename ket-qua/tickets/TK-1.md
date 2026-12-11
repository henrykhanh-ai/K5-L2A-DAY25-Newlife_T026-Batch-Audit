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
- **Đã làm:** `lo6_fixed.json`: `dz −0,44` cho Car (128 box) và Cyclist (59 box) theo `fix_log.csv`; median đáy Car −1,23 → −1,67 m, Cyclist −0,89 → −1,33 m (đọc từ nhãn). Còn lại: Pedestrian (n = 5, +0,87 m) chưa sửa; ≈ 10/56 Cyclist vốn sát đất có thể bị hạ chìm; [CHỜ vòng 3 lo6 và `batch_report_sau_sua.json`].
