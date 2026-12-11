"""Lot rules of src/batch_checks.py on six synthetic lots (fake BIN + prelabel.json, no VF data).

Run: python -m pytest -q tests/test_batch_rules.py
"""

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import batch_checks as bc  # noqa: E402

FRAMES = ("s01f00", "s01f10")
GROUND = -1.7
CAR = {"length": 4.4, "width": 1.8, "height": 1.5}
# (x, y, yaw): cars at least 12 m apart so a 1 m-widened box never reaches a neighbour
CARS = [(-20.0, -10.0, 0.0), (-8.0, -10.0, 0.4), (8.0, -10.0, 1.2), (20.0, -10.0, 2.0),
        (-20.0, 10.0, 3.0), (-8.0, 10.0, 4.0), (8.0, 10.0, 5.0), (20.0, 10.0, 0.8)]


def scene(seed, cars=CARS, near_side_only=False):
    """Flat noisy ground plus one solid block of points per car, as float32 x 4.

    near_side_only keeps the half of each car facing the sensor, as LiDAR sees it."""
    rng = np.random.default_rng(seed)
    ground = np.c_[rng.uniform(-32, 32, (30000, 2)), GROUND + rng.normal(0, 0.02, 30000)]
    blocks = []
    for x, y, yaw in cars:
        u = rng.uniform(-CAR["length"] / 2, CAR["length"] / 2, 900)
        v = rng.uniform(-CAR["width"] / 2, CAR["width"] / 2, 900)
        c, s = math.cos(yaw), math.sin(yaw)
        block = np.c_[x + c * u - s * v, y + s * u + c * v, rng.uniform(GROUND, GROUND + CAR["height"], 900)]
        if near_side_only:
            block = block[np.hypot(block[:, 0], block[:, 1]) <= math.hypot(x, y)]
        blocks.append(block)
    pts = np.vstack([ground, *blocks])
    return np.c_[pts, np.zeros(len(pts))].astype("<f4")


def true_boxes(cars=CARS):
    z = GROUND + CAR["height"] / 2
    return [dict(CAR, x=x, y=y, z=z, yaw=yaw, label="Car", score=0.9) for x, y, yaw in cars]


def lift(box, dz):
    box["z"] += dz


def scale(box, k):
    base = box["z"] - box["height"] / 2
    for key in ("length", "width", "height"):
        box[key] *= k
    box["z"] = base + box["height"] / 2


def shift(box, dx):
    box["x"] += dx


def turn(box, deg):
    box["yaw"] = (box["yaw"] + math.radians(deg)) % math.tau


def make_data(root, faults, odd=None, cars=CARS, near_side_only=()):
    """faults: lot -> function applied to every box. odd: lot -> {(frame, index): function} for single boxes.
    near_side_only: lots whose point clouds only show the side of each car facing the sensor."""
    clouds = {frame: scene(i, cars) for i, frame in enumerate(FRAMES)}
    seen = {frame: scene(i, cars, near_side_only=True) for i, frame in enumerate(FRAMES)}
    for i in range(1, 7):
        name = f"lo{i}"
        lidar = root / name / "lidar"
        lidar.mkdir(parents=True)
        frames = {}
        for frame in FRAMES:
            (seen if name in near_side_only else clouds)[frame].tofile(lidar / f"{frame}.bin")
            boxes = true_boxes(cars)
            for k, box in enumerate(boxes):
                if name in faults:
                    faults[name](box)
                if odd and (frame, k) in odd.get(name, {}):
                    odd[name][(frame, k)](box)
            frames[frame] = boxes
        (root / name / "prelabel.json").write_text(json.dumps({"meta": {"lot": name}, "frames": frames}),
                                                   encoding="utf-8")
    return root


def flagged(report):
    out = {f"lo{i}": set() for i in range(1, 7)}
    for entry in report:
        if entry["flag"]:
            out[entry["lot"]].add(entry["type"])
    return out


def entry(report, lot, lot_type):
    return next(e for e in report if e["lot"] == lot and e["type"] == lot_type)


def hit(e):
    return next(c for c in e["evidence"]["checks"] if c["flag"])


@pytest.fixture(scope="module")
def planted(tmp_path_factory):
    root = tmp_path_factory.mktemp("planted")
    faults = {"lo2": lambda b: lift(b, 0.5), "lo3": lambda b: scale(b, 1.2),
              "lo4": lambda b: shift(b, 0.6), "lo5": lambda b: turn(b, 30)}
    # lo6 is clean except two scattered box errors: one box 1 m too high, one 1.5 m off in x
    odd = {"lo6": {("s01f00", 0): lambda b: lift(b, 1.0), ("s01f10", 3): lambda b: shift(b, 1.5)}}
    report, _, _ = bc.run(bc.find_lots(make_data(root, faults, odd)))
    return report


def test_each_planted_fault_gets_its_own_code_and_only_that(planted):
    assert flagged(planted) == {"lo1": set(), "lo2": {"L-Z"}, "lo3": {"L-SIZE"}, "lo4": {"L-XY"},
                                "lo5": {"L-YAW"}, "lo6": set()}


def test_clean_lot_and_scattered_errors_give_l_none(planted):
    for lot in ("lo1", "lo6"):
        entries = [e for e in planted if e["lot"] == lot]
        assert len(entries) == 1 and entries[0]["type"] == "L-NONE" and entries[0]["flag"] is False


def test_evidence_carries_numbers_and_cross_lot_median(planted):
    for lot, lot_type in (("lo2", "L-Z"), ("lo3", "L-SIZE"), ("lo4", "L-XY"), ("lo5", "L-YAW")):
        check = hit(entry(planted, lot, lot_type))
        for key in ("n", "median", "iqr", "median_cac_lo_khac", "nguong", "nguong_iqr", "nguong_cheo",
                    "lech_cheo", "suggested_fix"):
            assert key in check, (lot, key)
        assert check["n"] >= bc.MIN_CLASS_BOXES and check["n_lo_khac"] == 5
        assert entry(planted, lot, lot_type)["evidence"]["suggested_fix"]


def test_suggested_fix_undoes_the_planted_fault(planted):
    dz = hit(entry(planted, "lo2", "L-Z"))["suggested_fix"]["dz"]
    assert dz == pytest.approx(-0.5, abs=0.05)
    fixes = {k: v for c in entry(planted, "lo3", "L-SIZE")["evidence"]["checks"] if c["flag"]
             for k, v in c["suggested_fix"].items() if k.startswith("scale_")}
    assert fixes and all(v == pytest.approx(1 / 1.2, abs=0.05) for v in fixes.values())
    xy = hit(entry(planted, "lo4", "L-XY"))["suggested_fix"]
    assert xy["dx"] == pytest.approx(-0.6, abs=0.1) and xy["dy"] == pytest.approx(0.0, abs=0.1)
    yaw = hit(entry(planted, "lo5", "L-YAW"))["suggested_fix"]
    assert yaw["dyaw_deg"] == pytest.approx(-30, abs=5)


def test_fix_against_other_lots_is_within_the_rubric_tolerance(planted):
    """RUBRIC tolerances: ±0.1 m height, ±0.05 scale, 0.15 m shift, ±10° yaw."""
    assert hit(entry(planted, "lo2", "L-Z"))["suggested_fix_theo_lo_khac"]["dz"] == pytest.approx(-0.5, abs=0.1)
    for c in entry(planted, "lo3", "L-SIZE")["evidence"]["checks"]:
        if c["flag"] and c["metric"].startswith("size_"):
            (scale,) = (v for k, v in c["suggested_fix_theo_lo_khac"].items() if k.startswith("scale_"))
            assert scale == pytest.approx(1 / 1.2, abs=0.05), c["metric"]
    xy = hit(entry(planted, "lo4", "L-XY"))["suggested_fix_theo_lo_khac"]
    assert math.hypot(xy["dx"] + 0.6, xy["dy"]) <= 0.15
    yaw = hit(entry(planted, "lo5", "L-YAW"))["suggested_fix_theo_lo_khac"]
    assert yaw["dyaw_deg"] == pytest.approx(-30, abs=10)


def test_the_same_bias_in_every_lot_is_not_a_lot_error(tmp_path):
    """All six lots 0.5 m high: over the threshold, but no lot differs from the others (a model error)."""
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {f"lo{i}": (lambda b: lift(b, 0.5)) for i in range(1, 7)})))
    assert all(not types for types in flagged(report).values())
    check = report[0]["evidence"]["checks"]["batch_rule_z"][0]
    assert check["vuot_nguong"] and not check["lech_cheo_du"]


def test_wide_spread_is_not_a_lot_error(tmp_path):
    """lo2 boxes lifted 0–1.2 m at random: the median is over 0.25 m but the IQR is too wide."""
    rng = np.random.default_rng(7)
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {"lo2": lambda b: lift(b, rng.uniform(0, 1.2))})))
    assert flagged(report)["lo2"] == set()
    check = next(e for e in report if e["lot"] == "lo2")["evidence"]["checks"]["batch_rule_z"][0]
    assert check["vuot_nguong"] and not check["trai_nho"]


def test_sizes_out_of_table_both_ways_are_not_a_lot_scale(tmp_path):
    """lo2: half the boxes ×0.7, half ×1.3. No single scale fixes that, so no L-SIZE (scattered errors)."""
    ks = itertools.cycle((0.7, 1.3))
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {"lo2": lambda b: scale(b, next(ks))})))
    assert flagged(report)["lo2"] == set()
    inside = next(c for c in next(e for e in report if e["lot"] == "lo2")["evidence"]["checks"]["batch_rule_size"]
                  if c["metric"] == "inside_4_3_car")
    assert inside["vuot_nguong"] and not inside["trai_nho"]


def test_yaw_error_near_90_degrees_is_caught(tmp_path):
    """89° sits on the ±90° fold of an axis: PCA noise splits it into +89 and −89, which must not cancel."""
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {"lo2": lambda b: turn(b, 89)})))
    assert flagged(report)["lo2"] == {"L-YAW"}
    fix = hit(entry(report, "lo2", "L-YAW"))["suggested_fix_theo_lo_khac"]["dyaw_deg"]
    assert abs(bc._wrap90(fix + 89)) <= 10


def test_near_side_bias_alone_is_not_an_xy_error(tmp_path):
    """lo3 sees only the near half of every car, all cars on one side of the sensor: the centroid moves
    toward the sensor although every box is right. The bias changes with bearing and yaw, so the IQR gate
    (XY_IQR_MAX) keeps lo3 unflagged."""
    one_side = [(-24.0, -14.0, 0.3), (-12.0, -16.0, 1.0), (0.0, -14.0, 1.9), (12.0, -16.0, 2.6),
                (24.0, -14.0, 0.0), (-6.0, -28.0, 2.2), (6.0, -30.0, 0.7)]
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {}, cars=one_side, near_side_only=("lo3",))))
    check = next(e for e in report if e["lot"] == "lo3")["evidence"]["checks"]["batch_rule_xy"][0]
    assert check["median"] > bc.XY_THRESHOLD and check["lech_cheo_du"]  # median and cross-lot gap alone would flag
    assert not check["trai_nho"] and flagged(report)["lo3"] == set()


def test_whole_lot_180_flip_is_reported_as_unchecked(tmp_path):
    """Known blind spot: a 180° flip of every box keeps the PCA axis and the relative headings."""
    report, _, _ = bc.run(bc.find_lots(make_data(tmp_path, {"lo2": lambda b: turn(b, 180)})))
    lo2 = next(e for e in report if e["lot"] == "lo2")
    assert lo2["type"] == "L-NONE"
    assert "180" in lo2["evidence"]["rules"]["batch_rule_yaw"]["chua_kiem"]
