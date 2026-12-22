# GB carbon forecast, issued Tue 11:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 03:30 to Wed 05:30 | 90.1 | Tue 21:00 to Tue 23:00 | 154.8 | 24.21 |
| 4h | Wed 02:00 to Wed 06:00 | 93.7 | Tue 12:00 to Tue 16:00 | 166.3 | 27.0 |
| 8h | Tue 23:30 to Wed 07:30 | 102.2 | Tue 12:00 to Tue 20:00 | 183.2 | 33.5 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 12:00 | 154.5 | 124 to 200 | 155 | 24.62 |
| Tue 12:30 | 154.7 | 122 to 200 | 153 | 22.19 |
| Tue 13:00 | 157.9 | 122 to 201 | 148 | 23.72 |
| Tue 13:30 | 159.5 | 124 to 202 | 147 | 25.96 |
| Tue 14:00 | 163.1 | 128 to 206 | 148 | 27.02 |
| Tue 14:30 | 169.3 | 129 to 209 | 151 | 30.02 |
| Tue 15:00 | 180.9 | 141 to 220 | 140 | 30.63 |
| Tue 15:30 | 190.5 | 144 to 228 | 133 | 31.83 |
| Tue 16:00 | 197.0 | 148 to 230 | 122 | 42.9 |
| Tue 16:30 | 198.3 | 148 to 232 | 121 | 43.9 |
| Tue 17:00 | 204.5 | 149 to 235 | 120 | 43.58 |
| Tue 17:30 | 201.8 | 140 to 240 | 119 | 43.66 |
| Tue 18:00 | 203.4 | 141 to 241 | 118 | 43.99 |
| Tue 18:30 | 201.1 | 140 to 240 | 117 | 42.6 |
| Tue 19:00 | 198.4 | 137 to 238 | 116 | 30.41 |
| Tue 19:30 | 196.5 | 134 to 236 | 109 | 28.96 |
| Tue 20:00 | 193.4 | 129 to 235 | 99 | 27.06 |
| Tue 20:30 | 181.0 | 125 to 228 | 91 | 26.86 |
| Tue 21:00 | 169.6 | 113 to 218 | 85 | 26.06 |
| Tue 21:30 | 153.2 | 97 to 211 | 80 | 24.66 |
| Tue 22:00 | 149.5 | 85 to 208 | 74 | 23.06 |
| Tue 22:30 | 146.9 | 76 to 205 | 68 | 23.06 |
| Tue 23:00 | 126.8 | 74 to 191 | 66 |  |
| Tue 23:30 | 118.6 | 73 to 187 | 68 |  |
| Wed 00:00 | 108.5 | 71 to 178 | 67 |  |
| Wed 00:30 | 108.7 | 72 to 178 | 67 |  |
| Wed 01:00 | 105.1 | 68 to 177 | 67 |  |
| Wed 01:30 | 104.7 | 68 to 176 | 74 |  |
| Wed 02:00 | 98.4 | 63 to 174 | 77 |  |
| Wed 02:30 | 98.3 | 62 to 175 | 82 |  |
| Wed 03:00 | 92.3 | 54 to 170 | 75 |  |
| Wed 03:30 | 90.9 | 54 to 170 | 75 |  |
| Wed 04:00 | 89.5 | 57 to 170 | 70 |  |
| Wed 04:30 | 91.4 | 60 to 174 | 70 |  |
| Wed 05:00 | 88.7 | 62 to 174 | 70 |  |
| Wed 05:30 | 99.8 | 66 to 178 | 74 |  |
| Wed 06:00 | 106.3 | 70 to 182 | 72 |  |
| Wed 06:30 | 115.3 | 71 to 184 | 71 |  |
| Wed 07:00 | 119.2 | 75 to 185 | 72 |  |
| Wed 07:30 | 125.8 | 74 to 188 | 71 |  |
| Wed 08:00 | 120.3 | 76 to 184 | 72 |  |
| Wed 08:30 | 118.1 | 82 to 184 | 71 |  |
| Wed 09:00 | 110.9 | 84 to 184 | 72 |  |
| Wed 09:30 | 109.7 | 79 to 184 | 73 |  |
| Wed 10:00 | 109.7 | 77 to 183 | 73 |  |
| Wed 10:30 | 108.3 | 70 to 183 | 74 |  |
| Wed 11:00 | 110.9 | 67 to 182 | 75 |  |
