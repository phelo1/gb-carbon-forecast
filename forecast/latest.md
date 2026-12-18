# GB carbon forecast, issued Fri 10:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 02:30 to Sat 04:30 | 77.3 | Fri 21:00 to Fri 23:00 | 101.5 | 21.01 |
| 4h | Sat 01:00 to Sat 05:00 | 78.4 | Fri 19:00 to Fri 23:00 | 120.5 | 22.61 |
| 8h | Fri 22:00 to Sat 06:00 | 82.3 | Fri 15:00 to Fri 23:00 | 134.6 | 29.11 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Fri 11:00 | 110.7 | 98 to 143 | 98 | 25.62 |
| Fri 11:30 | 110.9 | 97 to 143 | 97 | 25.86 |
| Fri 12:00 | 111.2 | 98 to 142 | 93 | 25.04 |
| Fri 12:30 | 114.1 | 98 to 143 | 96 | 25.6 |
| Fri 13:00 | 114.5 | 98 to 143 | 93 | 25.68 |
| Fri 13:30 | 116.3 | 99 to 144 | 94 | 27.37 |
| Fri 14:00 | 133.3 | 102 to 153 | 96 | 27.6 |
| Fri 14:30 | 135.5 | 103 to 155 | 96 | 28.18 |
| Fri 15:00 | 139.8 | 109 to 160 | 93 | 26.86 |
| Fri 15:30 | 144.0 | 110 to 164 | 92 | 26.66 |
| Fri 16:00 | 147.4 | 114 to 170 | 94 | 38.66 |
| Fri 16:30 | 153.6 | 115 to 174 | 98 | 39.44 |
| Fri 17:00 | 153.4 | 119 to 182 | 99 | 39.27 |
| Fri 17:30 | 151.8 | 119 to 182 | 100 | 38.86 |
| Fri 18:00 | 150.8 | 120 to 182 | 105 | 38.46 |
| Fri 18:30 | 149.5 | 118 to 180 | 106 | 36.64 |
| Fri 19:00 | 147.1 | 114 to 176 | 108 | 25.06 |
| Fri 19:30 | 147.3 | 110 to 171 | 113 | 23.86 |
| Fri 20:00 | 133.1 | 100 to 162 | 114 | 24.16 |
| Fri 20:30 | 130.3 | 98 to 156 | 119 | 23.75 |
| Fri 21:00 | 116.5 | 86 to 145 | 118 | 25.44 |
| Fri 21:30 | 106.3 | 82 to 140 | 125 | 22.21 |
| Fri 22:00 | 96.3 | 77 to 135 | 125 | 20.26 |
| Fri 22:30 | 87.0 | 72 to 127 | 129 | 16.13 |
| Fri 23:00 | 83.8 | 70 to 125 | 126 |  |
| Fri 23:30 | 82.0 | 67 to 123 | 126 |  |
| Sat 00:00 | 84.2 | 66 to 118 | 126 |  |
| Sat 00:30 | 80.3 | 65 to 118 | 124 |  |
| Sat 01:00 | 79.5 | 66 to 118 | 122 |  |
| Sat 01:30 | 79.5 | 64 to 118 | 121 |  |
| Sat 02:00 | 79.4 | 63 to 116 | 121 |  |
| Sat 02:30 | 78.5 | 63 to 116 | 120 |  |
| Sat 03:00 | 77.8 | 64 to 116 | 120 |  |
| Sat 03:30 | 76.9 | 65 to 116 | 120 |  |
| Sat 04:00 | 76.2 | 63 to 117 | 120 |  |
| Sat 04:30 | 79.5 | 64 to 126 | 121 |  |
| Sat 05:00 | 81.4 | 64 to 135 | 122 |  |
| Sat 05:30 | 94.3 | 68 to 138 | 123 |  |
| Sat 06:00 | 101.6 | 68 to 141 | 123 |  |
| Sat 06:30 | 103.7 | 69 to 142 | 124 |  |
| Sat 07:00 | 107.6 | 72 to 140 | 126 |  |
| Sat 07:30 | 109.6 | 74 to 142 | 128 |  |
| Sat 08:00 | 106.3 | 76 to 142 | 127 |  |
| Sat 08:30 | 106.4 | 80 to 144 | 125 |  |
| Sat 09:00 | 102.3 | 81 to 143 | 119 |  |
| Sat 09:30 | 100.9 | 80 to 146 | 119 |  |
| Sat 10:00 | 105.7 | 82 to 151 | 110 |  |
