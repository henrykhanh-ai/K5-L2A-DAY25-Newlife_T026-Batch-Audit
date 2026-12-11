# TK-4 · Box Car lo4 nhỏ đều trên cả ba chiều

- **Mã:** TK-4
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** median Car dài/rộng/cao = 0,80/0,83/0,82 lần kích thước điển hình, 5 lô khác 0,91/0,96/0,96; 0/135 box Car nằm trong Bảng 4.3 (lô khác 57 %).
- **Bằng chứng:** `batch_report.json` lo4 `size_*_car`, `inside_4_3_car` (n = 135); cờ E3 Car 48/135 (36 %), lô khác ≤ 2 %. Vòng 2 (P3, xem qua màn hình chủ máy P2): s02f27 p5 (pp_id 8) Car dài 3,54 m, E3 chinh; không thấy điểm tràn ở cạnh sau, trái, phải, nóc; cạnh trước không rõ; đáy sát đất. s03f52 p28 (pp_id 989) và s02f06 p31 (pp_id 394): E3 chinh, điểm xe tràn ra ngoài cả 4 cạnh box; p28 còn đáy lún 0,35 m dưới mặt đường (E2). Tổng: 3/3 Car E3, 2/3 tràn đủ 4 cạnh. Cyclist đối chứng s04f07 p14 (pp_id 37): chưa xác định (nghi box ma), đáy lún 0,28 m. [CHỜ P1 xác nhận điểm tràn thuộc xe và chốt L-SIZE]
- **Ví dụ:** lo4 s02f27 p5 (pp_id 8), Car 3,54 × 1,54 × 1,38 m; lo4 s03f52 (pp_id 989), 3,54 × 1,41 × 1,30 m; lo4 s02f06 (pp_id 394), 3,52 × 1,57 × 1,31 m.
- **Tác động:** 135 box Car trong 50 m; cả ba box mở đều dài < 3,8 m, ngoài Bảng 4.3, hai box nhỏ hơn hẳn đám điểm của xe. Giữ đáy khi sửa (`--keep-base`) sẽ giữ nguyên lỗi đáy lún của p28 — cần sửa riêng nếu P1 muốn.
- **Đề nghị:** kiểm hệ số kích thước ở bước xuất lô này.
- **Đã làm:** vòng 2 xong 4/4 (P3, máy P2), chưa sửa. [CHỜ P1 chốt L-SIZE; tham số đề xuất nếu xác nhận: Car `--scale-l 1.141 --scale-w 1.168 --scale-h 1.174 --keep-base`].
