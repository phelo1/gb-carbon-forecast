"""Forecaster agent v1: LightGBM on the point-in-time feature table.

Predicts the *change* from the last observed intensity (y - ci_last_obs). Residual targets
generalise better across seasons than raw levels, and fall back gracefully to persistence.
"""
from __future__ import annotations

import pandas as pd

FEATURES = ["horizon_h", "hour", "dow", "ci_last_obs", "ci_lag_24h", "ci_lag_168h",
            "wind_fc_mw", "demand_fc_mw", "wind_share_fc", "hour_sin", "hour_cos"]

PARAMS = dict(objective="l1", n_estimators=400, learning_rate=0.04, num_leaves=31,
              min_child_samples=40, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
              reg_lambda=1.0, verbose=-1)


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    import numpy as np
    df = df.copy()
    df["wind_share_fc"] = df["wind_fc_mw"] / df["demand_fc_mw"]
    df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
    df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
    return df


class Forecaster:
    def __init__(self, **overrides):
        from lightgbm import LGBMRegressor
        self.model = LGBMRegressor(**{**PARAMS, **overrides})

    def fit(self, df: pd.DataFrame) -> "Forecaster":
        df = df.dropna(subset=["ci_last_obs", "y_ci"])
        self.model.fit(df[FEATURES], df["y_ci"] - df["ci_last_obs"])
        return self

    def predict(self, df: pd.DataFrame):
        return df["ci_last_obs"].to_numpy() + self.model.predict(df[FEATURES])
