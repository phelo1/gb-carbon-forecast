"""Weather-feature ablation: rolling-origin backtest with and without Open-Meteo features.

    python scripts/weather_ablation.py            # fetches/caches weather, runs every variant, writes report
    python scripts/weather_ablation.py --budget 90  # stop after ~90 s; rerun to resume (per-day cache)

Variants (identical rows, identical folds):
  base          Forecaster v1 features only (no weather)
  wx_pit        + Open-Meteo Previous Runs forecasts, point-in-time (day1 for h<=18h, else day2)  [HONEST]
  wx_histfc     + Open-Meteo Historical Forecast API (stitched 0-6 h lead runs)  [ABLATION ONLY: optimistic]
  wx_reanalysis + ERA5 reanalysis, i.e. observed weather  [ABLATION ONLY: perfect-weather upper bound]

Only `wx_pit` can be adopted (ADR-0002, ADR-0005). The others size how much better weather
forecasts could ever help. Writes reports/weather-ablation-<date>.md.
"""
from __future__ import annotations

import argparse
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.agents.forecaster import FEATURES, QuantileBands, WEATHER_FEATURES, prepare  # noqa: E402
from gbcarbon.agents.rolling import BUCKETS, origin_days, predict_day, score  # noqa: E402
from gbcarbon.collectors import OpenMeteoCollector  # noqa: E402
from gbcarbon.features import WeatherAsOf  # noqa: E402
from gbcarbon.store import read_rows, write_rows  # noqa: E402

SOURCES = {"wx_pit": "previous_runs", "wx_histfc": "historical_forecast", "wx_reanalysis": "archive_90d"}
LABEL = {"base": "No weather (v1)", "wx_pit": "+ weather forecasts, point-in-time (Previous Runs)",
         "wx_histfc": "+ weather, Historical Forecast API (ablation only, short-lead, optimistic)",
         "wx_reanalysis": "+ weather, ERA5 reanalysis (ablation only, perfect weather)"}
CACHE = ROOT / "data" / "processed" / "ablation"


def weather_rows(name: str, start: date, end: date) -> list[dict]:
    try:
        return read_rows("open_meteo", name)
    except FileNotFoundError:
        wx = OpenMeteoCollector()
        fn = {"previous_runs": lambda: wx.previous_runs(start, end),
              "historical_forecast": lambda: wx.historical_forecast(start, end),
              "archive_90d": lambda: wx.archive(start, end)}[name]
        rows = fn()
        write_rows("open_meteo", name, rows)
        return rows


def attach(df: pd.DataFrame, wx: WeatherAsOf) -> pd.DataFrame:
    recs = [wx.as_of(ts.to_pydatetime(), T.to_pydatetime()) for ts, T in zip(df["ts_utc"], df["issued_utc"])]
    out = df.copy()
    w = pd.DataFrame.from_records(recs, index=df.index, columns=WEATHER_FEATURES).astype(float)
    for c in WEATHER_FEATURES:
        out[c] = w[c]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-train-days", type=int, default=28)
    ap.add_argument("--budget", type=float, default=1e9, help="seconds before pausing (resumable)")
    ap.add_argument("--variants", default="base,wx_pit,wx_histfc,wx_reanalysis")
    ap.add_argument("--bands", action="store_true", help="also score conformal band coverage (base vs wx_pit)")
    a = ap.parse_args()
    t0 = time.time()
    base = prepare(pd.read_csv(ROOT / "data/processed/features.csv", parse_dates=["issued_utc", "ts_utc"]))
    base = base.dropna(subset=["ci_last_obs"])
    start, end = base["issued_utc"].min().date(), base["ts_utc"].max().date()
    frames = {"base": base}
    CACHE.mkdir(parents=True, exist_ok=True)
    for v in a.variants.split(","):
        if v != "base":
            pk = CACHE / f"frame_{v}.pkl"
            if pk.exists():
                frames[v] = pd.read_pickle(pk)
                continue
            wx = WeatherAsOf(weather_rows(SOURCES[v], start, end))
            assert wx.point_in_time == (v == "wx_pit"), v
            frames[v] = attach(base, wx)
            frames[v].to_pickle(pk)
    print(f"features ready in {time.time() - t0:.0f}s", flush=True)
    days = origin_days(base, a.min_train_days)
    jobs = [(v, d, "point") for v in frames for d in days]
    if a.bands:
        jobs += [(v, d, "band") for v in ("base", "wx_pit") if v in frames for d in days]
    done = 0
    for v, d, kind in jobs:
        f = CACHE / f"{kind}_{v}_{pd.Timestamp(d):%Y%m%d}.csv"
        if f.exists():
            done += 1
            continue
        if time.time() - t0 > a.budget:
            print(f"paused: {done}/{len(jobs)} folds cached; rerun to resume")
            return 3
        df, feats = frames[v], FEATURES + (WEATHER_FEATURES if v != "base" else [])
        if kind == "point":
            out = predict_day(df, d, feats)[["issued_utc", "ts_utc", "horizon_h", "y_ci", "pred_model"]]
        else:
            day = df["issued_utc"].dt.floor("D")
            test = df[day == d].copy()
            lo, hi = QuantileBands(calib_days=7, features=feats).fit(df[df["ts_utc"] <= d]).predict(test)
            out = test[["issued_utc", "ts_utc", "horizon_h", "y_ci"]].assign(lo=lo, hi=hi)
        out.to_csv(f, index=False)
        done += 1
    report(frames, days, a)
    return 0


def load(kind: str, v: str, days) -> pd.DataFrame:
    return pd.concat([pd.read_csv(CACHE / f"{kind}_{v}_{pd.Timestamp(d):%Y%m%d}.csv",
                                  parse_dates=["issued_utc", "ts_utc"]) for d in days])


def report(frames, days, a) -> None:
    res = {v: load("point", v, days) for v in frames}
    sc = {v: score(r) for v, r in res.items()}
    sc2 = {v: score(r, window_slots=4) for v, r in res.items()}
    sc8 = {v: score(r, window_slots=16) for v, r in res.items()}
    b = sc["base"]
    n_days = len(days)
    lines = [f"# Weather-feature ablation {datetime.now(timezone.utc):%Y-%m-%d}", "",
             f"Rolling origin, {n_days} test days ({pd.Timestamp(days[0]):%Y-%m-%d} to {pd.Timestamp(days[-1]):%Y-%m-%d}), "
             f"{b['n']:,} scored half-hours per variant, identical rows and folds. LightGBM v1 hyper-parameters unchanged.", "",
             "Weather: Open-Meteo, 5 GB points (North Sea offshore, Scottish onshore, southern solar, Midlands, London);",
             "wind speed at 100 m, shortwave radiation, 2 m temperature, plus mean wind and mean temperature.", "",
             "**Only the point-in-time row is eligible for adoption.** The two rows marked *ablation only* use weather",
             "that was not knowable 24 h ahead and size the ceiling, not the product (ADR-0002, ADR-0005).", "",
             "## MAE by horizon (gCO2/kWh) and window regret", "",
             "| Variant | " + " | ".join(f"MAE {lo}-{hi}h" for lo, hi in BUCKETS)
             + " | MAE all | Δ vs base | 2h regret | 4h regret | 8h regret |",
             "|---|" + "---|" * (len(BUCKETS) + 5)]
    for v, s in sc.items():
        delta = "" if v == "base" else f"{(s['mae'] - b['mae']) / b['mae']:+.1%}"
        lines.append(f"| {LABEL[v]} | " + " | ".join(f"{s[f'mae_{lo}_{hi}h']:.2f}" for lo, hi in BUCKETS)
                     + f" | **{s['mae']:.2f}** | {delta} | {sc2[v]['regret']:.2f} | **{s['regret']:.2f}** | {sc8[v]['regret']:.2f} |")
    # per-week and wind-regime breakdown, base vs honest
    lines += ["", "## By week (MAE all horizons)", "", "| Week starting | " + " | ".join(LABEL[v].split(" (")[0] if v == "base" else v for v in res) + " |",
              "|---|" + "---|" * len(res)]
    wk = {v: r.assign(err=(r.pred_model - r.y_ci).abs(), wk=r.issued_utc.dt.tz_localize(None).dt.to_period("W-SUN").dt.start_time)
          .groupby("wk")["err"].mean() for v, r in res.items()}
    for w in wk["base"].index:
        lines.append(f"| {w:%Y-%m-%d} | " + " | ".join(f"{wk[v].get(w, float('nan')):.1f}" for v in res) + " |")
    if "wx_pit" in frames:
        f = frames["wx_pit"]
        daily_wind = f.groupby(f["ts_utc"].dt.floor("D"))["wx_wind_mean"].mean()
        thr = daily_wind.median()
        lines += ["", f"## By wind regime (target day's mean forecast 100 m wind at the two wind points; split at the median, {thr:.0f} km/h)", "",
                  "| Variant | Low-wind days MAE | High-wind days MAE |", "|---|---|---|"]
        for v, r in res.items():
            hi = r["ts_utc"].dt.floor("D").map(daily_wind) > thr
            e = (r.pred_model - r.y_ci).abs()
            lines.append(f"| {LABEL[v]} | {e[~hi].mean():.2f} | {e[hi].mean():.2f} |")
    if a.bands and all((CACHE / f"band_{v}_{pd.Timestamp(days[-1]):%Y%m%d}.csv").exists() for v in ("base", "wx_pit")):
        lines += ["", "## 80% conformal band (CQR, 7-day calibration)", "",
                  "| Variant | Coverage | Mean width | Worst week coverage |", "|---|---|---|---|"]
        for v in ("base", "wx_pit"):
            r = load("band", v, days)
            inside = (r.y_ci >= r.lo) & (r.y_ci <= r.hi)
            wkc = inside.groupby(r.issued_utc.dt.tz_localize(None).dt.to_period("W-SUN")).mean()
            lines.append(f"| {LABEL[v]} | {inside.mean():.1%} | {(r.hi - r.lo).mean():.1f} | {wkc.min():.1%} |")
    pit = sc.get("wx_pit")
    if pit:
        adopt = pit["mae"] < b["mae"] or pit["regret"] < b["regret"]
        lines += ["", "## Verdict", "",
                  f"Point-in-time weather: MAE {pit['mae']:.2f} vs {b['mae']:.2f} ({(pit['mae'] - b['mae']) / b['mae']:+.1%}), "
                  f"4h regret {pit['regret']:.2f} vs {b['regret']:.2f}. Adoption rule (ADR-0005): adopt if it lowers MAE or 4h window regret. "
                  f"**{'Adopted' if adopt else 'Not adopted'}.**"]
    out = ROOT / "reports" / f"weather-ablation-{datetime.now(timezone.utc):%Y-%m-%d}.md"
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    raise SystemExit(main())
