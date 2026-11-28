"""Build the fixed backtest slice and baseline score used by the CI regression gate.

    python scripts/make_gate_slice.py                  # rewrite tests/fixtures/gate_slice.csv.gz
    python scripts/make_gate_slice.py --baseline-only  # re-score the committed slice, update gate_baseline.json

The slice is 24 days of the point-in-time feature table (weather included, ADR-0005), thinned
to 4 issues a day so CI runs in seconds. Re-baselining is a deliberate act: do it in the same
commit as the model change that justifies it, and say why in the commit message.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.agents.forecaster import FEATURES, WEATHER_FEATURES  # noqa: E402
from gbcarbon.agents.rolling import gate_score  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
START, END = "2026-10-28", "2026-11-21"   # issues in [START, END)
ISSUE_HOURS = (0, 6, 12, 18)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline-only", action="store_true")
    a = ap.parse_args()
    FIX.mkdir(parents=True, exist_ok=True)
    if not a.baseline_only:
        src = ROOT / "data/processed/ablation/frame_wx_pit.pkl"  # features.csv + point-in-time weather
        df = pd.read_pickle(src)
        df = df[(df.issued_utc >= pd.Timestamp(START, tz="UTC")) & (df.issued_utc < pd.Timestamp(END, tz="UTC"))
                & df.issued_utc.dt.hour.isin(ISSUE_HOURS)]
        cols = ["issued_utc", "ts_utc", "horizon_h", "hour", "dow", "month", "ci_last_obs", "ci_lag_24h",
                "ci_lag_168h", "wind_fc_mw", "demand_fc_mw"] + WEATHER_FEATURES + ["y_ci"]
        df = df[cols]
        num = df.select_dtypes("number").columns
        df[num] = df[num].round(2)
        df.to_csv(FIX / "gate_slice.csv.gz", index=False, date_format="%Y-%m-%dT%H:%M:%S%z")
        print(f"{len(df)} rows -> tests/fixtures/gate_slice.csv.gz")
    df = pd.read_csv(FIX / "gate_slice.csv.gz", parse_dates=["issued_utc", "ts_utc"])
    s = {"with_weather": gate_score(df, FEATURES + WEATHER_FEATURES), "no_weather": gate_score(df, FEATURES)}
    base = {"slice": f"issues {START} to {END} (exclusive), hours {list(ISSUE_HOURS)} UTC; last 4 days scored",
            "mae_tolerance": 0.05, **{k: {m: round(v, 3) for m, v in d.items()} for k, d in s.items()}}
    (FIX / "gate_baseline.json").write_text(json.dumps(base, indent=1) + "\n")
    print(json.dumps(base, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
