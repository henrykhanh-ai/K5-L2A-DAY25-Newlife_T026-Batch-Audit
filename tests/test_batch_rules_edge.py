"""P3 review: edge cases and counter-examples for the lot rules in src/batch_checks.py.

Expected values are worked out by hand from the rule text (README, RUBRIC, the threshold constants),
not copied from the implementation. Synthetic data only, no VF data, no CVAT box opened.

Run: python -m pytest -q tests/test_batch_rules_edge.py
"""

import json
import math
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

import batch_checks as bc  # noqa: E402
import test_batch_rules as tb  # noqa: E402  (scene helpers only; its tests are not re-collected)


def _check(value, mode, threshold, spread=0.0, spread_max=1.0):
    return bc._check("m", "Car", 10, value, spread, expected=0.0 if mode == "abs" else None,
                     threshold=threshold, spread_max=spread_max, cross=0.0, mode=mode, fix={})


# ---- 1. Threshold boundaries: every rule uses a strict ">" / "<", and the IQR gate uses "<=" ----

@pytest.mark.parametrize("value, over", [(0.24, False), (0.25, False), (0.26, True), (-0.26, True)])
def test_abs_threshold_is_strict(value, over):
    """L-Z: |dz| = 0.25 m exactly is NOT over Z_THRESHOLD; 0.26 m is (either sign)."""
    assert _check(value, "abs", bc.Z_THRESHOLD)["vuot_nguong"] is over


@pytest.mark.parametrize("inside, under", [(0.61, False), (0.60, False), (0.59, True)])
def test_inside_table_share_is_strict(inside, under):
    """L-SIZE: 60 % of boxes inside Table 4.3 exactly is NOT under SIZE_INSIDE_MIN."""
    assert _check(inside, "below", bc.SIZE_INSIDE_MIN)["vuot_nguong"] is under


@pytest.mark.parametrize("spread, small", [(0.39, True), (0.40, True), (0.41, False)])
def test_iqr_gate_includes_the_limit(spread, small):
    """IQR = Z_IQR_MAX (0.40 m) still counts as a small spread; 0.41 m does not."""
    assert _check(0.5, "abs", bc.Z_THRESHOLD, spread, bc.Z_IQR_MAX)["trai_nho"] is small


# ---- 2. Cross-lot comparison ----

def _cross(value, others, mode="abs", cross=0.25):
    check = bc._check("dz_car", "Car", 50, value, 0.1, expected=0.0, threshold=0.25, spread_max=0.4,
                      cross=cross, mode=mode, fix={"class": "Car", "dz": -value})
    return bc._cross_compare(check, [dict(check, median=o) for o in others])


def test_one_other_lot_is_not_enough_to_flag():
    """A class seen in only one other lot (e.g. Truck in lo2) cannot be cross-checked, so never flagged."""
    out = _cross(0.9, [0.0])
    assert out["vuot_nguong"] and out["trai_nho"] and out["median_cac_lo_khac"] is None and not out["flag"]


def test_two_other_lots_are_enough():
    out = _cross(0.9, [0.0, 0.1])
    assert out["median_cac_lo_khac"] == pytest.approx(0.05) and out["flag"]


def test_cross_gap_exactly_at_threshold_does_not_flag():
    """|0.50 − 0.25| = 0.25 = Z_CROSS: not strictly greater, so no flag."""
    assert not _cross(0.50, [0.25, 0.25, 0.25])["flag"]
    assert _cross(0.51, [0.25, 0.25, 0.25])["flag"]


def test_flip_cross_gap_is_percentage_points_not_percent():
    """YAW_FLIP_CROSS = 0.30 is 30 percentage points (difference of shares), not 30 % relative.

    0.55 vs 0.30: relative +83 %, but only 25 points -> no flag.  0.85 vs 0.50: +35 points -> flag."""
    def flip(value, others):
        check = bc._check("flip_cyclist_vs_car", "Cyclist", 20, value, None, expected=0.0,
                          threshold=bc.YAW_FLIP_RATIO, spread_max=None, cross=bc.YAW_FLIP_CROSS, mode="above", fix={})
        return bc._cross_compare(check, [dict(check, median=o) for o in others])
    assert not flip(0.55, [0.30, 0.30, 0.30])["flag"]
    assert flip(0.85, [0.50, 0.50, 0.50])["flag"]
    # over the share threshold but not far from the others: no flag either
    assert not flip(0.60, [0.45, 0.45, 0.45])["flag"]


# ---- 3. MIN_CLASS_BOXES: 4 boxes are skipped, 5 are measured (batch_rule_size needs no point cloud) ----

def _cars(n, scale=1.0):
    return [dict(x=10.0 * i, y=0.0, z=-1.0, l=4.42 * scale, w=1.80 * scale, h=1.55 * scale, yaw=0.0,
                 label="Car", frame="s01f00", box_id=f"p{i + 1}") for i in range(n)]


@pytest.mark.parametrize("n, measured", [(4, False), (5, True), (6, True)])
def test_class_needs_five_boxes(n, measured):
    checks = bc.batch_rule_size(_cars(n), None)["evidence"]["checks"]
    assert bool(checks) is measured


def test_size_ratio_uses_readme_typical_car():
    """Car 4.42 × 1.80 × 1.55 m is the README typical size: ratio 1.0, inside Table 4.3."""
    checks = {c["metric"]: c for c in bc.batch_rule_size(_cars(5), None)["evidence"]["checks"]}
    assert checks["size_l_car"]["median"] == pytest.approx(1.0)
    assert checks["inside_4_3_car"]["median"] == pytest.approx(1.0)
    shrunk = {c["metric"]: c for c in bc.batch_rule_size(_cars(5, 0.8), None)["evidence"]["checks"]}
    # 4.42 × 0.8 = 3.54 m < 3.8 m, so every box leaves Table 4.3
    assert shrunk["size_l_car"]["median"] == pytest.approx(0.8) and shrunk["inside_4_3_car"]["median"] == 0.0


def test_non_car_typical_is_table_midpoint_so_threshold_is_always_over():
    """Known limit: Cyclist 'typical' length is the Table 4.3 midpoint (1.6+3.5)/2 = 2.55 m. A normal 1.9 m
    bicycle gives ratio 0.75, over the ±10 % threshold in every lot: for non-Car classes only the IQR and
    cross-lot conditions decide."""
    assert bc.TYPICAL["Cyclist"][0] == pytest.approx(2.55)
    cyc = [dict(b, label="Cyclist", l=1.9, w=0.7, h=1.75) for b in _cars(5)]
    check = next(c for c in bc.batch_rule_size(cyc, None)["evidence"]["checks"] if c["metric"] == "size_l_cyclist")
    assert check["vuot_nguong"]


# ---- 4. L-YAW: 180° flips of one class vs the whole lot ----

def _pairs(flip_cars=False, flip_cyclists=False, n=6):
    """n Car + Cyclist pairs 3 m apart, all heading yaw 0.3; pairs 30 m apart from each other."""
    boxes = []
    for i in range(n):
        car_yaw = 0.3 + (math.pi if flip_cars else 0.0)
        cyc_yaw = 0.3 + (math.pi if flip_cyclists else 0.0)
        boxes.append(dict(x=30.0 * i - 75, y=0.0, z=-1.0, l=4.4, w=1.8, h=1.5, yaw=car_yaw % math.tau,
                          label="Car", frame="s01f00", box_id=f"p{2 * i + 1}"))
        boxes.append(dict(x=30.0 * i - 75, y=3.0, z=-1.0, l=1.9, w=0.7, h=1.75, yaw=cyc_yaw % math.tau,
                          label="Cyclist", frame="s01f00", box_id=f"p{2 * i + 2}"))
    return boxes


@pytest.mark.parametrize("flip_cars, flip_cyclists, expected", [
    (False, False, 0), (True, False, 6), (False, True, 6), (True, True, 0)])
def test_flip_ratio_sees_one_class_flipped_but_not_the_whole_lot(flip_cars, flip_cyclists, expected):
    """Cyclist vs nearest Car within 8 m: a flip of ONE class shows (6/6), a flip of BOTH classes does not (0/6)."""
    boxes = _pairs(flip_cars, flip_cyclists)
    ctx = bc.LotContext(".", boxes)  # neighbors() needs no point cloud
    counted, flipped = bc._flip_ratio(boxes, ctx, "Cyclist", bc.YAW_CYCLIST_RADIUS, majority=False)
    assert counted == 6 and len(flipped) == expected


def test_cyclist_without_car_within_8m_is_not_counted():
    boxes = [dict(b, y=b["y"] + 6.0) if b["label"] == "Cyclist" else b for b in _pairs()]  # 9 m away
    ctx = bc.LotContext(".", boxes)
    assert bc._flip_ratio(boxes, ctx, "Cyclist", bc.YAW_CYCLIST_RADIUS, majority=False) == (0, [])


@pytest.mark.parametrize("deg", [0.0, 180.0, 359.0, -1.0, 90.0, -90.0])
def test_wrap90_folds_axes(deg):
    out = bc._wrap90(deg)
    assert -90.0 <= out < 90.0 and math.isclose(math.cos(math.radians(2 * out)), math.cos(math.radians(2 * deg)),
                                                abs_tol=1e-9)


def test_angle_diff_handles_the_0_360_seam():
    assert bc._angle_diff_deg(math.radians(359), math.radians(1)) == pytest.approx(2.0)
    assert bc._angle_diff_deg(0.0, math.pi) == pytest.approx(180.0)


# ---- 5. Known blind spot on real-like data: the PCA IQR gate ----

def _yaw_checks(report, lot):
    entry = next(e for e in report if e["lot"] == lot)
    checks = entry["evidence"]["checks"]
    return checks if isinstance(checks, list) else checks["batch_rule_yaw"]


def test_yaw_offset_is_missed_when_per_box_yaw_noise_widens_the_iqr(tmp_path):
    """Counter-example: in every lot half the boxes are turned −15° and half +15° (IQR = 30° by hand,
    over YAW_PCA_IQR_MAX = 20°); lo2 also gets +30° on every box. The median moves by 30° (> 15°, and
    30° from the other lots), but the IQR gate blocks the flag. On the six real lots yaw_pca IQR is
    19–29° (batch_report.json), so this is the regime the rule runs in.

    Note: a first version used random noise U(−25°, 25°); with 16 boxes its sample IQR was 16°, lo2 WAS
    flagged, so the gate depends on the sample, not only on the noise level."""
    def alternating(extra):
        sign = iter([-1, 1] * 100)
        return lambda b: tb.turn(b, 15 * next(sign) + extra)
    faults = {f"lo{i}": alternating(0) for i in range(1, 7)}
    faults["lo2"] = alternating(30)
    report, _, _ = bc.run(bc.find_lots(tb.make_data(tmp_path, faults)))
    pca = next(c for c in _yaw_checks(report, "lo2") if c["metric"] == "yaw_pca_car")
    assert pca["vuot_nguong"] and pca["lech_cheo_du"]  # the 30° is measured …
    assert not pca["trai_nho"] and "L-YAW" not in tb.flagged(report)["lo2"]  # … but not flagged


# ---- 6. Input contract: bad numbers, unknown class, range, empty lots, determinism ----

def _write_lot(path, boxes):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"frames": {"s01f00": boxes}}), encoding="utf-8")
    return path


BOX = dict(x=5.0, y=5.0, z=-1.0, length=4.4, width=1.8, height=1.5, yaw=0.0, label="Car")


@pytest.mark.parametrize("bad", [dict(x=float("nan")), dict(length=0.0), dict(width=-1.0), dict(yaw=float("inf"))])
def test_read_lot_rejects_bad_numbers(tmp_path, bad):
    with pytest.raises(ValueError):
        bc.read_lot(_write_lot(tmp_path / "p.json", [dict(BOX, **bad)]))


def test_read_lot_rejects_unknown_class_and_missing_field(tmp_path):
    with pytest.raises(ValueError):
        bc.read_lot(_write_lot(tmp_path / "a.json", [dict(BOX, label="Van")]))
    missing = dict(BOX)
    del missing["height"]
    with pytest.raises(KeyError):  # main() turns KeyError into exit code 2
        bc.read_lot(_write_lot(tmp_path / "b.json", [missing]))


def test_read_lot_drops_boxes_beyond_50m_and_normalises_yaw(tmp_path):
    boxes = bc.read_lot(_write_lot(tmp_path / "p.json", [dict(BOX, x=49.0, y=0.0), dict(BOX, x=40.0, y=31.0),
                                                         dict(BOX, yaw=-math.pi / 2)]))
    assert [b["box_id"] for b in boxes] == ["p1", "p3"]  # p2 is 50.6 m away; ids keep the file position
    assert boxes[1]["yaw"] == pytest.approx(1.5 * math.pi)


def test_empty_lots_give_l_none_without_crashing(tmp_path):
    for i in range(1, 7):
        (tmp_path / f"lo{i}").mkdir()
        (tmp_path / f"lo{i}" / "prelabel.json").write_text('{"frames": {}}', encoding="utf-8")
    report, flags, _ = bc.run(bc.find_lots(tmp_path))
    assert [e["type"] for e in report] == ["L-NONE"] * 6 and flags == []


def test_two_runs_give_the_same_report(tmp_path):
    root = tb.make_data(tmp_path, {"lo2": lambda b: tb.lift(b, 0.5)})
    first, _, _ = bc.run(bc.find_lots(root))
    second, _, _ = bc.run(bc.find_lots(root))
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
