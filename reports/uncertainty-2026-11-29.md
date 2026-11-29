# Uncertainty backtest 2026-11-29

Rolling origin, 32 test days (2026-09-26 to 2026-11-27), 36,112 scored half-hours. Target: an 80% band (P10 to P90) that contains the actual 80% of the time. Point-in-time features only (ADR-0002).

| Band | Coverage | Mean width (gCO2/kWh) | Interval score | Pinball P10 | Pinball P90 |
|---|---|---|---|---|---|
| LightGBM quantile (raw) | 50.2% | 38.0 | 114.8 | 5.12 | 6.36 |
| Conformal, 7-day calibration | 75.2% | 68.7 | 104.5 | 5.35 | 5.10 |
| Conformal, 14-day calibration | 73.4% | 69.8 | 107.2 | 5.45 | 5.27 |
| Conformal, 3-day calibration | 74.0% | 65.9 | 104.7 | 5.39 | 5.08 |
| Conformal, 21-day calibration | 74.5% | 73.6 | 109.8 | 5.58 | 5.40 |

## Coverage by horizon (14-day conformal band)

| Horizon | Coverage | Mean width |
|---|---|---|
| 0-6h | 71.0% | 58.6 |
| 6-12h | 72.8% | 69.1 |
| 12-24h | 74.9% | 75.9 |

## Coverage by week (14-day conformal band)

| Week starting | Coverage |
|---|---|
| 2026-09-21 | 62.9% |
| 2026-09-28 | 68.8% |
| 2026-10-05 | 93.9% |
| 2026-10-12 | 77.9% |
| 2026-10-19 | 78.8% |
| 2026-10-26 | 74.2% |
| 2026-11-02 | 62.1% |
| 2026-11-09 | 80.9% |
| 2026-11-16 | 73.5% |
| 2026-11-23 | 45.2% |

## Why this matters for the recommender

A 4h charging window whose P90 is still below the next-best window's P10 is a confident pick;
overlapping bands mean the choice is close and price should decide. forecast/latest.md shows
the band next to every half-hour so a user can see when the forecast is unsure.
