# GB carbon forecast, issued Sun 10:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Mon 02:00 to Mon 04:00 | 80.8 | Sun 21:00 to Sun 23:00 | 97.5 | 25.69 |
| 4h | Mon 00:30 to Mon 04:30 | 82.0 | Sun 11:00 to Sun 15:00 | 105.9 | 26.43 |
| 8h | Sun 21:30 to Mon 05:30 | 87.0 | Sun 11:00 to Sun 19:00 | 126.2 | 32.66 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sun 11:00 | 96.8 | 79 to 140 | 118 | 24.83 |
| Sun 11:30 | 96.5 | 78 to 140 | 118 | 26.26 |
| Sun 12:00 | 98.2 | 81 to 141 | 121 | 25.83 |
| Sun 12:30 | 104.4 | 85 to 142 | 125 | 26.65 |
| Sun 13:00 | 104.6 | 85 to 145 | 129 | 27.2 |
| Sun 13:30 | 109.5 | 85 to 148 | 131 | 26.46 |
| Sun 14:00 | 115.6 | 90 to 155 | 137 | 27.44 |
| Sun 14:30 | 121.5 | 95 to 158 | 140 | 26.75 |
| Sun 15:00 | 126.4 | 99 to 164 | 148 | 26.74 |
| Sun 15:30 | 128.2 | 104 to 168 | 153 | 29.06 |
| Sun 16:00 | 145.2 | 118 to 178 | 160 | 41.96 |
| Sun 16:30 | 149.4 | 122 to 179 | 165 | 42.79 |
| Sun 17:00 | 154.0 | 113 to 190 | 165 | 42.67 |
| Sun 17:30 | 154.4 | 113 to 195 | 167 | 42.56 |
| Sun 18:00 | 157.8 | 111 to 188 | 168 | 42.89 |
| Sun 18:30 | 156.0 | 107 to 186 | 169 | 42.55 |
| Sun 19:00 | 153.5 | 104 to 182 | 169 | 30.02 |
| Sun 19:30 | 147.8 | 98 to 178 | 167 | 28.34 |
| Sun 20:00 | 132.0 | 90 to 172 | 164 | 28.57 |
| Sun 20:30 | 115.9 | 80 to 168 | 158 | 25.37 |
| Sun 21:00 | 103.9 | 68 to 158 | 139 | 27.24 |
| Sun 21:30 | 98.8 | 66 to 156 | 127 | 25.0 |
| Sun 22:00 | 94.5 | 61 to 145 | 112 | 26.01 |
| Sun 22:30 | 92.9 | 57 to 141 | 106 | 24.51 |
| Sun 23:00 | 91.7 | 54 to 142 | 96 |  |
| Sun 23:30 | 91.6 | 54 to 142 | 100 |  |
| Mon 00:00 | 85.4 | 52 to 140 | 100 |  |
| Mon 00:30 | 83.7 | 51 to 140 | 105 |  |
| Mon 01:00 | 83.4 | 51 to 139 | 105 |  |
| Mon 01:30 | 82.5 | 50 to 139 | 98 |  |
| Mon 02:00 | 81.9 | 50 to 139 | 98 |  |
| Mon 02:30 | 80.8 | 46 to 138 | 99 |  |
| Mon 03:00 | 78.8 | 46 to 138 | 99 |  |
| Mon 03:30 | 81.8 | 48 to 138 | 97 |  |
| Mon 04:00 | 83.5 | 48 to 139 | 95 |  |
| Mon 04:30 | 85.4 | 45 to 146 | 95 |  |
| Mon 05:00 | 95.0 | 53 to 150 | 93 |  |
| Mon 05:30 | 113.9 | 60 to 158 | 93 |  |
| Mon 06:00 | 123.3 | 62 to 163 | 95 |  |
| Mon 06:30 | 139.8 | 68 to 170 | 98 |  |
| Mon 07:00 | 136.9 | 72 to 176 | 115 |  |
| Mon 07:30 | 139.5 | 79 to 173 | 126 |  |
| Mon 08:00 | 139.0 | 82 to 170 | 131 |  |
| Mon 08:30 | 133.6 | 81 to 166 | 131 |  |
| Mon 09:00 | 131.8 | 82 to 165 | 134 |  |
| Mon 09:30 | 130.1 | 81 to 164 |  |  |
| Mon 10:00 | 123.4 | 80 to 163 |  |  |
| Mon 10:30 | 122.6 | 78 to 163 |  |  |
