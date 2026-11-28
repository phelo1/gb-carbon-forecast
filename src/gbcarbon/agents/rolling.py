"""Rolling-origin evaluation shared by the backtest report, the weather ablation and the CI gate.

Train on every row whose target is observed before day d, forecast every issue on day d, step a
day. Everything here scores identical rows, so model variants are directly comparable.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .forecaster import FEATURES, Forecaster

BUCKETS = ((0, 6), (6, 12), (12, 24))


def window_regret(g: pd.DataFrame, col: str, n: int = 8) -> float | None:
    """Avg actual CI of the n-slot window chosen by `col`, minus the best achievable window."""
    g = g.sort_values("ts_utc")
    if len(g) < n:
        return None
    y = g["y_ci"].to_numpy()
    p = g[col].to_numpy()
    roll = lambda a: np.convolve(a, np.ones(n), "valid") / n  # noqa: E731
    return float(roll(y)[np.argmin(roll(p))] - roll(y).min())


def origin_days(df: pd.DataFrame, min_train_days: int) -> list:
    days = sorted(df["issued_utc"].dt.floor("D").unique())
    return days[min_train_days:]


def predict_day(df: pd.DataFrame, d, features: list[str] | None = None, **params) -> pd.DataFrame:
    """Fit on targets observed by the start of day d, predict every issue on day d."""
    day = df["issued_utc"].dt.floor("D")
    train = df[df["ts_utc"] <= d]
    test = df[day == d].copy()
    test["pred_model"] = Forecaster(features or FEATURES, **params).fit(train).predict(test)
    return test


def rolling_predictions(df: pd.DataFrame, min_train_days: int = 28, features: list[str] | None = None,
                        **params) -> pd.DataFrame:
    return pd.concat([predict_day(df, d, features, **params) for d in origin_days(df, min_train_days)])


def score(res: pd.DataFrame, col: str = "pred_model", window_slots: int = 8) -> dict:
    """MAE overall and per horizon bucket, plus mean window regret for a `window_slots` load."""
    err = (res[col] - res["y_ci"]).abs()
    out = {"mae": float(err.mean()), "n": int(len(res))}
    for lo, hi in BUCKETS:
        m = (res.horizon_h > lo) & (res.horizon_h <= hi)
        out[f"mae_{lo}_{hi}h"] = float(err[m].mean())
    r = res.groupby("issued_utc")[["ts_utc", "y_ci", col]].apply(
        lambda g: window_regret(g, col, window_slots)).dropna()
    out["regret"] = float(r.mean())
    out["best_block_hit"] = float((r < 1e-9).mean())
    return out


def gate_score(df: pd.DataFrame, features: list[str], n_test_days: int = 4) -> dict:
    """Small fixed rolling backtest used by the CI regression gate (tests/test_regression_gate.py).

    Rolling origin over the last `n_test_days` days of `df`; returns model MAE, 24h-persistence MAE
    and 4h window regret on the same rows.
    """
    from .forecaster import prepare
    df = prepare(df).dropna(subset=["ci_last_obs"])
    days = sorted(df["issued_utc"].dt.floor("D").unique())[-n_test_days:]
    res = pd.concat([predict_day(df, d, features) for d in days])
    persist = res["ci_lag_24h"].fillna(res["ci_last_obs"])
    s = score(res)
    return {"mae": s["mae"], "mae_persistence_24h": float((persist - res["y_ci"]).abs().mean()),
            "regret_4h": s["regret"], "n": s["n"]}
