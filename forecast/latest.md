# GB carbon forecast, issued Sat 11:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 04:30 to Sun 06:30 | 80.0 | Sat 21:00 to Sat 23:00 | 95.9 | 23.33 |
| 4h | Sun 03:30 to Sun 07:30 | 80.5 | Sat 12:00 to Sat 16:00 | 104.9 | 23.47 |
| 8h | Sat 23:00 to Sun 07:00 | 82.0 | Sat 12:00 to Sat 20:00 | 120.6 | 30.66 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sat 12:00 | 96.0 | 86 to 138 | 93 | 22.85 |
| Sat 12:30 | 96.0 | 86 to 139 | 91 | 22.25 |
| Sat 13:00 | 98.3 | 88 to 140 | 95 | 21.92 |
| Sat 13:30 | 103.0 | 93 to 145 | 105 | 21.08 |
| Sat 14:00 | 104.4 | 96 to 147 | 95 | 23.88 |
| Sat 14:30 | 114.7 | 97 to 154 | 88 | 24.61 |
| Sat 15:00 | 111.1 | 100 to 153 | 82 | 24.64 |
| Sat 15:30 | 115.8 | 104 to 154 | 82 | 26.5 |
| Sat 16:00 | 124.5 | 114 to 159 | 85 | 39.68 |
| Sat 16:30 | 126.5 | 115 to 161 | 90 | 41.76 |
| Sat 17:00 | 127.9 | 117 to 160 | 94 | 40.75 |
| Sat 17:30 | 141.7 | 121 to 162 | 97 | 40.92 |
| Sat 18:00 | 147.1 | 128 to 166 | 102 | 40.71 |
| Sat 18:30 | 142.1 | 120 to 166 | 105 | 40.69 |
| Sat 19:00 | 146.2 | 120 to 165 | 108 | 29.69 |
| Sat 19:30 | 134.9 | 111 to 163 | 110 | 28.56 |
| Sat 20:00 | 130.1 | 112 to 156 | 112 | 27.66 |
| Sat 20:30 | 128.1 | 108 to 150 | 113 | 25.66 |
| Sat 21:00 | 107.9 | 94 to 148 | 114 | 24.84 |
| Sat 21:30 | 95.2 | 87 to 139 | 112 | 23.66 |
| Sat 22:00 | 91.1 | 78 to 136 | 110 | 22.26 |
| Sat 22:30 | 89.4 | 77 to 133 | 109 | 22.55 |
| Sat 23:00 | 80.9 | 72 to 119 | 108 |  |
| Sat 23:30 | 79.6 | 69 to 118 | 106 |  |
| Sun 00:00 | 85.7 | 68 to 118 | 104 |  |
| Sun 00:30 | 84.8 | 68 to 118 | 104 |  |
| Sun 01:00 | 83.8 | 71 to 118 | 105 |  |
| Sun 01:30 | 80.4 | 69 to 117 | 101 |  |
| Sun 02:00 | 85.5 | 70 to 117 | 99 |  |
| Sun 02:30 | 85.5 | 68 to 116 | 98 |  |
| Sun 03:00 | 83.3 | 65 to 118 | 96 |  |
| Sun 03:30 | 81.7 | 64 to 117 | 95 |  |
| Sun 04:00 | 80.9 | 65 to 120 | 98 |  |
| Sun 04:30 | 79.7 | 64 to 122 | 99 |  |
| Sun 05:00 | 81.8 | 66 to 125 | 98 |  |
| Sun 05:30 | 81.1 | 67 to 131 | 98 |  |
| Sun 06:00 | 77.4 | 74 to 130 | 99 |  |
| Sun 06:30 | 79.7 | 77 to 135 | 101 |  |
| Sun 07:00 | 82.1 | 78 to 130 | 100 |  |
| Sun 07:30 | 95.7 | 82 to 140 | 99 |  |
| Sun 08:00 | 102.5 | 88 to 141 | 98 |  |
| Sun 08:30 | 108.2 | 89 to 142 | 100 |  |
| Sun 09:00 | 105.5 | 85 to 142 | 116 |  |
| Sun 09:30 | 107.9 | 95 to 146 | 126 |  |
| Sun 10:00 | 112.6 | 100 to 146 | 130 |  |
| Sun 10:30 | 113.7 | 100 to 151 | 133 |  |
