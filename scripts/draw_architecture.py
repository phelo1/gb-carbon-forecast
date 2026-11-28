"""Render docs/img/architecture.png (the README diagram). python scripts/draw_architecture.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "docs" / "img" / "architecture.png"
C = {"orch": "#2f3e4e", "src": "#d9e8f5", "agent": "#fbe3c8", "eval": "#d8efd9", "out": "#efe0f5", "ext": "#eeeeee"}

fig, ax = plt.subplots(figsize=(13, 8.2), dpi=150)
ax.set_xlim(0, 13); ax.set_ylim(0, 8.2); ax.axis("off")


def box(x, y, w, h, title, sub="", color="#fff", tc="#1b1b1b"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=color, ec="#5a6773", lw=1.2))
    ax.text(x + w / 2, y + h / 2 + (0.15 if sub else 0), title, ha="center", va="center",
            fontsize=10.5, weight="bold", color=tc)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.2, sub, ha="center", va="center", fontsize=8.2, color=tc)
    return (x, y, w, h)


def arrow(a, b, label="", rad=0.0, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=13, lw=1.3, color="#4b5763",
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls))
    if label:
        ax.text((a[0] + b[0]) / 2 + 0.08, (a[1] + b[1]) / 2, label, fontsize=7.8, color="#4b5763", va="center")


box(0.4, 7.15, 12.2, 0.75, "Run script + scheduler  (scripts/forecast_now.py + GitHub Actions)",
    "Actions schedule runs  ·  script calls each source in a fixed order  ·  optional sources degrade, never crash  ·  run log in latest.json", C["orch"], "white")
srcs = [("Carbon Intensity", "target + NESO forecast"), ("Elexon BMRS", "wind & demand fc vintages"),
        ("NESO Data Portal", "collected, not yet a feature"), ("Octopus Agile", "half-hourly £ by region"),
        ("Open-Meteo", "wind/solar/temp forecasts")]
xs = [0.4, 2.9, 5.4, 7.9, 10.4]
for i, (x, (t, s)) in enumerate(zip(xs, srcs)):
    box(x, 5.55, 2.2, 0.95, t, s, C["ext"] if i == 2 else C["src"])
    if i != 2:  # the live run does not call the NESO portal yet
        arrow((x + 1.1, 7.15), (x + 1.1, 6.5))

fb = box(1.6, 3.95, 5.0, 0.95, "Feature builder", "as-of table: only data published before issue time", C["agent"])
for x in xs[:2] + xs[4:]:
    arrow((x + 1.1, 5.55), (4.1, 4.9), rad=0.0)
fc = box(1.6, 2.35, 5.0, 0.95, "Forecaster agent", "LightGBM residual + P10-P90 conformal bands", C["agent"])
arrow((4.1, 3.95), (4.1, 3.3))
ev = box(7.7, 2.35, 4.9, 0.95, "Backtest / Eval agent", "rolling origin · MAE · window regret · coverage", C["eval"])
snap = box(7.7, 3.95, 4.9, 0.95, "NESO snapshot archive", "hourly Action archives NESO 48h vintages", C["ext"])
arrow((10.15, 3.95), (10.15, 3.3), "fair baseline")
arrow((6.6, 2.82), (7.7, 2.82))
ax.text(6.75, 2.95, "forecasts", fontsize=7.8, color="#4b5763")
rec = box(1.6, 0.6, 5.0, 1.0, "Recommender agent", "cleanest & clean+cheap 2/4/8h windows", C["agent"])
arrow((4.1, 2.35), (4.1, 1.6))
ax.plot([9.0, 9.0, 7.15, 7.15], [5.55, 5.25, 5.25, 1.35], color="#4b5763", lw=1.3)
arrow((7.15, 1.35), (6.6, 1.35))
ax.text(7.22, 4.5, "prices", fontsize=7.8, color="#4b5763", rotation=90)
out = box(7.7, 0.6, 4.9, 1.0, "forecast/latest.md + .json", "published 04:30 and 16:30 UTC", C["out"])
arrow((6.6, 1.1), (7.7, 1.1))
arrow((10.15, 2.35), (10.15, 1.6), "reports/", ls="--")
ax.text(6.5, 0.15, "github.com/phelo1/gb-carbon-forecast", ha="center", fontsize=8.5, color="#7a8590")
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print(OUT)
