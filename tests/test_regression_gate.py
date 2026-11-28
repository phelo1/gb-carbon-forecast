"""CI regression gate (docs/eval-plan.md): a small fixed rolling backtest that fails if the
forecaster's MAE regresses beyond the stated tolerance against the committed baseline.

Slice and baseline: tests/fixtures/, built by scripts/make_gate_slice.py. Tolerance: 5% MAE.
To move the baseline on purpose, rerun `python scripts/make_gate_slice.py --baseline-only` in the
same commit as the change that justifies it.
"""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
pd = pytest.importorskip("pandas")
pytest.importorskip("lightgbm")

from gbcarbon.agents.forecaster import FEATURES, WEATHER_FEATURES  # noqa: E402
from gbcarbon.agents.rolling import gate_score  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
BASE = json.loads((FIX / "gate_baseline.json").read_text())


@pytest.fixture(scope="module")
def slice_df():
    return pd.read_csv(FIX / "gate_slice.csv.gz", parse_dates=["issued_utc", "ts_utc"])


@pytest.fixture(scope="module")
def production(slice_df):
    """Production feature set (ADR-0005: weather adopted)."""
    return gate_score(slice_df, FEATURES + WEATHER_FEATURES)


def test_slice_is_point_in_time(slice_df):
    assert (slice_df["ts_utc"] > slice_df["issued_utc"]).all()
    assert (slice_df["horizon_h"] <= 24).all()


def test_mae_does_not_regress(production):
    ref = BASE["with_weather"]["mae"]
    limit = ref * (1 + BASE["mae_tolerance"])
    assert production["mae"] <= limit, (
        f"MAE regressed: {production['mae']:.2f} > {limit:.2f} (baseline {ref:.2f} + {BASE['mae_tolerance']:.0%})")


def test_still_beats_persistence(production):
    assert production["mae"] < 0.75 * production["mae_persistence_24h"]


def test_weather_still_earns_its_place(slice_df, production):
    """If weather stops helping on the gate slice, ADR-0005's adoption needs revisiting."""
    assert production["mae"] <= gate_score(slice_df, FEATURES)["mae"]
