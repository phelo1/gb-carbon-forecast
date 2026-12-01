# GB Carbon Forecast

Forecast Great Britain's grid carbon intensity (gCO2/kWh) 24 hours ahead, and tell people **when to run heavy loads** (EV charging, heat pumps, batch compute) so they use the cleanest and cheapest electricity.

Built as a **pipeline of single-purpose agents** (collectors, feature builder, forecaster, eval, recommender), and scored honestly against the grid operator's own published forecast. Two-minute overview: [`docs/demo.md`](docs/demo.md).

## Why GB

Britain publishes the best free, keyless grid data in Europe: half-hourly generation by fuel, day-ahead wind and demand forecasts, market prices, and (crucially) **NESO's own carbon-intensity forecast**, which gives us a real baseline to beat instead of a strawman.

## Architecture

![Architecture: run script and scheduler, collectors, feature builder, forecaster, eval agent, recommender](docs/img/architecture.png)

<details><summary>Text version</summary>

```
                 ┌──────── Run script (forecast_now.py) + GitHub Actions ────────────┐
                 │  Actions schedule; script runs steps in order, degrades on errors │
                 └──────┬──────────────┬──────────────┬──────────────┬──────────────┘
                        │              │              │              │
        Collector agents (one per source, isolated failures)        │
   ┌────────────────┐ ┌────────────┐ ┌───────────────┐ ┌───────────────┐
   │ Carbon Int. API│ │ Elexon BMRS│ │ NESO Portal   │ │ Open-Meteo    │
   │ target+baseline│ │ mix, wind, │ │ (collected,   │ │ wind, solar,  │
   │                │ │ demand, £  │ │ not a feature)│ │ temperature   │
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

Each agent is a Python module with one job and a plain input/output contract. There is no separate orchestrator process: `scripts/forecast_now.py` is a sequential run script that calls the sources in a fixed order and lets optional ones (weather, prices, bands) fail without killing the run, recording what happened in `run` inside `forecast/latest.json`; GitHub Actions does the scheduling. Design choices are recorded in [`docs/decisions`](docs/decisions).

## Data sources (all free, no API key)

| Source | Endpoint | Used for |
|---|---|---|
| NESO Carbon Intensity API | `api.carbonintensity.org.uk` | Target (actual gCO2/kWh), NESO forecast baseline, generation mix |
| Elexon Insights | `data.elexon.co.uk/bmrs/api/v1` | Generation by fuel (FUELHH), day-ahead wind (WINDFOR), demand (NDF/TSDF), market index price (MID) |
| NESO Data Portal | `api.neso.energy` (CKAN) | Embedded wind/solar forecasts, historic demand |
| Octopus Energy | `api.octopus.energy` | Agile half-hourly retail prices by region (the "cheapest" signal) |
| Open-Meteo | `api.open-meteo.com` (live), `previous-runs-api.open-meteo.com` (training) | Forecast wind at 100 m, solar radiation and temperature at 5 grid-relevant points ([ADR-0005](docs/decisions/0005-weather-forecast-features.md)) |

## Status

| Phase | State |
|---|---|
| 0. Collectors + docs | ✅ working (stdlib-only, tested against live APIs) |
| 1. NESO forecast snapshotting + point-in-time feature table | ✅ hourly snapshots via GitHub Actions; 30-day as-of table built |
| 2. Forecaster v1 (LightGBM on point-in-time forecasts + lags) | ✅ 44% better than persistence |
| 3. Rolling-origin backtest agent | ✅ 63 test days; NESO head-to-head once ~60 days of snapshots exist |
| 4. Live recommender with Octopus Agile prices | ✅ [`forecast/latest.md`](forecast/latest.md) |
| 5. Scheduled runs (GitHub Actions) | ✅ NESO snapshots hourly; forecast published 04:30 and 16:30 UTC |
| 6b. Adaptive offset live ([ADR-0008](docs/decisions/0008-persisted-adaptive-offset.md)): persisted in forecast/band_state.json, backtest coverage 79.5% | ✅ |
| 6. Uncertainty bands (conformal P10-P90) | ✅ 75% coverage on an 80% target, vs 51% for raw quantiles ([ADR-0004](docs/decisions/0004-uncertainty-bands.md)) |
| 7. Weather forecast features + ablation | ✅ point-in-time Open-Meteo forecasts cut MAE 6.9% and 4h regret 26% ([ADR-0005](docs/decisions/0005-weather-forecast-features.md)) |
| CI regression gate | ✅ fixed backtest slice in `tests/`; fails if MAE regresses more than 5% |

## Today's forecast

Retrained and republished twice a day: **[forecast/latest.md](forecast/latest.md)** (machine-readable: [`forecast/latest.json`](forecast/latest.json)). It gives the cleanest 2h, 4h and 8h windows for the next 24 hours, plus a clean-and-cheap window priced on Octopus Agile.

```bash
python scripts/forecast_now.py --region C --loads 2,4,8   # any DNO region A-P
```

## Results so far

Backtest (rolling origin, 63 test days to 27 Nov 2026, 71,808 scored half-hours, point-in-time features only):

| Model | MAE 0-6h | MAE 12-24h | MAE all | 4h-window regret |
|---|---|---|---|---|
| **Forecaster + weather forecasts (live model)** | **17.8** | **21.3** | **20.0** | **5.5** |
| Forecaster v1, no weather | 18.5 | 23.0 | 21.5 | 7.4 |
| Persistence 24h | 38.7 | 38.7 | 38.7 | 19.7 |
| Last observation | 21.8 | 41.6 | 35.3 | 35.7 |

For a 4-hour EV charge, following the model lands you within 5.5 gCO2/kWh of the cleanest possible block on average, versus 19.7 with yesterday's pattern. That is 48% skill over persistence on MAE.

The weather rows only use forecasts that existed at issue time (Open-Meteo Previous Runs, day-1/day-2 lead). Perfect-hindsight weather (ERA5) and short-lead archived forecasts were run as labelled ablations and did **not** beat the honest version: [`reports/weather-ablation-2026-11-28.md`](reports/weather-ablation-2026-11-28.md). Full reports: [`reports/`](reports).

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
python scripts/weather_ablation.py    # with/without weather ablation -> reports/ (resumable: --budget 90)
python -m pytest                      # unit tests + CI regression gate (fixed backtest slice)
```

Python 3.11+. Collectors use only the standard library.

## Repo layout

```
src/gbcarbon/collectors/   one module per data source
src/gbcarbon/features.py   point-in-time (as-of) feature builder
src/gbcarbon/agents/       forecaster, rolling backtest + CI gate scoring, recommender
reports/                   dated backtest reports
data/snapshots/            our own archive of NESO forecast vintages (committed hourly)
scripts/                   runnable entry points
docs/decisions/            architecture decision records
docs/eval-plan.md          how we score, and what counts as winning
tests/                     unit tests + regression gate (tests/fixtures: fixed slice + baseline)
```

## License

MIT


**Adaptive bands (ADR-0007, 2026-11-29):** online offset update lifts 80% band coverage from 75.3% to 79.5% and improves interval score 102.3 to 99.5 (reports/adaptive-2026-11-29.md). Live wiring pending.
