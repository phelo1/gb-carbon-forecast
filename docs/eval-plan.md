# Eval plan

## What we predict

National GB carbon intensity, half-hourly, for the 48 half-hours starting at forecast issue time
`T` (issued hourly). Horizon of record: **24 h ahead**.

## The baseline trap (found on day one)

The `/intensity/{from}/{to}` history endpoint returns NESO's *final* forecast for each half-hour,
made shortly before it happens. Over 30 days to 26 Nov 2026 that forecast scored **MAE 7.1 gCO2/kWh**.
Comparing a 24 h-ahead model against it would be unfair to us and meaningless to readers.

**Fix:** a snapshot job calls `/intensity/{T}/fw48h` every hour and stores
`(issued_at, ts_utc, ci_forecast)`. The fair baseline for horizon `h` is NESO's forecast issued at
`ts_utc - h`. We start snapshotting immediately so that history accumulates while we build.

## Metrics

| Metric | Why |
|---|---|
| MAE (gCO2/kWh) by horizon bucket (0–6 h, 6–12 h, 12–24 h, 24–48 h) | Headline accuracy |
| RMSE | Penalises the big misses that move a recommendation |
| Skill vs NESO: `1 - MAE_model / MAE_neso` | Single number for "did we beat the operator" |
| **Window regret** (gCO2/kWh): avg CI of the window we recommended minus avg CI of the truly best window of the same length | The metric that matters to a user charging an EV |
| Price regret (£/MWh), same idea | For the "cheapest" half of the promise |
| Hit rate: recommended window overlaps the true best window | Easy to explain |

## Baselines (scored on identical timestamps)

1. NESO forecast at matched horizon (the bar)
2. Persistence 24 h: same half-hour yesterday (30-day MAE 35.4)
3. Seasonal naive 7 d: same half-hour last week (30-day MAE 71.7)
4. Simple blend: NESO forecast corrected by our model's residual model (the likely winner)

## Protocol

- **Rolling-origin backtest:** train on everything before day `d`, forecast day `d`, step one day.
  No feature may use data published after the issue time (Elexon `publishTime` is kept for this).
- Minimum 60 days of out-of-sample issues before any claim; report per-month and by weather
  regime (high-wind vs low-wind days), since wind drives most of GB's variation.
- The backtest agent writes `reports/backtest-<date>.md` with tables and plots.

## CI regression gate (implemented 2026-11-28)

The full backtest takes minutes and needs data that is not in git, so CI runs a small fixed one:

- **Slice:** `tests/fixtures/gate_slice.csv.gz`, 24 days of the point-in-time feature table
  (issues 2026-10-28 to 2026-11-20, at 00/06/12/18 UTC, 4,608 rows, weather included).
- **Protocol:** rolling origin over the last 4 days of the slice, production feature set.
- **Baseline:** `tests/fixtures/gate_baseline.json` (MAE 12.28 gCO2/kWh with weather, 13.69 without,
  persistence 32.27 on the same rows).
- **Fails if:** MAE exceeds the baseline by more than **5%** (limit 12.90). The model uses LightGBM's
  fixed default seed, so the gate is deterministic for a given library version; with other seeds the
  slice scores 11.3 to 12.3, all inside the limit. Removing the lag and forecast features pushes MAE
  to 22, so real regressions are caught;
  the model stops beating 24h persistence by 25%; or weather features stop beating no-weather
  (which would reopen ADR-0005).
- **Moving the baseline** is deliberate: `python scripts/make_gate_slice.py --baseline-only` in the
  same commit as the change that justifies it.

## Definition of done for v1

- Beats persistence on every horizon bucket.
- Beats or matches NESO at 12–24 h, **or** reduces window regret vs NESO-based recommendations.
- Results reproducible from a clean clone with one command.
