# ADR-0002: Point-in-time features and our own NESO forecast archive

- Status: Accepted
- Date: 2026-11-27

## Context

A 24h-ahead forecast is only meaningful if every input was knowable 24 h earlier. Two traps:

1. **NESO's history endpoint** returns the final, near-time forecast for each half-hour
   (30-day MAE 7.1 gCO2/kWh). It is not what NESO predicted a day ahead, and NESO does not
   publish older vintages.
2. **Elexon forecasts are revised** many times a day. Joining the latest revision onto a past
   target leaks the future into training.

## Decision

- **Snapshot NESO hourly.** `scripts/snapshot_neso.py` saves the live 48h forecast with its issue
  time to `data/snapshots/neso_fw48h/<YYYY-MM>.csv`, committed to the repo by a scheduled GitHub
  Action. This archive is the fair baseline: NESO's forecast for `ts` issued at `ts - h`.
- **Rebuild Elexon vintages.** Elexon keeps every published version of WINDFOR and NDF, so
  `forecast_vintages()` backfills them and `Vintages.as_of(ts, T)` returns the latest value
  published at or before issue time `T`.
- **Long-format training table.** One row per (issue hour `T`, target half-hour `ts`), 48 targets
  per issue, with `horizon_h` as a feature. Lags are only used when they are on or before `T`.
- **Weather reanalysis is excluded from honest features.** Open-Meteo's archive is observed
  weather, not a forecast; it may only be used in a clearly labelled "perfect-weather" ablation.
  Live runs use the Open-Meteo forecast.

## Consequences

- The NESO head-to-head starts accumulating from 2026-11-27 and needs ~60 days before we claim a
  result. Model work proceeds meanwhile against persistence and against NESO's near-time number.
- Snapshot data (~2 MB/month) lives in git: simple, auditable, free.
