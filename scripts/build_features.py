"""Backfill Elexon forecast vintages and build the as-of feature table.

    python scripts/build_features.py --days 30
Writes data/processed/features.csv (one row per issue hour x target half-hour, 24h horizon).
"""
from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.collectors import CarbonIntensityCollector, OpenMeteoCollector, forecast_vintages  # noqa: E402
from gbcarbon.features import Vintages, WeatherAsOf, build_asof_table  # noqa: E402
from gbcarbon.store import read_rows, write_rows  # noqa: E402


def cached(source, name, fn):
    try:
        return read_rows(source, name)
    except FileNotFoundError:
        rows = fn()
        write_rows(source, name, rows)
        return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--no-weather", action="store_true", help="skip Open-Meteo Previous Runs features (ADR-0005)")
    a = ap.parse_args()
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start = now - timedelta(days=a.days)
    if a.refresh:
        for n in ("windfor_vintages", "ndf_vintages"):
            (ROOT / "data/raw/elexon" / f"{n}.csv").unlink(missing_ok=True)
        (ROOT / "data/raw/open_meteo/previous_runs.csv").unlink(missing_ok=True)

    hist = CarbonIntensityCollector().history(start - timedelta(days=8), now)
    actuals = {datetime.fromisoformat(r["ts_utc"]): float(r["ci_actual"])
               for r in hist if r["ci_actual"] is not None}
    # vintages published from 2 days before the window so the first issues have a forecast
    wind = Vintages(cached("elexon", "windfor_vintages",
                           lambda: forecast_vintages("WINDFOR", start - timedelta(days=2), now)))
    demand = Vintages(cached("elexon", "ndf_vintages",
                             lambda: forecast_vintages("NDF", start - timedelta(days=2), now)))
    issues = [start + timedelta(hours=h) for h in range(a.days * 24)]
    wx = None
    if not a.no_weather:
        wx = WeatherAsOf(cached("open_meteo", "previous_runs",
                                lambda: OpenMeteoCollector().previous_runs((start - timedelta(days=2)).date(), now.date())))
    rows = build_asof_table(actuals, issues, wind, demand, horizon_h=24, weather=wx)

    out = ROOT / "data" / "processed" / "features.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    cover = {c: sum(r[c] is not None for r in rows) / len(rows) for c in ("wind_fc_mw", "demand_fc_mw", "ci_lag_24h", "ci_last_obs")}
    print(f"{len(rows)} rows, {len(issues)} issues -> {out.relative_to(ROOT)}")
    print("coverage:", {k: f"{v:.0%}" for k, v in cover.items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
