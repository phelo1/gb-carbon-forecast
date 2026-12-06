# GB carbon forecast, issued Sun 13:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Mon 04:00 to Mon 06:00 | 202.0 | Sun 18:00 to Sun 20:00 | 227.2 | 52.24 |
| 4h | Mon 03:00 to Mon 07:00 | 208.4 | Sun 19:00 to Sun 23:00 | 230.1 | 40.48 |
| 8h | Mon 03:00 to Mon 11:00 | 216.2 | Sun 15:00 to Sun 23:00 | 230.6 | 48.07 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sun 14:00 | 230.2 | 188 to 253 | 239 | 38.8 |
| Sun 14:30 | 231.3 | 188 to 255 | 240 | 39.94 |
| Sun 15:00 | 232.5 | 190 to 256 | 240 | 43.08 |
| Sun 15:30 | 232.6 | 190 to 258 | 238 | 46.44 |
| Sun 16:00 | 232.8 | 188 to 258 | 238 | 58.53 |
| Sun 16:30 | 233.8 | 191 to 258 | 235 | 60.95 |
| Sun 17:00 | 231.8 | 188 to 257 | 232 | 60.86 |
| Sun 17:30 | 230.7 | 188 to 257 | 231 | 59.16 |
| Sun 18:00 | 227.2 | 186 to 254 | 230 | 59.25 |
| Sun 18:30 | 226.6 | 186 to 254 | 227 | 57.0 |
| Sun 19:00 | 225.2 | 184 to 252 | 226 | 47.54 |
| Sun 19:30 | 229.9 | 180 to 258 | 225 | 45.19 |
| Sun 20:00 | 232.5 | 180 to 258 | 225 | 43.25 |
| Sun 20:30 | 231.2 | 179 to 258 | 225 | 39.3 |
| Sun 21:00 | 230.5 | 177 to 257 | 228 | 41.14 |
| Sun 21:30 | 232.4 | 173 to 255 | 230 | 36.85 |
| Sun 22:00 | 229.6 | 171 to 255 | 227 | 36.5 |
| Sun 22:30 | 229.7 | 162 to 255 | 223 | 34.09 |
| Sun 23:00 | 236.8 | 168 to 257 | 223 |  |
| Sun 23:30 | 236.9 | 168 to 257 | 225 |  |
| Mon 00:00 | 235.6 | 182 to 257 | 221 |  |
| Mon 00:30 | 235.0 | 185 to 257 | 222 |  |
| Mon 01:00 | 232.9 | 185 to 257 | 218 |  |
| Mon 01:30 | 232.9 | 174 to 268 | 217 |  |
| Mon 02:00 | 230.2 | 168 to 268 | 216 |  |
| Mon 02:30 | 228.5 | 163 to 268 | 213 |  |
| Mon 03:00 | 212.5 | 158 to 264 | 205 |  |
| Mon 03:30 | 209.8 | 158 to 262 | 199 |  |
| Mon 04:00 | 194.5 | 149 to 258 | 197 |  |
| Mon 04:30 | 201.3 | 153 to 258 | 194 |  |
| Mon 05:00 | 203.5 | 151 to 257 | 191 |  |
| Mon 05:30 | 208.6 | 157 to 262 | 209 |  |
| Mon 06:00 | 213.4 | 161 to 267 | 222 |  |
| Mon 06:30 | 223.7 | 170 to 271 | 229 |  |
| Mon 07:00 | 227.7 | 182 to 273 | 230 |  |
| Mon 07:30 | 230.4 | 182 to 271 | 231 |  |
| Mon 08:00 | 227.6 | 177 to 270 | 228 |  |
| Mon 08:30 | 223.3 | 175 to 268 | 227 |  |
| Mon 09:00 | 224.4 | 176 to 268 | 225 |  |
| Mon 09:30 | 222.3 | 174 to 267 | 221 |  |
| Mon 10:00 | 219.5 | 174 to 266 | 218 |  |
| Mon 10:30 | 217.3 | 173 to 266 | 212 |  |
| Mon 11:00 | 217.1 | 172 to 266 | 209 |  |
| Mon 11:30 | 215.2 | 171 to 267 | 208 |  |
| Mon 12:00 | 216.4 | 171 to 267 | 207 |  |
| Mon 12:30 | 216.5 | 172 to 266 | 206 |  |
| Mon 13:00 | 216.9 | 172 to 266 | 208 |  |
