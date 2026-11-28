# ADR-0003: LightGBM residual forecaster and Agile-priced recommendations

- Status: Accepted
- Date: 2026-11-28

## Context

Phase 2 needed a model that beats naive baselines honestly, trains in seconds (so it can retrain
on every run in CI), and is explainable in an interview. Phase 4 needed a "cheapest" signal that
means something to a household.

## Decision

- **Model:** LightGBM, L1 loss, predicting `y - ci_last_obs` (change from the last observed
  half-hour). Residual targets transfer across seasons and degrade to persistence, not nonsense.
  Features: horizon, time of day/week, last observation, 24h and 7d lags, Elexon wind and demand
  forecasts as published at issue time, and forecast wind share.
- **Retrain every run** on the last 45 days instead of shipping a pickled model: no model
  registry, no drift between training and serving code, and seasonal shifts are tracked
  automatically. Cost is about a minute of CI.
- **Price = Octopus Agile** half-hourly retail rates (public, keyless, published ~16:00 UK for
  the next day), per DNO region, default London (C). Wholesale MID stays as a training/analysis
  signal, not the user-facing price.
- **Two recommendations per load length:** cleanest (carbon only) and balanced (0.7 carbon,
  0.3 price, min-max normalised over the horizon).
- **Publish as files** (`forecast/latest.json`, `forecast/latest.md`) committed twice daily by a
  GitHub Action. Any front end (a Page, a Home Assistant integration) reads the JSON.

## Results at decision time

Rolling-origin backtest, 63 test days to 2026-11-27: MAE 21.5 gCO2/kWh vs 38.7 for 24h
persistence (44% skill); 4h-window regret 7.4 vs 19.7.

## Consequences

- Recommendations only extend as far as published Agile prices for the balanced view; carbon-only
  windows always cover 24h.
- Head-to-head with NESO's 24h-ahead forecast waits on ~60 days of our snapshots (ADR-0002).
