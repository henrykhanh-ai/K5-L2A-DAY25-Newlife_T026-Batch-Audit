"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Box rules are the three from Day 24. Lot rules: batch_rule_z (L-Z), batch_rule_size (L-SIZE),
batch_rule_xy (L-XY), batch_rule_yaw (L-YAW); thresholds are the constants below (from audit_plan.md).
run() measures all lots first, then flags a lot only when a metric is over its threshold, its IQR is
small, AND it differs from the median of the other lots. evidence carries suggested_fix for the reviewer.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0

# ---- Ngưỡng lô (nguồn: ket-qua/audit_plan.md, mục 2 "Thống kê sẽ tính"). ----
# Đổi ngưỡng thì sửa ở đây VÀ ghi dòng "thay đổi <hh:mm>" trong audit_plan.md mục 5.
# Một lô chỉ bị cảnh báo khi cả ba điều kiện cùng đúng, trên một class có >= MIN_CLASS_BOXES box:
#   (1) chỉ số vượt ngưỡng  (2) độ trải (IQR) nhỏ  (3) lệch so với median của các lô còn lại > ngưỡng chéo.
MIN_CLASS_BOXES = 5          # audit_plan §2: class cần ít nhất 5 box mới tính
# L-XY và PCA của L-YAW bỏ qua class này: người đi bộ gần tròn, ít điểm (n = 5–6 mỗi lô), trục PCA và
# tâm điểm không đáng tin; trên data thật hai cờ nhầm (lo1 L-YAW, lo4 L-XY) đều đến từ Pedestrian.
SKIP_ORIENT_CLASSES = ("Pedestrian",)
CROSS_MIN_LOTS = 2           # cần ít nhất 2 lô khác có cùng chỉ số mới so chéo được
# L-Z · audit_plan §2: median(đáy box − mặt đất) theo class
Z_THRESHOLD = 0.25           # m
Z_IQR_MAX = 0.40             # m; thay đổi từ 0,20: trên data thật các lô sạch có IQR 0,12–0,43
Z_CROSS = 0.25               # m, lệch so với median các lô khác
# L-SIZE · audit_plan §2: median l/w/h chia kích thước điển hình, tỉ lệ box trong Bảng 4.3
SIZE_RATIO_THRESHOLD = 0.10  # |median/điển hình − 1|
SIZE_IQR_MAX = 0.25          # IQR của tỉ lệ từng box (tạm đặt, chờ P1 chốt trong audit_plan)
SIZE_CROSS = 0.10            # lệch tỉ lệ so với median các lô khác
SIZE_INSIDE_MIN = 0.60       # tỉ lệ box nằm trong Bảng 4.3 thấp hơn mức này là vượt ngưỡng
SIZE_INSIDE_CROSS = 0.20     # thấp hơn median các lô khác quá mức này
# L-XY · audit_plan §2: median (tâm điểm − tâm box) theo x, y
XY_MARGIN = 1.0              # m, nới mỗi phía của box khi lấy điểm
XY_GROUND_CLEAR = 0.2        # m, bỏ điểm thấp hơn mặt đất + 0,2 m
XY_MIN_POINTS = 10           # box ít điểm hơn thì bỏ qua
XY_THRESHOLD = 0.30          # m, độ dài vector median (dx, dy)
XY_IQR_MAX = 0.50            # m, IQR lớn nhất của dx và dy (tạm đặt, chờ P1 chốt)
XY_CROSS = 0.30              # m
# L-YAW · audit_plan §2
YAW_PCA_MIN_POINTS = 30      # chỉ tính box >= 30 điểm
YAW_PCA_ELONGATION = 1.5     # trị riêng lớn / nhỏ; vật gần tròn (người đi bộ) không cho hướng
YAW_PCA_THRESHOLD = 15.0     # độ, |median(yaw − trục PCA)| mod 180°
YAW_PCA_IQR_MAX = 20.0       # độ (tạm đặt, chờ P1 chốt)
YAW_PCA_CROSS = 15.0         # độ
YAW_FLIP_DEG = 135.0         # hai box coi là ngược hướng khi lệch yaw > 135°
YAW_CYCLIST_RADIUS = 8.0     # m, Car gần nhất của Cyclist
YAW_CAR_RADIUS = 10.0        # m, xe lân cận của Car
YAW_FLIP_RATIO = 0.50        # tỉ lệ box ngược hướng vượt mức này là vượt ngưỡng
YAW_FLIP_CROSS = 0.30        # cao hơn median các lô khác quá mức này
# Kích thước điển hình: Car theo README, class khác lấy điểm giữa Bảng 4.3
TYPICAL = {"Car": (4.42, 1.80, 1.55)}
TYPICAL.update({cls: tuple((lo + hi) / 2 for lo, hi in dims) for cls, dims in SIZES.items() if cls not in TYPICAL})


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----
# evidence["checks"] lists one dict per (class, metric). run() compares every check with the same
# check of the other lots before it decides the final flag; "flag" here is the lot-alone verdict.

def _median_iqr(values):
    q25, q50, q75 = np.percentile(np.asarray(values, dtype=float), (25, 50, 75))
    return float(q50), float(q75 - q25)


def _wrap90(deg):
    """Fold an angle in degrees to [−90°, 90°): axes have no head or tail."""
    return (deg + 90.0) % 180.0 - 90.0


def _axial_median_iqr(degs):
    """Median and IQR of axial angles (period 180°), centred on their circular mean so ±90° do not cancel."""
    doubled = np.radians(np.asarray(degs, dtype=float) * 2)
    centre = math.degrees(math.atan2(np.sin(doubled).sum(), np.cos(doubled).sum())) / 2
    med, iqr = _median_iqr([_wrap90(d - centre) for d in degs])
    return _wrap90(centre + med), iqr


def _tangential_shift(samples):
    """Least-squares lot shift (sx, sy) from the part of each offset across the sensor ray.

    samples: (box x, box y, offset x, offset y). LiDAR sees the near side of an object, which pulls the
    centroid toward the sensor along the ray; that bias has no component across the ray, so a shift
    measured across rays from boxes at several bearings is free of it. None when the bearings are too alike.
    """
    rows = []
    for x, y, ox, oy in samples:
        r = math.hypot(x, y)
        if r >= 1.0:
            tx, ty = -y / r, x / r
            rows.append((tx, ty, max(-1.5, min(1.5, ox * tx + oy * ty))))
    if len(rows) < MIN_CLASS_BOXES:
        return None
    t = np.array([(a, b) for a, b, _ in rows])
    c = np.array([v for _, _, v in rows])
    keep = np.ones(len(rows), bool)
    shift = None
    for _ in range(2):  # refit once without the boxes that disagree most (scattered box errors)
        normal = t[keep].T @ t[keep] / keep.sum()
        if np.linalg.eigvalsh(normal)[0] < 0.05:
            return None
        shift = np.linalg.solve(normal, t[keep].T @ c[keep] / keep.sum())
        resid = np.abs(c - t @ shift)
        keep = resid <= max(np.percentile(resid, 80), 0.05)
        if keep.sum() < MIN_CLASS_BOXES:
            break
    return float(shift[0]), float(shift[1])


def _ground(ctx, box):
    cache = ctx.__dict__.setdefault("_ground_cache", {})
    key = (box["frame"], box["box_id"])
    if key not in cache:
        cache[key] = ctx.ground_z(box)
    return cache[key]


def _near_points(ctx, box, margin=XY_MARGIN):
    """Points in the box footprint widened by `margin` on each side, above ground + XY_GROUND_CLEAR.

    Widened on purpose: points_in() of a box that is shifted or turned cuts the object, which pulls
    the centroid and the PCA axis back toward the wrong box and hides the error.
    """
    pts, u, v = ctx.footprint(box)
    ground = _ground(ctx, box)
    floor = (ground if ground is not None else base(box)) + XY_GROUND_CLEAR
    top = box["z"] + box["h"] / 2 + margin
    keep = (u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin) & (pts[:, 2] >= floor) & (pts[:, 2] <= top)
    return pts[keep]


def _angle_diff_deg(a, b):
    """Heading difference in degrees, 0–180 (head and tail count)."""
    return abs((a - b + math.pi) % math.tau - math.pi) * 180 / math.pi


def _check(metric, cls, n, value, spread, *, expected, threshold, spread_max, cross, mode, fix, vector=None):
    """mode abs: |value − expected| > threshold. above: value > threshold. below: value < threshold."""
    if mode == "abs":
        exceeds = abs(value - expected) > threshold
    elif mode == "above":
        exceeds = value > threshold
    else:
        exceeds = value < threshold
    check = {"metric": metric, "class": cls, "n": n, "median": round(value, 4),
             "iqr": None if spread is None else round(spread, 4), "expected": expected, "mode": mode,
             "nguong": threshold, "nguong_iqr": spread_max, "nguong_cheo": cross,
             "vuot_nguong": bool(exceeds), "trai_nho": spread is None or spread <= spread_max,
             "suggested_fix": fix}
    if vector is not None:
        check["vector"] = [round(vector[0], 4), round(vector[1], 4)]
    return check


def _result(lot_type, evidence, checks):
    evidence["checks"] = checks
    flag = any(c["vuot_nguong"] and c["trai_nho"] for c in checks)
    return {"flag": flag, "type": lot_type if flag else "L-NONE", "evidence": evidence}


def _by_class(lot):
    groups = {}
    for box in lot:
        groups.setdefault(box["label"], []).append(box)
    return groups


def batch_rule_z(lot, ctx):
    """L-Z: per class, median(base − ground) without boxes whose ground is None, IQR, and median base vs REF_BASE."""
    evidence, checks = {}, []
    for cls, group in _by_class(lot).items():
        if len(group) < MIN_CLASS_BOXES:
            continue
        key = cls.lower()
        median_base = statistics.median(base(b) for b in group)
        evidence[f"median_base_{key}"] = round(median_base, 3)
        evidence[f"n_{key}"] = len(group)
        if cls in REF_BASE:
            evidence[f"ref_{key}"] = REF_BASE[cls]
            evidence[f"lech_ref_{key}"] = round(median_base - REF_BASE[cls], 3)
        gaps = [base(b) - g for b in group if (g := _ground(ctx, b)) is not None]
        evidence[f"n_co_mat_dat_{key}"] = len(gaps)
        if len(gaps) < MIN_CLASS_BOXES:
            continue
        med, iqr = _median_iqr(gaps)
        checks.append(_check(f"dz_{key}", cls, len(gaps), med, iqr, expected=0.0, threshold=Z_THRESHOLD,
                             spread_max=Z_IQR_MAX, cross=Z_CROSS, mode="abs",
                             fix={"class": cls, "dz": round(-med, 3)}))
    return _result("L-Z", evidence, checks)


def batch_rule_size(lot, ctx):
    """L-SIZE: per class, median l/w/h over the typical size, and the share of boxes inside Table 4.3."""
    evidence, checks = {}, []
    for cls, group in _by_class(lot).items():
        if len(group) < MIN_CLASS_BOXES:
            continue
        key = cls.lower()
        ratios, spreads = {}, []
        for k, typical in zip("lwh", TYPICAL[cls]):
            med, iqr = _median_iqr([b[k] / typical for b in group])
            ratios[k] = med
            spreads.append(iqr)
            checks.append(_check(f"size_{k}_{key}", cls, len(group), med, iqr, expected=1.0,
                                 threshold=SIZE_RATIO_THRESHOLD, spread_max=SIZE_IQR_MAX, cross=SIZE_CROSS,
                                 mode="abs", fix={"class": cls, f"scale_{k}": round(1 / med, 3)}))
        inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls])) for b in group) / len(group)
        # spread = the widest l/w/h ratio IQR: boxes out of the table in both directions are no lot-wide scale
        checks.append(_check(f"inside_4_3_{key}", cls, len(group), inside, max(spreads), expected=1.0,
                             threshold=SIZE_INSIDE_MIN, spread_max=SIZE_IQR_MAX, cross=SIZE_INSIDE_CROSS, mode="below",
                             fix={"class": cls, **{f"scale_{k}": round(1 / r, 3) for k, r in ratios.items()}}))
        evidence[f"typical_{key}"] = [round(t, 3) for t in TYPICAL[cls]]
        evidence[f"ty_le_trong_bang_{key}"] = round(inside, 3)
    return _result("L-SIZE", evidence, checks)


def batch_rule_xy(lot, ctx):
    """L-XY: per class, median of (centroid of points in the 1 m-widened box − box centre) along x and y.

    Known bias: LiDAR sees the near side, so the centroid leans toward the sensor. It varies with bearing and
    yaw, so it shows up as a wide IQR (blocked by XY_IQR_MAX) and, if alike in every lot, as no cross-lot gap."""
    evidence, checks = {}, []
    for cls, group in _by_class(lot).items():
        if len(group) < MIN_CLASS_BOXES or cls in SKIP_ORIENT_CLASSES:
            continue
        offsets, samples = [], []
        for b in group:
            pts = _near_points(ctx, b)
            if len(pts) >= XY_MIN_POINTS:
                offsets.append((float(pts[:, 0].mean()) - b["x"], float(pts[:, 1].mean()) - b["y"]))
                samples.append((b["x"], b["y"], *offsets[-1]))
        key = cls.lower()
        evidence[f"n_du_diem_{key}"] = len(offsets)
        if len(offsets) < MIN_CLASS_BOXES:
            continue
        mdx, iqr_x = _median_iqr([o[0] for o in offsets])
        mdy, iqr_y = _median_iqr([o[1] for o in offsets])
        evidence[f"iqr_dx_{key}"], evidence[f"iqr_dy_{key}"] = round(iqr_x, 3), round(iqr_y, 3)
        tangential = _tangential_shift(samples)
        check = _check(f"xy_{key}", cls, len(offsets), math.hypot(mdx, mdy), max(iqr_x, iqr_y),
                       expected=0.0, threshold=XY_THRESHOLD, spread_max=XY_IQR_MAX, cross=XY_CROSS,
                       mode="above", vector=(mdx, mdy),
                       fix={"class": cls, "dx": round(mdx, 3), "dy": round(mdy, 3)})
        # Second opinion for the reviewer only, not a flag condition: on near-side-only test scenes it still
        # read 0.5 m, so it does not remove the near-side bias reliably. The IQR gate is what blocks that case.
        check["dich_tiep_tuyen"] = None if tangential is None else [round(v, 4) for v in tangential]
        checks.append(check)
    return _result("L-XY", evidence, checks)


def _pca_deviation_deg(ctx, box):
    """yaw − principal axis of the points, folded to (−90°, 90°]; None if too few points or no clear axis."""
    pts = _near_points(ctx, box)
    if len(pts) < YAW_PCA_MIN_POINTS:
        return None
    xy = pts[:, :2].astype(float) - pts[:, :2].mean(axis=0)
    evals, evecs = np.linalg.eigh(np.cov(xy.T))
    if evals[0] <= 0 or evals[1] / evals[0] < YAW_PCA_ELONGATION:
        return None
    axis = math.atan2(evecs[1, 1], evecs[0, 1])
    dev = (box["yaw"] - axis + math.pi / 2) % math.pi - math.pi / 2
    return math.degrees(dev)


def _flip_ratio(lot, ctx, target, radius, majority):
    """Share of `target` boxes that point > YAW_FLIP_DEG away from nearby Cars.

    majority=False: compare with the nearest Car. True: with most of the nearby Cars (needs >= 2).
    """
    flipped, counted = [], 0
    for b in (x for x in lot if x["label"] == target):
        cars = [o for o in ctx.neighbors(b, radius) if o["label"] == "Car"]
        if majority:
            if len(cars) < 2:
                continue
            opposite = sum(_angle_diff_deg(b["yaw"], o["yaw"]) > YAW_FLIP_DEG for o in cars)
            is_flipped = opposite > len(cars) / 2
        else:
            if not cars:
                continue
            near = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
            is_flipped = _angle_diff_deg(b["yaw"], near["yaw"]) > YAW_FLIP_DEG
        counted += 1
        if is_flipped:
            flipped.append(f"{b['frame']}:{b['box_id']}")
    return counted, flipped


def batch_rule_yaw(lot, ctx):
    """L-YAW: (a) yaw vs PCA axis of the points, mod 180°; (b) Cyclists opposite to the nearest Car within 8 m;
    (c) Cars opposite to most Cars within 10 m. (a) cannot see a 180° flip; (b) and (c) only see partial flips."""
    evidence, checks = {}, []
    for cls, group in _by_class(lot).items():
        if len(group) < MIN_CLASS_BOXES or cls in SKIP_ORIENT_CLASSES:
            continue
        devs = [d for b in group if (d := _pca_deviation_deg(ctx, b)) is not None]
        key = cls.lower()
        evidence[f"n_pca_{key}"] = len(devs)
        if len(devs) < MIN_CLASS_BOXES:
            continue
        med, iqr = _axial_median_iqr(devs)
        check = _check(f"yaw_pca_{key}", cls, len(devs), med, iqr, expected=0.0,
                       threshold=YAW_PCA_THRESHOLD, spread_max=YAW_PCA_IQR_MAX, cross=YAW_PCA_CROSS,
                       mode="abs", fix={"class": cls, "dyaw": round(-math.radians(med), 4),
                                        "dyaw_deg": round(-med, 1)})
        check["chu_ky"] = 180.0
        checks.append(check)
    for metric, target, radius, majority in (("flip_cyclist_vs_car", "Cyclist", YAW_CYCLIST_RADIUS, False),
                                             ("flip_car_vs_cars", "Car", YAW_CAR_RADIUS, True)):
        counted, flipped = _flip_ratio(lot, ctx, target, radius, majority)
        evidence[f"n_{metric}"] = counted
        if counted < MIN_CLASS_BOXES:
            continue
        evidence[f"box_{metric}"] = flipped[:20]
        checks.append(_check(metric, target, counted, len(flipped) / counted, None, expected=0.0,
                             threshold=YAW_FLIP_RATIO, spread_max=None, cross=YAW_FLIP_CROSS, mode="above",
                             fix={"class": target, "dyaw": round(math.pi, 4), "dyaw_deg": 180.0,
                                  "pham_vi": "chỉ các box ngược hướng (--only), mở box xác nhận trước"}))
    evidence["chua_kiem"] = ("Lật 180° cả lô: PCA chỉ biết trục (mod 180°) và (b), (c) so hướng giữa các box, "
                             "nên lô lật toàn bộ vẫn ra L-NONE. Ngược 180° bắt buộc xác nhận bằng camera.")
    return _result("L-YAW", evidence, checks)


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def _fix_from_others(check, other):
    """The correction that brings this lot to the median of the other lots (suggested_fix uses the reference)."""
    metric, med, cls = check["metric"], check["median"], check["class"]
    if metric.startswith("dz_"):
        return {"class": cls, "dz": round(other - med, 3)}
    if metric.startswith("size_") and med:
        return {"class": cls, f"scale_{metric.split('_')[1]}": round(other / med, 3)}
    if metric.startswith("xy_"):
        return {"class": cls, "dx": round(check["vector"][0] - other[0], 3),
                "dy": round(check["vector"][1] - other[1], 3)}
    if metric.startswith("yaw_pca_"):
        turn = _wrap90(other - med)
        return {"class": cls, "dyaw": round(math.radians(turn), 4), "dyaw_deg": round(turn, 1)}
    return None


def _cross_compare(check, others):
    """Annotate one check with the median of the same check in the other lots, and decide the final flag."""
    out = dict(check)
    if len(others) < CROSS_MIN_LOTS:
        out.update(median_cac_lo_khac=None, n_lo_khac=len(others), lech_cheo=None, lech_cheo_du=False)
    else:
        if "vector" in check:
            ox = statistics.median(o["vector"][0] for o in others)
            oy = statistics.median(o["vector"][1] for o in others)
            gap = math.hypot(check["vector"][0] - ox, check["vector"][1] - oy)
            out["median_cac_lo_khac"] = [round(ox, 4), round(oy, 4)]
        elif check.get("chu_ky"):
            other, _ = _axial_median_iqr([o["median"] for o in others])
            gap = abs(_wrap90(check["median"] - other))
            out["median_cac_lo_khac"] = round(other, 4)
        else:
            other = statistics.median(o["median"] for o in others)
            gap = {"abs": abs(check["median"] - other), "above": check["median"] - other,
                   "below": other - check["median"]}[check["mode"]]
            out["median_cac_lo_khac"] = round(other, 4)
        out.update(n_lo_khac=len(others), lech_cheo=round(gap, 4), lech_cheo_du=gap > check["nguong_cheo"])
        out["suggested_fix_theo_lo_khac"] = _fix_from_others(check, out["median_cac_lo_khac"])
    out["flag"] = bool(out["vuot_nguong"] and out["trai_nho"] and out["lech_cheo_du"])
    return out


def run(lots):
    """Pass 1 measures every lot; pass 2 flags a lot only against the other lots (see the thresholds above)."""
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    measured, flags, table = {}, [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        codes = {}
        for box in boxes:
            for rule_name, rule in box_rules:
                for code in rule(box, ctx):
                    flags.append((name, box["frame"], box["box_id"], box["label"], code, rule_name))
                    codes[code] = codes.get(code, 0) + 1
        results = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            results[rule_name] = result
        rates = {code: round(k / len(boxes), 3) for code, k in sorted(codes.items())} if boxes else {}
        measured[name] = (results, {"n_box": len(boxes), "ti_le_E": rates})
        table.extend(class_table(name, boxes))
        del ctx  # free the point clouds before the next lot

    report = []
    for name, (results, summary) in measured.items():
        entries, all_checks, all_evidence = [], {}, {}
        for rule_name, result in results.items():
            evidence = dict(result.get("evidence", {}))
            checks = evidence.pop("checks", None)
            all_evidence[rule_name] = evidence
            if checks is None:  # a rule without checks keeps its own verdict
                if result.get("flag"):
                    entries.append({"lot": name, "flag": True, "type": result["type"], "evidence": evidence,
                                    "rule": rule_name})
                continue
            judged = []
            for check in checks:
                others = [c for lot, (res, _) in measured.items() if lot != name
                          for c in res[rule_name]["evidence"].get("checks", ()) if c["metric"] == check["metric"]]
                judged.append(_cross_compare(check, others))
            all_checks[rule_name] = judged
            hits = [c for c in judged if c["flag"]]
            if hits:
                lot_type = {"batch_rule_z": "L-Z", "batch_rule_size": "L-SIZE", "batch_rule_xy": "L-XY",
                            "batch_rule_yaw": "L-YAW"}.get(rule_name, result["type"])
                if lot_type == "L-NONE":
                    lot_type = "L-OTHER"
                evidence.update(checks=judged, suggested_fix=[c["suggested_fix"] for c in hits], **summary)
                entries.append({"lot": name, "flag": True, "type": lot_type, "evidence": evidence, "rule": rule_name})
        for e in entries:  # a flagged lot still shows the numbers of its other rules
            e["evidence"]["cac_rule_khac"] = {r: dict(all_evidence[r], checks=all_checks.get(r, []))
                                              for r in all_evidence if r != e["rule"]}
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE",
                                   "evidence": dict(summary, checks=all_checks, rules=all_evidence)}])
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
