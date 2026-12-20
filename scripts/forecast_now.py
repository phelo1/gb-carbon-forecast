"""Live run: train on recent history, forecast the next 24h, recommend load windows.

    python scripts/forecast_now.py --region C --loads 2,4,8
Writes forecast/latest.json and forecast/latest.md.

This is a sequential run script, not a general orchestrator: it calls each collector in a fixed
order, retrains, predicts and writes the files. Optional sources (weather, prices, bands) are
wrapped so a failure degrades the output and is recorded in the run log instead of killing the
run. Scheduling is done by GitHub Actions (.github/workflows/forecast.yml).

Weather (ADR-0005): training rows use Open-Meteo Previous Runs forecasts (point-in-time); the live
issue uses the Open-Meteo forecast API, falling back to Previous Runs if it is rate limited, and
to the no-weather v1 model if both fail.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.agents.forecaster import (FEATURES, WEATHER_FEATURES, Forecaster,  # noqa: E402
                                        QuantileBands, prepare)
from gbcarbon.agents.adaptive import load_state, update_state, widen  # noqa: E402
from gbcarbon.agents.recommender import best_window  # noqa: E402
from gbcarbon.collectors import (CarbonIntensityCollector, OctopusAgileCollector,  # noqa: E402
                                 OpenMeteoCollector, forecast_vintages)
from gbcarbon.collectors.octopus import REGIONS  # noqa: E402
from gbcarbon.features import Vintages, WeatherAsOf, build_asof_table  # noqa: E402

UK = "Europe/London"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--train-days", type=int, default=45)
    ap.add_argument("--region", default="C", choices=sorted(REGIONS))
    ap.add_argument("--loads", default="2,4,8", help="load lengths in hours")
    a = ap.parse_args()
    log: dict = {"sources": {}}
    now = datetime.now(timezone.utc)
    T = now.replace(minute=0 if now.minute < 30 else 30, second=0, microsecond=0)
    start = T - timedelta(days=a.train_days)

    ci = CarbonIntensityCollector()
    hist = ci.history(start - timedelta(days=8), T + timedelta(minutes=30))
    actuals = {datetime.fromisoformat(r["ts_utc"]): float(r["ci_actual"]) for r in hist if r["ci_actual"] is not None}
    log["sources"]["carbon_intensity"] = len(actuals)
    wind_rows = forecast_vintages("WINDFOR", start - timedelta(days=2), T + timedelta(minutes=1))
    ndf_rows = forecast_vintages("NDF", start - timedelta(days=2), T + timedelta(minutes=1))
    log["sources"]["elexon_windfor"], log["sources"]["elexon_ndf"] = len(wind_rows), len(ndf_rows)
    wind, demand = Vintages(wind_rows), Vintages(ndf_rows)

    wx_train, wx_live = weather(start, T, log)
    feats = FEATURES + (WEATHER_FEATURES if wx_train and wx_live else [])
    if not (wx_train and wx_live):
        wx_train = wx_live = None

    issues = [start + timedelta(hours=h) for h in range(a.train_days * 24)]
    train = prepare(pd.DataFrame(build_asof_table(actuals, issues, wind, demand, weather=wx_train)))
    T_obs = max(t for t in actuals if t <= T)
    if T - T_obs > timedelta(hours=12):  # upstream outage: keep the last published forecast instead of a broken one
        print(f"Carbon Intensity API data stale since {T_obs.isoformat()}; not publishing a new forecast.")
        return 0
    if T - T_obs > timedelta(hours=3):  # upstream actuals stalled: anchor on NESO's own estimate for the gap
        for r in hist:
            t = datetime.fromisoformat(r["ts_utc"])
            if t > T_obs and t <= T and r.get("ci_forecast") is not None:
                actuals[t] = float(r["ci_forecast"])
        T_obs = max(t for t in actuals if t <= T)
        log["actuals_stalled"] = "anchored on NESO forecast for the gap"  # actuals lag a little; issue from the last observed slot
    live = prepare(pd.DataFrame(build_asof_table(actuals, [T_obs], wind, demand, require_target=False,
                                                 weather=wx_live)))
    live = live[pd.to_datetime(live["ts_utc"]) > pd.Timestamp(T)]
    live["ci_pred"] = Forecaster(feats).fit(train).predict(live).round(1)
    try:  # 80% band; optional, so a failure here never blocks the point forecast
        train["ts_utc"], train["issued_utc"] = pd.to_datetime(train["ts_utc"]), pd.to_datetime(train["issued_utc"])
        lo, hi = QuantileBands(calib_days=7, features=feats).fit(train).predict(live)
        state_path = ROOT / "forecast" / "band_state.json"
        state = load_state(state_path)
        try:  # score the previously published bands against actuals that have arrived since
            prev = json.loads((ROOT / "forecast" / "latest.json").read_text())["forecast"]
            state = update_state(state, prev, {t.isoformat(): v for t, v in actuals.items()})
        except Exception as e:
            log["band_state_update"] = f"skipped: {str(e)[:100]}"
        d = state["delta"]
        pairs = [widen(float(a_), float(b_), d) for a_, b_ in zip(lo, hi)]
        live["ci_p10"], live["ci_p90"] = [round(p_[0], 1) for p_ in pairs], [round(p_[1], 1) for p_ in pairs]
        state_path.write_text(json.dumps(state, indent=1))
        log["bands"] = f"ok (adaptive offset {d:+.1f} gCO2/kWh)"
    except Exception as e:
        live["ci_p10"] = live["ci_p90"] = None
        log["bands"] = f"failed: {str(e)[:120]}"

    neso = {r["ts_utc"]: r["ci_forecast"] for r in ci.forecast_48h(T)}
    live["ci_neso"] = live["ts_utc"].map(neso)
    try:
        prices = {r["ts_utc"]: r["price_p_kwh"] for r in
                  OctopusAgileCollector().rates(T, T + timedelta(hours=25), a.region)}
        live["price_p_kwh"] = live["ts_utc"].map(prices)
        log["sources"]["octopus_agile"] = len(prices)
    except Exception as e:  # prices are optional; carbon-only recommendation still works
        live["price_p_kwh"] = None
        log["sources"]["octopus_agile"] = f"failed: {str(e)[:120]}"

    slots = [{"ts_utc": r.ts_utc, "ci": r.ci_pred,
              "price": None if pd.isna(r.price_p_kwh) else float(r.price_p_kwh)} for r in live.itertuples()]
    priced = [s for s in slots if s["price"] is not None]
    recs = {}
    for h in [float(x) for x in a.loads.split(",")]:
        if len(slots) < max(1, int(round(h * 2))):  # short forecast horizon: skip this load, do not crash the run
            log.setdefault("skipped_loads", []).append(f"{h:g}h: only {len(slots)} slots")
            continue
        recs[f"{h:g}h"] = {
            "cleanest": best_window(slots, h, w_carbon=1.0, w_price=0.0),
            "balanced": best_window(priced, h) if len(priced) >= h * 2 else None,
        }

    out = {"issued_utc": T.isoformat(), "region": f"{a.region} ({REGIONS[a.region]})",
           "model": "Forecaster v1 (LightGBM, residual on last observation)"
                    + (" + Open-Meteo weather" if wx_live else " (no weather: source unavailable)")
                    + " + 80% conformal band",
           "recommendations": recs, "run": log,
           "forecast": live[["ts_utc", "horizon_h", "ci_pred", "ci_p10", "ci_p90", "ci_neso", "price_p_kwh"]].to_dict("records")}
    d = ROOT / "forecast"
    d.mkdir(exist_ok=True)
    (d / "latest.json").write_text(json.dumps(out, indent=1, default=str))
    (d / "latest.md").write_text(render_md(out))
    print(render_md(out))
    return 0


def weather(start: datetime, T: datetime, log: dict):
    """(training WeatherAsOf, live WeatherAsOf); either is None if its source failed."""
    wx = OpenMeteoCollector()
    train = live = None
    try:  # point-in-time archive of past forecasts for the training window
        rows = wx.previous_runs(start.date() - timedelta(days=1), T.date())
        train = WeatherAsOf(rows)
        log["sources"]["open_meteo_previous_runs"] = len(rows)
    except Exception as e:
        log["sources"]["open_meteo_previous_runs"] = f"failed: {str(e)[:120]}"
    try:  # the live forecast, as published now
        rows = wx.forecast(days=3)
        live = WeatherAsOf(rows)
        log["sources"]["open_meteo_forecast"] = len(rows)
    except Exception as e:
        log["sources"]["open_meteo_forecast"] = f"failed: {str(e)[:120]}"
        try:  # same forecasts at fixed lead (day1/day2), still published before T
            rows = wx.previous_runs(past_days=1, forecast_days=3)
            live = WeatherAsOf(rows)
            log["sources"]["open_meteo_forecast_fallback_previous_runs"] = len(rows)
        except Exception as e2:
            log["sources"]["open_meteo_forecast_fallback_previous_runs"] = f"failed: {str(e2)[:120]}"
    log["weather"] = "on" if train and live else "off (v1 features only)"
    return train, live


def uk(ts: str) -> str:
    return pd.Timestamp(ts).tz_convert(UK).strftime("%a %H:%M")


def render_md(o: dict) -> str:
    lines = [f"# GB carbon forecast, issued {uk(o['issued_utc'])} UK time", "",
             f"Prices: Octopus Agile, region {o['region']}. Model: {o['model']}.", "",
             "## When to run heavy loads", "",
             "| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |",
             "|---|---|---|---|---|---|"]
    for k, r in o["recommendations"].items():
        c, b = r["cleanest"], r["balanced"]
        end = lambda w: uk((pd.Timestamp(w["end_slot_utc"]) + pd.Timedelta(minutes=30)).isoformat())  # noqa: E731
        bc = f"{uk(b['start_utc'])} to {end(b)} | {b['avg_ci']} | {b['avg_price']}" if b else "no prices yet | | "
        lines.append(f"| {k} | {uk(c['start_utc'])} to {end(c)} | {c['avg_ci']} | {bc} |")
    lines += ["", "## Next 24 hours", "",
              "80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).", "",
              "| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |", "|---|---|---|---|---|"]
    for r in o["forecast"]:
        p = "" if r["price_p_kwh"] is None or pd.isna(r["price_p_kwh"]) else r["price_p_kwh"]
        n = "" if r["ci_neso"] is None or pd.isna(r["ci_neso"]) else int(r["ci_neso"])
        lo, hi = r.get("ci_p10"), r.get("ci_p90")
        band = "" if lo is None or pd.isna(lo) else f"{lo:.0f} to {hi:.0f}"
        lines.append(f"| {uk(r['ts_utc'])} | {r['ci_pred']} | {band} | {n} | {p} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
