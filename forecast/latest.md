# GB carbon forecast, issued Wed 11:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 02:00 to Thu 04:00 | 53.6 | Wed 21:00 to Wed 23:00 | 72.2 | 9.19 |
| 4h | Thu 01:00 to Thu 05:00 | 55.2 | Wed 19:00 to Wed 23:00 | 84.9 | 13.41 |
| 8h | Wed 21:30 to Thu 05:30 | 62.2 | Wed 15:00 to Wed 23:00 | 102.6 | 23.44 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 12:00 | 88.0 | 57 to 131 | 75 | 22.16 |
| Wed 12:30 | 90.0 | 58 to 131 | 78 | 22.45 |
| Wed 13:00 | 90.9 | 57 to 131 | 77 | 22.42 |
| Wed 13:30 | 95.7 | 59 to 132 | 77 | 22.06 |
| Wed 14:00 | 95.8 | 59 to 136 | 77 | 21.72 |
| Wed 14:30 | 98.7 | 59 to 138 | 76 | 22.44 |
| Wed 15:00 | 104.3 | 62 to 142 | 75 | 22.26 |
| Wed 15:30 | 113.3 | 71 to 143 | 71 | 24.4 |
| Wed 16:00 | 123.3 | 75 to 145 | 71 | 35.81 |
| Wed 16:30 | 126.6 | 77 to 146 | 70 | 37.46 |
| Wed 17:00 | 125.9 | 68 to 157 | 70 | 37.46 |
| Wed 17:30 | 123.9 | 68 to 155 | 70 | 37.32 |
| Wed 18:00 | 123.6 | 65 to 153 | 70 | 37.76 |
| Wed 18:30 | 121.4 | 63 to 152 | 69 | 35.37 |
| Wed 19:00 | 117.0 | 60 to 148 | 70 | 20.86 |
| Wed 19:30 | 104.1 | 58 to 143 | 70 | 18.86 |
| Wed 20:00 | 87.3 | 40 to 140 | 69 | 16.93 |
| Wed 20:30 | 82.1 | 38 to 138 | 69 | 13.86 |
| Wed 21:00 | 72.4 | 34 to 128 | 68 | 14.58 |
| Wed 21:30 | 72.6 | 32 to 126 | 68 | 9.91 |
| Wed 22:00 | 72.4 | 30 to 121 | 68 | 7.59 |
| Wed 22:30 | 71.5 | 29 to 120 | 69 | 4.66 |
| Wed 23:00 | 69.9 | 21 to 125 | 67 |  |
| Wed 23:30 | 70.2 | 21 to 125 | 62 |  |
| Thu 00:00 | 65.9 | 15 to 120 | 60 |  |
| Thu 00:30 | 62.3 | 15 to 120 | 60 |  |
| Thu 01:00 | 57.6 | 13 to 119 | 62 |  |
| Thu 01:30 | 56.3 | 13 to 119 | 60 |  |
| Thu 02:00 | 54.7 | 12 to 119 | 61 |  |
| Thu 02:30 | 54.5 | 12 to 119 | 60 |  |
| Thu 03:00 | 52.6 | 12 to 120 | 60 |  |
| Thu 03:30 | 52.6 | 12 to 120 | 61 |  |
| Thu 04:00 | 55.3 | 13 to 120 | 63 |  |
| Thu 04:30 | 58.3 | 16 to 121 | 66 |  |
| Thu 05:00 | 68.9 | 23 to 130 | 71 |  |
| Thu 05:30 | 79.8 | 28 to 148 | 73 |  |
| Thu 06:00 | 81.4 | 35 to 147 | 77 |  |
| Thu 06:30 | 89.7 | 35 to 149 | 78 |  |
| Thu 07:00 | 96.0 | 38 to 148 | 81 |  |
| Thu 07:30 | 99.6 | 37 to 148 | 83 |  |
| Thu 08:00 | 100.4 | 40 to 154 | 82 |  |
| Thu 08:30 | 102.2 | 42 to 155 | 87 |  |
| Thu 09:00 | 101.4 | 43 to 155 | 94 |  |
| Thu 09:30 | 104.9 | 45 to 165 | 90 |  |
| Thu 10:00 | 102.1 | 44 to 157 | 97 |  |
| Thu 10:30 | 94.3 | 44 to 157 | 107 |  |
