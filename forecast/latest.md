# GB carbon forecast, issued Wed 21:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 02:00 to Thu 04:00 | 52.3 | Thu 02:00 to Thu 04:00 | 52.3 | 0.55 |
| 4h | Thu 01:00 to Thu 05:00 | 54.1 | Thu 01:00 to Thu 05:00 | 54.1 | 0.55 |
| 8h | Wed 21:30 to Thu 05:30 | 60.1 | Wed 21:30 to Thu 05:30 | 60.1 | 1.92 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 21:30 | 68.2 | 46 to 121 | 85 | 9.91 |
| Wed 22:00 | 67.0 | 41 to 112 | 87 | 7.59 |
| Wed 22:30 | 67.5 | 40 to 110 | 87 | 4.66 |
| Wed 23:00 | 66.9 | 38 to 110 | 85 | 0.92 |
| Wed 23:30 | 66.3 | 38 to 110 | 85 | 0.66 |
| Thu 00:00 | 64.7 | 35 to 104 | 85 | 0.55 |
| Thu 00:30 | 61.7 | 35 to 104 | 85 | 1.06 |
| Thu 01:00 | 57.9 | 33 to 101 | 87 | 0.59 |
| Thu 01:30 | 54.9 | 31 to 101 | 86 | 0.27 |
| Thu 02:00 | 53.4 | 30 to 101 | 86 | 0.66 |
| Thu 02:30 | 52.3 | 29 to 100 | 85 | 0.36 |
| Thu 03:00 | 51.7 | 14 to 116 | 82 | 0.54 |
| Thu 03:30 | 51.7 | 14 to 115 | 80 | 0.64 |
| Thu 04:00 | 53.4 | 15 to 118 | 80 | 0.86 |
| Thu 04:30 | 57.5 | 18 to 119 | 79 | 0.5 |
| Thu 05:00 | 66.3 | 28 to 128 | 76 | 0.9 |
| Thu 05:30 | 75.4 | 32 to 144 | 81 | 3.66 |
| Thu 06:00 | 79.4 | 37 to 138 | 82 | 3.38 |
| Thu 06:30 | 85.0 | 38 to 141 | 84 | 8.84 |
| Thu 07:00 | 89.3 | 39 to 145 | 84 | 10.47 |
| Thu 07:30 | 95.7 | 41 to 146 | 84 | 15.26 |
| Thu 08:00 | 104.9 | 44 to 154 | 83 | 15.36 |
| Thu 08:30 | 102.1 | 45 to 154 | 82 | 16.46 |
| Thu 09:00 | 99.1 | 40 to 164 | 79 | 13.16 |
| Thu 09:30 | 99.0 | 42 to 166 | 74 | 12.45 |
| Thu 10:00 | 96.8 | 39 to 165 | 74 | 13.3 |
| Thu 10:30 | 92.0 | 39 to 165 | 72 | 14.42 |
| Thu 11:00 | 93.7 | 33 to 163 | 70 | 13.32 |
| Thu 11:30 | 93.7 | 33 to 161 | 70 | 14.35 |
| Thu 12:00 | 92.0 | 28 to 160 | 66 | 14.66 |
| Thu 12:30 | 88.6 | 28 to 161 | 65 | 14.26 |
| Thu 13:00 | 82.3 | 28 to 163 | 63 | 15.6 |
| Thu 13:30 | 82.3 | 27 to 161 | 58 | 11.76 |
| Thu 14:00 | 82.7 | 29 to 162 | 58 | 17.23 |
| Thu 14:30 | 82.5 | 28 to 162 | 58 | 16.98 |
| Thu 15:00 | 84.1 | 34 to 164 | 59 | 18.92 |
| Thu 15:30 | 85.8 | 35 to 164 | 57 | 20.74 |
| Thu 16:00 | 83.6 | 39 to 175 | 58 | 31.15 |
| Thu 16:30 | 84.1 | 39 to 175 | 58 | 30.27 |
| Thu 17:00 | 92.9 | 42 to 176 | 59 | 29.11 |
| Thu 17:30 | 84.9 | 40 to 175 | 60 | 30.1 |
| Thu 18:00 | 85.0 | 38 to 173 | 59 | 29.54 |
| Thu 18:30 | 79.8 | 34 to 165 | 59 | 30.23 |
| Thu 19:00 | 77.1 | 33 to 160 | 60 | 19.03 |
| Thu 19:30 | 72.7 | 29 to 151 | 58 | 16.98 |
| Thu 20:00 | 76.7 | 24 to 148 | 59 | 17.18 |
| Thu 20:30 | 76.0 | 22 to 146 | 59 | 15.49 |
