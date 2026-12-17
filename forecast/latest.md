# GB carbon forecast, issued Thu 11:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Fri 02:00 to Fri 04:00 | 72.9 | Thu 21:00 to Thu 23:00 | 92.7 | 24.11 |
| 4h | Fri 00:30 to Fri 04:30 | 74.5 | Thu 19:00 to Thu 23:00 | 104.8 | 25.0 |
| 8h | Thu 22:00 to Fri 06:00 | 78.4 | Thu 15:00 to Thu 23:00 | 122.3 | 31.76 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 11:30 | 120.5 | 112 to 143 | 93 | 26.72 |
| Thu 12:00 | 122.8 | 111 to 141 | 93 | 27.64 |
| Thu 12:30 | 123.7 | 112 to 144 | 92 | 26.68 |
| Thu 13:00 | 123.8 | 115 to 142 | 94 | 28.9 |
| Thu 13:30 | 125.1 | 114 to 144 | 95 | 28.06 |
| Thu 14:00 | 127.6 | 118 to 147 | 96 | 29.24 |
| Thu 14:30 | 133.0 | 118 to 148 | 94 | 28.77 |
| Thu 15:00 | 134.7 | 120 to 149 | 90 | 28.21 |
| Thu 15:30 | 140.3 | 125 to 155 | 84 | 29.21 |
| Thu 16:00 | 144.4 | 128 to 156 | 83 | 41.32 |
| Thu 16:30 | 146.2 | 127 to 160 | 83 | 41.96 |
| Thu 17:00 | 144.8 | 126 to 159 | 82 | 42.01 |
| Thu 17:30 | 144.3 | 126 to 160 | 83 | 42.53 |
| Thu 18:00 | 133.6 | 120 to 152 | 86 | 42.22 |
| Thu 18:30 | 130.3 | 118 to 150 | 87 | 40.6 |
| Thu 19:00 | 128.7 | 114 to 147 | 88 | 26.06 |
| Thu 19:30 | 123.1 | 107 to 146 | 94 | 26.46 |
| Thu 20:00 | 109.7 | 101 to 137 | 94 | 25.66 |
| Thu 20:30 | 106.0 | 98 to 137 | 100 | 25.42 |
| Thu 21:00 | 99.4 | 86 to 131 | 103 | 26.85 |
| Thu 21:30 | 98.9 | 80 to 130 | 107 | 24.25 |
| Thu 22:00 | 91.4 | 68 to 126 | 108 | 23.74 |
| Thu 22:30 | 81.2 | 61 to 122 | 107 | 21.59 |
| Thu 23:00 | 75.5 | 66 to 123 | 107 |  |
| Thu 23:30 | 74.8 | 66 to 123 | 109 |  |
| Fri 00:00 | 76.2 | 65 to 119 | 111 |  |
| Fri 00:30 | 76.6 | 66 to 120 | 112 |  |
| Fri 01:00 | 78.1 | 65 to 120 | 114 |  |
| Fri 01:30 | 76.8 | 65 to 120 | 115 |  |
| Fri 02:00 | 72.7 | 61 to 120 | 116 |  |
| Fri 02:30 | 71.8 | 61 to 121 | 119 |  |
| Fri 03:00 | 73.4 | 61 to 121 | 121 |  |
| Fri 03:30 | 73.7 | 63 to 121 | 121 |  |
| Fri 04:00 | 73.3 | 63 to 120 | 122 |  |
| Fri 04:30 | 77.0 | 66 to 123 | 123 |  |
| Fri 05:00 | 84.5 | 68 to 128 | 125 |  |
| Fri 05:30 | 97.7 | 77 to 134 | 126 |  |
| Fri 06:00 | 109.2 | 88 to 141 | 127 |  |
| Fri 06:30 | 128.7 | 95 to 146 | 123 |  |
| Fri 07:00 | 132.1 | 97 to 146 | 118 |  |
| Fri 07:30 | 130.1 | 105 to 144 | 110 |  |
| Fri 08:00 | 125.7 | 108 to 143 | 107 |  |
| Fri 08:30 | 122.5 | 109 to 145 | 104 |  |
| Fri 09:00 | 126.5 | 117 to 156 | 103 |  |
| Fri 09:30 | 120.0 | 114 to 154 | 104 |  |
| Fri 10:00 | 116.1 | 110 to 150 | 106 |  |
