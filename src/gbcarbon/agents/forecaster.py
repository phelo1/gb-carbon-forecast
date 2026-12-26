"""Forecaster agent v1: LightGBM on the point-in-time feature table.

Predicts the *change* from the last observed intensity (y - ci_last_obs). Residual targets
generalise better across seasons than raw levels, and fall back gracefully to persistence.
"""
from __future__ import annotations

import pandas as pd

FEATURES = ["horizon_h", "hour", "dow", "ci_last_obs", "ci_lag_24h", "ci_lag_168h",
            "wind_fc_mw", "demand_fc_mw", "wind_share_fc", "hour_sin", "hour_cos"]

# Open-Meteo forecast features (ADR-0005); point-in-time via features.WeatherAsOf.
WEATHER_FEATURES = ["wx_london_demand_shortwave_radiation", "wx_london_demand_temperature_2m",
                    "wx_midlands_demand_temperature_2m", "wx_north_sea_offshore_wind_speed_100m",
                    "wx_scotland_onshore_wind_speed_100m", "wx_south_solar_shortwave_radiation",
                    "wx_wind_mean", "wx_temp_mean"]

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
    def __init__(self, features: list[str] | None = None, **overrides):
        from lightgbm import LGBMRegressor
        self.features = list(features or FEATURES)
        self.model = LGBMRegressor(**{**PARAMS, **overrides})

    def fit(self, df: pd.DataFrame) -> "Forecaster":
        df = df.dropna(subset=["ci_last_obs", "y_ci"])
        self.model.fit(_num(df[self.features]), df["y_ci"] - df["ci_last_obs"])
        return self

    def predict(self, df: pd.DataFrame):
        return df["ci_last_obs"].to_numpy() + self.model.predict(_num(df[self.features]))


def _num(X: pd.DataFrame) -> pd.DataFrame:
    """Coerce to float: a lag column that is all-None in a live frame arrives as object dtype."""
    return X.apply(pd.to_numeric, errors="coerce").astype(float)


class QuantileBands:
    """80% prediction interval (P10-P90) around the point forecast, conformally calibrated.

    Two LightGBM quantile models predict the P10 and P90 residual. Raw quantile regression
    tends to under-cover out of sample, so we hold back the most recent `calib_days` of the
    training window, measure how often the raw band missed there, and widen it by exactly
    enough to hit the target coverage (conformalized quantile regression, Romano et al. 2019).
    The widening is computed per horizon bucket, because 20h-ahead errors are bigger than 1h.
    """

    BUCKETS = ((0, 6), (6, 12), (12, 48))

    def __init__(self, lo: float = 0.1, hi: float = 0.9, calib_days: int = 7, conformal: bool = True,
                 n_estimators: int = 250, features: list[str] | None = None):
        self.features = list(features or FEATURES)
        self.lo, self.hi, self.calib_days, self.conformal = lo, hi, calib_days, conformal
        self.n_estimators = n_estimators
        self.widen: dict[tuple[float, float], float] = {}

    def _model(self, alpha: float):
        from lightgbm import LGBMRegressor
        p = {**PARAMS, "objective": "quantile", "alpha": alpha, "n_estimators": self.n_estimators}
        return LGBMRegressor(**p)

    def _raw(self, df: pd.DataFrame):
        base = df["ci_last_obs"].to_numpy()
        return base + self.m_lo.predict(_num(df[self.features])), base + self.m_hi.predict(_num(df[self.features]))

    def _bucket(self, h):
        import numpy as np
        out = np.zeros(len(h), dtype=int)
        for i, (lo, hi) in enumerate(self.BUCKETS):
            out[(h > lo) & (h <= hi)] = i
        return out

    def fit(self, df: pd.DataFrame) -> "QuantileBands":
        import numpy as np
        df = df.dropna(subset=["ci_last_obs", "y_ci"])
        if self.conformal:
            cut = df["ts_utc"].max() - pd.Timedelta(days=self.calib_days)
            fit_df, cal = df[df["ts_utc"] <= cut], df[df["issued_utc"] > cut]
        else:
            fit_df, cal = df, df.iloc[:0]
        r = fit_df["y_ci"] - fit_df["ci_last_obs"]
        self.m_lo = self._model(self.lo).fit(_num(fit_df[self.features]), r)
        self.m_hi = self._model(self.hi).fit(_num(fit_df[self.features]), r)
        self.widen = {}
        if len(cal):
            lo, hi = self._raw(cal)
            y = cal["y_ci"].to_numpy()
            score = np.maximum(lo - y, y - hi)  # >0 means the raw band missed
            b = self._bucket(cal["horizon_h"].to_numpy())
            level = self.hi - self.lo
            for i, key in enumerate(self.BUCKETS):
                s = score[b == i]
                if len(s):
                    q = min(1.0, np.ceil((len(s) + 1) * level) / len(s))
                    self.widen[key] = float(np.quantile(s, q))
        return self

    def predict(self, df: pd.DataFrame):
        import numpy as np
        lo, hi = self._raw(df)
        lo, hi = np.minimum(lo, hi), np.maximum(lo, hi)  # no crossed bands
        if self.widen:
            b = self._bucket(df["horizon_h"].to_numpy())
            w = np.array([self.widen.get(k, 0.0) for k in self.BUCKETS])[b]
            lo, hi = lo - w, hi + w
        return np.maximum(lo, 0.0), hi
