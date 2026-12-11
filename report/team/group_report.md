# Báo cáo nhóm · Day 25 · Batch Audit

**Nhóm:** Newlife_T026 · **Lớp:** AI20K K5, level L2A · **Tag:** `lock-d25` (commit `6b2b1a6`), `submit-d25`

## 1. Phân công

Chi tiết trong [TEAM.md](../../TEAM.md). Mọi nhật ký dùng mã vai.

| Vai | Phần chính | Lô ở T4 (vòng 1 · 2 · 3) | QC T6 |
|---|---|---|---|
| P1 · Project Lead | luật quyết định, `decision.md`, `diagnosis.json`, review PR, tag | lo1, lo2 · lo6 · lo5 | rút mẫu, gộp, quyết định |
| P2 · PO/PM | `audit_plan.md`, `audit_log.csv` (sổ 40 lượt), slide | lo3, lo4 · lo1, lo2 · lo6 | 30 box (lo1, lo2, lo6) |
| P3 · AI Engineer | `batch_checks.py` (review, test), `script_note.md`, `model_defect_report.md`, `TK-*`, T1 | lo5 · lo3, lo4 · lo1, lo2 | 15 box (lo3, lo5) |
| P4 · Data Engineer | dữ liệu, task CVAT, `fix_lot.py`, `fix_log.csv`, `lo*_fixed.json`, rút mẫu QC | lo6 · lo5 · lo3, lo4 | 15 box (lo3, lo4) |

## 2. Bảng 6 lô

Ngân sách mở box: **30/40** lượt (vòng 2: 25, vòng 3: 5, dự phòng dùng 2/4). QC: **60 box**, seed `random.seed("Newlife_T026")`; lo4, lo6 rút trên bản đã sửa.

| Lô | Script báo | Mở box (T4) | Chẩn đoán | Phép sửa giữ lại | Sau sửa | QC T6 (n · lỗi lặp nhiều nhất) | Quyết định · `root_cause` |
|---|---|---|---|---|---|---|---|
| lo1 | `L-XY` Cyclist: lệch tâm 0,36 m (lô khác 0,09) | 4: 1 E7, 3 E6 box ma | L-NONE (chưa đạt 2/3) | không sửa | – | 12 · E6 4/12 | **Hold** · model |
| lo2 | `L-SIZE` Car, Cyclist | 4: 0/4 lỗi kích thước cả lô (1 E3, 1 E7 lẻ) | L-NONE (cảnh báo nhầm) | không sửa | – | 10 · E3 3/10 | **Release** |
| lo3 | không cờ | 4: 0/4 ngược đầu | L-NONE | không sửa | – | 9 · E6 2/9 | **Release** |
| lo4 | `L-SIZE` Car: l/w/h 0,80/0,83/0,82 lần điển hình (lô khác 0,91/0,96/0,96), 0/135 Car trong Bảng 4.3 | 4: 3/3 Car E3 | `L-SIZE` Car | ×1,141 / 1,168 / 1,174, giữ đáy (135 Car) | dài 0,801 → 0,914; Car trong Bảng 4.3 0 → 54,8 %; script L-NONE; vòng 3 đạt 2/2 | 12 · E6 8/12 (P4, chưa xem lại trong CVAT) | **Hold** · model |
| lo5 | không cờ | 4: 1 E1, 2 E6 | L-NONE | không sửa | – | 9 · E6 8/9 (5 chắc chắn) | **Hold** · model |
| lo6 | `L-Z`: đáy − mặt đất Car +0,52 m (n = 117), Cyclist +0,55 m (n = 56), lô khác +0,08/+0,12 | 5: 5/5 E2 | `L-Z` cả 3 class | `dz -0.44` (192 box) | Car +0,08, Cyclist +0,11; Pedestrian +0,43 (n = 5) còn cờ; vòng 3 đạt 3/3 | 8 · E3 3/8 | **Release** · quy trình |

Luật quyết định theo bảng README: bằng chứng mơ hồ hoặc mẫu nhỏ → Hold; lỗi giống ở nhiều lô của cùng model → lỗi model; còn lỗi cả lô sau sửa → Rework. `qc_sample.py` gợi ý Rework cho lo1, lo4, lo5, lo6 vì một mã lặp > 30 % mẫu; nhóm không theo gợi ý này, lý do từng lô trong [decision.md](../../ket-qua/decision.md).

## 3. Dẫn chứng

| Nội dung | Tệp |
|---|---|
| Kế hoạch, giả thuyết, chia 40 lượt, thay đổi sau khoá | [audit_plan.md](../../ket-qua/audit_plan.md) |
| Sổ mở box (30 lượt) | [audit_log.csv](../../ket-qua/audit_log.csv) |
| Script và kết quả đo cả lô, trước/sau sửa | [batch_report.json](../../ket-qua/batch_report.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [flags.csv](../../ket-qua/flags.csv), [script_note.md](../../ket-qua/script_note.md) |
| Phép sửa | [fix_log.csv](../../ket-qua/fix_log.csv), `lo4_fixed.json`, `lo6_fixed.json` |
| QC 60 box | [qc.csv](../../ket-qua/qc.csv) |
| Quyết định | [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json) |
| Lỗi model và phiếu lỗi | [model_defect_report.md](../../ket-qua/model_defect_report.md), [tickets/TK-1 … TK-10](../../ket-qua/tickets/) |
| Pre-label có tiết kiệm công không (T1) | [prelabel_report.md](../../ket-qua/prelabel_report.md) |

## 4. Kết luận và điều nhóm bỏ sót

**Kết luận chính.**
- Hai lỗi cả lô xác nhận được bằng cả số đo liên lô lẫn mở box: lo4 `L-SIZE` Car và lo6 `L-Z`. Cả hai sửa bằng một phép biến đổi chung và qua vòng 3.
- Hai cảnh báo của script không được box mở xác nhận: lo1 `L-XY` (Hold) và lo2 `L-SIZE` (cảnh báo nhầm).
- Box ma (E6) là lỗi model lớn nhất: có ở cả 6 lô, script bỏ sót 5/5 box ma xác nhận ở T4 vì cờ E6 chỉ bắt box dưới 5 điểm. 32 box có tâm cách cảm biến < 3 m là ứng viên box ma trên xe ego (TK-10).

**Điều nhóm bỏ sót hoặc làm chưa tới.**
1. **Sửa lo6 làm lún các box vốn đúng.** `dz -0.44` áp cho cả 192 box, kể cả những box không bị nâng (ví dụ 10/56 Cyclist). Đo lại `lo6_fixed.json` sau khi khoá: box có đáy lún dưới mặt đất quá 0,3 m tăng từ 1/178 lên **22/178** (Car 14, Cyclist 7, Pedestrian 1). Median cả lô vẫn đạt nên script không thấy, và vòng 3 chỉ mở box vốn bị nâng. Đúng ra phải chỉ hạ box có đáy hở, và xác minh cả trên box vốn đúng. Nhóm không sửa phán quyết sau khoá.
2. **QC lo4 chưa có người xem lại.** P4 chấm 8/12 E6 bằng ảnh chiếu có AI hỗ trợ; số đo cho thấy chỉ 1/8 box gần trống. Lo4 để Hold thay vì kết luận.
3. **T1 chưa đo được** công sửa pre-label vì không có frame Day 24 và CSV v1.
4. **Mức lỗi E3 chưa có dung sai chung**: người chấm khác nhau ghi `nhe`/`chinh` khác nhau cho xe nhỏ hơn Bảng 4.3 khoảng 1 %; P1 chuẩn hoá về `chinh` khi gộp.

**Sau phản biện (T7–T8):** _P1 cập nhật sau khi Coach công bố đáp án: lô nào nhóm chẩn đoán đúng/sai, và điều chỉnh nếu có (qua `verdict_revised.json`)._
