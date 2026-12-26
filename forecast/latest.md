# GB carbon forecast, issued Sat 22:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 00:30 to Sun 02:30 | 45.6 | Sun 00:30 to Sun 02:30 | 45.6 | -0.85 |
| 4h | Sat 22:30 to Sun 02:30 | 45.9 | Sat 22:30 to Sun 02:30 | 45.9 | -0.75 |
| 8h | Sat 22:30 to Sun 06:30 | 48.7 | Sat 22:30 to Sun 06:30 | 48.7 | -0.92 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 22:30 | 45.6 | 30 to 70 | 43 | 0.3 |
| Sat 23:00 | 45.6 | 30 to 71 | 41 | -1.42 |
| Sat 23:30 | 46.0 | 31 to 71 | 39 | -0.87 |
| Sun 00:00 | 47.5 | 31 to 70 | 38 | -0.64 |
| Sun 00:30 | 45.4 | 31 to 70 | 37 | -0.44 |
| Sun 01:00 | 45.1 | 31 to 70 | 36 | -0.74 |
| Sun 01:30 | 45.5 | 30 to 69 | 35 | -0.98 |
| Sun 02:00 | 46.5 | 30 to 70 | 35 | -1.23 |
| Sun 02:30 | 46.9 | 29 to 70 | 33 | 0.0 |
| Sun 03:00 | 47.6 | 28 to 71 | 33 | -0.96 |
| Sun 03:30 | 47.6 | 29 to 71 | 33 | -1.17 |
| Sun 04:00 | 50.3 | 28 to 75 | 34 | -0.94 |
| Sun 04:30 | 51.8 | 29 to 77 | 36 | -1.24 |
| Sun 05:00 | 53.2 | 32 to 78 | 37 | -0.94 |
| Sun 05:30 | 57.0 | 36 to 94 | 38 | -1.7 |
| Sun 06:00 | 57.1 | 37 to 96 | 40 | -1.8 |
| Sun 06:30 | 57.5 | 36 to 96 | 42 | 0.37 |
| Sun 07:00 | 57.2 | 35 to 96 | 44 | 0.66 |
| Sun 07:30 | 58.0 | 36 to 97 | 46 | 3.46 |
| Sun 08:00 | 57.4 | 38 to 98 | 47 | 1.34 |
| Sun 08:30 | 54.4 | 40 to 101 | 46 | 6.06 |
| Sun 09:00 | 53.4 | 40 to 100 | 52 | 3.5 |
| Sun 09:30 | 52.6 | 41 to 103 | 54 | 5.56 |
| Sun 10:00 | 53.3 | 37 to 104 | 52 | 5.81 |
| Sun 10:30 | 53.4 | 37 to 104 | 53 | 5.51 |
| Sun 11:00 | 52.4 | 38 to 105 | 53 | 6.01 |
| Sun 11:30 | 53.7 | 39 to 104 | 52 | 6.95 |
| Sun 12:00 | 60.5 | 40 to 101 | 52 | 6.65 |
| Sun 12:30 | 61.1 | 42 to 101 | 54 | 7.44 |
| Sun 13:00 | 62.1 | 42 to 101 | 49 | 10.5 |
| Sun 13:30 | 65.8 | 42 to 105 | 48 | 8.81 |
| Sun 14:00 | 68.9 | 42 to 113 | 48 | 11.38 |
| Sun 14:30 | 72.1 | 42 to 115 | 45 | 11.54 |
| Sun 15:00 | 69.4 | 41 to 118 | 42 | 11.92 |
| Sun 15:30 | 69.4 | 43 to 116 | 42 | 11.29 |
| Sun 16:00 | 66.1 | 42 to 115 | 42 | 23.36 |
| Sun 16:30 | 66.7 | 42 to 114 | 40 | 24.36 |
| Sun 17:00 | 68.1 | 42 to 117 | 38 | 23.94 |
| Sun 17:30 | 69.1 | 41 to 115 | 38 | 23.9 |
| Sun 18:00 | 70.7 | 42 to 113 | 40 | 24.78 |
| Sun 18:30 | 65.6 | 39 to 110 | 41 | 23.01 |
| Sun 19:00 | 63.3 | 38 to 99 | 41 | 11.08 |
| Sun 19:30 | 63.2 | 30 to 96 | 42 | 8.34 |
| Sun 20:00 | 56.8 | 27 to 92 | 43 | 7.04 |
| Sun 20:30 | 55.7 | 26 to 92 | 44 | 2.28 |
| Sun 21:00 | 52.0 | 21 to 87 | 45 | 6.04 |
| Sun 21:30 | 50.0 | 21 to 86 | 44 | 0.88 |
