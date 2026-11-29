# ADR-0006: Calibration window sweep for conformal bands

Status: accepted (no change to production default)

Question: is the 75% coverage (target 80%) caused by a stale calibration window? Tried 3, 7, 14 and 21 days (32 test days, 36,112 half-hours; reports/uncertainty-2026-11-29.md).

Result: coverage 74.0 / 75.2 / 73.4 / 74.5%. Interval score 104.7 / 104.5 / 107.2 / 109.8. Window length does not move coverage; a faster-adapting window is not the fix. Keeping 7 days (best interval score, tied with 3).

Reading: the shortfall is exchangeability breaking between calibration week and test day (regime shifts in wind), not calibration staleness. Next candidates: regime-aware (wind-forecast-bucketed) widening, or online adaptive conformal (Gibbs and Candes 2021) updating the miscoverage level after each day.
