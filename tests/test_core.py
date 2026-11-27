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
