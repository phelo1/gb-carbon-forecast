# GB carbon forecast, issued Tue 15:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 04:00 to Wed 06:00 | 128.7 | Tue 21:00 to Tue 23:00 | 149.2 | 27.67 |
| 4h | Wed 01:00 to Wed 05:00 | 132.0 | Tue 19:00 to Tue 23:00 | 165.6 | 32.74 |
| 8h | Tue 22:00 to Wed 06:00 | 133.9 | no prices yet | |  |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 16:00 | 206.9 | 177 to 219 | 200 | 59.38 |
| Tue 16:30 | 208.2 | 177 to 218 | 196 | 59.4 |
| Tue 17:00 | 205.1 | 158 to 220 | 193 | 60.23 |
| Tue 17:30 | 203.1 | 158 to 218 | 190 | 60.23 |
| Tue 18:00 | 196.5 | 152 to 214 | 187 | 58.46 |
| Tue 18:30 | 193.5 | 151 to 214 | 184 | 54.66 |
| Tue 19:00 | 196.4 | 150 to 213 | 181 | 43.06 |
| Tue 19:30 | 185.0 | 148 to 210 | 170 | 39.5 |
| Tue 20:00 | 174.6 | 142 to 207 | 152 | 36.53 |
| Tue 20:30 | 171.8 | 136 to 204 | 135 | 32.13 |
| Tue 21:00 | 156.0 | 129 to 198 | 127 | 30.48 |
| Tue 21:30 | 155.5 | 120 to 202 | 118 | 28.66 |
| Tue 22:00 | 146.5 | 117 to 198 | 106 | 26.66 |
| Tue 22:30 | 138.7 | 112 to 196 | 102 | 24.88 |
| Tue 23:00 | 139.9 | 111 to 196 | 92 |  |
| Tue 23:30 | 137.3 | 107 to 196 | 89 |  |
| Wed 00:00 | 131.2 | 102 to 196 | 89 |  |
| Wed 00:30 | 130.1 | 100 to 196 | 88 |  |
| Wed 01:00 | 126.0 | 98 to 196 | 85 |  |
| Wed 01:30 | 131.7 | 97 to 196 | 84 |  |
| Wed 02:00 | 135.5 | 96 to 196 | 83 |  |
| Wed 02:30 | 137.2 | 99 to 196 | 83 |  |
| Wed 03:00 | 137.3 | 99 to 195 | 82 |  |
| Wed 03:30 | 136.3 | 94 to 201 | 81 |  |
| Wed 04:00 | 126.3 | 89 to 201 | 80 |  |
| Wed 04:30 | 125.5 | 91 to 203 | 81 |  |
| Wed 05:00 | 129.6 | 98 to 206 | 82 |  |
| Wed 05:30 | 133.2 | 102 to 208 | 82 |  |
| Wed 06:00 | 154.4 | 113 to 210 | 88 |  |
| Wed 06:30 | 156.2 | 116 to 212 | 96 |  |
| Wed 07:00 | 159.2 | 117 to 213 | 110 |  |
| Wed 07:30 | 153.6 | 116 to 213 | 116 |  |
| Wed 08:00 | 150.2 | 113 to 210 | 126 |  |
| Wed 08:30 | 142.3 | 110 to 209 | 130 |  |
| Wed 09:00 | 154.8 | 117 to 217 | 131 |  |
| Wed 09:30 | 143.7 | 101 to 214 | 128 |  |
| Wed 10:00 | 140.2 | 96 to 215 | 127 |  |
| Wed 10:30 | 137.3 | 92 to 214 | 131 |  |
| Wed 11:00 | 143.9 | 98 to 215 | 137 |  |
| Wed 11:30 | 141.7 | 96 to 215 | 142 |  |
| Wed 12:00 | 147.7 | 108 to 217 | 146 |  |
| Wed 12:30 | 144.7 | 107 to 217 | 147 |  |
| Wed 13:00 | 155.6 | 122 to 221 | 150 |  |
| Wed 13:30 | 155.2 | 124 to 221 | 161 |  |
| Wed 14:00 | 174.9 | 128 to 223 | 165 |  |
| Wed 14:30 | 176.3 | 126 to 226 | 172 |  |
| Wed 15:00 | 169.9 | 129 to 225 | 175 |  |
