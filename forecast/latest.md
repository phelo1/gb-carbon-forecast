# GB carbon forecast, issued Tue 12:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 03:30 to Wed 05:30 | 43.5 | Tue 21:00 to Tue 23:00 | 53.5 | 5.23 |
| 4h | Wed 02:00 to Wed 06:00 | 44.1 | Tue 19:00 to Tue 23:00 | 63.2 | 10.32 |
| 8h | Wed 00:00 to Wed 08:00 | 45.8 | Tue 15:00 to Tue 23:00 | 76.0 | 19.18 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 13:00 | 50.6 | 36 to 126 | 47 | 10.78 |
| Tue 13:30 | 54.1 | 36 to 129 | 47 | 12.38 |
| Tue 14:00 | 59.2 | 38 to 129 | 47 | 14.91 |
| Tue 14:30 | 68.8 | 41 to 134 | 51 | 17.07 |
| Tue 15:00 | 74.5 | 46 to 135 | 49 | 17.95 |
| Tue 15:30 | 80.2 | 48 to 136 | 49 | 18.9 |
| Tue 16:00 | 89.7 | 54 to 136 | 52 | 30.86 |
| Tue 16:30 | 96.0 | 55 to 134 | 53 | 32.06 |
| Tue 17:00 | 98.8 | 57 to 135 | 55 | 30.8 |
| Tue 17:30 | 97.5 | 57 to 134 | 54 | 30.88 |
| Tue 18:00 | 89.1 | 56 to 135 | 54 | 31.57 |
| Tue 18:30 | 84.9 | 46 to 138 | 52 | 31.24 |
| Tue 19:00 | 84.9 | 45 to 126 | 50 | 18.74 |
| Tue 19:30 | 78.7 | 38 to 123 | 50 | 17.86 |
| Tue 20:00 | 66.4 | 27 to 121 | 50 | 14.42 |
| Tue 20:30 | 61.8 | 21 to 114 | 49 | 10.62 |
| Tue 21:00 | 58.1 | 8 to 108 | 51 | 10.58 |
| Tue 21:30 | 57.2 | 10 to 106 | 49 | 4.48 |
| Tue 22:00 | 50.4 | 11 to 99 | 51 | 4.82 |
| Tue 22:30 | 48.4 | 9 to 96 | 51 | 1.03 |
| Tue 23:00 | 49.4 | 9 to 94 | 50 |  |
| Tue 23:30 | 47.8 | 8 to 93 | 51 |  |
| Wed 00:00 | 46.8 | 7 to 85 | 49 |  |
| Wed 00:30 | 47.6 | 6 to 91 | 48 |  |
| Wed 01:00 | 47.8 | 4 to 94 | 47 |  |
| Wed 01:30 | 46.3 | 4 to 94 | 45 |  |
| Wed 02:00 | 44.3 | 2 to 94 | 43 |  |
| Wed 02:30 | 44.2 | 2 to 96 | 41 |  |
| Wed 03:00 | 43.7 | 3 to 96 | 41 |  |
| Wed 03:30 | 43.5 | 3 to 96 | 40 |  |
| Wed 04:00 | 44.2 | 2 to 98 | 40 |  |
| Wed 04:30 | 43.5 | 6 to 100 | 40 |  |
| Wed 05:00 | 43.0 | 7 to 103 | 42 |  |
| Wed 05:30 | 46.2 | 9 to 114 | 43 |  |
| Wed 06:00 | 49.1 | 12 to 116 | 46 |  |
| Wed 06:30 | 48.4 | 17 to 117 | 47 |  |
| Wed 07:00 | 48.1 | 17 to 123 | 45 |  |
| Wed 07:30 | 46.6 | 18 to 126 | 46 |  |
| Wed 08:00 | 54.5 | 22 to 130 | 43 |  |
| Wed 08:30 | 53.5 | 22 to 134 | 42 |  |
| Wed 09:00 | 55.7 | 23 to 133 | 42 |  |
| Wed 09:30 | 52.6 | 26 to 135 | 40 |  |
| Wed 10:00 | 49.0 | 26 to 135 | 40 |  |
| Wed 10:30 | 46.3 | 25 to 135 | 39 |  |
| Wed 11:00 | 45.4 | 24 to 134 | 39 |  |
| Wed 11:30 | 45.3 | 24 to 134 | 41 |  |
| Wed 12:00 | 46.4 | 24 to 134 | 42 |  |
