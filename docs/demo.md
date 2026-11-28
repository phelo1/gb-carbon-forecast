# GB Carbon Forecast in two minutes

## The problem

Britain's electricity gets much cleaner or dirtier within a day: on a windy night it can be under
50 gCO2/kWh, on a still winter evening over 250. If you can move a heavy load (an EV charge, a heat
pump boost, a batch job) by a few hours, you can cut its emissions a lot and often its price as well.
To do that you need two things: a forecast of carbon intensity for the next 24 hours, and an honest
measure of how much to trust it.

This project builds both from free, keyless public data: the grid operator's (NESO) carbon-intensity
API, Elexon's wind and demand forecasts, Octopus Agile retail prices and Open-Meteo weather forecasts.
Every forecast is made only from data that had been published at the time it is made.

## What it does

Twice a day a GitHub Action retrains the model on the last 45 days and publishes
[`forecast/latest.md`](../forecast/latest.md) (and `.json`): a half-hourly carbon forecast for the next
24 hours with an 80% band, and the best 2, 4 and 8-hour windows to run a load, both the cleanest one
and a clean-and-cheap one priced on Octopus Agile.

How it works:

1. **Collectors**, one per source, standard library only. A failing optional source (weather, prices)
   degrades the run instead of stopping it.
2. **Point-in-time feature table.** One row per (issue time, target half-hour), using only what was
   public at the issue time: Elexon's forecast as published then, and weather forecasts made 24 to 48
   hours ahead (Open-Meteo Previous Runs).
3. **Forecaster.** LightGBM predicting the change from the last observed value, plus conformal
   P10-P90 bands.
4. **Eval.** Rolling-origin backtest (retrain each day, forecast the next) scored on MAE and on
   *window regret*: how much dirtier the recommended 4-hour block really was than the best one.
5. **Recommender.** Picks the windows from the forecast and prices.

`scripts/forecast_now.py` runs these steps in order; GitHub Actions does the scheduling. A separate
Action saves NESO's own 48-hour forecast every hour, so we can later compare against it fairly.

## Results (63 test days to 27 Nov 2026, 71,808 scored half-hours)

| Model | MAE (gCO2/kWh) | 4h window regret |
|---|---|---|
| **Live model (LightGBM + weather forecasts)** | **20.0** | **5.5** |
| Same model without weather | 21.5 | 7.4 |
| Same half-hour yesterday (persistence) | 38.7 | 19.7 |

- 48% lower error than persistence. For a 4-hour EV charge, following the model lands you within
  5.5 gCO2/kWh of the best possible block on average.
- **Weather earned its place in an ablation** ([report](../reports/weather-ablation-2026-11-28.md),
  [ADR-0005](decisions/0005-weather-forecast-features.md)): honest, point-in-time weather forecasts cut
  MAE by 6.9% and window regret by 26%. Perfect-hindsight weather did no better, which is consistent
  with the honest version not leaking the future (the report also checks that directly).
- **The bands are honest about being imperfect:** an 80% band that covers 76% in backtest (raw
  quantile regression covered only 51%). Coverage still drops in unusual weeks; that is written up in
  [ADR-0004](decisions/0004-uncertainty-bands.md), not hidden.
- **Not claimed yet:** beating NESO's own day-ahead forecast. Its past day-ahead forecasts are not
  published, so we archive them ourselves from 27 Nov 2026 and will compare after about 60 days.

## Engineering choices worth a look

- **Point-in-time discipline** ([ADR-0002](decisions/0002-point-in-time-features-and-neso-snapshots.md)):
  NESO's history endpoint shows a near-final forecast (MAE 7.1) that would make any day-ahead model
  look bad; we found that on day one and built our own forecast archive instead.
- **CI regression gate:** every push reruns a small fixed backtest
  (`tests/test_regression_gate.py`) and fails if MAE gets more than 5% worse, or if weather stops
  helping.
- **Decision records** for every major choice, each with the evidence that settled it.

## How to run

```bash
git clone https://github.com/phelo1/gb-carbon-forecast && cd gb-carbon-forecast
pip install pandas lightgbm scikit-learn pytest
python -m pytest -q                                   # unit tests + regression gate (seconds)
python scripts/forecast_now.py --region C --loads 2,4,8   # live forecast -> forecast/latest.md
```

To reproduce the reports (needs a few minutes and network access to the public APIs):

```bash
python scripts/build_features.py --days 90            # point-in-time table, weather included
python scripts/backtest.py                            # -> reports/backtest-<date>.md
python scripts/weather_ablation.py                    # -> reports/weather-ablation-<date>.md
python scripts/backtest_uncertainty.py                # -> reports/uncertainty-<date>.md
```

Python 3.11+. Regions are Octopus DNO letters A to P (C is London).
