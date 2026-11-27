"""Run every collector for a window and write CSVs. One failing source never kills the run.

    python scripts/collect.py --days 14
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gbcarbon.collectors import (CarbonIntensityCollector, ElexonCollector,  # noqa: E402
                                 NesoPortalCollector, OpenMeteoCollector)
from gbcarbon.http import SourceError  # noqa: E402
from gbcarbon.store import write_rows  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    args = ap.parse_args()
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start = now - timedelta(days=args.days)

    ci, ex, neso, wx = CarbonIntensityCollector(), ElexonCollector(), NesoPortalCollector(), OpenMeteoCollector()
    jobs = {
        ("carbon_intensity", "history"): lambda: ci.history(start, now),
        ("carbon_intensity", "neso_forecast_48h"): lambda: ci.forecast_48h(now),
        ("carbon_intensity", "generation_mix"): lambda: ci.generation_mix(start, now),
        ("elexon", "fuel_mix"): lambda: ex.fuel_mix(start, now),
        ("elexon", "wind_forecast"): lambda: ex.wind_forecast(now, now + timedelta(days=2)),
        ("elexon", "demand_forecast"): lambda: ex.demand_forecast(now, now + timedelta(days=2)),
        ("elexon", "market_price"): lambda: ex.market_price(start, now),
        ("neso_portal", "catalogue_embedded_forecast"): lambda: neso.search("embedded wind solar forecast"),
        ("open_meteo", "archive"): lambda: wx.archive(start.date(), now.date()),
        ("open_meteo", "forecast"): lambda: wx.forecast(2),
    }
    report = {}
    for (src, name), fn in jobs.items():
        try:
            rows = fn()
            path = write_rows(src, name, rows)
            report[f"{src}/{name}"] = {"ok": True, "rows": len(rows), "path": str(path.relative_to(Path.cwd())) if path.is_relative_to(Path.cwd()) else str(path)}
        except (SourceError, KeyError, ValueError) as e:
            report[f"{src}/{name}"] = {"ok": False, "error": str(e)[:200]}
    print(json.dumps(report, indent=2))
    return 0 if all(r["ok"] for r in report.values() if not r.get("optional")) else 1


if __name__ == "__main__":
    raise SystemExit(main())
