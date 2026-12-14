# GB carbon forecast, issued Mon 06:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Tue 02:00 to Tue 04:00 | 68.2 | Mon 21:00 to Mon 23:00 | 95.2 | 23.27 |
| 4h | Tue 00:30 to Tue 04:30 | 71.0 | Mon 19:00 to Mon 23:00 | 108.4 | 24.59 |
| 8h | Mon 21:30 to Tue 05:30 | 78.7 | Mon 07:00 to Mon 15:00 | 125.9 | 27.63 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Mon 07:00 | 135.4 | 98 to 152 | 115 | 28.32 |
| Mon 07:30 | 134.2 | 104 to 153 | 126 | 30.66 |
| Mon 08:00 | 131.9 | 107 to 148 | 131 | 27.32 |
| Mon 08:30 | 127.2 | 106 to 143 | 131 | 26.0 |
| Mon 09:00 | 119.6 | 105 to 142 | 134 | 26.6 |
| Mon 09:30 | 118.2 | 104 to 140 |  | 26.68 |
| Mon 10:00 | 112.6 | 103 to 142 |  | 26.18 |
| Mon 10:30 | 120.5 | 101 to 140 |  | 25.96 |
| Mon 11:00 | 122.6 | 102 to 139 |  | 26.62 |
| Mon 11:30 | 123.3 | 103 to 139 |  | 26.64 |
| Mon 12:00 | 122.5 | 103 to 139 |  | 26.54 |
| Mon 12:30 | 123.2 | 92 to 150 |  | 26.2 |
| Mon 13:00 | 124.0 | 93 to 150 |  | 27.81 |
| Mon 13:30 | 129.3 | 94 to 153 |  | 28.59 |
| Mon 14:00 | 133.1 | 98 to 154 |  | 30.45 |
| Mon 14:30 | 136.9 | 100 to 157 |  | 31.52 |
| Mon 15:00 | 136.1 | 101 to 159 |  | 31.66 |
| Mon 15:30 | 144.1 | 105 to 168 |  | 33.57 |
| Mon 16:00 | 145.6 | 107 to 170 |  | 44.88 |
| Mon 16:30 | 141.7 | 108 to 174 |  | 44.86 |
| Mon 17:00 | 144.9 | 107 to 175 |  | 44.64 |
| Mon 17:30 | 142.5 | 108 to 174 |  | 44.66 |
| Mon 18:00 | 141.6 | 108 to 173 |  | 44.28 |
| Mon 18:30 | 144.1 | 102 to 172 |  | 43.14 |
| Mon 19:00 | 132.6 | 98 to 167 |  | 28.74 |
| Mon 19:30 | 127.3 | 94 to 160 |  | 26.15 |
| Mon 20:00 | 116.5 | 88 to 152 |  | 25.34 |
| Mon 20:30 | 110.2 | 84 to 151 |  | 23.36 |
| Mon 21:00 | 107.1 | 78 to 150 |  | 24.58 |
| Mon 21:30 | 95.7 | 71 to 150 |  | 23.29 |
| Mon 22:00 | 93.3 | 69 to 146 |  | 22.91 |
| Mon 22:30 | 84.7 | 61 to 142 |  | 22.31 |
| Mon 23:00 | 78.9 | 57 to 139 |  |  |
| Mon 23:30 | 74.8 | 55 to 139 |  |  |
| Tue 00:00 | 79.7 | 57 to 135 |  |  |
| Tue 00:30 | 77.1 | 57 to 136 |  |  |
| Tue 01:00 | 78.1 | 58 to 136 |  |  |
| Tue 01:30 | 68.1 | 55 to 136 |  |  |
| Tue 02:00 | 70.6 | 59 to 136 |  |  |
| Tue 02:30 | 68.2 | 58 to 136 |  |  |
| Tue 03:00 | 67.4 | 60 to 137 |  |  |
| Tue 03:30 | 66.4 | 62 to 137 |  |  |
| Tue 04:00 | 72.3 | 62 to 140 |  |  |
| Tue 04:30 | 77.3 | 65 to 143 |  |  |
| Tue 05:00 | 107.0 | 72 to 180 |  |  |
| Tue 05:30 | 116.4 | 77 to 182 |  |  |
| Tue 06:00 | 134.8 | 82 to 187 |  |  |
