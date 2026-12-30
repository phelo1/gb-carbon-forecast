# GB carbon forecast, issued Wed 22:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 00:30 to Thu 02:30 | 46.7 | Thu 02:30 to Thu 04:30 | 48.0 | 12.59 |
| 4h | Wed 23:00 to Thu 03:00 | 47.0 | Thu 00:30 to Thu 04:30 | 47.3 | 14.11 |
| 8h | Wed 22:30 to Thu 06:30 | 49.6 | Wed 22:30 to Thu 06:30 | 49.6 | 13.75 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 22:30 | 48.7 | 43 to 87 | 53 | 15.65 |
| Wed 23:00 | 45.6 | 42 to 91 | 56 | 16.69 |
| Wed 23:30 | 45.5 | 41 to 91 | 53 | 15.61 |
| Thu 00:00 | 49.9 | 38 to 88 | 53 | 13.66 |
| Thu 00:30 | 46.5 | 38 to 88 | 56 | 16.84 |
| Thu 01:00 | 46.7 | 37 to 88 | 61 | 16.5 |
| Thu 01:30 | 46.1 | 36 to 86 | 65 | 14.3 |
| Thu 02:00 | 47.6 | 35 to 88 | 66 | 14.9 |
| Thu 02:30 | 47.7 | 35 to 88 | 67 | 13.66 |
| Thu 03:00 | 47.1 | 35 to 82 | 71 | 13.34 |
| Thu 03:30 | 48.8 | 34 to 82 | 71 | 11.43 |
| Thu 04:00 | 48.2 | 36 to 78 | 73 | 11.91 |
| Thu 04:30 | 52.6 | 36 to 80 | 74 | 11.86 |
| Thu 05:00 | 53.4 | 37 to 84 | 74 | 11.01 |
| Thu 05:30 | 59.6 | 40 to 102 | 78 | 10.69 |
| Thu 06:00 | 59.3 | 44 to 102 | 79 | 11.93 |
| Thu 06:30 | 58.7 | 45 to 112 | 79 | 13.66 |
| Thu 07:00 | 55.0 | 46 to 114 | 78 | 12.06 |
| Thu 07:30 | 53.3 | 47 to 113 | 87 | 14.7 |
| Thu 08:00 | 59.1 | 48 to 125 | 90 | 16.19 |
| Thu 08:30 | 58.2 | 49 to 118 | 88 | 21.54 |
| Thu 09:00 | 59.8 | 49 to 119 | 86 | 21.87 |
| Thu 09:30 | 56.5 | 48 to 119 | 85 | 23.43 |
| Thu 10:00 | 54.7 | 48 to 121 | 80 | 23.23 |
| Thu 10:30 | 54.3 | 48 to 120 | 73 | 22.03 |
| Thu 11:00 | 54.8 | 48 to 116 | 70 | 20.65 |
| Thu 11:30 | 55.5 | 47 to 116 | 71 | 20.88 |
| Thu 12:00 | 54.4 | 47 to 118 | 72 | 21.22 |
| Thu 12:30 | 55.1 | 47 to 117 | 73 | 20.74 |
| Thu 13:00 | 55.0 | 45 to 115 | 80 | 22.1 |
| Thu 13:30 | 61.2 | 49 to 119 | 77 | 22.96 |
| Thu 14:00 | 68.3 | 54 to 121 | 88 | 24.94 |
| Thu 14:30 | 68.6 | 60 to 122 | 100 | 26.46 |
| Thu 15:00 | 74.9 | 60 to 119 | 104 | 25.13 |
| Thu 15:30 | 79.6 | 65 to 115 | 104 | 26.4 |
| Thu 16:00 | 84.2 | 66 to 116 | 106 | 37.22 |
| Thu 16:30 | 86.0 | 69 to 116 | 104 | 39.01 |
| Thu 17:00 | 89.4 | 70 to 124 | 106 | 38.47 |
| Thu 17:30 | 81.2 | 69 to 120 | 109 | 38.65 |
| Thu 18:00 | 74.2 | 66 to 120 | 110 | 39.01 |
| Thu 18:30 | 71.0 | 64 to 125 | 110 | 37.86 |
| Thu 19:00 | 68.3 | 54 to 113 | 112 | 25.98 |
| Thu 19:30 | 66.3 | 50 to 110 | 112 | 25.5 |
| Thu 20:00 | 56.3 | 43 to 106 | 110 | 25.7 |
| Thu 20:30 | 52.5 | 36 to 104 | 111 | 22.26 |
| Thu 21:00 | 50.7 | 36 to 104 | 112 | 24.18 |
| Thu 21:30 | 50.8 | 33 to 101 | 114 | 20.19 |
