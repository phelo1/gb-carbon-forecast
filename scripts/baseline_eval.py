"""Score NESO's forecast and naive baselines on collected history. Run after collect.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from gbcarbon.agents.backtest import score_history  # noqa: E402
from gbcarbon.store import read_rows  # noqa: E402

print(json.dumps(score_history(read_rows("carbon_intensity", "history")), indent=2))
