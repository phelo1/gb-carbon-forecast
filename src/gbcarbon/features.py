"""Feature builder: an as-of (point-in-time) training table.

One row per (issue time T, target half-hour ts) with T < ts <= T + horizon.
Every feature is restricted to information published at or before T, so a backtest on this
table is an honest simulation of running the forecaster live at T. See ADR-0002.
"""
from __future__ import annotations

import bisect
from collections import defaultdict
from datetime import datetime, timedelta

HALF = timedelta(minutes=30)


class Vintages:
    """Forecast versions per target time; answers 'latest value published at or before T'."""

    def __init__(self, rows: list[dict]):
        by_ts: dict[datetime, list[tuple[datetime, float]]] = defaultdict(list)
        for r in rows:
            by_ts[_dt(r["ts_utc"])].append((_dt(r["published_utc"]), float(r["value"])))
        self._pub: dict[datetime, list[datetime]] = {}
        self._val: dict[datetime, list[float]] = {}
        for ts, items in by_ts.items():
            items.sort()
            self._pub[ts] = [p for p, _ in items]
            self._val[ts] = [v for _, v in items]

    def as_of(self, ts: datetime, issued: datetime) -> float | None:
        pubs = self._pub.get(ts)
        if not pubs:
            # hourly datasets (WINDFOR) cover the half-hour via the hour start
            pubs = self._pub.get(ts.replace(minute=0))
            if not pubs:
                return None
            ts = ts.replace(minute=0)
        i = bisect.bisect_right(pubs, issued) - 1
        return self._val[ts][i] if i >= 0 else None


WX_POINT_VARS = {  # (point, variable) pairs used as features; see ADR-0005
    ("north_sea_offshore", "wind_speed_100m"), ("scotland_onshore", "wind_speed_100m"),
    ("south_solar", "shortwave_radiation"), ("london_demand", "shortwave_radiation"),
    ("midlands_demand", "temperature_2m"), ("london_demand", "temperature_2m"),
}
WX_FEATURES = sorted(f"wx_{p}_{v}" for p, v in WX_POINT_VARS) + ["wx_wind_mean", "wx_temp_mean"]
D1_MAX_HORIZON_H = 18.0


class WeatherAsOf:
    """Weather features for target `ts` as knowable at issue time `T` (ADR-0005).

    With Open-Meteo Previous Runs rows (columns ``<point>_<var>_d1`` / ``_d2``): a ``_d1`` value
    comes from a run initialised >= 24 h before valid time; allowing up to 6 h for that run to be
    published, it is public by ``ts - 18h``. So horizons <= 18 h use ``_d1`` and longer ones use
    ``_d2`` (public by ``ts - 42h``). Nothing published after T is used.

    With plain rows (no suffix: historical-forecast or reanalysis) the value is used as-is. That is
    NOT point-in-time and is only allowed in a labelled ablation (`point_in_time` is False).
    """

    def __init__(self, rows: list[dict]):
        self._rows = {_dt(r["ts_utc"]): r for r in rows}
        keys = set().union(*(r.keys() for r in rows)) if rows else set()
        self.point_in_time = any(k.endswith("_d1") for k in keys)

    def as_of(self, ts: datetime, issued: datetime) -> dict:
        r = self._rows.get(ts.replace(minute=0))
        out = dict.fromkeys(WX_FEATURES)
        if r is None:
            return out
        suffix = ""
        if self.point_in_time:
            suffix = "_d1" if (ts - issued) <= timedelta(hours=D1_MAX_HORIZON_H) else "_d2"
        for p, v in WX_POINT_VARS:
            out[f"wx_{p}_{v}"] = _num(r.get(f"{p}_{v}{suffix}"))
        w = [out["wx_north_sea_offshore_wind_speed_100m"], out["wx_scotland_onshore_wind_speed_100m"]]
        t = [out["wx_midlands_demand_temperature_2m"], out["wx_london_demand_temperature_2m"]]
        out["wx_wind_mean"] = sum(w) / 2 if None not in w else None
        out["wx_temp_mean"] = sum(t) / 2 if None not in t else None
        return out


def build_asof_table(actuals: dict[datetime, float], issues: list[datetime],
                     wind: Vintages | None = None, demand: Vintages | None = None,
                     horizon_h: int = 24, require_target: bool = True,
                     weather: WeatherAsOf | None = None) -> list[dict]:
    rows: list[dict] = []
    steps = horizon_h * 2
    for T in issues:
        last_obs = _last_at_or_before(actuals, T)
        for k in range(1, steps + 1):
            ts = T + k * HALF
            y = actuals.get(ts)
            if y is None and require_target:
                continue
            lag24 = actuals.get(ts - timedelta(hours=24)) if ts - timedelta(hours=24) <= T else None
            lag168 = actuals.get(ts - timedelta(days=7))
            row = {
                "issued_utc": T.isoformat(), "ts_utc": ts.isoformat(), "horizon_h": k / 2,
                "hour": ts.hour + ts.minute / 60, "dow": ts.weekday(), "month": ts.month,
                "ci_last_obs": last_obs, "ci_lag_24h": lag24, "ci_lag_168h": lag168,
                "wind_fc_mw": wind.as_of(ts, T) if wind else None,
                "demand_fc_mw": demand.as_of(ts, T) if demand else None,
            }
            if weather is not None:
                row.update(weather.as_of(ts, T))
            row["y_ci"] = y
            rows.append(row)
    return rows


def _last_at_or_before(actuals: dict[datetime, float], T: datetime) -> float | None:
    t = T
    for _ in range(6):  # tolerate up to 3h of missing actuals
        if t in actuals:
            return actuals[t]
        t -= HALF
    return None


def _num(v):
    if v is None or v == "" or v == "None":
        return None
    return float(v)


def _dt(v):
    return v if isinstance(v, datetime) else datetime.fromisoformat(v)
