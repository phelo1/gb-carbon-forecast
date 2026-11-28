"""Live run: train on recent history, forecast the next 24h, recommend load windows.

    python scripts/forecast_now.py --region C --loads 2,4,8
Writes forecast/latest.json and forecast/latest.md. This is the orchestrator for a live run:
each collector is called in turn, a failing optional source (prices) degrades the output
rather than killing it, and the run report records what happened.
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
from gbcarbon.agents.forecaster import Forecaster, prepare  # noqa: E402
from gbcarbon.agents.recommender import best_window  # noqa: E402
from gbcarbon.collectors import (CarbonIntensityCollector, OctopusAgileCollector,  # noqa: E402
                                 forecast_vintages)
from gbcarbon.collectors.octopus import REGIONS  # noqa: E402
from gbcarbon.features import Vintages, build_asof_table  # noqa: E402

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

    issues = [start + timedelta(hours=h) for h in range(a.train_days * 24)]
    train = prepare(pd.DataFrame(build_asof_table(actuals, issues, wind, demand)))
    T_obs = max(t for t in actuals if t <= T)  # actuals lag a little; issue from the last observed slot
    live = prepare(pd.DataFrame(build_asof_table(actuals, [T_obs], wind, demand, require_target=False)))
    live = live[pd.to_datetime(live["ts_utc"]) > pd.Timestamp(T)]
    live["ci_pred"] = Forecaster().fit(train).predict(live).round(1)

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
        recs[f"{h:g}h"] = {
            "cleanest": best_window(slots, h, w_carbon=1.0, w_price=0.0),
            "balanced": best_window(priced, h) if len(priced) >= h * 2 else None,
        }

    out = {"issued_utc": T.isoformat(), "region": f"{a.region} ({REGIONS[a.region]})",
           "model": "Forecaster v1 (LightGBM, residual on last observation)",
           "recommendations": recs, "run": log,
           "forecast": live[["ts_utc", "horizon_h", "ci_pred", "ci_neso", "price_p_kwh"]].to_dict("records")}
    d = ROOT / "forecast"
    d.mkdir(exist_ok=True)
    (d / "latest.json").write_text(json.dumps(out, indent=1, default=str))
    (d / "latest.md").write_text(render_md(out))
    print(render_md(out))
    return 0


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
    lines += ["", "## Next 24 hours", "", "| UK time | Our forecast | NESO forecast | Agile p/kWh |", "|---|---|---|---|"]
    for r in o["forecast"]:
        p = "" if r["price_p_kwh"] is None or pd.isna(r["price_p_kwh"]) else r["price_p_kwh"]
        n = "" if r["ci_neso"] is None or pd.isna(r["ci_neso"]) else int(r["ci_neso"])
        lines.append(f"| {uk(r['ts_utc'])} | {r['ci_pred']} | {n} | {p} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
