# GB carbon forecast, issued Sat 19:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 11:00 to Sun 13:00 | 112.8 | Sun 11:00 to Sun 13:00 | 112.8 | 26.59 |
| 4h | Sun 09:00 to Sun 13:00 | 115.6 | Sun 09:00 to Sun 13:00 | 115.6 | 26.59 |
| 8h | Sun 08:00 to Sun 16:00 | 122.0 | Sun 07:00 to Sun 15:00 | 122.2 | 26.55 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 20:00 | 185.1 | 146 to 235 |  | 30.53 |
| Sat 20:30 | 185.0 | 145 to 235 |  | 30.94 |
| Sat 21:00 | 178.2 | 146 to 235 |  | 30.71 |
| Sat 21:30 | 177.5 | 146 to 234 |  | 26.06 |
| Sat 22:00 | 178.1 | 144 to 234 |  | 25.66 |
| Sat 22:30 | 178.8 | 143 to 234 |  | 24.02 |
| Sat 23:00 | 181.3 | 143 to 235 |  | 26.66 |
| Sat 23:30 | 178.5 | 144 to 235 |  | 27.74 |
| Sun 00:00 | 186.4 | 137 to 243 |  | 30.0 |
| Sun 00:30 | 186.4 | 137 to 243 |  | 30.0 |
| Sun 01:00 | 181.2 | 138 to 246 |  | 29.46 |
| Sun 01:30 | 180.5 | 138 to 247 |  | 26.3 |
| Sun 02:00 | 169.0 | 132 to 244 |  | 25.98 |
| Sun 02:30 | 166.5 | 133 to 244 |  | 23.84 |
| Sun 03:00 | 173.2 | 132 to 236 |  | 24.06 |
| Sun 03:30 | 175.9 | 133 to 236 |  | 23.76 |
| Sun 04:00 | 164.1 | 122 to 234 |  | 23.96 |
| Sun 04:30 | 168.7 | 123 to 236 |  | 23.06 |
| Sun 05:00 | 148.1 | 108 to 229 |  | 24.2 |
| Sun 05:30 | 153.6 | 105 to 228 |  | 23.66 |
| Sun 06:00 | 138.8 | 98 to 220 |  | 24.22 |
| Sun 06:30 | 143.8 | 99 to 222 |  | 23.66 |
| Sun 07:00 | 131.9 | 69 to 221 |  | 24.06 |
| Sun 07:30 | 140.1 | 83 to 218 |  | 24.38 |
| Sun 08:00 | 124.5 | 68 to 214 |  | 23.51 |
| Sun 08:30 | 129.6 | 85 to 213 |  | 25.46 |
| Sun 09:00 | 116.2 | 75 to 212 |  | 25.98 |
| Sun 09:30 | 123.9 | 82 to 213 |  | 27.24 |
| Sun 10:00 | 117.2 | 69 to 212 |  | 26.4 |
| Sun 10:30 | 116.5 | 70 to 211 |  | 26.74 |
| Sun 11:00 | 115.6 | 64 to 210 |  | 26.46 |
| Sun 11:30 | 114.9 | 63 to 210 |  | 27.08 |
| Sun 12:00 | 112.9 | 68 to 209 |  | 26.76 |
| Sun 12:30 | 107.8 | 73 to 210 |  | 26.06 |
| Sun 13:00 | 118.9 | 77 to 212 |  | 28.46 |
| Sun 13:30 | 123.7 | 75 to 212 |  | 28.06 |
| Sun 14:00 | 129.7 | 74 to 215 |  | 28.89 |
| Sun 14:30 | 131.8 | 82 to 216 |  | 29.26 |
| Sun 15:00 | 131.8 | 92 to 217 |  | 30.2 |
| Sun 15:30 | 136.8 | 104 to 218 |  | 32.26 |
| Sun 16:00 | 150.1 | 121 to 220 |  | 44.22 |
| Sun 16:30 | 155.2 | 121 to 220 |  | 45.73 |
| Sun 17:00 | 144.1 | 119 to 220 |  | 45.18 |
| Sun 17:30 | 143.8 | 119 to 221 |  | 44.98 |
