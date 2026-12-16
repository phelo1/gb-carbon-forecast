# GB carbon forecast, issued Wed 15:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 03:00 to Thu 05:00 | 105.8 | Wed 21:00 to Wed 23:00 | 149.4 | 25.39 |
| 4h | Thu 01:00 to Thu 05:00 | 109.8 | Wed 19:00 to Wed 23:00 | 164.8 | 26.3 |
| 8h | Wed 22:00 to Thu 06:00 | 117.1 | no prices yet | |  |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 16:00 | 186.1 | 168 to 202 | 183 | 42.3 |
| Wed 16:30 | 187.7 | 168 to 203 | 182 | 41.86 |
| Wed 17:00 | 184.7 | 166 to 202 | 183 | 41.9 |
| Wed 17:30 | 185.2 | 163 to 200 | 184 | 42.7 |
| Wed 18:00 | 188.1 | 164 to 199 | 184 | 41.86 |
| Wed 18:30 | 183.9 | 162 to 198 | 185 | 41.13 |
| Wed 19:00 | 184.7 | 162 to 198 | 186 | 28.26 |
| Wed 19:30 | 184.2 | 158 to 194 | 186 | 27.05 |
| Wed 20:00 | 179.4 | 153 to 191 | 187 | 27.07 |
| Wed 20:30 | 172.5 | 148 to 188 | 186 | 26.5 |
| Wed 21:00 | 164.3 | 132 to 190 | 185 | 26.81 |
| Wed 21:30 | 153.4 | 122 to 185 | 182 | 25.95 |
| Wed 22:00 | 142.6 | 103 to 182 | 176 | 25.4 |
| Wed 22:30 | 137.3 | 94 to 180 | 156 | 23.4 |
| Wed 23:00 | 118.2 | 93 to 176 | 133 |  |
| Wed 23:30 | 111.5 | 84 to 174 | 129 |  |
| Thu 00:00 | 116.9 | 85 to 174 | 134 |  |
| Thu 00:30 | 127.3 | 90 to 174 | 134 |  |
| Thu 01:00 | 114.4 | 86 to 172 | 133 |  |
| Thu 01:30 | 114.4 | 77 to 172 | 128 |  |
| Thu 02:00 | 113.1 | 78 to 171 | 124 |  |
| Thu 02:30 | 113.5 | 81 to 171 | 124 |  |
| Thu 03:00 | 105.4 | 80 to 169 | 125 |  |
| Thu 03:30 | 107.1 | 78 to 168 | 127 |  |
| Thu 04:00 | 103.2 | 81 to 165 | 128 |  |
| Thu 04:30 | 107.7 | 85 to 169 | 135 |  |
| Thu 05:00 | 115.5 | 91 to 173 | 138 |  |
| Thu 05:30 | 125.6 | 99 to 178 | 142 |  |
| Thu 06:00 | 158.4 | 103 to 191 | 150 |  |
| Thu 06:30 | 176.8 | 123 to 198 | 164 |  |
| Thu 07:00 | 189.0 | 141 to 201 | 178 |  |
| Thu 07:30 | 190.5 | 147 to 203 | 177 |  |
| Thu 08:00 | 184.1 | 148 to 201 | 177 |  |
| Thu 08:30 | 180.3 | 149 to 200 | 175 |  |
| Thu 09:00 | 172.9 | 144 to 197 | 170 |  |
| Thu 09:30 | 169.7 | 139 to 195 | 161 |  |
| Thu 10:00 | 156.1 | 131 to 192 | 150 |  |
| Thu 10:30 | 151.6 | 129 to 190 | 135 |  |
| Thu 11:00 | 139.9 | 121 to 184 | 124 |  |
| Thu 11:30 | 139.6 | 121 to 182 | 124 |  |
| Thu 12:00 | 129.2 | 115 to 171 | 122 |  |
| Thu 12:30 | 130.0 | 116 to 174 | 120 |  |
| Thu 13:00 | 132.9 | 123 to 174 | 115 |  |
| Thu 13:30 | 135.3 | 122 to 176 | 113 |  |
| Thu 14:00 | 134.3 | 125 to 177 | 114 |  |
| Thu 14:30 | 135.6 | 126 to 178 | 117 |  |
