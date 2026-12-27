# GB carbon forecast, issued Sun 11:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 22:00 to Mon 00:00 | 41.0 | Sun 21:00 to Sun 23:00 | 42.7 | 1.79 |
| 4h | Sun 21:00 to Mon 01:00 | 43.9 | Sun 19:00 to Sun 23:00 | 49.6 | 4.49 |
| 8h | Sun 20:30 to Mon 04:30 | 46.2 | Sun 15:00 to Sun 23:00 | 58.5 | 12.65 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sun 11:30 | 43.7 | 48 to 84 | 36 | 6.95 |
| Sun 12:00 | 52.9 | 49 to 83 | 37 | 6.65 |
| Sun 12:30 | 55.2 | 54 to 93 | 34 | 7.44 |
| Sun 13:00 | 53.8 | 54 to 93 | 30 | 10.5 |
| Sun 13:30 | 55.5 | 56 to 95 | 30 | 8.81 |
| Sun 14:00 | 59.3 | 56 to 96 | 31 | 11.38 |
| Sun 14:30 | 64.8 | 56 to 105 | 32 | 11.54 |
| Sun 15:00 | 65.8 | 56 to 104 | 32 | 11.92 |
| Sun 15:30 | 68.5 | 57 to 106 | 31 | 11.29 |
| Sun 16:00 | 67.7 | 59 to 111 | 32 | 23.36 |
| Sun 16:30 | 68.3 | 58 to 112 | 32 | 24.36 |
| Sun 17:00 | 72.0 | 60 to 114 | 33 | 23.94 |
| Sun 17:30 | 66.6 | 58 to 116 | 33 | 23.9 |
| Sun 18:00 | 66.8 | 56 to 110 | 33 | 24.78 |
| Sun 18:30 | 63.8 | 53 to 105 | 33 | 23.01 |
| Sun 19:00 | 60.8 | 48 to 94 | 35 | 11.08 |
| Sun 19:30 | 59.4 | 40 to 94 | 34 | 8.34 |
| Sun 20:00 | 56.5 | 35 to 85 | 34 | 7.04 |
| Sun 20:30 | 49.7 | 31 to 82 | 35 | 2.28 |
| Sun 21:00 | 44.3 | 30 to 76 | 35 | 6.04 |
| Sun 21:30 | 43.1 | 30 to 75 | 36 | 0.88 |
| Sun 22:00 | 42.3 | 29 to 69 | 35 | 0.66 |
| Sun 22:30 | 41.0 | 29 to 66 | 35 | -0.41 |
| Sun 23:00 | 41.0 | 24 to 71 | 35 |  |
| Sun 23:30 | 39.8 | 24 to 71 | 39 |  |
| Mon 00:00 | 50.4 | 28 to 70 | 38 |  |
| Mon 00:30 | 49.0 | 28 to 70 | 38 |  |
| Mon 01:00 | 47.7 | 28 to 70 | 39 |  |
| Mon 01:30 | 47.7 | 28 to 70 | 39 |  |
| Mon 02:00 | 48.3 | 28 to 71 | 39 |  |
| Mon 02:30 | 48.4 | 28 to 71 | 41 |  |
| Mon 03:00 | 49.4 | 28 to 72 | 40 |  |
| Mon 03:30 | 48.3 | 27 to 73 | 41 |  |
| Mon 04:00 | 48.3 | 29 to 74 | 41 |  |
| Mon 04:30 | 50.3 | 32 to 75 | 41 |  |
| Mon 05:00 | 54.4 | 33 to 75 | 40 |  |
| Mon 05:30 | 56.0 | 36 to 86 | 40 |  |
| Mon 06:00 | 57.2 | 38 to 90 | 40 |  |
| Mon 06:30 | 57.2 | 38 to 90 | 43 |  |
| Mon 07:00 | 58.9 | 38 to 89 | 43 |  |
| Mon 07:30 | 56.4 | 38 to 88 | 43 |  |
| Mon 08:00 | 55.8 | 38 to 88 | 44 |  |
| Mon 08:30 | 53.1 | 41 to 88 | 45 |  |
| Mon 09:00 | 54.3 | 42 to 92 | 46 |  |
| Mon 09:30 | 57.4 | 42 to 92 | 45 |  |
| Mon 10:00 | 58.0 | 42 to 90 | 43 |  |
| Mon 10:30 | 58.7 | 42 to 90 | 44 |  |
