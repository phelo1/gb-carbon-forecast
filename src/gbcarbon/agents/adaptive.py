"""Persisted online adaptive conformal offset (ADR-0007, ADR-0008).

State lives in forecast/band_state.json: {"delta": float, "scored_through": ISO ts}. Each run scores
the previous published bands against actuals that have arrived since `scored_through`, nudges
delta by gamma * (miss_rate - 0.2) * SCALE * (slots / 48), and then widens new bands by delta.
Only realised past outcomes feed the update, so it stays point-in-time.
"""
from __future__ import annotations
import json
from pathlib import Path

GAMMA, SCALE, TARGET_MISS = 0.5, 100.0, 0.2
CLIP = (-30.0, 150.0)


def load_state(path: Path) -> dict:
    try:
        s = json.loads(Path(path).read_text())
        return {"delta": float(s["delta"]), "scored_through": s.get("scored_through")}
    except Exception:
        return {"delta": 0.0, "scored_through": None}


def update_state(state: dict, prev_rows: list[dict], actuals: dict) -> dict:
    """prev_rows: earlier forecast rows with ts_utc, ci_p10, ci_p90. actuals: ts_utc str -> value."""
    since = state.get("scored_through") or ""
    scored = [(r["ts_utc"], actuals[r["ts_utc"]], r["ci_p10"], r["ci_p90"]) for r in prev_rows
              if r.get("ci_p10") is not None and r.get("ci_p90") is not None
              and r["ts_utc"] in actuals and r["ts_utc"] > since]
    if not scored:
        return dict(state, n_scored=0)
    miss = sum(1 for _, y, lo, hi in scored if y < lo or y > hi) / len(scored)
    delta = state["delta"] + GAMMA * (miss - TARGET_MISS) * SCALE * min(len(scored) / 48, 1.0)
    return {"delta": float(min(max(delta, CLIP[0]), CLIP[1])), "scored_through": max(t for t, *_ in scored),
            "n_scored": len(scored), "last_miss_rate": round(miss, 3)}


def widen(lo: float, hi: float, delta: float) -> tuple[float, float]:
    return max(lo - delta, 0.0), hi + delta
