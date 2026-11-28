# ADR-0004: 80% uncertainty bands via conformalized quantile regression

Date: 2026-11-28 · Status: accepted

## Context
A single number ("98 gCO2/kWh at 03:00") hides how sure the model is. A user choosing between two charging windows needs to know whether the difference is real. We want an 80% band (P10 to P90) that actually contains the outcome about 80% of the time, out of sample.

## Options
1. **Raw LightGBM quantile regression** (objective=quantile, alpha 0.1 and 0.9) on the same residual target as the point model.
2. **Empirical residual quantiles** of the point model per horizon. Simple, but constant width: it cannot say "tonight is windy and uncertain, tomorrow is calm".
3. **Conformalized quantile regression (CQR)**, Romano, Patterson and Candès (2019): option 1, then hold back the latest days of training, measure how far the raw band misses, and widen it per horizon bucket by the amount that would have achieved 80% there.

## Decision
Option 3, with a 7-day calibration window and three horizon buckets (0-6h, 6-12h, 12-48h).

## Evidence (reports/uncertainty-2026-11-28.md; 63 rolling-origin days, 71,808 half-hours)

| Band | Coverage (target 80%) | Mean width | Interval score |
|---|---|---|---|
| Raw quantile | 50.9% | 38.4 | 113.1 |
| CQR, 7-day calibration | 75.3% | 68.7 | **102.3** |
| CQR, 14-day calibration | 74.6% | 69.9 | 104.9 |

- Raw quantile bands are badly overconfident: they miss half the time. Shipping them would have been worse than shipping nothing.
- CQR fixes most of the gap and has the best interval score (width plus miss penalty), so it is a better band, not just a wider one.
- It still under-covers by ~5 points, and coverage swings by week (35% in the week of 23 Nov, 87% in others). Conformal guarantees assume the calibration week looks like the test week; GB weather regimes break that. Calibration length (7 vs 14 days) barely matters, so the fix is not "more data".

## Consequences
- forecast/latest.md shows the band on every half-hour, labelled with the measured 75% coverage rather than a promised 80%.
- Next: make the band respond to the regime (weather-forecast features from Open-Meteo, and/or adaptive conformal inference that updates the widening online from each day's misses). The coverage-by-week table is the regression test for that work.
