# GB carbon forecast, issued Tue 07:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 02:30 to Wed 04:30 | 64.5 | Tue 21:00 to Tue 23:00 | 94.2 | 31.07 |
| 4h | Wed 01:00 to Wed 05:00 | 66.3 | Tue 19:00 to Tue 23:00 | 116.1 | 32.15 |
| 8h | Tue 22:00 to Wed 06:00 | 71.9 | Tue 07:30 to Tue 15:30 | 123.3 | 33.9 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 07:30 | 121.1 | 80 to 134 | 90 | 36.06 |
| Tue 08:00 | 125.1 | 82 to 134 | 91 | 32.27 |
| Tue 08:30 | 122.2 | 79 to 132 | 93 | 33.28 |
| Tue 09:00 | 121.2 | 81 to 138 | 92 | 33.52 |
| Tue 09:30 | 120.2 | 80 to 138 | 94 | 33.62 |
| Tue 10:00 | 117.0 | 84 to 136 | 97 | 32.12 |
| Tue 10:30 | 116.0 | 82 to 135 | 100 | 32.66 |
| Tue 11:00 | 115.7 | 83 to 135 | 101 | 32.29 |
| Tue 11:30 | 121.1 | 84 to 136 | 103 | 32.29 |
| Tue 12:00 | 121.5 | 86 to 139 | 104 | 33.35 |
| Tue 12:30 | 122.6 | 87 to 139 | 106 | 34.0 |
| Tue 13:00 | 125.7 | 86 to 142 | 107 | 34.46 |
| Tue 13:30 | 129.8 | 90 to 148 | 106 | 35.26 |
| Tue 14:00 | 128.2 | 88 to 150 | 106 | 35.07 |
| Tue 14:30 | 133.3 | 89 to 155 | 109 | 35.98 |
| Tue 15:00 | 132.7 | 92 to 157 | 109 | 36.2 |
| Tue 15:30 | 137.3 | 93 to 159 | 112 | 38.3 |
| Tue 16:00 | 148.4 | 95 to 162 | 118 | 49.86 |
| Tue 16:30 | 151.7 | 95 to 163 | 124 | 49.46 |
| Tue 17:00 | 153.0 | 95 to 165 | 127 | 49.1 |
| Tue 17:30 | 150.7 | 95 to 163 | 130 | 49.9 |
| Tue 18:00 | 146.2 | 94 to 162 | 132 | 48.94 |
| Tue 18:30 | 145.8 | 91 to 160 | 135 | 48.6 |
| Tue 19:00 | 146.4 | 94 to 168 | 138 | 35.13 |
| Tue 19:30 | 142.0 | 92 to 155 | 137 | 34.66 |
| Tue 20:00 | 133.9 | 84 to 152 | 136 | 31.98 |
| Tue 20:30 | 129.4 | 72 to 147 | 133 | 31.16 |
| Tue 21:00 | 115.5 | 65 to 141 | 131 | 33.14 |
| Tue 21:30 | 99.0 | 62 to 136 | 120 | 31.82 |
| Tue 22:00 | 88.3 | 57 to 130 | 116 | 30.34 |
| Tue 22:30 | 74.1 | 43 to 121 | 110 | 28.98 |
| Tue 23:00 | 69.7 | 40 to 119 | 108 |  |
| Tue 23:30 | 68.8 | 39 to 118 | 110 |  |
| Wed 00:00 | 71.3 | 45 to 122 | 108 |  |
| Wed 00:30 | 72.2 | 46 to 123 | 109 |  |
| Wed 01:00 | 68.9 | 44 to 121 | 109 |  |
| Wed 01:30 | 71.1 | 45 to 122 | 108 |  |
| Wed 02:00 | 66.4 | 42 to 120 | 104 |  |
| Wed 02:30 | 65.4 | 39 to 116 | 106 |  |
| Wed 03:00 | 64.3 | 39 to 116 | 107 |  |
| Wed 03:30 | 63.6 | 41 to 116 | 106 |  |
| Wed 04:00 | 64.5 | 43 to 117 | 108 |  |
| Wed 04:30 | 65.9 | 45 to 121 | 106 |  |
| Wed 05:00 | 82.9 | 52 to 166 | 110 |  |
| Wed 05:30 | 92.4 | 60 to 168 | 113 |  |
| Wed 06:00 | 104.2 | 74 to 171 | 115 |  |
| Wed 06:30 | 111.3 | 78 to 173 | 126 |  |
