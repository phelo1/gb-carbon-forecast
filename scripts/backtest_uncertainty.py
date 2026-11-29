"""Rolling-origin backtest of the P10-P90 bands. Writes reports/uncertainty-<date>.md.

Same protocol as scripts/backtest.py (train on everything observed before day d, forecast day d).
Compares raw LightGBM quantile regression with the conformally calibrated version: an 80% band
should contain the actual ~80% of the time, and be as narrow as possible while doing so.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.agents.forecaster import QuantileBands, prepare  # noqa: E402

BUCKETS = [(0, 6), (6, 12), (12, 24)]
VARIANTS = {
    "raw": ("LightGBM quantile (raw)", dict(conformal=False)),
    "cqr7": ("Conformal, 7-day calibration", dict(calib_days=7)),
    "cqr14": ("Conformal, 14-day calibration", dict(calib_days=14)),
    "cqr3": ("Conformal, 3-day calibration", dict(calib_days=3)),
    "cqr21": ("Conformal, 21-day calibration", dict(calib_days=21)),
}


def pinball(y, q, a):
    d = y - q
    return np.mean(np.maximum(a * d, (a - 1) * d))


def interval_score(y, lo, hi, alpha=0.2):
    """Winkler/interval score: width plus a penalty for each miss. Lower is better."""
    return np.mean((hi - lo) + (2 / alpha) * (lo - y) * (y < lo) + (2 / alpha) * (y - hi) * (y > hi))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-train-days", type=int, default=28)
    ap.add_argument("--step", type=int, default=1, help="test every n-th day")
    a = ap.parse_args()
    df = prepare(pd.read_csv(ROOT / "data/processed/features.csv", parse_dates=["issued_utc", "ts_utc"]))
    df = df.dropna(subset=["ci_last_obs"])
    df["day"] = df["issued_utc"].dt.floor("D")
    days = sorted(df["day"].unique())[a.min_train_days::a.step]
    out = []
    for d in days:
        train = df[df["ts_utc"] <= d]
        test = df[df["day"] == d].copy()
        for name, kw in VARIANTS.items():
            lo, hi = QuantileBands(**kw[1]).fit(train).predict(test)
            test[f"lo_{name}"], test[f"hi_{name}"] = lo, hi
        out.append(test)
        print(f"{pd.Timestamp(d):%Y-%m-%d} done", flush=True)
    res = pd.concat(out)
    y = res["y_ci"].to_numpy()

    lines = [f"# Uncertainty backtest {datetime.now(timezone.utc):%Y-%m-%d}", "",
             f"Rolling origin, {len(days)} test days ({res['day'].min():%Y-%m-%d} to {res['day'].max():%Y-%m-%d}), "
             f"{len(res):,} scored half-hours. Target: an 80% band (P10 to P90) that contains the actual "
             "80% of the time. Point-in-time features only (ADR-0002).", "",
             "| Band | Coverage | Mean width (gCO2/kWh) | Interval score | Pinball P10 | Pinball P90 |",
             "|---|---|---|---|---|---|"]
    for name, (label, _) in VARIANTS.items():
        lo, hi = res[f"lo_{name}"].to_numpy(), res[f"hi_{name}"].to_numpy()
        cov = np.mean((y >= lo) & (y <= hi))
        lines.append(f"| {label} | {cov:.1%} | {np.mean(hi - lo):.1f} | {interval_score(y, lo, hi):.1f} | "
                     f"{pinball(y, lo, 0.1):.2f} | {pinball(y, hi, 0.9):.2f} |")
    lines += ["", "## Coverage by horizon (14-day conformal band)", "",
              "| Horizon | Coverage | Mean width |", "|---|---|---|"]
    for lo_h, hi_h in BUCKETS:
        m = res[(res.horizon_h > lo_h) & (res.horizon_h <= hi_h)]
        c = np.mean((m.y_ci >= m.lo_cqr14) & (m.y_ci <= m.hi_cqr14))
        lines.append(f"| {lo_h}-{hi_h}h | {c:.1%} | {np.mean(m.hi_cqr14 - m.lo_cqr14):.1f} |")
    wk = res.groupby(res["day"].dt.tz_localize(None).dt.to_period("W") if res["day"].dt.tz is not None else res["day"].dt.to_period("W"))
    lines += ["", "## Coverage by week (14-day conformal band)", "", "| Week starting | Coverage |", "|---|---|"]
    for w, g in wk:
        c = np.mean((g.y_ci >= g.lo_cqr14) & (g.y_ci <= g.hi_cqr14))
        lines.append(f"| {w.start_time:%Y-%m-%d} | {c:.1%} |")
    lines += ["", "## Why this matters for the recommender", "",
              "A 4h charging window whose P90 is still below the next-best window's P10 is a confident pick;",
              "overlapping bands mean the choice is close and price should decide. forecast/latest.md shows",
              "the band next to every half-hour so a user can see when the forecast is unsure."]
    p = ROOT / "reports" / f"uncertainty-{datetime.now(timezone.utc):%Y-%m-%d}.md"
    p.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
