"""Record NESO's live 48h carbon-intensity forecast as it stands right now.

NESO does not archive its forecast vintages, so the only way to know what NESO predicted 24h
ahead is to save it ourselves. Run hourly (GitHub Actions does this). Appends to
data/snapshots/neso_fw48h/<YYYY-MM>.csv with columns issued_utc, ts_utc, horizon_h, ci_forecast.
"""
from __future__ import annotations

import csv
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gbcarbon.collectors import CarbonIntensityCollector  # noqa: E402

COLS = ["issued_utc", "ts_utc", "horizon_h", "ci_forecast"]


def main() -> int:
    now = datetime.now(timezone.utc)
    issued = now.replace(minute=0 if now.minute < 30 else 30, second=0, microsecond=0)
    rows = CarbonIntensityCollector().forecast_48h(issued)
    path = ROOT / "data" / "snapshots" / "neso_fw48h" / f"{issued:%Y-%m}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    if path.exists():
        with path.open() as f:
            seen = {(r["issued_utc"], r["ts_utc"]) for r in csv.DictReader(f)}
    new = []
    for r in rows:
        ts = datetime.fromisoformat(r["ts_utc"])
        if ts <= issued or r["ci_forecast"] is None:
            continue
        key = (issued.isoformat(), r["ts_utc"])
        if key in seen:
            continue
        new.append({"issued_utc": key[0], "ts_utc": key[1],
                    "horizon_h": (ts - issued).total_seconds() / 3600, "ci_forecast": r["ci_forecast"]})
    write_header = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        if write_header:
            w.writeheader()
        w.writerows(new)
    print(f"{issued.isoformat()}: +{len(new)} rows -> {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
