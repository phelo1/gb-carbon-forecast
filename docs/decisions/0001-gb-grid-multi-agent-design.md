# ADR-0001: Forecast GB carbon intensity with a multi-agent pipeline

- Status: Accepted
- Date: 2026-11-27

## Context

The goal is a portfolio project that shows real forecasting and agent-orchestration skill, with a
useful output: "run your heavy load in these hours". The first idea was Ireland (EirGrid + Met
Éireann), but Irish data is harder to pull programmatically and has no public carbon forecast to
benchmark against.

## Decision

1. **Grid: Great Britain.** NESO's Carbon Intensity API publishes actuals *and* its own forecast,
   Elexon Insights publishes fuel mix, wind and demand forecasts and prices, all keyless.
2. **Target:** national half-hourly carbon intensity (gCO2/kWh), forecast for the next 24 h.
3. **Baseline to beat:** NESO's own forecast, captured as it was published 24 h ahead (see `docs/eval-plan.md`).
4. **Agents, each with one job:** per-source collectors, feature builder, forecaster,
   backtest/eval, recommender, and an orchestrator that runs them and isolates failures.
   A failing source degrades the run; it never kills it.
   *Update 2026-11-28:* the orchestrator was never built as a separate component. What exists is a
   sequential run script (`scripts/forecast_now.py`) that calls each step in a fixed order and wraps
   optional sources so they degrade the run, plus GitHub Actions for scheduling. No dynamic routing,
   retries across agents or run-report store; the run log is the `run` field of `forecast/latest.json`.
5. **Collectors are stdlib-only** (urllib/json/csv) so they run anywhere, including GitHub Actions,
   with no install step. Modelling dependencies (pandas, LightGBM) are added only in the
   forecaster.
6. **Storage starts as CSV in `data/raw/`**, git-ignored. Move to Parquet + DuckDB when the history
   passes ~1 year or joins get slow.
7. **All times stored as UTC ISO-8601.** GB settlement periods are a presentation detail; DST makes
   them a frequent source of off-by-one bugs.
8. **"Cheapest" uses Elexon's Market Index Price (APX provider)** as a wholesale proxy. Retail
   time-of-use tariffs (for example Octopus Agile) can be added later as a user-specific layer.

## Consequences

- Honest benchmark: we can say exactly how much better or worse we are than the system operator.
- Weather forecasts at a few points are a coarse proxy for GB wind/solar output; Elexon's wind
  forecast and NESO's embedded forecasts carry most of that signal.
- Open-Meteo's free tier is rate-limited per IP; collectors report the failure and carry on, and
  production runs should cache or stagger requests.
