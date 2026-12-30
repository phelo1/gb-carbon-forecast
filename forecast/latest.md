# GB carbon forecast, issued Wed 12:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 12:30 to Wed 14:30 | 49.8 | Wed 12:30 to Wed 14:30 | 49.8 | 21.06 |
| 4h | Thu 00:30 to Thu 04:30 | 55.0 | Wed 12:30 to Wed 16:30 | 58.2 | 23.95 |
| 8h | Wed 22:00 to Thu 06:00 | 55.8 | Wed 12:30 to Wed 20:30 | 75.0 | 29.31 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Wed 12:30 | 49.2 | 42 to 114 | 49 | 19.43 |
| Wed 13:00 | 48.8 | 43 to 116 | 50 | 21.05 |
| Wed 13:30 | 49.7 | 44 to 119 | 54 | 22.2 |
| Wed 14:00 | 51.4 | 46 to 123 | 60 | 21.55 |
| Wed 14:30 | 52.3 | 48 to 126 | 67 | 23.69 |
| Wed 15:00 | 58.3 | 54 to 130 | 68 | 22.66 |
| Wed 15:30 | 64.9 | 55 to 131 | 74 | 24.33 |
| Wed 16:00 | 91.3 | 65 to 137 | 79 | 36.66 |
| Wed 16:30 | 95.7 | 68 to 141 | 83 | 38.41 |
| Wed 17:00 | 95.9 | 69 to 148 | 83 | 39.59 |
| Wed 17:30 | 92.7 | 68 to 149 | 81 | 39.74 |
| Wed 18:00 | 96.4 | 68 to 147 | 78 | 39.36 |
| Wed 18:30 | 90.8 | 65 to 148 | 80 | 39.6 |
| Wed 19:00 | 93.7 | 63 to 145 | 81 | 26.46 |
| Wed 19:30 | 87.3 | 58 to 143 | 82 | 27.22 |
| Wed 20:00 | 80.9 | 47 to 138 | 82 | 26.98 |
| Wed 20:30 | 69.2 | 41 to 133 | 84 | 25.48 |
| Wed 21:00 | 65.2 | 36 to 115 | 86 | 27.54 |
| Wed 21:30 | 59.0 | 36 to 112 | 89 | 22.61 |
| Wed 22:00 | 58.8 | 36 to 106 | 91 | 19.75 |
| Wed 22:30 | 58.2 | 39 to 98 | 96 | 15.65 |
| Wed 23:00 | 56.4 | 39 to 100 | 93 |  |
| Wed 23:30 | 54.9 | 39 to 100 | 91 |  |
| Thu 00:00 | 55.7 | 37 to 99 | 91 |  |
| Thu 00:30 | 54.1 | 37 to 99 | 90 |  |
| Thu 01:00 | 54.6 | 37 to 101 | 91 |  |
| Thu 01:30 | 53.6 | 36 to 98 | 90 |  |
| Thu 02:00 | 57.0 | 38 to 103 | 91 |  |
| Thu 02:30 | 56.2 | 36 to 101 | 93 |  |
| Thu 03:00 | 55.2 | 34 to 103 | 94 |  |
| Thu 03:30 | 56.3 | 31 to 103 | 93 |  |
| Thu 04:00 | 53.3 | 31 to 101 | 94 |  |
| Thu 04:30 | 56.3 | 32 to 98 | 91 |  |
| Thu 05:00 | 53.5 | 31 to 96 | 89 |  |
| Thu 05:30 | 58.7 | 35 to 116 | 89 |  |
| Thu 06:00 | 59.1 | 38 to 115 | 89 |  |
| Thu 06:30 | 61.3 | 41 to 120 | 89 |  |
| Thu 07:00 | 59.9 | 42 to 123 | 88 |  |
| Thu 07:30 | 60.6 | 46 to 126 | 89 |  |
| Thu 08:00 | 61.1 | 45 to 132 | 87 |  |
| Thu 08:30 | 61.1 | 45 to 131 | 87 |  |
| Thu 09:00 | 60.9 | 46 to 130 | 86 |  |
| Thu 09:30 | 60.0 | 47 to 129 | 83 |  |
| Thu 10:00 | 56.5 | 46 to 130 | 79 |  |
| Thu 10:30 | 56.4 | 46 to 129 | 74 |  |
| Thu 11:00 | 51.7 | 44 to 127 | 74 |  |
