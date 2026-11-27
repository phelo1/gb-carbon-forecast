"""Rolling-origin backtest of the forecaster vs baselines. Writes reports/backtest-<date>.md.

Train on every issue before day d, forecast all issues on day d, step a day. Scores on identical
rows: MAE by horizon bucket, skill vs persistence, and 4h-load window regret.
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
from gbcarbon.agents.forecaster import FEATURES, Forecaster, prepare  # noqa: E402

BUCKETS = [(0, 6), (6, 12), (12, 24)]


def window_regret(g: pd.DataFrame, col: str, n: int = 8) -> float | None:
    """Avg actual CI of the n-slot window chosen by `col`, minus the best achievable window."""
    g = g.sort_values("ts_utc")
    if len(g) < n:
        return None
    y = g["y_ci"].to_numpy()
    p = g[col].to_numpy()
    roll = lambda a: np.convolve(a, np.ones(n), "valid") / n  # noqa: E731
    return float(roll(y)[np.argmin(roll(p))] - roll(y).min())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-train-days", type=int, default=28)
    a = ap.parse_args()
    df = prepare(pd.read_csv(ROOT / "data/processed/features.csv", parse_dates=["issued_utc", "ts_utc"]))
    df = df.dropna(subset=["ci_last_obs"])
    df["day"] = df["issued_utc"].dt.floor("D")
    days = sorted(df["day"].unique())
    preds = []
    for d in days[a.min_train_days:]:
        train = df[df["ts_utc"] <= d]          # targets fully observed before the test day starts
        test = df[df["day"] == d].copy()
        test["pred_model"] = Forecaster().fit(train).predict(test)
        preds.append(test)
    res = pd.concat(preds)
    res["pred_persist24"] = res["ci_lag_24h"].fillna(res["ci_last_obs"])
    res["pred_last_obs"] = res["ci_last_obs"]
    models = {"Forecaster v1 (LightGBM)": "pred_model", "Persistence 24h": "pred_persist24",
              "Last observation": "pred_last_obs"}

    lines = [f"# Backtest {datetime.now(timezone.utc):%Y-%m-%d}", "",
             f"Rolling origin, {len(days) - a.min_train_days} test days "
             f"({res['day'].min():%Y-%m-%d} to {res['day'].max():%Y-%m-%d}), "
             f"{res['issued_utc'].nunique()} hourly issues, {len(res):,} scored half-hours. "
             "Point-in-time features only (ADR-0002).", "",
             "## MAE by horizon (gCO2/kWh)", "",
             "| Model | " + " | ".join(f"{lo}-{hi}h" for lo, hi in BUCKETS) + " | All |",
             "|---|" + "---|" * (len(BUCKETS) + 1)]
    summary = {}
    for name, col in models.items():
        cells = []
        for lo, hi in BUCKETS:
            m = res[(res.horizon_h > lo) & (res.horizon_h <= hi)]
            cells.append(f"{(m[col] - m.y_ci).abs().mean():.1f}")
        allm = (res[col] - res.y_ci).abs().mean()
        summary[name] = allm
        lines.append(f"| {name} | " + " | ".join(cells) + f" | {allm:.1f} |")
    skill = 1 - summary["Forecaster v1 (LightGBM)"] / summary["Persistence 24h"]
    lines += ["", f"Skill vs 24h persistence: **{skill:.0%}**", "",
              "## 4-hour load window regret (gCO2/kWh)", "",
              "For each issue, pick the cleanest 4h block in the next 24h by forecast; regret is how much",
              "dirtier it really was than the true best block. Lower is better; 0 is perfect.", "",
              "| Model | Mean regret | Picked the true best block |", "|---|---|---|"]
    for name, col in models.items():
        r = res.groupby("issued_utc").apply(lambda g: window_regret(g, col), include_groups=False).dropna()
        lines.append(f"| {name} | {r.mean():.1f} | {(r < 1e-9).mean():.0%} |")
    imp = Forecaster().fit(df).model.feature_importances_
    lines += ["", "## Feature importance (split count, model trained on all data)", ""]
    lines += [f"- {f}: {i}" for f, i in sorted(zip(FEATURES, imp), key=lambda x: -x[1])]
    lines += ["", "## Not yet compared", "",
              "NESO's own 24h-ahead forecast: its vintages are only archived from 2026-11-27 by our hourly",
              "snapshot Action. The head-to-head is added once ~60 days accumulate (docs/eval-plan.md)."]
    out = ROOT / "reports" / f"backtest-{datetime.now(timezone.utc):%Y-%m-%d}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
