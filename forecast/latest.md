# GB carbon forecast, issued Sun 10:00 UK time

Prices: Octopus Agile, region C (London). Model: Forecaster v1 (LightGBM, residual on last observation) + Open-Meteo weather + 80% conformal band.

## When to run heavy loads

| Load | Cleanest window (UK time) | Avg gCO2/kWh | Clean + cheap window | Avg gCO2/kWh | Avg p/kWh |
|---|---|---|---|---|---|
| 2h | Sun 12:00 to Sun 14:00 | 110.4 | Sun 12:00 to Sun 14:00 | 110.4 | 27.34 |
| 4h | Sun 11:00 to Sun 15:00 | 112.2 | Sun 11:00 to Sun 15:00 | 112.2 | 27.63 |

## Next 24 hours

80% band: the actual should fall inside it about 4 times in 5 (backtest coverage 76% with weather features, see reports/).

| UK time | Our forecast | 80% band | NESO forecast | Agile p/kWh |
|---|---|---|---|---|
| Sun 10:30 | 119.5 | 66 to 208 |  | 26.74 |
| Sun 11:00 | 112.0 | 68 to 206 |  | 26.46 |
| Sun 11:30 | 113.3 | 68 to 206 |  | 27.08 |
| Sun 12:00 | 114.4 | 78 to 205 |  | 26.76 |
| Sun 12:30 | 109.7 | 77 to 207 |  | 26.06 |
| Sun 13:00 | 106.0 | 76 to 205 |  | 28.46 |
| Sun 13:30 | 111.4 | 75 to 207 |  | 28.06 |
| Sun 14:00 | 115.3 | 76 to 208 |  | 28.89 |
| Sun 14:30 | 115.8 | 79 to 209 |  | 29.26 |
| Sun 15:00 | 135.4 | 84 to 213 |  | 30.2 |
| Sun 15:30 | 134.7 | 100 to 214 |  | 32.26 |
| Sun 16:00 | 148.3 | 119 to 215 |  | 44.22 |
| Sun 16:30 | 152.4 | 122 to 216 |  | 45.73 |
| Sun 17:00 | 149.6 | 119 to 216 |  | 45.18 |
| Sun 17:30 | 149.7 | 122 to 217 |  | 44.98 |
