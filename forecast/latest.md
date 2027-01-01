# GB carbon forecast, issued Fri 13:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 01:00 to Sat 03:00 | 92.8 | Fri 21:00 to Fri 23:00 | 101.7 | 20.58 |
| 4h | Fri 23:30 to Sat 03:30 | 94.3 | Fri 19:00 to Fri 23:00 | 119.3 | 21.66 |
| 8h | Fri 21:30 to Sat 05:30 | 97.4 | Fri 15:00 to Fri 23:00 | 138.3 | 28.52 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Fri 13:30 | 137.3 | 146 to 176 | 118 | 26.62 |
| Fri 14:00 | 138.4 | 159 to 174 | 113 | 23.86 |
| Fri 14:30 | 138.8 | 161 to 176 | 112 | 22.26 |
| Fri 15:00 | 142.8 | 164 to 174 | 107 | 23.04 |
| Fri 15:30 | 151.1 | 166 to 173 | 106 | 25.62 |
| Fri 16:00 | 156.4 | 166 to 170 | 106 | 38.76 |
| Fri 16:30 | 167.1 | 167 to 180 | 105 | 40.12 |
| Fri 17:00 | 165.2 | 164 to 174 | 101 | 40.55 |
| Fri 17:30 | 162.2 | 161 to 173 | 101 | 39.66 |
| Fri 18:00 | 158.6 | 157 to 173 | 103 | 38.73 |
| Fri 18:30 | 155.1 | 154 to 168 | 104 | 36.49 |
| Fri 19:00 | 151.3 | 146 to 165 | 100 | 25.15 |
| Fri 19:30 | 146.0 | 138 to 163 | 101 | 24.59 |
| Fri 20:00 | 127.5 | 132 to 159 | 101 | 22.56 |
| Fri 20:30 | 123.1 | 126 to 156 | 102 | 18.66 |
| Fri 21:00 | 104.8 | 111 to 151 | 101 | 22.5 |
| Fri 21:30 | 100.9 | 112 to 151 | 98 | 20.5 |
| Fri 22:00 | 102.4 | 110 to 151 | 97 | 20.66 |
| Fri 22:30 | 98.6 | 114 to 144 | 97 | 18.66 |
| Fri 23:00 | 96.4 | 108 to 142 | 98 |  |
| Fri 23:30 | 96.1 | 108 to 139 | 95 |  |
| Sat 00:00 | 93.1 | 102 to 140 | 95 |  |
| Sat 00:30 | 98.1 | 103 to 141 | 96 |  |
| Sat 01:00 | 90.8 | 101 to 139 | 97 |  |
| Sat 01:30 | 91.4 | 101 to 138 | 97 |  |
| Sat 02:00 | 93.8 | 102 to 136 | 99 |  |
| Sat 02:30 | 95.0 | 101 to 133 | 98 |  |
| Sat 03:00 | 95.9 | 97 to 133 | 97 |  |
| Sat 03:30 | 98.7 | 96 to 135 | 100 |  |
| Sat 04:00 | 103.2 | 104 to 134 | 100 |  |
| Sat 04:30 | 101.5 | 103 to 138 | 98 |  |
| Sat 05:00 | 102.4 | 102 to 135 | 97 |  |
| Sat 05:30 | 104.5 | 106 to 140 | 96 |  |
| Sat 06:00 | 104.7 | 107 to 144 | 97 |  |
| Sat 06:30 | 109.4 | 108 to 151 | 99 |  |
| Sat 07:00 | 115.5 | 109 to 147 | 98 |  |
| Sat 07:30 | 136.8 | 113 to 150 | 101 |  |
| Sat 08:00 | 140.1 | 109 to 149 | 102 |  |
| Sat 08:30 | 139.5 | 111 to 153 | 107 |  |
| Sat 09:00 | 139.4 | 113 to 155 | 128 |  |
| Sat 09:30 | 140.5 | 114 to 156 | 129 |  |
| Sat 10:00 | 138.0 | 122 to 152 | 130 |  |
| Sat 10:30 | 136.7 | 120 to 152 | 128 |  |
| Sat 11:00 | 132.0 | 119 to 153 | 122 |  |
| Sat 11:30 | 132.4 | 119 to 153 | 111 |  |
| Sat 12:00 | 134.2 | 117 to 153 | 110 |  |
