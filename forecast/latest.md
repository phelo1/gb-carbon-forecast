# GB carbon forecast, issued Wed 14:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 22:30 to Thu 00:30 | 192.4 | Wed 21:00 to Wed 23:00 | 201.2 | 38.28 |
| 4h | Wed 22:00 to Thu 02:00 | 195.7 | Wed 19:00 to Wed 23:00 | 205.4 | 42.43 |
| 8h | Wed 20:30 to Thu 04:30 | 198.8 | Wed 15:00 to Wed 23:00 | 209.9 | 50.15 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 14:30 | 217.7 | 184 to 232 | 217 | 43.82 |
| Wed 15:00 | 218.8 | 187 to 236 | 216 | 45.82 |
| Wed 15:30 | 218.5 | 189 to 237 | 213 | 48.46 |
| Wed 16:00 | 216.7 | 190 to 238 | 214 | 60.85 |
| Wed 16:30 | 215.5 | 190 to 238 | 216 | 61.51 |
| Wed 17:00 | 212.2 | 192 to 239 | 219 | 61.69 |
| Wed 17:30 | 210.2 | 192 to 239 | 219 | 61.63 |
| Wed 18:00 | 211.0 | 191 to 239 | 219 | 61.63 |
| Wed 18:30 | 212.1 | 190 to 238 | 220 | 61.33 |
| Wed 19:00 | 209.6 | 188 to 237 | 220 | 49.17 |
| Wed 19:30 | 209.7 | 184 to 240 | 218 | 47.35 |
| Wed 20:00 | 209.8 | 184 to 239 | 216 | 46.49 |
| Wed 20:30 | 209.2 | 182 to 239 | 214 | 43.33 |
| Wed 21:00 | 207.4 | 178 to 238 | 211 | 41.87 |
| Wed 21:30 | 206.6 | 175 to 238 | 208 | 38.72 |
| Wed 22:00 | 197.5 | 169 to 238 | 200 | 37.72 |
| Wed 22:30 | 193.4 | 162 to 235 | 197 | 34.8 |
| Wed 23:00 | 191.8 | 162 to 237 | 196 |  |
| Wed 23:30 | 189.7 | 160 to 237 | 193 |  |
| Thu 00:00 | 194.7 | 164 to 237 | 194 |  |
| Thu 00:30 | 193.8 | 163 to 237 | 199 |  |
| Thu 01:00 | 201.3 | 168 to 237 | 198 |  |
| Thu 01:30 | 203.1 | 167 to 239 | 201 |  |
| Thu 02:00 | 198.3 | 169 to 238 | 198 |  |
| Thu 02:30 | 199.5 | 169 to 239 | 196 |  |
| Thu 03:00 | 197.0 | 169 to 238 | 190 |  |
| Thu 03:30 | 197.0 | 168 to 238 | 188 |  |
| Thu 04:00 | 200.6 | 168 to 239 | 189 |  |
| Thu 04:30 | 210.3 | 176 to 244 | 190 |  |
| Thu 05:00 | 214.0 | 179 to 247 | 194 |  |
| Thu 05:30 | 215.8 | 182 to 247 | 199 |  |
| Thu 06:00 | 219.9 | 186 to 253 | 215 |  |
| Thu 06:30 | 221.7 | 186 to 251 | 225 |  |
| Thu 07:00 | 222.9 | 184 to 254 | 227 |  |
| Thu 07:30 | 223.3 | 186 to 253 | 227 |  |
| Thu 08:00 | 219.5 | 189 to 250 | 226 |  |
| Thu 08:30 | 216.0 | 188 to 247 | 229 |  |
| Thu 09:00 | 217.0 | 186 to 247 | 225 |  |
| Thu 09:30 | 217.0 | 185 to 244 | 222 |  |
| Thu 10:00 | 215.8 | 184 to 243 | 217 |  |
| Thu 10:30 | 214.6 | 182 to 244 | 216 |  |
| Thu 11:00 | 214.7 | 183 to 242 | 216 |  |
| Thu 11:30 | 214.1 | 183 to 242 | 217 |  |
| Thu 12:00 | 214.4 | 184 to 244 | 218 |  |
| Thu 12:30 | 214.0 | 184 to 243 | 220 |  |
| Thu 13:00 | 215.1 | 184 to 243 | 220 |  |
