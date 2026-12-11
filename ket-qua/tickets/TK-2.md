# TK-2 · Model vẽ Car ngắn hơn kích thước chuẩn ở mọi lô

- **Mã:** TK-2
- **Batch:** lo1, lo2, lo3, lo5, lo6 (lỗi chung của model; lo4 có thêm lỗi riêng, xem TK-4)
- **Mức:** nhe
- **Trạng thái:** mở
- **Kiểu:** E3
- **Hiện tượng:** median chiều dài Car = 0,91 × 4,42 m ≈ 4,0 m (median của 5 lô không bị cảnh báo L-SIZE Car); chỉ 51–69 % box Car nằm trong Bảng 4.3 (dài 3,8–5,3 m).
- **Bằng chứng:** `batch_report.json` `size_l_car` và `inside_4_3_car` ở mọi lô (lo5: dài 0,93, 69 % trong bảng; lo6: 0,90, 53 %; lo2: 0,99, 51 %); cờ E3 Car ≤ 2 %/lô nên lệch nhỏ hơn 15 % ở đa số box.
- **Ví dụ:** lo5 s02f33 p20 (pp_id 990), Car dài 4,08 m, rộng 1,75 m, cao 1,57 m.
- **Tác động:** khoảng 30–50 % box Car mỗi lô nằm ngoài Bảng 4.3; lệch giống nhau ở các lô nên không phải lỗi lô, lô vẫn Release.
- **Đề nghị:** đội model hiệu chỉnh hồi quy kích thước Car (anchor chiều dài) hoặc thêm dữ liệu xe cỡ thường.
- **Đã làm:** không sửa (lỗi chung của model, README: không sửa cả lô).
