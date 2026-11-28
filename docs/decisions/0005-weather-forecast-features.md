# ADR-0005: Open-Meteo weather forecasts as features, point-in-time via the Previous Runs API

- Status: Accepted
- Date: 2026-11-28

## Context

Wind and solar output drive most of GB's carbon-intensity swings. Elexon's WINDFOR gives a
transmission-level wind forecast, but nothing in v1 knew about solar, embedded wind or
temperature-driven demand. ADR-0002 forbids training on weather that was not knowable at issue
time, and the Open-Meteo **forecast** endpoint hit its shared daily limit from the build sandbox
(again on 2026-11-28), so we could not record live forecasts ourselves for a backfill.

Open-Meteo offers three archives of *past* weather, which are not equally honest:

| Endpoint | What it is | Point-in-time at 24 h ahead? |
|---|---|---|
| `archive-api` (ERA5) | Reanalysis, i.e. observed weather | No: perfect hindsight |
| `historical-forecast-api` | One seamless series stitched from the first ~0-6 h of successive model runs | No: a 20 h-ahead row would use a forecast made 2 h before |
| `previous-runs-api` `_previous_day1/2` | The value each model predicted 24 h / 48 h before valid time | **Yes**, with the lead rule below |

## Decision

1. **Training and backtest features come from the Previous Runs API.** Lead rule: a `_previous_day1`
   value comes from a run initialised at least 24 h before valid time; allowing 6 h for that run to
   be published, it is public by `ts - 18h`. So horizons up to 18 h use day1 and longer horizons use
   day2 (public by `ts - 42h`). Implemented in `features.WeatherAsOf`, unit-tested.
2. **Live runs (`forecast_now.py`) use the Open-Meteo forecast API**, the freshest forecast at issue
   time. If it is rate limited, they fall back to the Previous Runs API (same lead rule, still
   published before T); if that fails too, the run serves the v1 no-weather model and says so in
   `run.weather` in `forecast/latest.json`.
3. **Features:** 100 m wind at North Sea offshore and Scottish onshore points, shortwave radiation
   at the south-of-England solar point and London, 2 m temperature at Midlands and London, plus the
   mean of the two winds and the two temperatures. Hourly values cover both half-hours.
4. **Historical Forecast and ERA5 appear only in the ablation**, labelled as optimistic / perfect
   weather (`scripts/weather_ablation.py`).
5. **Adoption rule, fixed before the run:** adopt only if point-in-time weather lowers rolling-backtest
   MAE or 4 h window regret.

## Evidence (reports/weather-ablation-2026-11-28.md; 63 rolling-origin days, 71,808 half-hours per variant)

| Variant | MAE 0-6h | MAE 12-24h | MAE all | 4h regret |
|---|---|---|---|---|
| No weather (v1) | 18.48 | 23.04 | 21.50 | 7.43 |
| **+ weather, point-in-time** | **17.76** | **21.31** | **20.01 (-6.9%)** | **5.53** |
| + weather, Historical Forecast (ablation only) | 18.20 | 22.08 | 20.66 | 5.23 |
| + weather, ERA5 (ablation only) | 18.58 | 22.27 | 20.93 | 5.24 |

Both criteria improve, so weather is **adopted**. The gain (~1.5 gCO2/kWh MAE, ~1.9 regret) is well
outside seed noise (~0.4). The three weather sources are within noise of each other: the value is in
knowing the *shape* of tomorrow's wind and sun, not in a perfect forecast of it.

## Consequences

- Skill vs 24 h persistence rises from 44% to 48% (MAE 20.0 vs 38.7).
- Train/serve skew: live forecasts are fresher than the day1/day2 values the model trained on. That
  can only make live inputs more accurate than in training; the backtest numbers are the conservative
  ones. The fallback path removes the skew when the forecast API is unavailable.
- Weather barely moves band coverage (75.3% to 76.0%); adaptive conformal remains the fix for
  regime-dependent coverage (ADR-0004).
- The CI regression gate (`tests/test_regression_gate.py`) runs on the production feature set and
  also fails if weather stops beating no-weather on its fixed slice, which would reopen this ADR.
- Previous Runs data starts January 2024 for most models, which is enough for any training window
  we use. Adds no dependencies: the collector is stdlib-only.
