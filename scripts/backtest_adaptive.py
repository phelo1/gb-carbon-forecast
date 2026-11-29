"""Online adaptive conformal on top of the 7-day CQR band (ADR-0007).

After each test day we see how often the band missed and nudge a carried additive offset
`delta` (gCO2/kWh) added to the band half-widths: delta += gamma * (miss_rate - 0.2) * scale.
Only past days are used when scoring a day, so it stays point-in-time.
"""
from __future__ import annotations
import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.agents.forecaster import QuantileBands, prepare  # noqa: E402

GAMMAS = [0.0, 0.5, 1.0, 2.0]
SCALE = 100.0  # gCO2/kWh per unit of miss-rate error

def iscore(y, lo, hi, a=0.2):
    return np.mean((hi - lo) + (2 / a) * (lo - y) * (y < lo) + (2 / a) * (y - hi) * (y > hi))

def main():
    df = prepare(pd.read_csv(ROOT / "data/processed/features.csv", parse_dates=["issued_utc", "ts_utc"]))
    df = df.dropna(subset=["ci_last_obs"])
    df["day"] = df["issued_utc"].dt.floor("D")
    days = sorted(df["day"].unique())[28:]
    delta = {g: 0.0 for g in GAMMAS}
    rows = []
    for d in days:
        train = df[df["ts_utc"] <= d]
        test = df[df["day"] == d]
        lo, hi = QuantileBands(calib_days=7).fit(train).predict(test)
        y = test["y_ci"].to_numpy()
        for g in GAMMAS:
            l, h = np.maximum(lo - delta[g], 0), hi + delta[g]
            miss = 1 - np.mean((y >= l) & (y <= h))
            rows.append(dict(day=d, g=g, cov=1 - miss, width=np.mean(h - l), iscore=iscore(y, l, h), n=len(y), delta=delta[g]))
            delta[g] = float(np.clip(delta[g] + g * (miss - 0.2) * SCALE, -30, 150))
        print(f"{pd.Timestamp(d):%Y-%m-%d}", flush=True)
    r = pd.DataFrame(rows)
    out = ["# Online adaptive conformal backtest " + f"{datetime.now(timezone.utc):%Y-%m-%d}", "",
           f"{r.day.nunique()} test days, offset clipped to [-30, 150] gCO2/kWh.", "",
           "| gamma | Coverage | Mean width | Interval score | Worst-day coverage |", "|---|---|---|---|---|"]
    for g, x in r.groupby("g"):
        w = x.n / x.n.sum()
        out.append(f"| {g} | {(x['cov']*w).sum():.1%} | {(x.width*w).sum():.1f} | {(x.iscore*w).sum():.1f} | {x['cov'].min():.0%} |")
    p = ROOT / "reports" / f"adaptive-{datetime.now(timezone.utc):%Y-%m-%d}.md"
    p.write_text("\n".join(out) + "\n"); print("\n".join(out))

main()
