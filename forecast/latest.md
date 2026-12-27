# GB carbon forecast, issued Sun 20:30 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 22:00 to Mon 00:00 | 46.4 | Sun 22:00 to Mon 00:00 | 46.4 | -1.04 |
| 4h | Sun 21:00 to Mon 01:00 | 51.9 | Sun 21:00 to Mon 01:00 | 51.9 | -0.67 |
| 8h | Sun 21:00 to Mon 05:00 | 57.4 | Sun 21:00 to Mon 05:00 | 57.4 | -1.99 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sun 21:00 | 53.3 | 57 to 75 | 59 | 6.04 |
| Sun 21:30 | 50.8 | 57 to 74 | 58 | 0.88 |
| Sun 22:00 | 49.3 | 56 to 74 | 56 | 0.66 |
| Sun 22:30 | 48.5 | 55 to 72 | 57 | -0.41 |
| Sun 23:00 | 44.4 | 54 to 73 | 55 | -2.54 |
| Sun 23:30 | 43.5 | 54 to 73 | 60 | -1.88 |
| Mon 00:00 | 63.2 | 56 to 74 | 58 | -4.3 |
| Mon 00:30 | 61.9 | 56 to 74 | 58 | -3.82 |
| Mon 01:00 | 61.3 | 55 to 75 | 58 | -2.24 |
| Mon 01:30 | 62.0 | 55 to 75 | 57 | -2.87 |
| Mon 02:00 | 62.5 | 55 to 74 | 56 | -3.17 |
| Mon 02:30 | 63.0 | 52 to 77 | 56 | -3.34 |
| Mon 03:00 | 63.5 | 53 to 78 | 55 | -4.14 |
| Mon 03:30 | 62.2 | 53 to 78 | 54 | -3.66 |
| Mon 04:00 | 62.7 | 56 to 79 | 53 | -3.92 |
| Mon 04:30 | 66.3 | 58 to 81 | 53 | -3.17 |
| Mon 05:00 | 70.9 | 61 to 84 | 50 | -2.94 |
| Mon 05:30 | 74.4 | 67 to 98 | 50 | -3.24 |
| Mon 06:00 | 74.1 | 70 to 102 | 49 | -3.34 |
| Mon 06:30 | 74.2 | 70 to 102 | 50 | -2.36 |
| Mon 07:00 | 74.1 | 70 to 99 | 49 | -1.52 |
| Mon 07:30 | 72.1 | 72 to 99 | 48 | 1.24 |
| Mon 08:00 | 71.6 | 72 to 99 | 48 | 0.52 |
| Mon 08:30 | 70.4 | 66 to 105 | 47 | 3.16 |
| Mon 09:00 | 69.2 | 66 to 106 | 48 | 1.78 |
| Mon 09:30 | 69.9 | 65 to 108 | 47 | 2.3 |
| Mon 10:00 | 69.7 | 65 to 108 | 45 | 0.34 |
| Mon 10:30 | 70.7 | 65 to 108 | 46 | 1.66 |
| Mon 11:00 | 72.1 | 64 to 109 | 45 | 1.88 |
| Mon 11:30 | 72.0 | 64 to 109 | 43 | 3.44 |
| Mon 12:00 | 75.2 | 66 to 109 | 43 | 1.83 |
| Mon 12:30 | 76.1 | 66 to 109 | 43 | 3.66 |
| Mon 13:00 | 74.8 | 67 to 109 | 45 | 5.0 |
| Mon 13:30 | 77.0 | 68 to 115 | 45 | 7.06 |
| Mon 14:00 | 81.7 | 69 to 120 | 47 | 9.24 |
| Mon 14:30 | 83.8 | 69 to 122 | 46 | 11.86 |
| Mon 15:00 | 86.0 | 70 to 123 | 49 | 13.26 |
| Mon 15:30 | 87.1 | 74 to 127 | 50 | 17.14 |
| Mon 16:00 | 90.6 | 77 to 135 | 54 | 28.38 |
| Mon 16:30 | 112.3 | 84 to 135 | 55 | 29.48 |
| Mon 17:00 | 112.0 | 85 to 135 | 54 | 29.34 |
| Mon 17:30 | 111.1 | 85 to 134 | 53 | 28.8 |
| Mon 18:00 | 109.7 | 83 to 133 | 52 | 28.78 |
| Mon 18:30 | 108.4 | 78 to 130 | 50 | 30.66 |
| Mon 19:00 | 91.4 | 75 to 121 | 49 | 16.74 |
| Mon 19:30 | 87.8 | 64 to 116 | 49 | 16.89 |
| Mon 20:00 | 75.1 | 56 to 110 | 50 | 16.7 |
