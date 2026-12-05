# GB carbon forecast, issued Sat 13:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 02:00 to Sun 04:00 | 181.2 | Sat 21:00 to Sat 23:00 | 211.0 | 36.27 |
| 4h | Sun 01:00 to Sun 05:00 | 182.3 | Sat 19:00 to Sat 23:00 | 213.7 | 40.19 |
| 8h | Sat 22:30 to Sun 06:30 | 190.1 | Sat 15:00 to Sat 23:00 | 220.6 | 48.91 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 14:00 | 222.8 | 169 to 238 | 228 | 43.96 |
| Sat 14:30 | 225.4 | 171 to 241 | 234 | 45.4 |
| Sat 15:00 | 230.7 | 173 to 244 | 237 | 45.65 |
| Sat 15:30 | 232.0 | 174 to 245 | 239 | 48.2 |
| Sat 16:00 | 230.8 | 176 to 248 | 242 | 60.01 |
| Sat 16:30 | 232.3 | 176 to 248 | 243 | 62.65 |
| Sat 17:00 | 230.5 | 180 to 251 | 244 | 61.77 |
| Sat 17:30 | 227.5 | 179 to 249 | 245 | 61.55 |
| Sat 18:00 | 218.0 | 181 to 249 | 247 | 61.0 |
| Sat 18:30 | 218.3 | 181 to 249 | 247 | 60.12 |
| Sat 19:00 | 216.8 | 176 to 256 | 246 | 47.54 |
| Sat 19:30 | 216.8 | 175 to 257 | 244 | 45.6 |
| Sat 20:00 | 215.8 | 172 to 258 | 243 | 43.52 |
| Sat 20:30 | 216.5 | 169 to 259 | 242 | 39.8 |
| Sat 21:00 | 216.0 | 170 to 258 | 244 | 38.57 |
| Sat 21:30 | 214.5 | 167 to 257 | 246 | 36.43 |
| Sat 22:00 | 210.7 | 163 to 255 | 242 | 35.63 |
| Sat 22:30 | 202.7 | 155 to 251 | 235 | 34.45 |
| Sat 23:00 | 200.8 | 152 to 251 | 227 |  |
| Sat 23:30 | 199.4 | 152 to 250 | 226 |  |
| Sun 00:00 | 195.8 | 157 to 253 | 221 |  |
| Sun 00:30 | 185.8 | 148 to 249 | 219 |  |
| Sun 01:00 | 183.8 | 143 to 253 | 217 |  |
| Sun 01:30 | 183.0 | 142 to 253 | 209 |  |
| Sun 02:00 | 182.7 | 141 to 252 | 201 |  |
| Sun 02:30 | 182.7 | 142 to 252 | 198 |  |
| Sun 03:00 | 179.9 | 140 to 251 | 187 |  |
| Sun 03:30 | 179.5 | 142 to 251 | 177 |  |
| Sun 04:00 | 186.4 | 147 to 249 | 172 |  |
| Sun 04:30 | 180.6 | 143 to 250 | 169 |  |
| Sun 05:00 | 197.4 | 145 to 253 | 167 |  |
| Sun 05:30 | 199.4 | 147 to 257 | 169 |  |
| Sun 06:00 | 201.0 | 151 to 260 | 172 |  |
| Sun 06:30 | 208.5 | 160 to 260 | 176 |  |
| Sun 07:00 | 209.7 | 157 to 258 | 181 |  |
| Sun 07:30 | 211.2 | 156 to 256 | 189 |  |
| Sun 08:00 | 209.4 | 156 to 255 | 195 |  |
| Sun 08:30 | 204.3 | 152 to 251 | 198 |  |
| Sun 09:00 | 204.6 | 151 to 252 | 200 |  |
| Sun 09:30 | 201.5 | 150 to 251 | 202 |  |
| Sun 10:00 | 198.2 | 148 to 251 | 200 |  |
| Sun 10:30 | 196.5 | 145 to 252 | 197 |  |
| Sun 11:00 | 199.0 | 149 to 250 | 194 |  |
| Sun 11:30 | 199.4 | 151 to 252 | 192 |  |
| Sun 12:00 | 201.0 | 153 to 252 | 194 |  |
| Sun 12:30 | 197.7 | 157 to 250 | 193 |  |
