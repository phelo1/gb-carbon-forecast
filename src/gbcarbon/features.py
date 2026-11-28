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


def build_asof_table(actuals: dict[datetime, float], issues: list[datetime],
                     wind: Vintages | None = None, demand: Vintages | None = None,
                     horizon_h: int = 24, require_target: bool = True) -> list[dict]:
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
            rows.append({
                "issued_utc": T.isoformat(), "ts_utc": ts.isoformat(), "horizon_h": k / 2,
                "hour": ts.hour + ts.minute / 60, "dow": ts.weekday(), "month": ts.month,
                "ci_last_obs": last_obs, "ci_lag_24h": lag24, "ci_lag_168h": lag168,
                "wind_fc_mw": wind.as_of(ts, T) if wind else None,
                "demand_fc_mw": demand.as_of(ts, T) if demand else None,
                "y_ci": y,
            })
    return rows


def _last_at_or_before(actuals: dict[datetime, float], T: datetime) -> float | None:
    t = T
    for _ in range(6):  # tolerate up to 3h of missing actuals
        if t in actuals:
            return actuals[t]
        t -= HALF
    return None


def _dt(v):
    return v if isinstance(v, datetime) else datetime.fromisoformat(v)
