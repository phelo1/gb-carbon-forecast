"""Open-Meteo weather (no key). Four endpoints, each with a different honesty status (ADR-0005):

- ``forecast()``        live forecast API: what we serve with in ``forecast_now.py``.
- ``previous_runs()``   Previous Runs API: the value each model predicted 24 h (``_previous_day1``)
                        or 48 h (``_previous_day2``) before valid time. Point-in-time: this is what
                        the honest backtest trains on.
- ``historical_forecast()`` Historical Forecast API: a seamless series stitched from the *first hours*
                        of successive runs. Only ~0-6 h lead, so for a 24 h-ahead model it is
                        optimistic. Ablation only, labelled as such.
- ``archive()``         ERA5 reanalysis (observed weather). Never a feature; "perfect weather"
                        ablation only (ADR-0002).

Points are chosen to proxy where GB generation and demand sit: North Sea offshore wind,
Scottish onshore wind, southern solar, and the Midlands/London demand centres.
"""
from __future__ import annotations

from datetime import date

from ..http import SourceError, get_json, parse_ts

FORECAST = "https://api.open-meteo.com/v1/forecast"
ARCHIVE = "https://archive-api.open-meteo.com/v1/archive"
HISTORICAL_FORECAST = "https://historical-forecast-api.open-meteo.com/v1/forecast"
PREVIOUS_RUNS = "https://previous-runs-api.open-meteo.com/v1/forecast"
VARS = "wind_speed_100m,shortwave_radiation,temperature_2m,cloud_cover"
FEATURE_VARS = ("wind_speed_100m", "shortwave_radiation", "temperature_2m")

POINTS = {
    "north_sea_offshore": (54.0, 1.8),    # Dogger Bank / Hornsea area
    "scotland_onshore": (57.0, -4.0),
    "south_solar": (51.2, -1.5),
    "midlands_demand": (52.5, -1.9),
    "london_demand": (51.5, -0.1),
}


class OpenMeteoCollector:
    name = "open_meteo"

    def _fetch(self, url: str, params: dict, variables: list[str] | None = None) -> list[dict]:
        names = list(POINTS)
        variables = variables or VARS.split(",")
        params = {**params,
                  "latitude": ",".join(str(POINTS[n][0]) for n in names),
                  "longitude": ",".join(str(POINTS[n][1]) for n in names),
                  "hourly": ",".join(variables), "timezone": "UTC"}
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
                for v in variables:
                    row[f"{name}_{v}"] = h[v][i]
        return [wide[k] for k in sorted(wide)]

    def forecast(self, days: int = 2, past_days: int = 0) -> list[dict]:
        return self._fetch(FORECAST, {"forecast_days": days, "past_days": past_days})

    def archive(self, start: date, end: date) -> list[dict]:
        return self._fetch(ARCHIVE, {"start_date": start.isoformat(), "end_date": end.isoformat()})

    def historical_forecast(self, start: date, end: date) -> list[dict]:
        return self._fetch(HISTORICAL_FORECAST, {"start_date": start.isoformat(), "end_date": end.isoformat()},
                           list(FEATURE_VARS))

    def previous_runs(self, start: date | None = None, end: date | None = None, lead_days=(1, 2),
                      past_days: int | None = None, forecast_days: int | None = None) -> list[dict]:
        """Columns ``<point>_<var>_d<N>``: the value predicted N*24 h before valid time.

        Either give start/end dates (backfill) or past_days/forecast_days (live).
        """
        variables = [f"{v}_previous_day{d}" for d in lead_days for v in FEATURE_VARS]
        if start is not None:
            p = {"start_date": start.isoformat(), "end_date": (end or start).isoformat()}
        else:
            p = {"past_days": past_days or 0, "forecast_days": forecast_days or 2}
        rows = self._fetch(PREVIOUS_RUNS, p, variables)
        for r in rows:  # shorten '..._previous_day1' -> '..._d1'
            for k in [k for k in r if "_previous_day" in k]:
                r[k.replace("_previous_day", "_d")] = r.pop(k)
        return rows
