import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gbcarbon.agents.backtest import score_history  # noqa: E402
from gbcarbon.agents.recommender import best_window  # noqa: E402
from gbcarbon.http import parse_ts  # noqa: E402


def test_parse_iso_and_pretty_agree():
    assert parse_ts("2026-11-26T20:30Z") == parse_ts("Thu 2026-11-26 11:30 PM (UTC+03:00)")
    assert parse_ts("2026-11-26T00:00Z").isoformat() == "2026-11-26T00:00:00+00:00"
    assert parse_ts("Thu 2026-11-26 12:15 AM (UTC+00:00)").hour == 0


def test_best_window_picks_cleanest_block():
    slots = [{"ts_utc": str(i), "ci": v} for i, v in enumerate([200, 180, 60, 50, 55, 190])]
    out = best_window(slots, hours=1.5)
    assert out["start_utc"] == "2"
    assert out["avg_ci"] == 55.0


def test_best_window_trades_carbon_for_price():
    slots = [
        {"ts_utc": "a", "ci": 100, "price": 300},
        {"ts_utc": "b", "ci": 110, "price": 20},
    ]
    assert best_window(slots, 0.5, w_carbon=0.3, w_price=0.7)["start_utc"] == "b"


def test_score_history_uses_common_timestamps():
    from datetime import datetime, timedelta, timezone
    t0 = datetime(2026, 11, 1, tzinfo=timezone.utc)
    rows = [{"ts_utc": (t0 + timedelta(minutes=30 * i)).isoformat(), "ci_forecast": "100",
             "ci_actual": str(100 + (i % 2))} for i in range(48 * 9)]
    s = score_history(rows)
    assert s["neso_forecast"]["n"] == s["persistence_24h"]["n"] == s["seasonal_naive_7d"]["n"] > 0


def test_vintages_never_leak_future_revisions():
    from datetime import datetime, timezone
    from gbcarbon.features import Vintages
    U = timezone.utc
    ts = datetime(2026, 11, 2, 12, tzinfo=U)
    v = Vintages([
        {"ts_utc": ts.isoformat(), "published_utc": datetime(2026, 11, 1, 9, tzinfo=U).isoformat(), "value": 100},
        {"ts_utc": ts.isoformat(), "published_utc": datetime(2026, 11, 2, 9, tzinfo=U).isoformat(), "value": 200},
    ])
    assert v.as_of(ts, datetime(2026, 11, 1, 8, tzinfo=U)) is None
    assert v.as_of(ts, datetime(2026, 11, 1, 12, tzinfo=U)) == 100
    assert v.as_of(ts, datetime(2026, 11, 2, 10, tzinfo=U)) == 200
    assert v.as_of(ts.replace(minute=30), datetime(2026, 11, 2, 10, tzinfo=U)) == 200  # hourly -> half-hour


def test_asof_table_lags_respect_issue_time():
    from datetime import datetime, timedelta, timezone
    from gbcarbon.features import build_asof_table
    T = datetime(2026, 11, 10, tzinfo=timezone.utc)
    actuals = {T + timedelta(minutes=30 * i): float(i) for i in range(-48 * 8, 49)}
    rows = build_asof_table(actuals, [T], horizon_h=24)
    assert len(rows) == 48 and rows[-1]["horizon_h"] == 24.0
    assert all(datetime.fromisoformat(r["ts_utc"]) - timedelta(hours=24) <= T for r in rows if r["ci_lag_24h"] is not None)
    assert rows[0]["ci_last_obs"] == actuals[T]


def test_fair_baseline_buckets_by_horizon():
    from datetime import datetime, timezone
    from gbcarbon.agents.backtest import fair_neso_baseline
    ts = datetime(2026, 11, 2, 12, tzinfo=timezone.utc)
    snaps = [{"ts_utc": ts.isoformat(), "horizon_h": "20", "ci_forecast": "110"},
             {"ts_utc": ts.isoformat(), "horizon_h": "2", "ci_forecast": "101"}]
    out = fair_neso_baseline(snaps, {ts: 100.0})
    assert out["12-24h"]["mae"] == 10.0 and out["0-6h"]["mae"] == 1.0 and out["24-48h"] is None


def test_forecaster_learns_wind_signal():
    import pytest
    pd = pytest.importorskip("pandas")
    pytest.importorskip("lightgbm")
    import numpy as np
    from gbcarbon.agents.forecaster import Forecaster, prepare
    rng = np.random.default_rng(0)
    n = 4000
    wind = rng.uniform(2000, 20000, n)
    df = pd.DataFrame({"horizon_h": rng.uniform(0.5, 24, n), "hour": rng.integers(0, 24, n),
                       "dow": rng.integers(0, 7, n), "ci_last_obs": rng.uniform(80, 220, n),
                       "ci_lag_24h": 150.0, "ci_lag_168h": 150.0, "wind_fc_mw": wind,
                       "demand_fc_mw": 30000.0})
    df["y_ci"] = 260 - wind / 100 + rng.normal(0, 3, n)
    df = prepare(df)
    f = Forecaster(n_estimators=200).fit(df.iloc[:3000])
    err = np.abs(f.predict(df.iloc[3000:]) - df["y_ci"].iloc[3000:]).mean()
    assert err < 15


def test_asof_table_can_emit_prediction_rows():
    from datetime import datetime, timedelta, timezone
    from gbcarbon.features import build_asof_table
    T = datetime(2026, 11, 10, tzinfo=timezone.utc)
    actuals = {T - timedelta(minutes=30 * i): 100.0 for i in range(48 * 8)}
    rows = build_asof_table(actuals, [T], horizon_h=24, require_target=False)
    assert len(rows) == 48 and all(r["y_ci"] is None for r in rows)


def test_quantile_bands_cover_and_do_not_cross():
    import numpy as np
    import pandas as pd
    from gbcarbon.agents.forecaster import FEATURES, QuantileBands

    rng = np.random.default_rng(0)
    n = 24 * 40
    issued = pd.date_range("2026-10-01", periods=n, freq="h", tz="UTC")
    df = pd.DataFrame({"issued_utc": issued, "ts_utc": issued + pd.Timedelta(hours=3), "horizon_h": 3.0})
    for f in FEATURES:
        if f not in df:
            df[f] = rng.normal(size=n)
    df["ci_last_obs"] = 150.0
    df["y_ci"] = 150 + rng.normal(scale=20, size=n)
    train, test = df.iloc[: n - 240], df.iloc[n - 240:]
    lo, hi = QuantileBands(n_estimators=50).fit(train).predict(test)
    assert (lo <= hi).all() and (lo >= 0).all()
    cov = np.mean((test.y_ci >= lo) & (test.y_ci <= hi))
    assert 0.65 < cov < 0.95


def test_weather_asof_uses_lead_that_was_published_by_issue_time():
    from datetime import datetime, timedelta, timezone
    from gbcarbon.features import D1_MAX_HORIZON_H, WeatherAsOf
    ts = datetime(2026, 11, 10, 12, tzinfo=timezone.utc)
    row = {"ts_utc": ts.isoformat(), "north_sea_offshore_wind_speed_100m_d1": "40",
           "north_sea_offshore_wind_speed_100m_d2": "30"}
    wx = WeatherAsOf([row])
    assert wx.point_in_time
    near = wx.as_of(ts + timedelta(minutes=30), ts - timedelta(hours=6))          # 6.5h ahead -> day1
    far = wx.as_of(ts, ts - timedelta(hours=D1_MAX_HORIZON_H + 1))                # 19h ahead -> day2
    assert near["wx_north_sea_offshore_wind_speed_100m"] == 40.0
    assert far["wx_north_sea_offshore_wind_speed_100m"] == 30.0
    assert far["wx_wind_mean"] is None  # missing point -> no fabricated aggregate


def test_weather_asof_plain_rows_are_flagged_not_point_in_time():
    from gbcarbon.features import WeatherAsOf
    wx = WeatherAsOf([{"ts_utc": "2026-11-10T12:00:00+00:00", "north_sea_offshore_wind_speed_100m": "40"}])
    assert not wx.point_in_time


def test_adaptive_offset_widens_after_misses_and_is_point_in_time(tmp_path):
    from gbcarbon.agents.adaptive import load_state, update_state, widen
    assert load_state(tmp_path / "none.json") == {"delta": 0.0, "scored_through": None}
    rows = [{"ts_utc": f"2026-11-0{1}T{h:02d}:00:00+00:00", "ci_p10": 100, "ci_p90": 120} for h in range(24)]
    act = {r["ts_utc"]: 200.0 for r in rows}           # every slot misses
    s = update_state({"delta": 0.0, "scored_through": None}, rows, act)
    assert s["delta"] > 0 and s["scored_through"] == rows[-1]["ts_utc"]
    again = update_state(s, rows, act)                  # already scored: no double count
    assert again["delta"] == s["delta"]
    act_ok = {r["ts_utc"]: 110.0 for r in rows}
    shrunk = update_state({"delta": 20.0, "scored_through": None}, rows, act_ok)
    assert shrunk["delta"] < 20.0
    assert widen(10, 50, 20) == (0.0, 70)


def test_best_window_partial_prices_does_not_crash():
    from gbcarbon.agents.recommender import best_window
    slots = [{"ts_utc": str(i), "ci": 100 - i, "price": 10.0 if i < 3 else None} for i in range(8)]
    r = best_window(slots, 1.0, w_carbon=1.0, w_price=0.0)
    assert r["avg_price"] is None and r["start_utc"] == "6"


def test_best_window_short_horizon_raises_clean_error():
    import pytest
    from gbcarbon.agents.recommender import best_window
    with pytest.raises(ValueError):
        best_window([{"ts_utc": "t", "ci": 100, "price": None}] * 3, 4)


def test_predict_tolerates_object_dtype_lag():
    import numpy as np, pandas as pd
    from gbcarbon.agents.forecaster import Forecaster
    rng = np.random.default_rng(0)
    n = 400
    df = pd.DataFrame({"horizon_h": rng.integers(1, 48, n), "ci_last_obs": 150.0, "ci_lag_24h": 150.0,
                       "ci_lag_168h": 150.0, "y_ci": 150 + rng.normal(0, 5, n)})
    f = Forecaster(["horizon_h", "ci_last_obs", "ci_lag_24h", "ci_lag_168h"]).fit(df)
    live = df.iloc[:5].copy()
    live["ci_lag_168h"] = pd.Series([None] * 5, dtype=object)
    assert len(f.predict(live)) == 5
