# GB carbon forecast, issued Sat 10:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 10:30 to Sat 12:30 | 105.7 | Sat 10:30 to Sat 12:30 | 105.7 | 25.84 |
| 4h | Sat 10:30 to Sat 14:30 | 122.6 | Sat 10:30 to Sat 14:30 | 122.6 | 26.93 |
| 8h | Sun 02:00 to Sun 10:00 | 146.6 | Sat 10:30 to Sat 18:30 | 152.5 | 32.51 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 10:30 | 97.6 | 64 to 168 | 111 | 25.46 |
| Sat 11:00 | 101.3 | 67 to 160 | 110 | 24.84 |
| Sat 11:30 | 101.2 | 67 to 160 | 111 | 26.46 |
| Sat 12:00 | 122.5 | 79 to 178 | 110 | 26.58 |
| Sat 12:30 | 131.9 | 85 to 182 | 107 | 27.35 |
| Sat 13:00 | 134.7 | 89 to 181 | 111 | 26.86 |
| Sat 13:30 | 137.6 | 94 to 186 | 113 | 28.86 |
| Sat 14:00 | 154.2 | 104 to 202 | 119 | 29.06 |
| Sat 14:30 | 158.4 | 108 to 205 | 124 | 26.66 |
| Sat 15:00 | 166.7 | 111 to 204 | 128 | 26.54 |
| Sat 15:30 | 168.4 | 112 to 216 | 136 | 29.56 |
| Sat 16:00 | 189.7 | 109 to 240 | 141 | 44.55 |
| Sat 16:30 | 190.7 | 110 to 241 | 143 | 44.37 |
| Sat 17:00 | 194.8 | 109 to 246 | 148 | 44.24 |
| Sat 17:30 | 195.3 | 109 to 247 | 151 | 44.86 |
| Sat 18:00 | 195.6 | 109 to 246 |  | 43.84 |
| Sat 18:30 | 195.7 | 109 to 245 |  | 43.34 |
| Sat 19:00 | 191.2 | 106 to 245 |  | 30.72 |
| Sat 19:30 | 188.9 | 105 to 252 |  | 30.5 |
| Sat 20:00 | 194.8 | 106 to 256 |  | 30.53 |
| Sat 20:30 | 192.7 | 105 to 254 |  | 30.94 |
| Sat 21:00 | 190.0 | 102 to 254 |  | 30.71 |
| Sat 21:30 | 189.3 | 99 to 254 |  | 26.06 |
| Sat 22:00 | 185.9 | 97 to 249 |  | 25.66 |
| Sat 22:30 | 185.6 | 96 to 245 |  | 24.02 |
| Sat 23:00 | 185.1 | 94 to 244 |  |  |
| Sat 23:30 | 185.6 | 92 to 241 |  |  |
| Sun 00:00 | 184.3 | 93 to 240 |  |  |
| Sun 00:30 | 184.5 | 94 to 241 |  |  |
| Sun 01:00 | 184.0 | 93 to 244 |  |  |
| Sun 01:30 | 184.3 | 92 to 244 |  |  |
| Sun 02:00 | 184.4 | 90 to 243 |  |  |
| Sun 02:30 | 184.8 | 89 to 243 |  |  |
| Sun 03:00 | 178.2 | 85 to 243 |  |  |
| Sun 03:30 | 176.1 | 85 to 243 |  |  |
| Sun 04:00 | 159.8 | 91 to 220 |  |  |
| Sun 04:30 | 159.8 | 92 to 222 |  |  |
| Sun 05:00 | 135.4 | 77 to 193 |  |  |
| Sun 05:30 | 134.9 | 78 to 200 |  |  |
| Sun 06:00 | 129.7 | 68 to 189 |  |  |
| Sun 06:30 | 141.7 | 69 to 193 |  |  |
| Sun 07:00 | 123.1 | 63 to 184 |  |  |
| Sun 07:30 | 137.3 | 67 to 185 |  |  |
| Sun 08:00 | 125.3 | 66 to 172 |  |  |
| Sun 08:30 | 133.9 | 68 to 177 |  |  |
| Sun 09:00 | 119.8 | 65 to 174 |  |  |
| Sun 09:30 | 122.0 | 67 to 176 |  |  |
