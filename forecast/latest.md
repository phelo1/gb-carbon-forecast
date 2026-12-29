# GB carbon forecast, issued Tue 22:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Wed 02:30 to Wed 04:30 | 46.3 | Wed 02:30 to Wed 04:30 | 46.3 | 1.54 |
| 4h | Wed 01:30 to Wed 05:30 | 46.8 | Wed 01:30 to Wed 05:30 | 46.8 | 1.68 |
| 8h | Tue 22:30 to Wed 06:30 | 49.1 | Tue 22:30 to Wed 06:30 | 49.1 | 1.77 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Tue 22:30 | 50.0 | 17 to 88 | 31 | 1.03 |
| Tue 23:00 | 50.0 | 17 to 87 | 31 | 1.66 |
| Tue 23:30 | 49.4 | 18 to 87 | 30 | 1.66 |
| Wed 00:00 | 55.0 | 17 to 82 | 29 | 1.46 |
| Wed 00:30 | 51.4 | 17 to 87 | 30 | 2.6 |
| Wed 01:00 | 50.1 | 15 to 88 | 29 | 3.19 |
| Wed 01:30 | 47.7 | 14 to 87 | 26 | 1.66 |
| Wed 02:00 | 47.3 | 13 to 89 | 26 | 2.26 |
| Wed 02:30 | 47.1 | 12 to 89 | 25 | 1.66 |
| Wed 03:00 | 46.0 | 14 to 89 | 24 | 1.7 |
| Wed 03:30 | 46.2 | 13 to 89 | 23 | 1.16 |
| Wed 04:00 | 45.9 | 11 to 92 | 24 | 1.66 |
| Wed 04:30 | 47.1 | 14 to 96 | 24 | 1.66 |
| Wed 05:00 | 47.4 | 17 to 97 | 25 | 1.66 |
| Wed 05:30 | 52.5 | 24 to 110 | 27 | 1.66 |
| Wed 06:00 | 52.8 | 25 to 112 | 29 | 1.66 |
| Wed 06:30 | 51.3 | 27 to 113 | 30 | 8.35 |
| Wed 07:00 | 54.2 | 28 to 116 | 30 | 8.95 |
| Wed 07:30 | 52.1 | 28 to 118 | 30 | 12.36 |
| Wed 08:00 | 58.2 | 31 to 125 | 32 | 11.76 |
| Wed 08:30 | 56.2 | 34 to 130 | 33 | 14.86 |
| Wed 09:00 | 51.4 | 33 to 131 | 33 | 15.04 |
| Wed 09:30 | 49.4 | 36 to 132 | 32 | 16.42 |
| Wed 10:00 | 52.6 | 34 to 132 | 32 | 16.69 |
| Wed 10:30 | 48.8 | 33 to 130 | 34 | 16.76 |
| Wed 11:00 | 45.5 | 33 to 128 | 33 | 15.72 |
| Wed 11:30 | 46.5 | 29 to 129 | 36 | 16.59 |
| Wed 12:00 | 46.9 | 30 to 130 | 38 | 18.26 |
| Wed 12:30 | 48.8 | 33 to 132 | 38 | 19.43 |
| Wed 13:00 | 50.3 | 35 to 133 | 38 | 21.05 |
| Wed 13:30 | 51.6 | 35 to 135 | 39 | 22.2 |
| Wed 14:00 | 54.2 | 35 to 138 | 49 | 21.55 |
| Wed 14:30 | 55.7 | 37 to 144 | 57 | 23.69 |
| Wed 15:00 | 59.5 | 44 to 146 | 58 | 22.66 |
| Wed 15:30 | 66.4 | 45 to 146 | 52 | 24.33 |
| Wed 16:00 | 72.7 | 48 to 145 | 53 | 36.66 |
| Wed 16:30 | 89.7 | 52 to 146 | 54 | 38.41 |
| Wed 17:00 | 99.4 | 54 to 152 | 56 | 39.59 |
| Wed 17:30 | 98.8 | 54 to 153 | 58 | 39.74 |
| Wed 18:00 | 99.2 | 54 to 156 | 60 | 39.36 |
| Wed 18:30 | 93.3 | 51 to 151 | 61 | 39.6 |
| Wed 19:00 | 91.7 | 48 to 151 | 61 | 26.46 |
| Wed 19:30 | 83.0 | 42 to 140 | 62 | 27.22 |
| Wed 20:00 | 79.1 | 34 to 137 | 62 | 26.98 |
| Wed 20:30 | 64.6 | 30 to 136 | 64 | 25.48 |
| Wed 21:00 | 59.2 | 22 to 133 | 64 | 27.54 |
| Wed 21:30 | 58.0 | 18 to 126 | 65 | 22.61 |
