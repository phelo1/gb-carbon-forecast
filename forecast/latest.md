# GB carbon forecast, issued Tue 00:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Tue 03:00 to Tue 05:00 | 56.8 | Tue 03:00 to Tue 05:00 | 56.8 | 2.28 |
| 4h | Tue 01:00 to Tue 05:00 | 57.6 | Tue 01:30 to Tue 05:30 | 57.6 | 2.39 |
| 8h | Tue 01:00 to Tue 09:00 | 64.4 | Tue 01:00 to Tue 09:00 | 64.4 | 3.6 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 01:00 | 59.9 | 38 to 94 | 54 | 3.13 |
| Tue 01:30 | 58.2 | 38 to 94 | 51 | 2.66 |
| Tue 02:00 | 57.7 | 38 to 94 | 50 | 2.66 |
| Tue 02:30 | 57.8 | 38 to 94 | 52 | 2.66 |
| Tue 03:00 | 57.9 | 38 to 95 | 50 | 2.4 |
| Tue 03:30 | 56.9 | 38 to 96 | 47 | 1.85 |
| Tue 04:00 | 56.1 | 39 to 96 | 46 | 2.47 |
| Tue 04:30 | 56.1 | 38 to 100 | 45 | 2.4 |
| Tue 05:00 | 60.0 | 41 to 99 | 47 | 2.03 |
| Tue 05:30 | 66.1 | 47 to 112 | 48 | 2.5 |
| Tue 06:00 | 67.8 | 48 to 116 | 47 | 1.26 |
| Tue 06:30 | 73.0 | 47 to 121 | 45 | 5.91 |
| Tue 07:00 | 77.2 | 48 to 124 | 45 | 0.46 |
| Tue 07:30 | 76.9 | 48 to 125 | 46 | 7.86 |
| Tue 08:00 | 74.5 | 48 to 126 | 41 | 7.32 |
| Tue 08:30 | 74.1 | 51 to 131 | 38 | 9.98 |
| Tue 09:00 | 70.4 | 54 to 135 | 38 | 11.28 |
| Tue 09:30 | 68.8 | 53 to 135 | 37 | 10.99 |
| Tue 10:00 | 63.7 | 54 to 135 | 37 | 9.31 |
| Tue 10:30 | 62.8 | 55 to 137 | 35 | 9.25 |
| Tue 11:00 | 63.0 | 56 to 136 | 35 | 8.7 |
| Tue 11:30 | 62.7 | 57 to 136 | 36 | 8.08 |
| Tue 12:00 | 59.0 | 55 to 137 | 38 | 8.34 |
| Tue 12:30 | 62.1 | 49 to 143 | 40 | 9.95 |
| Tue 13:00 | 65.1 | 53 to 147 | 40 | 10.78 |
| Tue 13:30 | 66.2 | 54 to 149 | 40 | 12.38 |
| Tue 14:00 | 69.3 | 55 to 148 | 40 | 14.91 |
| Tue 14:30 | 75.3 | 56 to 154 | 42 | 17.07 |
| Tue 15:00 | 86.2 | 58 to 159 | 42 | 17.95 |
| Tue 15:30 | 87.9 | 61 to 160 | 43 | 18.9 |
| Tue 16:00 | 100.5 | 65 to 156 | 43 | 30.86 |
| Tue 16:30 | 108.7 | 65 to 155 | 43 | 32.06 |
| Tue 17:00 | 108.0 | 65 to 155 | 42 | 30.8 |
| Tue 17:30 | 105.5 | 65 to 155 | 44 | 30.88 |
| Tue 18:00 | 102.1 | 65 to 154 | 43 | 31.57 |
| Tue 18:30 | 96.6 | 61 to 153 | 42 | 31.24 |
| Tue 19:00 | 95.5 | 57 to 145 | 42 | 18.74 |
| Tue 19:30 | 84.8 | 52 to 140 | 42 | 17.86 |
| Tue 20:00 | 76.1 | 46 to 141 | 43 | 14.42 |
| Tue 20:30 | 77.0 | 38 to 134 | 43 | 10.62 |
| Tue 21:00 | 69.7 | 29 to 129 | 42 | 10.58 |
| Tue 21:30 | 67.4 | 29 to 128 | 43 | 4.48 |
| Tue 22:00 | 62.2 | 28 to 113 | 42 | 4.82 |
| Tue 22:30 | 59.0 | 27 to 110 | 38 | 1.03 |
| Tue 23:00 | 60.8 | 27 to 108 | 36 |  |
| Tue 23:30 | 62.1 | 27 to 109 | 33 |  |
| Wed 00:00 | 55.1 | 25 to 104 | 33 |  |
