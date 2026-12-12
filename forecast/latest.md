# GB carbon forecast, issued Sat 08:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 02:30 to Sun 04:30 | 74.5 | Sat 21:00 to Sat 23:00 | 96.8 | 25.75 |
| 4h | Sun 01:00 to Sun 05:00 | 75.0 | Sat 19:00 to Sat 23:00 | 101.4 | 26.44 |
| 8h | Sat 21:00 to Sun 05:00 | 82.7 | Sat 15:00 to Sat 23:00 | 120.9 | 33.35 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 08:30 | 206.4 | 186 to 230 | 208 | 32.7 |
| Sat 09:00 | 196.7 | 179 to 225 | 207 | 31.98 |
| Sat 09:30 | 198.3 | 179 to 227 | 206 | 31.86 |
| Sat 10:00 | 189.0 | 176 to 224 | 202 | 32.46 |
| Sat 10:30 | 188.0 | 175 to 224 | 198 | 31.63 |
| Sat 11:00 | 180.1 | 171 to 220 | 194 | 30.78 |
| Sat 11:30 | 179.4 | 170 to 219 | 191 | 29.81 |
| Sat 12:00 | 176.8 | 159 to 217 | 185 | 28.87 |
| Sat 12:30 | 173.5 | 160 to 217 | 180 | 27.65 |
| Sat 13:00 | 166.1 | 138 to 212 | 176 | 28.97 |
| Sat 13:30 | 164.1 | 137 to 212 | 172 | 29.05 |
| Sat 14:00 | 163.9 | 132 to 221 | 169 | 30.79 |
| Sat 14:30 | 162.4 | 133 to 222 | 168 | 31.35 |
| Sat 15:00 | 138.8 | 123 to 219 | 165 | 31.14 |
| Sat 15:30 | 143.0 | 128 to 219 | 162 | 31.04 |
| Sat 16:00 | 144.5 | 120 to 219 | 159 | 43.8 |
| Sat 16:30 | 145.7 | 120 to 220 | 157 | 43.75 |
| Sat 17:00 | 142.0 | 116 to 218 | 155 | 45.48 |
| Sat 17:30 | 141.3 | 112 to 218 | 152 | 43.5 |
| Sat 18:00 | 139.1 | 112 to 216 | 132 | 41.88 |
| Sat 18:30 | 129.2 | 101 to 212 | 125 | 41.57 |
| Sat 19:00 | 107.6 | 104 to 204 | 114 | 27.45 |
| Sat 19:30 | 107.3 | 100 to 203 | 110 | 27.02 |
| Sat 20:00 | 107.0 | 101 to 203 | 104 | 28.56 |
| Sat 20:30 | 102.2 | 100 to 202 | 99 | 25.47 |
| Sat 21:00 | 102.9 | 98 to 201 | 96 | 27.58 |
| Sat 21:30 | 100.8 | 96 to 200 | 95 | 25.9 |
| Sat 22:00 | 94.3 | 94 to 199 | 93 | 26.55 |
| Sat 22:30 | 89.2 | 90 to 198 | 90 | 22.96 |
| Sat 23:00 | 87.4 | 91 to 198 | 84 |  |
| Sat 23:30 | 85.6 | 90 to 198 | 78 |  |
| Sun 00:00 | 81.6 | 80 to 198 | 76 |  |
| Sun 00:30 | 80.8 | 81 to 198 | 79 |  |
| Sun 01:00 | 77.5 | 79 to 198 | 81 |  |
| Sun 01:30 | 75.1 | 77 to 197 | 80 |  |
| Sun 02:00 | 75.0 | 74 to 198 | 78 |  |
| Sun 02:30 | 73.6 | 74 to 198 | 76 |  |
| Sun 03:00 | 75.0 | 65 to 198 | 78 |  |
| Sun 03:30 | 74.8 | 65 to 198 | 78 |  |
| Sun 04:00 | 74.7 | 62 to 197 | 77 |  |
| Sun 04:30 | 74.5 | 63 to 199 | 72 |  |
| Sun 05:00 | 131.9 | 82 to 234 | 71 |  |
| Sun 05:30 | 135.3 | 86 to 235 | 71 |  |
| Sun 06:00 | 140.5 | 88 to 234 | 74 |  |
| Sun 06:30 | 138.3 | 88 to 235 | 75 |  |
| Sun 07:00 | 133.3 | 82 to 235 | 77 |  |
| Sun 07:30 | 136.3 | 83 to 236 | 78 |  |
