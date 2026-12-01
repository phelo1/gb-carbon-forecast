"""Recommender agent (v0): pick the best contiguous window for a flexible load.

Score = w_carbon * normalised carbon + w_price * normalised price. Lower is better.
"""
from __future__ import annotations


def best_window(slots: list[dict], hours: float, w_carbon: float = 0.7, w_price: float = 0.3) -> dict:
    """slots: half-hourly dicts with ts_utc, ci (gCO2/kWh) and optional price (GBP/MWh)."""
    n = max(1, int(round(hours * 2)))
    if len(slots) < n:
        raise ValueError("not enough forecast slots for that load length")

    def norm(key: str) -> list[float]:
        vals = [s.get(key) for s in slots]
        if any(v is None for v in vals):
            return [0.0] * len(slots)
        lo, hi = min(vals), max(vals)
        return [0.0 if hi == lo else (v - lo) / (hi - lo) for v in vals]

    c, p = norm("ci"), norm("price")
    has_price = all(s.get("price") is not None for s in slots)  # partial price coverage: carbon only
    wc, wp = (w_carbon, w_price) if has_price else (1.0, 0.0)
    score = [wc * c[i] + wp * p[i] for i in range(len(slots))]
    best = min(range(len(slots) - n + 1), key=lambda i: sum(score[i:i + n]))
    window = slots[best:best + n]
    return {
        "start_utc": window[0]["ts_utc"],
        "end_slot_utc": window[-1]["ts_utc"],
        "avg_ci": round(sum(s["ci"] for s in window) / n, 1),
        "avg_price": round(sum(s["price"] for s in window) / n, 2) if has_price else None,
    }
