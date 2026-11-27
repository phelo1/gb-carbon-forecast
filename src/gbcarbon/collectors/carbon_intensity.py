"""NESO Carbon Intensity API (api.carbonintensity.org.uk). No key.

Gives us both the target (actual gCO2/kWh) and the baseline we must beat (NESO's own forecast).
"""
from __future__ import annotations

from datetime import datetime, timedelta

from ..http import chunks, get_json, iso_z, parse_ts

BASE = "https://api.carbonintensity.org.uk"


class CarbonIntensityCollector:
    name = "carbon_intensity"

    def history(self, start: datetime, end: datetime) -> list[dict]:
        """Half-hourly national forecast + actual. API caps a range at 14 days, so we chunk."""
        rows: list[dict] = []
        for a, b in chunks(start, end, timedelta(days=13)):
            payload = get_json(f"{BASE}/intensity/{iso_z(a)}/{iso_z(b)}")
            for r in payload.get("data", []):
                rows.append({
                    "ts_utc": parse_ts(r["from"]).isoformat(),
                    "ci_forecast": r["intensity"].get("forecast"),
                    "ci_actual": r["intensity"].get("actual"),
                    "ci_index": r["intensity"].get("index"),
                })
        return _dedupe(rows)

    def forecast_48h(self, from_: datetime) -> list[dict]:
        """NESO's forward forecast from a point in time: the live baseline."""
        payload = get_json(f"{BASE}/intensity/{iso_z(from_)}/fw48h")
        return [{
            "ts_utc": parse_ts(r["from"]).isoformat(),
            "ci_forecast": r["intensity"].get("forecast"),
        } for r in payload.get("data", [])]

    def generation_mix(self, start: datetime, end: datetime) -> list[dict]:
        rows: list[dict] = []
        for a, b in chunks(start, end, timedelta(days=13)):
            payload = get_json(f"{BASE}/generation/{iso_z(a)}/{iso_z(b)}")
            for r in payload.get("data", []):
                row = {"ts_utc": parse_ts(r["from"]).isoformat()}
                for f in r.get("generationmix", []):
                    row[f"mix_{f['fuel']}_pct"] = f["perc"]
                rows.append(row)
        return _dedupe(rows)


def _dedupe(rows: list[dict]) -> list[dict]:
    seen: dict[str, dict] = {}
    for r in rows:
        seen[r["ts_utc"]] = r
    return [seen[k] for k in sorted(seen)]
