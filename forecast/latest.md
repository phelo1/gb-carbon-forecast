# GB carbon forecast, issued Thu 11:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Thu 12:00 to Thu 14:00 | 45.9 | Thu 12:00 to Thu 14:00 | 45.9 | 14.07 |
| 4h | Fri 02:00 to Fri 06:00 | 50.4 | Thu 12:00 to Thu 16:00 | 52.3 | 16.27 |
| 8h | Thu 23:00 to Fri 07:00 | 52.3 | Thu 12:00 to Thu 20:00 | 58.3 | 21.66 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Thu 12:00 | 45.6 | 37 to 118 | 57 | 14.66 |
| Thu 12:30 | 46.4 | 37 to 119 | 58 | 14.26 |
| Thu 13:00 | 45.8 | 38 to 120 | 61 | 15.6 |
| Thu 13:30 | 45.9 | 39 to 114 | 60 | 11.76 |
| Thu 14:00 | 54.7 | 40 to 118 | 61 | 17.23 |
| Thu 14:30 | 56.3 | 41 to 119 | 63 | 16.98 |
| Thu 15:00 | 61.7 | 41 to 126 | 64 | 18.92 |
| Thu 15:30 | 61.8 | 41 to 126 | 66 | 20.74 |
| Thu 16:00 | 64.0 | 41 to 138 | 67 | 31.15 |
| Thu 16:30 | 63.7 | 42 to 139 | 69 | 30.27 |
| Thu 17:00 | 75.1 | 57 to 141 | 69 | 29.11 |
| Thu 17:30 | 62.8 | 39 to 154 | 67 | 30.1 |
| Thu 18:00 | 62.9 | 36 to 153 | 67 | 29.54 |
| Thu 18:30 | 61.5 | 32 to 140 | 65 | 30.23 |
| Thu 19:00 | 60.8 | 32 to 135 | 64 | 19.03 |
| Thu 19:30 | 63.1 | 30 to 126 | 64 | 16.98 |
| Thu 20:00 | 59.6 | 24 to 120 | 64 | 17.18 |
| Thu 20:30 | 59.9 | 24 to 119 | 65 | 15.49 |
| Thu 21:00 | 60.5 | 20 to 115 | 64 | 19.31 |
| Thu 21:30 | 60.8 | 20 to 114 | 63 | 16.17 |
| Thu 22:00 | 60.3 | 20 to 114 | 62 | 18.66 |
| Thu 22:30 | 60.5 | 19 to 113 | 63 | 16.86 |
| Thu 23:00 | 51.6 | 11 to 113 | 61 |  |
| Thu 23:30 | 51.2 | 4 to 120 | 62 |  |
| Fri 00:00 | 52.9 | 3 to 116 | 63 |  |
| Fri 00:30 | 51.8 | 3 to 116 | 62 |  |
| Fri 01:00 | 56.6 | 12 to 120 | 61 |  |
| Fri 01:30 | 56.5 | 12 to 120 | 65 |  |
| Fri 02:00 | 50.8 | 11 to 118 | 67 |  |
| Fri 02:30 | 50.1 | 11 to 119 | 69 |  |
| Fri 03:00 | 48.8 | 10 to 118 | 72 |  |
| Fri 03:30 | 48.3 | 10 to 119 | 73 |  |
| Fri 04:00 | 49.0 | 12 to 119 | 76 |  |
| Fri 04:30 | 50.3 | 14 to 123 | 76 |  |
| Fri 05:00 | 50.8 | 17 to 128 | 80 |  |
| Fri 05:30 | 55.0 | 19 to 151 | 81 |  |
| Fri 06:00 | 56.7 | 13 to 151 | 81 |  |
| Fri 06:30 | 56.8 | 14 to 151 | 83 |  |
| Fri 07:00 | 61.1 | 16 to 150 | 84 |  |
| Fri 07:30 | 61.8 | 16 to 146 | 84 |  |
| Fri 08:00 | 57.8 | 21 to 143 | 84 |  |
| Fri 08:30 | 57.4 | 21 to 143 | 83 |  |
| Fri 09:00 | 65.3 | 22 to 146 | 82 |  |
| Fri 09:30 | 66.3 | 21 to 147 | 82 |  |
| Fri 10:00 | 67.4 | 21 to 144 | 84 |  |
| Fri 10:30 | 65.6 | 22 to 143 | 82 |  |
| Fri 11:00 | 67.0 | 22 to 143 | 81 |  |
