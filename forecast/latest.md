# GB carbon forecast, issued Fri 11:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 02:00 to Sat 04:00 | 48.8 | Fri 21:00 to Fri 23:00 | 51.1 | 17.46 |
| 4h | Fri 22:30 to Sat 02:30 | 48.9 | Fri 19:00 to Fri 23:00 | 53.6 | 18.7 |
| 8h | Fri 22:00 to Sat 06:00 | 49.3 | Fri 15:00 to Fri 23:00 | 62.3 | 24.62 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Fri 12:00 | 55.7 | 53 to 117 | 53 | 22.58 |
| Fri 12:30 | 55.9 | 54 to 117 | 54 | 23.58 |
| Fri 13:00 | 62.9 | 55 to 119 | 54 | 22.87 |
| Fri 13:30 | 64.2 | 55 to 120 | 54 | 23.25 |
| Fri 14:00 | 70.3 | 54 to 125 | 54 | 21.66 |
| Fri 14:30 | 75.4 | 55 to 126 | 58 | 18.86 |
| Fri 15:00 | 79.4 | 49 to 128 | 58 | 19.82 |
| Fri 15:30 | 76.0 | 47 to 124 | 59 | 19.9 |
| Fri 16:00 | 71.6 | 53 to 124 | 60 | 35.05 |
| Fri 16:30 | 71.7 | 53 to 124 | 60 | 34.65 |
| Fri 17:00 | 68.9 | 43 to 134 | 61 | 34.45 |
| Fri 17:30 | 69.2 | 42 to 134 | 61 | 33.39 |
| Fri 18:00 | 66.0 | 42 to 133 | 61 | 34.57 |
| Fri 18:30 | 64.8 | 39 to 130 | 63 | 32.61 |
| Fri 19:00 | 60.0 | 38 to 122 | 63 | 21.25 |
| Fri 19:30 | 58.0 | 35 to 115 | 61 | 19.94 |
| Fri 20:00 | 52.2 | 27 to 112 | 63 | 20.23 |
| Fri 20:30 | 54.5 | 26 to 112 | 64 | 18.29 |
| Fri 21:00 | 53.0 | 23 to 108 | 64 | 20.1 |
| Fri 21:30 | 53.1 | 22 to 105 | 62 | 17.47 |
| Fri 22:00 | 49.6 | 23 to 107 | 60 | 17.5 |
| Fri 22:30 | 48.7 | 23 to 107 | 60 | 14.78 |
| Fri 23:00 | 48.8 | 21 to 107 | 58 |  |
| Fri 23:30 | 49.0 | 22 to 107 | 57 |  |
| Sat 00:00 | 49.0 | 21 to 103 | 54 |  |
| Sat 00:30 | 48.7 | 21 to 103 | 51 |  |
| Sat 01:00 | 48.6 | 21 to 104 | 50 |  |
| Sat 01:30 | 49.3 | 19 to 104 | 48 |  |
| Sat 02:00 | 48.7 | 19 to 103 | 44 |  |
| Sat 02:30 | 49.1 | 19 to 104 | 44 |  |
| Sat 03:00 | 48.9 | 18 to 100 | 43 |  |
| Sat 03:30 | 48.5 | 18 to 100 | 39 |  |
| Sat 04:00 | 49.0 | 18 to 102 | 36 |  |
| Sat 04:30 | 50.6 | 21 to 105 | 36 |  |
| Sat 05:00 | 50.7 | 20 to 103 | 37 |  |
| Sat 05:30 | 52.0 | 24 to 119 | 36 |  |
| Sat 06:00 | 52.1 | 27 to 124 | 37 |  |
| Sat 06:30 | 52.2 | 27 to 125 | 35 |  |
| Sat 07:00 | 50.9 | 27 to 118 | 35 |  |
| Sat 07:30 | 52.2 | 26 to 118 | 35 |  |
| Sat 08:00 | 56.1 | 24 to 119 | 33 |  |
| Sat 08:30 | 54.1 | 24 to 119 | 31 |  |
| Sat 09:00 | 55.1 | 24 to 118 | 29 |  |
| Sat 09:30 | 54.0 | 24 to 118 | 29 |  |
| Sat 10:00 | 53.3 | 24 to 118 | 30 |  |
| Sat 10:30 | 52.7 | 25 to 116 | 32 |  |
