# GB carbon forecast, issued Sat 11:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 11:30 to Sat 13:30 | 43.4 | Sat 11:30 to Sat 13:30 | 43.4 | 8.88 |
| 4h | Sat 11:30 to Sat 15:30 | 47.1 | Sat 11:30 to Sat 15:30 | 47.1 | 8.71 |
| 8h | Sat 11:30 to Sat 19:30 | 52.8 | Sat 11:30 to Sat 19:30 | 52.8 | 14.04 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 11:30 | 43.0 | 37 to 83 | 33 | 9.02 |
| Sat 12:00 | 41.6 | 42 to 85 | 34 | 9.25 |
| Sat 12:30 | 42.4 | 42 to 86 | 36 | 9.16 |
| Sat 13:00 | 46.5 | 43 to 86 | 36 | 8.11 |
| Sat 13:30 | 47.6 | 43 to 88 | 34 | 8.86 |
| Sat 14:00 | 50.6 | 41 to 84 | 35 | 8.03 |
| Sat 14:30 | 52.4 | 41 to 86 | 36 | 8.42 |
| Sat 15:00 | 52.8 | 37 to 86 | 36 | 8.86 |
| Sat 15:30 | 52.9 | 37 to 87 | 36 | 10.45 |
| Sat 16:00 | 55.3 | 40 to 82 | 37 | 22.87 |
| Sat 16:30 | 55.5 | 36 to 89 | 37 | 23.87 |
| Sat 17:00 | 52.6 | 34 to 94 | 37 | 22.99 |
| Sat 17:30 | 50.9 | 34 to 93 | 38 | 22.33 |
| Sat 18:00 | 68.1 | 34 to 91 | 37 | 23.06 |
| Sat 18:30 | 66.0 | 30 to 91 | 36 | 20.86 |
| Sat 19:00 | 66.0 | 28 to 89 | 37 | 8.52 |
| Sat 19:30 | 66.5 | 22 to 82 | 37 | 5.66 |
| Sat 20:00 | 62.3 | 17 to 78 | 37 | 1.7 |
| Sat 20:30 | 61.6 | 18 to 78 | 37 | -1.34 |
| Sat 21:00 | 61.2 | 14 to 76 | 37 | 0.44 |
| Sat 21:30 | 60.9 | 14 to 71 | 36 | -2.96 |
| Sat 22:00 | 61.3 | 14 to 74 | 35 | 0.88 |
| Sat 22:30 | 59.6 | 12 to 77 | 35 | 0.3 |
| Sat 23:00 | 58.7 | 12 to 79 | 35 |  |
| Sat 23:30 | 58.8 | 12 to 79 | 33 |  |
| Sun 00:00 | 59.6 | 12 to 76 | 31 |  |
| Sun 00:30 | 58.1 | 12 to 76 | 33 |  |
| Sun 01:00 | 57.6 | 12 to 77 | 36 |  |
| Sun 01:30 | 57.3 | 12 to 77 | 37 |  |
| Sun 02:00 | 57.7 | 12 to 76 | 34 |  |
| Sun 02:30 | 57.7 | 12 to 76 | 31 |  |
| Sun 03:00 | 56.2 | 12 to 77 | 35 |  |
| Sun 03:30 | 56.7 | 12 to 77 | 36 |  |
| Sun 04:00 | 56.9 | 14 to 79 | 38 |  |
| Sun 04:30 | 56.5 | 16 to 80 | 40 |  |
| Sun 05:00 | 58.0 | 17 to 86 | 44 |  |
| Sun 05:30 | 61.0 | 19 to 94 | 48 |  |
| Sun 06:00 | 60.9 | 21 to 95 | 53 |  |
| Sun 06:30 | 60.8 | 21 to 96 | 57 |  |
| Sun 07:00 | 60.5 | 22 to 96 | 58 |  |
| Sun 07:30 | 61.1 | 22 to 94 | 61 |  |
| Sun 08:00 | 64.3 | 22 to 96 | 64 |  |
| Sun 08:30 | 64.1 | 24 to 98 | 67 |  |
| Sun 09:00 | 64.8 | 27 to 98 | 69 |  |
| Sun 09:30 | 64.6 | 26 to 101 | 67 |  |
| Sun 10:00 | 64.6 | 26 to 98 | 64 |  |
