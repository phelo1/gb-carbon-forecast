# GB carbon forecast, issued Thu 06:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Fri 02:00 to Fri 04:00 | 76.4 | Thu 21:00 to Thu 23:00 | 110.7 | 25.96 |
| 4h | Fri 01:00 to Fri 05:00 | 79.0 | Thu 09:00 to Thu 13:00 | 111.3 | 27.72 |
| 8h | Thu 22:00 to Fri 06:00 | 86.1 | Thu 06:30 to Thu 14:30 | 114.5 | 28.07 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 06:30 | 107.1 | 39 to 158 | 66 | 28.46 |
| Thu 07:00 | 116.1 | 42 to 165 | 74 | 29.78 |
| Thu 07:30 | 117.1 | 48 to 164 | 80 | 30.79 |
| Thu 08:00 | 114.7 | 47 to 160 | 83 | 30.62 |
| Thu 08:30 | 111.3 | 45 to 158 | 87 | 30.74 |
| Thu 09:00 | 113.8 | 50 to 160 | 91 | 30.46 |
| Thu 09:30 | 112.2 | 49 to 160 | 94 | 29.86 |
| Thu 10:00 | 107.8 | 46 to 157 | 95 | 28.86 |
| Thu 10:30 | 110.0 | 44 to 157 | 98 | 27.7 |
| Thu 11:00 | 109.5 | 44 to 155 | 101 | 26.95 |
| Thu 11:30 | 109.7 | 44 to 155 | 102 | 26.41 |
| Thu 12:00 | 114.7 | 42 to 162 | 104 | 25.59 |
| Thu 12:30 | 112.9 | 40 to 162 | 109 | 25.95 |
| Thu 13:00 | 122.2 | 45 to 168 | 115 | 25.58 |
| Thu 13:30 | 122.0 | 46 to 171 | 118 | 25.36 |
| Thu 14:00 | 130.1 | 48 to 177 | 121 | 26.06 |
| Thu 14:30 | 132.8 | 50 to 181 | 120 | 26.66 |
| Thu 15:00 | 135.4 | 50 to 182 | 139 | 26.58 |
| Thu 15:30 | 139.4 | 51 to 191 | 147 | 30.92 |
| Thu 16:00 | 145.1 | 53 to 198 | 152 | 42.22 |
| Thu 16:30 | 146.8 | 55 to 198 | 159 | 43.06 |
| Thu 17:00 | 152.5 | 56 to 195 | 166 | 42.88 |
| Thu 17:30 | 152.1 | 55 to 195 | 170 | 42.89 |
| Thu 18:00 | 148.8 | 54 to 202 | 171 | 42.06 |
| Thu 18:30 | 145.0 | 54 to 196 | 173 | 41.26 |
| Thu 19:00 | 145.6 | 54 to 199 | 176 | 28.06 |
| Thu 19:30 | 144.1 | 53 to 199 | 176 | 28.26 |
| Thu 20:00 | 139.9 | 52 to 186 | 177 | 28.56 |
| Thu 20:30 | 131.1 | 47 to 185 | 173 | 27.26 |
| Thu 21:00 | 121.8 | 41 to 185 | 172 | 27.3 |
| Thu 21:30 | 118.2 | 39 to 177 | 162 | 26.26 |
| Thu 22:00 | 105.0 | 31 to 171 | 151 | 25.74 |
| Thu 22:30 | 97.6 | 28 to 163 | 137 | 24.56 |
| Thu 23:00 | 90.4 | 22 to 145 | 131 |  |
| Thu 23:30 | 87.3 | 22 to 144 | 123 |  |
| Fri 00:00 | 90.0 | 21 to 145 | 121 |  |
| Fri 00:30 | 88.3 | 21 to 147 | 124 |  |
| Fri 01:00 | 81.2 | 19 to 144 | 129 |  |
| Fri 01:30 | 85.9 | 20 to 142 | 131 |  |
| Fri 02:00 | 77.1 | 18 to 142 | 133 |  |
| Fri 02:30 | 76.3 | 18 to 143 | 133 |  |
| Fri 03:00 | 75.2 | 18 to 142 | 133 |  |
| Fri 03:30 | 76.9 | 18 to 142 | 130 |  |
| Fri 04:00 | 78.0 | 18 to 142 | 128 |  |
| Fri 04:30 | 81.7 | 19 to 142 | 128 |  |
| Fri 05:00 | 89.2 | 19 to 193 | 126 |  |
| Fri 05:30 | 97.0 | 23 to 196 | 125 |  |
