# GB carbon forecast, issued Thu 21:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 22:30 to Fri 00:30 | 60.9 | Thu 22:30 to Fri 00:30 | 60.9 | 16.58 |
| 4h | Thu 21:30 to Fri 01:30 | 62.8 | Thu 21:30 to Fri 01:30 | 62.8 | 16.62 |
| 8h | Thu 21:30 to Fri 05:30 | 64.4 | Thu 21:30 to Fri 05:30 | 64.4 | 15.42 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 21:30 | 66.0 | 47 to 114 | 63 | 16.17 |
| Thu 22:00 | 64.1 | 50 to 113 | 64 | 18.66 |
| Thu 22:30 | 60.8 | 49 to 113 | 61 | 16.86 |
| Thu 23:00 | 61.4 | 44 to 114 | 61 | 15.82 |
| Thu 23:30 | 58.3 | 44 to 114 | 56 | 17.16 |
| Fri 00:00 | 63.0 | 45 to 111 | 52 | 16.48 |
| Fri 00:30 | 62.7 | 43 to 112 | 53 | 16.99 |
| Fri 01:00 | 66.4 | 43 to 113 | 55 | 14.86 |
| Fri 01:30 | 67.4 | 43 to 113 | 55 | 14.66 |
| Fri 02:00 | 66.9 | 42 to 112 | 54 | 15.48 |
| Fri 02:30 | 67.3 | 42 to 112 | 53 | 15.66 |
| Fri 03:00 | 67.7 | 29 to 125 | 51 | 13.76 |
| Fri 03:30 | 63.5 | 29 to 125 | 48 | 13.72 |
| Fri 04:00 | 61.9 | 32 to 124 | 47 | 13.11 |
| Fri 04:30 | 66.2 | 35 to 130 | 47 | 13.69 |
| Fri 05:00 | 66.8 | 36 to 135 | 47 | 13.6 |
| Fri 05:30 | 68.5 | 38 to 151 | 48 | 13.84 |
| Fri 06:00 | 69.9 | 40 to 153 | 50 | 13.96 |
| Fri 06:30 | 70.0 | 40 to 153 | 48 | 14.66 |
| Fri 07:00 | 70.9 | 41 to 149 | 48 | 14.35 |
| Fri 07:30 | 70.3 | 42 to 148 | 47 | 17.69 |
| Fri 08:00 | 63.9 | 49 to 144 | 46 | 15.86 |
| Fri 08:30 | 63.6 | 49 to 144 | 46 | 19.43 |
| Fri 09:00 | 69.5 | 43 to 152 | 45 | 18.17 |
| Fri 09:30 | 70.3 | 42 to 152 | 44 | 19.42 |
| Fri 10:00 | 70.4 | 42 to 152 | 41 | 19.16 |
| Fri 10:30 | 69.1 | 42 to 152 | 40 | 19.28 |
| Fri 11:00 | 65.4 | 42 to 153 | 39 | 20.46 |
| Fri 11:30 | 66.0 | 44 to 154 | 38 | 22.82 |
| Fri 12:00 | 70.0 | 48 to 157 | 37 | 22.58 |
| Fri 12:30 | 72.4 | 49 to 157 | 37 | 23.58 |
| Fri 13:00 | 75.6 | 49 to 161 | 37 | 22.87 |
| Fri 13:30 | 75.7 | 49 to 161 | 37 | 23.25 |
| Fri 14:00 | 79.0 | 48 to 161 | 38 | 21.66 |
| Fri 14:30 | 80.1 | 48 to 163 | 39 | 18.86 |
| Fri 15:00 | 84.0 | 47 to 167 | 40 | 19.82 |
| Fri 15:30 | 83.3 | 46 to 164 | 39 | 19.9 |
| Fri 16:00 | 86.2 | 47 to 163 | 40 | 35.05 |
| Fri 16:30 | 82.8 | 45 to 163 | 44 | 34.65 |
| Fri 17:00 | 81.1 | 45 to 163 | 46 | 34.45 |
| Fri 17:30 | 80.7 | 43 to 161 | 47 | 33.39 |
| Fri 18:00 | 77.6 | 43 to 158 | 50 | 34.57 |
| Fri 18:30 | 77.6 | 40 to 158 | 50 | 32.61 |
| Fri 19:00 | 76.9 | 38 to 152 | 49 | 21.25 |
| Fri 19:30 | 76.2 | 37 to 145 | 46 | 19.94 |
| Fri 20:00 | 72.7 | 33 to 138 | 46 | 20.23 |
| Fri 20:30 | 70.3 | 31 to 137 | 47 | 18.29 |
