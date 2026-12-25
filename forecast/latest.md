# GB carbon forecast, issued Fri 21:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sat 02:00 to Sat 04:00 | 46.9 | Sat 02:00 to Sat 04:00 | 46.9 | 8.26 |
| 4h | Sat 00:00 to Sat 04:00 | 47.5 | Sat 00:00 to Sat 04:00 | 47.5 | 9.71 |
| 8h | Fri 21:30 to Sat 05:30 | 48.8 | Fri 23:30 to Sat 07:30 | 49.3 | 9.21 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Fri 21:30 | 52.2 | 38 to 104 | 41 | 17.47 |
| Fri 22:00 | 51.4 | 36 to 99 | 41 | 17.5 |
| Fri 22:30 | 50.7 | 36 to 99 | 41 | 14.78 |
| Fri 23:00 | 46.9 | 36 to 98 | 40 | 12.76 |
| Fri 23:30 | 47.2 | 36 to 98 | 38 | 9.67 |
| Sat 00:00 | 48.1 | 37 to 98 | 38 | 9.64 |
| Sat 00:30 | 47.5 | 37 to 98 | 37 | 14.66 |
| Sat 01:00 | 48.3 | 38 to 96 | 31 | 12.72 |
| Sat 01:30 | 48.4 | 37 to 96 | 32 | 7.66 |
| Sat 02:00 | 46.5 | 37 to 97 | 32 | 8.58 |
| Sat 02:30 | 46.9 | 36 to 96 | 33 | 7.66 |
| Sat 03:00 | 47.1 | 32 to 101 | 32 | 9.13 |
| Sat 03:30 | 46.9 | 33 to 102 | 29 | 7.66 |
| Sat 04:00 | 48.7 | 30 to 101 | 28 | 9.66 |
| Sat 04:30 | 51.8 | 31 to 106 | 29 | 8.86 |
| Sat 05:00 | 52.5 | 32 to 107 | 28 | 8.06 |
| Sat 05:30 | 55.9 | 37 to 117 | 32 | 7.26 |
| Sat 06:00 | 53.6 | 39 to 120 | 34 | 8.14 |
| Sat 06:30 | 53.6 | 39 to 120 | 34 | 8.78 |
| Sat 07:00 | 46.3 | 38 to 116 | 32 | 9.3 |
| Sat 07:30 | 50.1 | 38 to 116 | 33 | 9.66 |
| Sat 08:00 | 48.5 | 38 to 114 | 34 | 8.08 |
| Sat 08:30 | 48.6 | 38 to 115 | 36 | 8.66 |
| Sat 09:00 | 51.6 | 34 to 120 | 37 | 9.97 |
| Sat 09:30 | 50.8 | 33 to 119 | 39 | 9.35 |
| Sat 10:00 | 51.7 | 34 to 118 | 37 | 8.65 |
| Sat 10:30 | 51.4 | 35 to 122 | 34 | 7.79 |
| Sat 11:00 | 51.8 | 37 to 124 | 33 | 7.63 |
| Sat 11:30 | 51.7 | 37 to 123 | 34 | 9.02 |
| Sat 12:00 | 50.9 | 42 to 126 | 37 | 9.25 |
| Sat 12:30 | 51.7 | 43 to 126 | 37 | 9.16 |
| Sat 13:00 | 53.8 | 39 to 124 | 38 | 8.11 |
| Sat 13:30 | 55.3 | 39 to 125 | 39 | 8.86 |
| Sat 14:00 | 53.6 | 36 to 122 | 40 | 8.03 |
| Sat 14:30 | 53.3 | 36 to 124 | 42 | 8.42 |
| Sat 15:00 | 55.2 | 37 to 125 | 42 | 8.86 |
| Sat 15:30 | 57.9 | 38 to 126 | 42 | 10.45 |
| Sat 16:00 | 59.5 | 36 to 128 | 41 | 22.87 |
| Sat 16:30 | 58.0 | 36 to 130 | 42 | 23.87 |
| Sat 17:00 | 51.4 | 36 to 131 | 40 | 22.99 |
| Sat 17:30 | 49.5 | 35 to 131 | 40 | 22.33 |
| Sat 18:00 | 70.3 | 31 to 127 | 40 | 23.06 |
| Sat 18:30 | 69.7 | 29 to 126 | 40 | 20.86 |
| Sat 19:00 | 65.5 | 27 to 122 | 40 | 8.52 |
| Sat 19:30 | 65.2 | 22 to 119 | 42 | 5.66 |
| Sat 20:00 | 64.2 | 19 to 117 | 44 | 1.7 |
| Sat 20:30 | 64.2 | 20 to 117 | 47 | -1.34 |
