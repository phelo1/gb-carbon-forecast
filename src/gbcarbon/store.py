"""Plain CSV storage under data/raw/<source>/<name>.csv. Swap for Parquet/DuckDB later (see ADR-0001)."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data" / "raw"


def write_rows(source: str, name: str, rows: list[dict]) -> Path:
    path = ROOT / source / f"{name}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    cols: list[str] = []
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    return path


def read_rows(source: str, name: str) -> list[dict]:
    path = ROOT / source / f"{name}.csv"
    with path.open() as f:
        return list(csv.DictReader(f))
