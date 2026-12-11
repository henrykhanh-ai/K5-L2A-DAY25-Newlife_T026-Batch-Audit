# TEAM · Day 25

- Mã nhóm: Newlife_T026
- Lớp: K5-L2A
- Ghi chú MSSV: bỏ tiền tố `2A` (ví dụ `2A202603094` ghi `202603094`) vì `labkit` chỉ nhận MSSV toàn số (P1 chốt 14:50). Tên tệp báo cáo cá nhân dùng đúng dạng này.

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 202603055 | Nguyễn Duy Khánh | P1 | Project Lead: điều phối, luật quyết định, QC lead, `decision.md`, `diagnosis.json`, `root_cause`, review PR, tag `lock-d25` và `submit-d25`, `group_report.md` |
| 202603094 | Nguyễn Thị Thúy An | P2 | PO/PM: `audit_plan.md`, `audit_log.csv` và đếm 40 lượt, `TEAM.md`, nhắc giờ, slide `present.pdf` |
| 202603070 | Lê Ngọc Bích Loan | P3 | AI Engineer: `src/batch_checks.py`, `batch_report.json`, `script_note.md`, `model_defect_report.md`, phiếu lỗi `TK-*` |
| 202603035 | Nguyễn Việt Quân | P4 | Data Engineer: mở gói dữ liệu, tạo 6 task CVAT, máy chung, `fix_lot.py`, `fix_log.csv`, gom `lo*_fixed.json`, `batch_report_sau_sua.json`, rút mẫu QC |

## Chia vòng

**Nhóm 4 người** (nhóm này)

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 (luật quyết định, nguyên nhân gốc), P2 (kế hoạch) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P3 (`batch_checks.py`), P4 (`fix_lot.py`) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P2 (nhật ký mở box, ngân sách), P4 (nhật ký sửa), P3 (báo cáo lỗi model, phiếu lỗi) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P1 (QC lead, `decision.md`), P4 (rút mẫu), P1 và P2 (xem box) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P2 (nhóm 4 người nên P2 kiêm: nhắc giờ, đổi vòng, tên tệp, slide) |

Task CVAT gốc: lo1, lo2 trên máy P1; lo3, lo4 trên máy P2; lo5 trên máy P3; lo6 trên máy P4. Máy chung giữ đủ 6 lô là máy P4.

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
