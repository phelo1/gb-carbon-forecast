# GB carbon forecast, issued Mon 13:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Tue 01:00 to Tue 03:00 | 46.7 | Mon 21:00 to Mon 23:00 | 52.0 | 7.9 |
| 4h | Mon 22:30 to Tue 02:30 | 46.9 | Mon 19:00 to Mon 23:00 | 56.7 | 11.81 |
| 8h | Mon 22:00 to Tue 06:00 | 48.2 | Mon 15:00 to Mon 23:00 | 68.2 | 18.77 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Mon 14:00 | 58.0 | 38 to 120 | 48 | 9.24 |
| Mon 14:30 | 62.0 | 38 to 121 | 54 | 11.86 |
| Mon 15:00 | 65.9 | 40 to 124 | 55 | 13.26 |
| Mon 15:30 | 68.6 | 42 to 132 | 53 | 17.14 |
| Mon 16:00 | 73.7 | 44 to 134 | 50 | 28.38 |
| Mon 16:30 | 87.0 | 52 to 135 | 52 | 29.48 |
| Mon 17:00 | 87.1 | 53 to 136 | 53 | 29.34 |
| Mon 17:30 | 85.9 | 54 to 137 | 52 | 28.8 |
| Mon 18:00 | 87.4 | 52 to 135 | 52 | 28.78 |
| Mon 18:30 | 81.9 | 49 to 132 | 51 | 30.66 |
| Mon 19:00 | 69.2 | 39 to 126 | 52 | 16.74 |
| Mon 19:30 | 63.4 | 28 to 120 | 52 | 16.89 |
| Mon 20:00 | 56.7 | 19 to 116 | 53 | 16.7 |
| Mon 20:30 | 56.6 | 18 to 107 | 52 | 12.53 |
| Mon 21:00 | 55.6 | 13 to 103 | 52 | 12.97 |
| Mon 21:30 | 56.0 | 10 to 104 | 53 | 6.66 |
| Mon 22:00 | 52.9 | 13 to 96 | 49 | 8.06 |
| Mon 22:30 | 43.5 | 10 to 92 | 50 | 3.92 |
| Mon 23:00 | 47.0 | 12 to 94 | 48 |  |
| Mon 23:30 | 47.0 | 12 to 94 | 46 |  |
| Tue 00:00 | 50.1 | 10 to 88 | 44 |  |
| Tue 00:30 | 47.6 | 10 to 89 | 41 |  |
| Tue 01:00 | 46.6 | 5 to 94 | 38 |  |
| Tue 01:30 | 45.9 | 4 to 94 | 38 |  |
| Tue 02:00 | 47.1 | 4 to 94 | 38 |  |
| Tue 02:30 | 47.3 | 4 to 94 | 39 |  |
| Tue 03:00 | 46.8 | 4 to 94 | 38 |  |
| Tue 03:30 | 46.7 | 4 to 94 | 38 |  |
| Tue 04:00 | 47.1 | 4 to 94 | 39 |  |
| Tue 04:30 | 48.4 | 6 to 96 | 39 |  |
| Tue 05:00 | 51.4 | 9 to 97 | 39 |  |
| Tue 05:30 | 55.8 | 14 to 111 | 40 |  |
| Tue 06:00 | 57.2 | 16 to 114 | 41 |  |
| Tue 06:30 | 61.5 | 18 to 114 | 42 |  |
| Tue 07:00 | 66.4 | 19 to 118 | 42 |  |
| Tue 07:30 | 65.0 | 20 to 122 | 42 |  |
| Tue 08:00 | 70.9 | 22 to 122 | 41 |  |
| Tue 08:30 | 73.8 | 22 to 128 | 39 |  |
| Tue 09:00 | 72.6 | 26 to 134 | 36 |  |
| Tue 09:30 | 71.4 | 26 to 135 | 36 |  |
| Tue 10:00 | 67.1 | 27 to 133 | 35 |  |
| Tue 10:30 | 62.6 | 27 to 132 | 34 |  |
| Tue 11:00 | 61.8 | 29 to 132 | 34 |  |
| Tue 11:30 | 61.5 | 29 to 134 | 36 |  |
| Tue 12:00 | 59.9 | 33 to 137 | 37 |  |
| Tue 12:30 | 60.3 | 34 to 137 | 37 |  |
