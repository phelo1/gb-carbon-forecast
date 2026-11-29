# ADR-0007: Online adaptive conformal offset

Status: accepted as validated experiment; not yet wired into forecast_now.py

Problem: 7-day CQR bands cover 75.3% against an 80% target (ADR-0004, ADR-0006), because wind regimes shift between calibration week and test day.

Tried: after each test day, add a carried offset delta to the band half-widths, updated by delta += gamma * (day miss rate - 0.2) * 100 gCO2/kWh (in the spirit of Gibbs and Candes 2021). Only past days feed the update. scripts/backtest_adaptive.py, 63 days.

Result (reports/adaptive-2026-11-29.md): gamma 0.5 gives coverage 79.5% (from 75.3%), mean width 75.0 (from 68.7), interval score 99.5 (from 102.3, lower is better), worst-day coverage 30% (from 8%). gamma 1 and 2 hit 80% but overreact: wider bands and worse scores.

Decision: gamma 0.5 is the pick, since it improves coverage and the interval score together. Not shipped live yet because the offset is state: it needs persisting between the twice-daily Actions runs (a small JSON in forecast/ updated from realised outcomes). That is the next step.
