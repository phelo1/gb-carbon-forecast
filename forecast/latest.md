# GB carbon forecast, issued Thu 12:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 21:30 to Thu 23:30 | 47.1 | Thu 21:00 to Thu 23:00 | 47.2 | 20.46 |
| 4h | Thu 20:30 to Fri 00:30 | 48.0 | Thu 19:00 to Thu 23:00 | 50.7 | 22.66 |
| 8h | Thu 20:00 to Fri 04:00 | 50.4 | Thu 15:00 to Thu 23:00 | 61.3 | 28.94 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 13:00 | 50.3 | 45 to 81 | 48 | 22.1 |
| Thu 13:30 | 54.0 | 50 to 84 | 46 | 22.96 |
| Thu 14:00 | 58.6 | 51 to 86 | 45 | 24.94 |
| Thu 14:30 | 62.2 | 57 to 87 | 44 | 26.46 |
| Thu 15:00 | 66.9 | 57 to 90 | 48 | 25.13 |
| Thu 15:30 | 69.1 | 64 to 93 | 47 | 26.4 |
| Thu 16:00 | 71.1 | 68 to 96 | 52 | 37.22 |
| Thu 16:30 | 82.4 | 73 to 101 | 53 | 39.01 |
| Thu 17:00 | 78.1 | 73 to 105 | 55 | 38.47 |
| Thu 17:30 | 74.4 | 73 to 102 | 54 | 38.65 |
| Thu 18:00 | 70.5 | 70 to 99 | 54 | 39.01 |
| Thu 18:30 | 63.2 | 68 to 99 | 56 | 37.86 |
| Thu 19:00 | 57.8 | 62 to 91 | 58 | 25.98 |
| Thu 19:30 | 58.9 | 56 to 88 | 63 | 25.5 |
| Thu 20:00 | 51.3 | 45 to 82 | 66 | 25.7 |
| Thu 20:30 | 49.0 | 35 to 79 | 69 | 22.26 |
| Thu 21:00 | 48.2 | 32 to 80 | 71 | 24.18 |
| Thu 21:30 | 47.2 | 32 to 77 | 73 | 20.19 |
| Thu 22:00 | 45.9 | 33 to 78 | 77 | 19.69 |
| Thu 22:30 | 47.4 | 31 to 72 | 79 | 17.79 |
| Thu 23:00 | 48.0 | 33 to 70 | 79 |  |
| Thu 23:30 | 47.8 | 32 to 70 | 77 |  |
| Fri 00:00 | 50.1 | 36 to 70 | 78 |  |
| Fri 00:30 | 49.3 | 33 to 71 | 81 |  |
| Fri 01:00 | 49.0 | 37 to 72 | 83 |  |
| Fri 01:30 | 49.1 | 37 to 69 | 90 |  |
| Fri 02:00 | 55.2 | 42 to 69 | 93 |  |
| Fri 02:30 | 54.9 | 38 to 72 | 92 |  |
| Fri 03:00 | 57.2 | 43 to 70 | 96 |  |
| Fri 03:30 | 57.5 | 42 to 71 | 104 |  |
| Fri 04:00 | 64.0 | 48 to 83 | 111 |  |
| Fri 04:30 | 62.0 | 48 to 84 | 120 |  |
| Fri 05:00 | 73.3 | 52 to 102 | 128 |  |
| Fri 05:30 | 80.2 | 55 to 109 | 140 |  |
| Fri 06:00 | 98.1 | 67 to 124 | 149 |  |
| Fri 06:30 | 101.3 | 69 to 127 | 166 |  |
| Fri 07:00 | 119.2 | 79 to 145 | 170 |  |
| Fri 07:30 | 119.6 | 82 to 145 | 175 |  |
| Fri 08:00 | 123.9 | 92 to 159 | 180 |  |
| Fri 08:30 | 125.8 | 91 to 157 | 182 |  |
| Fri 09:00 | 146.0 | 92 to 172 | 181 |  |
| Fri 09:30 | 146.9 | 90 to 171 | 177 |  |
| Fri 10:00 | 146.1 | 90 to 171 | 172 |  |
| Fri 10:30 | 147.1 | 89 to 173 | 168 |  |
| Fri 11:00 | 145.4 | 89 to 174 | 166 |  |
| Fri 11:30 | 145.9 | 89 to 175 | 164 |  |
