# GB carbon forecast, issued Sat 19:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 02:00 to Sun 04:00 | 83.8 | Sun 02:30 to Sun 04:30 | 84.0 | 14.57 |
| 4h | Sun 01:00 to Sun 05:00 | 84.9 | Sun 01:00 to Sun 05:00 | 84.9 | 15.93 |
| 8h | Sat 21:00 to Sun 05:00 | 88.5 | Sat 21:00 to Sun 05:00 | 88.5 | 19.95 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 20:00 | 113.9 | 93 to 206 | 104 | 28.56 |
| Sat 20:30 | 104.2 | 92 to 202 | 99 | 25.47 |
| Sat 21:00 | 102.9 | 93 to 202 | 96 | 27.58 |
| Sat 21:30 | 100.8 | 90 to 202 | 95 | 25.9 |
| Sat 22:00 | 95.3 | 86 to 200 | 93 | 26.55 |
| Sat 22:30 | 89.8 | 84 to 199 | 90 | 22.96 |
| Sat 23:00 | 86.5 | 84 to 200 | 84 | 21.09 |
| Sat 23:30 | 83.8 | 84 to 201 | 78 | 23.12 |
| Sun 00:00 | 88.7 | 79 to 199 | 76 | 21.66 |
| Sun 00:30 | 89.7 | 79 to 200 | 79 | 22.98 |
| Sun 01:00 | 86.9 | 78 to 200 | 81 | 20.82 |
| Sun 01:30 | 86.6 | 78 to 200 | 80 | 17.03 |
| Sun 02:00 | 84.0 | 76 to 200 | 78 | 15.93 |
| Sun 02:30 | 83.5 | 75 to 200 | 76 | 14.66 |
| Sun 03:00 | 83.7 | 70 to 200 | 78 | 13.88 |
| Sun 03:30 | 84.1 | 71 to 200 | 78 | 15.06 |
| Sun 04:00 | 84.6 | 62 to 199 | 77 | 14.7 |
| Sun 04:30 | 85.8 | 64 to 200 | 72 | 15.36 |
| Sun 05:00 | 122.7 | 76 to 233 | 71 | 14.66 |
| Sun 05:30 | 125.7 | 78 to 235 | 71 | 14.1 |
| Sun 06:00 | 126.9 | 82 to 234 | 74 | 14.66 |
| Sun 06:30 | 125.9 | 83 to 235 | 75 | 15.78 |
| Sun 07:00 | 125.0 | 84 to 235 | 77 | 19.98 |
| Sun 07:30 | 127.4 | 84 to 235 | 78 | 21.66 |
