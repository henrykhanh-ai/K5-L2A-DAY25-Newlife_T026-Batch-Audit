# TK-9 · Box Car lo4 s03f52 đáy lún dưới mặt đường

- **Mã:** TK-9
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E2
- **Hiện tượng:** đáy box Car thấp hơn mặt đường 0,35 m (> 0,3 m).
- **Bằng chứng:** P3 mở box ở vòng 2 (xem qua màn hình chủ máy P2), P1 xác nhận ghi phiếu; `audit_log.csv` dòng E2 chinh của p28, `opened = N` (cùng lượt với dòng E3), `fixed = N`; script cũng gắn cờ E2 (`rule_base`) và E3 cho box này (`flags.csv`).
- **Ví dụ:** lo4 s03f52 p28 (pp_id 989), Car 3,54 × 1,41 × 1,30 m.
- **Tác động:** 1 box; lỗi lẻ, khác kiểu với lỗi kích thước của cả lô. Cùng box này có E3 thuộc lỗi lô L-SIZE (TK-4); phiếu này chỉ tính lỗi đáy (E2), không tính lại E3.
- **Đề nghị:** đội model kiểm ước lượng đáy box với mặt đất cục bộ ở nơi có bụi cây, sát tường.
- **Đã làm:** chưa sửa. Lô đã sửa L-SIZE với `--keep-base`: trong `lo4_fixed.json` box này thành 4,04 × 1,64 × 1,53 m nhưng đáy vẫn −2,58 m như trước, nên lỗi E2 **vẫn còn**. Cần sửa riêng nếu P1 quyết định.
