# Uncertainty backtest 2026-11-28

Rolling origin, 63 test days (2026-09-26 to 2026-11-27), 71,808 scored half-hours. Target: an 80% band (P10 to P90) that contains the actual 80% of the time. Point-in-time features only (ADR-0002).

| Band | Coverage | Mean width (gCO2/kWh) | Interval score | Pinball P10 | Pinball P90 |
|---|---|---|---|---|---|
| LightGBM quantile (raw) | 50.9% | 38.4 | 113.1 | 4.92 | 6.39 |
| Conformal, 7-day calibration | 75.3% | 68.7 | 102.3 | 5.16 | 5.07 |
| Conformal, 14-day calibration | 74.6% | 69.9 | 104.9 | 5.26 | 5.24 |

## Coverage by horizon (14-day conformal band)

| Horizon | Coverage | Mean width |
|---|---|---|
| 0-6h | 73.9% | 58.8 |
| 6-12h | 75.2% | 69.2 |
| 12-24h | 74.6% | 75.8 |

## Coverage by week (14-day conformal band)

| Week starting | Coverage |
|---|---|
| 2026-09-21 | 57.6% |
| 2026-09-28 | 68.5% |
| 2026-10-05 | 87.4% |
| 2026-10-12 | 80.3% |
| 2026-10-19 | 79.8% |
| 2026-10-26 | 79.9% |
| 2026-11-02 | 64.4% |
| 2026-11-09 | 86.6% |
| 2026-11-16 | 79.3% |
| 2026-11-23 | 34.6% |

## Why this matters for the recommender

A 4h charging window whose P90 is still below the next-best window's P10 is a confident pick;
overlapping bands mean the choice is close and price should decide. forecast/latest.md shows
the band next to every half-hour so a user can see when the forecast is unsure.
