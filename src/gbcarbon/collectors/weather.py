"""Open-Meteo weather (no key). Forecast API for live runs, archive API for backtests.

Points are chosen to proxy where GB generation and demand sit: North Sea offshore wind,
Scottish onshore wind, southern solar, and the Midlands/London demand centres.
"""
from __future__ import annotations

from datetime import date

from ..http import SourceError, get_json, parse_ts

FORECAST = "https://api.open-meteo.com/v1/forecast"
ARCHIVE = "https://archive-api.open-meteo.com/v1/archive"
VARS = "wind_speed_100m,shortwave_radiation,temperature_2m,cloud_cover"

POINTS = {
    "north_sea_offshore": (54.0, 1.8),    # Dogger Bank / Hornsea area
    "scotland_onshore": (57.0, -4.0),
    "south_solar": (51.2, -1.5),
    "midlands_demand": (52.5, -1.9),
    "london_demand": (51.5, -0.1),
}


class OpenMeteoCollector:
    name = "open_meteo"

    def _fetch(self, url: str, params: dict) -> list[dict]:
        names = list(POINTS)
        params = {**params,
                  "latitude": ",".join(str(POINTS[n][0]) for n in names),
                  "longitude": ",".join(str(POINTS[n][1]) for n in names),
                  "hourly": VARS, "timezone": "UTC"}
        payload = get_json(url, params)
        if isinstance(payload, dict) and payload.get("error"):
            raise SourceError(f"open-meteo: {payload.get('reason')}")
        locs = payload if isinstance(payload, list) else [payload]
        wide: dict[str, dict] = {}
        for name, loc in zip(names, locs):
            h = loc["hourly"]
            for i, t in enumerate(h["time"]):
                ts = parse_ts(t).isoformat()
                row = wide.setdefault(ts, {"ts_utc": ts})
                for v in VARS.split(","):
                    row[f"{name}_{v}"] = h[v][i]
        return [wide[k] for k in sorted(wide)]

    def forecast(self, days: int = 2) -> list[dict]:
        return self._fetch(FORECAST, {"forecast_days": days})

    def archive(self, start: date, end: date) -> list[dict]:
        return self._fetch(ARCHIVE, {"start_date": start.isoformat(), "end_date": end.isoformat()})
