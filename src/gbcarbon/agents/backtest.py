"""Backtest / eval agent (v0): scores forecasts against actuals on the same half-hours.

v0 compares NESO's published forecast with simple baselines. Our model must beat NESO on
MAE over a held-out window before we claim anything (see docs/eval-plan.md).
"""
from __future__ import annotations

from datetime import datetime, timedelta


def mae(pairs: list[tuple[float, float]]) -> float:
    return sum(abs(p - a) for p, a in pairs) / len(pairs)


def rmse(pairs: list[tuple[float, float]]) -> float:
    return (sum((p - a) ** 2 for p, a in pairs) / len(pairs)) ** 0.5


def score_history(rows: list[dict]) -> dict:
    """rows: carbon_intensity/history CSV rows (ts_utc, ci_forecast, ci_actual)."""
    actual = {datetime.fromisoformat(r["ts_utc"]): float(r["ci_actual"])
              for r in rows if r.get("ci_actual") not in (None, "", "None")}
    neso = {datetime.fromisoformat(r["ts_utc"]): float(r["ci_forecast"])
            for r in rows if r.get("ci_forecast") not in (None, "", "None")}
    day = timedelta(days=1)
    week = timedelta(days=7)
    out = {}
    candidates = {
        "neso_forecast": lambda t: neso.get(t),
        "persistence_24h": lambda t: actual.get(t - day),
        "seasonal_naive_7d": lambda t: actual.get(t - week),
    }
    # Score every model on the same timestamps only (intersection), so the comparison is fair.
    common = [t for t in actual if all(fn(t) is not None for fn in candidates.values())]
    for name, fn in candidates.items():
        pairs = [(fn(t), actual[t]) for t in common]
        out[name] = {"mae": round(mae(pairs), 2), "rmse": round(rmse(pairs), 2), "n": len(pairs)} if pairs else None
    return out


def fair_neso_baseline(snapshots: list[dict], actuals: dict[datetime, float],
                       buckets: tuple[tuple[float, float], ...] = ((0, 6), (6, 12), (12, 24), (24, 48))) -> dict:
    """Score NESO's forecast by horizon, using only the vintages we snapshotted at issue time.

    snapshots: rows from data/snapshots/neso_fw48h (issued_utc, ts_utc, horizon_h, ci_forecast).
    This is the bar our 24h-ahead model is judged against (docs/eval-plan.md).
    """
    out = {}
    for lo, hi in buckets:
        pairs = []
        for r in snapshots:
            h = float(r["horizon_h"])
            if lo < h <= hi:
                a = actuals.get(datetime.fromisoformat(r["ts_utc"]))
                if a is not None:
                    pairs.append((float(r["ci_forecast"]), a))
        out[f"{lo}-{hi}h"] = {"mae": round(mae(pairs), 2), "n": len(pairs)} if pairs else None
    return out
