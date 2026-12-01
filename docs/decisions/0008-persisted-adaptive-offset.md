# ADR-0008: Persist the adaptive conformal offset between runs

Status: accepted, live 2026-12-01

Problem: ADR-0007 validated an online offset (gamma 0.5, coverage 75.3% -> 79.5%) but it is state, and the Actions runner is stateless.

Decision: forecast/band_state.json holds {delta, scored_through}. Each run (twice daily) scores the previously published bands in forecast/latest.json against actuals that arrived after scored_through, updates delta by gamma * (miss_rate - 0.2) * 100 * (slots / 48), clipped to [-30, 150], then widens the new bands by delta. Pure logic is in src/gbcarbon/agents/adaptive.py with a unit test.

Tradeoffs: scoring the applied (already widened) bands matches the backtest. Runs twice a day, so each update is weighted by the share of a day scored, which approximates the daily update that was backtested; the live variant itself is not separately backtested. Failure to read state or the previous forecast degrades to delta unchanged and is logged in the run record.
