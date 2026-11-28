# GB Carbon Forecast

Forecast Great Britain's grid carbon intensity (gCO2/kWh) 24 hours ahead, and tell people **when to run heavy loads** (EV charging, heat pumps, batch compute) so they use the cleanest and cheapest electricity.

Built as a **multi-agent pipeline**, and scored honestly against the grid operator's own published forecast.

## Why GB

Britain publishes the best free, keyless grid data in Europe: half-hourly generation by fuel, day-ahead wind and demand forecasts, market prices, and (crucially) **NESO's own carbon-intensity forecast**, which gives us a real baseline to beat instead of a strawman.

## Architecture

![Architecture: orchestrator, five collector agents, feature builder, forecaster, eval agent, recommender](docs/img/architecture.png)

<details><summary>Text version</summary>

```
                 ┌────────────────────────── Orchestrator ──────────────────────────┐
                 │  schedules runs, routes failures, writes a run report            │
                 └──────┬──────────────┬──────────────┬──────────────┬──────────────┘
                        │              │              │              │
        Collector agents (one per source, isolated failures)        │
   ┌────────────────┐ ┌────────────┐ ┌───────────────┐ ┌───────────────┐
   │ Carbon Int. API│ │ Elexon BMRS│ │ NESO Portal   │ │ Open-Meteo    │
   │ target+baseline│ │ mix, wind, │ │ embedded wind │ │ wind, solar,  │
   │                │ │ demand, £  │ │ /solar, demand│ │ temperature   │
   └───────┬────────┘ └─────┬──────┘ └──────┬────────┘ └──────┬────────┘
           └───────────────┬┴───────────────┴─────────────────┘
                           ▼
                  Feature builder (half-hourly UTC grid)
                           ▼
                 Forecaster agent ──► Backtest / Eval agent ◄── NESO forecast snapshots
                           ▼                     │ (MAE, RMSE, window-regret)
                 Recommender agent ◄─────────────┘
                 "Charge 01:30–05:30 UTC: ~98 gCO2/kWh, ~£71/MWh"
```

</details>

Each agent has one job, a typed input/output contract, and its own tests. Design choices are recorded in [`docs/decisions`](docs/decisions).

## Data sources (all free, no API key)

| Source | Endpoint | Used for |
|---|---|---|
| NESO Carbon Intensity API | `api.carbonintensity.org.uk` | Target (actual gCO2/kWh), NESO forecast baseline, generation mix |
| Elexon Insights | `data.elexon.co.uk/bmrs/api/v1` | Generation by fuel (FUELHH), day-ahead wind (WINDFOR), demand (NDF/TSDF), market index price (MID) |
| NESO Data Portal | `api.neso.energy` (CKAN) | Embedded wind/solar forecasts, historic demand |
| Octopus Energy | `api.octopus.energy` | Agile half-hourly retail prices by region (the "cheapest" signal) |
| Open-Meteo | `api.open-meteo.com`, `archive-api.open-meteo.com` | Wind at 100 m, solar radiation, temperature, cloud at 5 grid-relevant points |

## Status

| Phase | State |
|---|---|
| 0. Collectors + docs | ✅ working (stdlib-only, tested against live APIs) |
| 1. NESO forecast snapshotting + point-in-time feature table | ✅ hourly snapshots via GitHub Actions; 30-day as-of table built |
| 2. Forecaster v1 (LightGBM on point-in-time forecasts + lags) | ✅ 44% better than persistence |
| 3. Rolling-origin backtest agent | ✅ 63 test days; NESO head-to-head once ~60 days of snapshots exist |
| 4. Live recommender with Octopus Agile prices | ✅ [`forecast/latest.md`](forecast/latest.md) |
| 5. Scheduled runs (GitHub Actions) | ✅ NESO snapshots hourly; forecast published 04:30 and 16:30 UTC |
| 6. Uncertainty bands (conformal P10-P90) | ✅ 75% coverage on an 80% target, vs 51% for raw quantiles ([ADR-0004](docs/decisions/0004-uncertainty-bands.md)) |

## Today's forecast

Retrained and republished twice a day: **[forecast/latest.md](forecast/latest.md)** (machine-readable: [`forecast/latest.json`](forecast/latest.json)). It gives the cleanest 2h, 4h and 8h windows for the next 24 hours, plus a clean-and-cheap window priced on Octopus Agile.

```bash
python scripts/forecast_now.py --region C --loads 2,4,8   # any DNO region A-P
```

## Results so far

Backtest (rolling origin, 63 test days to 27 Nov 2026, 71,808 scored half-hours, point-in-time features only):

| Model | MAE 0-6h | MAE 12-24h | 4h-window regret |
|---|---|---|---|
| **Forecaster v1 (LightGBM)** | **18.5** | **23.0** | **7.4** |
| Persistence 24h | 38.7 | 38.7 | 19.7 |
| Last observation | 21.8 | 41.6 | 35.7 |

For a 4-hour EV charge, following the model lands you within 7.4 gCO2/kWh of the cleanest possible block on average, versus 19.7 with yesterday's pattern. Full report: [`reports/`](reports).

### How sure is it?

Every half-hour in the live forecast carries an 80% band. Raw LightGBM quantile bands looked tidy but contained the actual only **51%** of the time; conformal calibration on the latest week brings that to **75%** with the best interval score of the three variants. It still drifts in unusual weather weeks, and that gap is written up rather than hidden: [`reports/uncertainty-2026-11-28.md`](reports/uncertainty-2026-11-28.md), [ADR-0004](docs/decisions/0004-uncertainty-bands.md).

Reference point (30 days to 26 Nov 2026, 1,105 half-hours): NESO's near-time forecast MAE 7.1 gCO2/kWh, 24h persistence 35.4, 7-day seasonal naive 71.7. See [`docs/eval-plan.md`](docs/eval-plan.md) for why the 7.1 is **not** the bar a 24h-ahead model should be judged against.

## Quick start

```bash
python scripts/collect.py --days 30   # pulls every source into data/raw/
python scripts/baseline_eval.py       # scores NESO + naive baselines
python scripts/build_features.py --days 30  # point-in-time training table
python scripts/snapshot_neso.py       # save NESO's live 48h forecast (runs hourly in CI)
pip install pandas lightgbm scikit-learn && python scripts/backtest.py   # rolling-origin backtest -> reports/
python scripts/backtest_uncertainty.py  # coverage of the 80% bands -> reports/
python -m pytest                      # unit tests
```

Python 3.11+. Collectors use only the standard library.

## Repo layout

```
src/gbcarbon/collectors/   one module per data source
src/gbcarbon/features.py   point-in-time (as-of) feature builder
src/gbcarbon/agents/       forecaster, backtest, recommender (orchestrator next)
reports/                   dated backtest reports
data/snapshots/            our own archive of NESO forecast vintages (committed hourly)
scripts/                   runnable entry points
docs/decisions/            architecture decision records
docs/eval-plan.md          how we score, and what counts as winning
tests/                     unit tests
```

## License

MIT
