# GB carbon forecast, issued Thu 18:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Fri 12:00 to Fri 14:00 | 211.3 | no prices yet | |  |
| 4h | Fri 11:00 to Fri 15:00 | 212.2 | no prices yet | |  |
| 8h | Fri 10:00 to Fri 18:00 | 215.8 | no prices yet | |  |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 18:30 | 235.8 | 212 to 255 | 235 |  |
| Thu 19:00 | 233.1 | 211 to 252 | 231 |  |
| Thu 19:30 | 233.6 | 212 to 252 | 230 |  |
| Thu 20:00 | 234.5 | 210 to 252 | 228 |  |
| Thu 20:30 | 234.6 | 209 to 252 | 224 |  |
| Thu 21:00 | 233.3 | 205 to 250 | 221 |  |
| Thu 21:30 | 228.2 | 203 to 249 | 215 |  |
| Thu 22:00 | 223.0 | 202 to 248 | 207 |  |
| Thu 22:30 | 220.2 | 195 to 247 | 203 |  |
| Thu 23:00 | 216.1 | 190 to 246 | 191 |  |
| Thu 23:30 | 216.1 | 191 to 246 | 198 |  |
| Fri 00:00 | 215.7 | 187 to 251 | 200 |  |
| Fri 00:30 | 215.2 | 186 to 251 | 199 |  |
| Fri 01:00 | 219.6 | 190 to 252 | 195 |  |
| Fri 01:30 | 218.9 | 190 to 252 | 187 |  |
| Fri 02:00 | 220.8 | 189 to 254 | 182 |  |
| Fri 02:30 | 217.0 | 189 to 253 | 179 |  |
| Fri 03:00 | 216.2 | 188 to 254 | 175 |  |
| Fri 03:30 | 215.6 | 189 to 254 | 170 |  |
| Fri 04:00 | 216.6 | 195 to 254 | 166 |  |
| Fri 04:30 | 221.1 | 199 to 257 | 167 |  |
| Fri 05:00 | 225.3 | 200 to 260 | 167 |  |
| Fri 05:30 | 230.2 | 203 to 261 | 183 |  |
| Fri 06:00 | 239.2 | 199 to 272 | 197 |  |
| Fri 06:30 | 244.8 | 204 to 274 | 208 |  |
| Fri 07:00 | 243.5 | 206 to 272 | 210 |  |
| Fri 07:30 | 243.2 | 205 to 270 | 213 |  |
| Fri 08:00 | 240.3 | 204 to 268 | 213 |  |
| Fri 08:30 | 235.9 | 201 to 265 | 211 |  |
| Fri 09:00 | 232.8 | 200 to 263 | 209 |  |
| Fri 09:30 | 230.8 | 198 to 260 | 205 |  |
| Fri 10:00 | 221.5 | 197 to 259 | 201 |  |
| Fri 10:30 | 219.5 | 194 to 259 | 198 |  |
| Fri 11:00 | 212.8 | 188 to 259 | 196 |  |
| Fri 11:30 | 211.9 | 187 to 259 | 195 |  |
| Fri 12:00 | 211.9 | 186 to 259 | 194 |  |
| Fri 12:30 | 210.3 | 187 to 260 | 192 |  |
| Fri 13:00 | 211.5 | 189 to 260 | 191 |  |
| Fri 13:30 | 211.7 | 188 to 262 | 194 |  |
| Fri 14:00 | 214.5 | 190 to 263 | 196 |  |
| Fri 14:30 | 213.4 | 189 to 262 | 196 |  |
| Fri 15:00 | 214.9 | 194 to 263 | 197 |  |
| Fri 15:30 | 216.7 | 196 to 263 | 195 |  |
| Fri 16:00 | 221.3 | 193 to 262 | 196 |  |
| Fri 16:30 | 221.8 | 194 to 262 | 195 |  |
| Fri 17:00 | 219.8 | 191 to 260 | 195 |  |
| Fri 17:30 | 219.4 | 191 to 260 | 195 |  |
