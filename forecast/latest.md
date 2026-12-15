# GB carbon forecast, issued Tue 12:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 01:30 to Wed 03:30 | 84.4 | Tue 21:00 to Tue 23:00 | 107.4 | 23.56 |
| 4h | Wed 00:00 to Wed 04:00 | 85.7 | Tue 19:00 to Tue 23:00 | 120.6 | 24.54 |
| 8h | Tue 21:30 to Wed 05:30 | 92.3 | Tue 15:00 to Tue 23:00 | 133.0 | 30.68 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 13:00 | 131.5 | 110 to 162 | 132 | 25.46 |
| Tue 13:30 | 133.7 | 111 to 164 | 133 | 25.1 |
| Tue 14:00 | 130.3 | 110 to 162 | 132 | 27.26 |
| Tue 14:30 | 131.6 | 110 to 164 | 132 | 26.76 |
| Tue 15:00 | 131.1 | 112 to 162 | 134 | 26.86 |
| Tue 15:30 | 138.3 | 112 to 170 | 136 | 28.14 |
| Tue 16:00 | 144.8 | 117 to 172 | 139 | 40.15 |
| Tue 16:30 | 148.8 | 119 to 173 | 139 | 40.59 |
| Tue 17:00 | 149.3 | 121 to 174 | 138 | 40.19 |
| Tue 17:30 | 150.0 | 122 to 173 | 137 | 40.26 |
| Tue 18:00 | 151.8 | 123 to 172 | 139 | 39.66 |
| Tue 18:30 | 148.5 | 110 to 179 | 142 | 38.66 |
| Tue 19:00 | 147.1 | 110 to 179 | 143 | 26.33 |
| Tue 19:30 | 141.2 | 104 to 178 | 143 | 25.2 |
| Tue 20:00 | 128.8 | 99 to 167 | 134 | 25.48 |
| Tue 20:30 | 118.2 | 92 to 161 | 135 | 25.06 |
| Tue 21:00 | 112.4 | 81 to 154 | 132 | 25.26 |
| Tue 21:30 | 111.2 | 74 to 152 | 130 | 23.66 |
| Tue 22:00 | 105.7 | 68 to 146 | 126 | 22.66 |
| Tue 22:30 | 100.2 | 59 to 144 | 121 | 22.66 |
| Tue 23:00 | 90.5 | 54 to 143 | 115 |  |
| Tue 23:30 | 89.1 | 54 to 143 | 111 |  |
| Wed 00:00 | 89.1 | 57 to 142 | 114 |  |
| Wed 00:30 | 86.1 | 56 to 141 | 115 |  |
| Wed 01:00 | 85.6 | 55 to 142 | 119 |  |
| Wed 01:30 | 85.6 | 56 to 142 | 120 |  |
| Wed 02:00 | 84.9 | 56 to 140 | 121 |  |
| Wed 02:30 | 84.5 | 58 to 140 | 122 |  |
| Wed 03:00 | 82.6 | 57 to 140 | 123 |  |
| Wed 03:30 | 87.4 | 60 to 141 | 123 |  |
| Wed 04:00 | 91.0 | 59 to 144 | 124 |  |
| Wed 04:30 | 102.2 | 63 to 151 | 123 |  |
| Wed 05:00 | 101.5 | 67 to 154 | 126 |  |
| Wed 05:30 | 124.1 | 74 to 162 | 126 |  |
| Wed 06:00 | 144.3 | 75 to 173 | 136 |  |
| Wed 06:30 | 167.1 | 84 to 193 | 150 |  |
| Wed 07:00 | 164.8 | 99 to 193 | 163 |  |
| Wed 07:30 | 168.9 | 109 to 194 | 167 |  |
| Wed 08:00 | 164.2 | 117 to 189 | 168 |  |
| Wed 08:30 | 162.6 | 118 to 190 | 167 |  |
| Wed 09:00 | 166.3 | 122 to 190 | 167 |  |
| Wed 09:30 | 167.2 | 121 to 189 | 166 |  |
| Wed 10:00 | 163.6 | 118 to 188 | 165 |  |
| Wed 10:30 | 162.0 | 115 to 188 | 163 |  |
| Wed 11:00 | 158.3 | 111 to 186 | 163 |  |
| Wed 11:30 | 158.8 | 114 to 186 | 162 |  |
| Wed 12:00 | 166.7 | 115 to 187 | 162 |  |
