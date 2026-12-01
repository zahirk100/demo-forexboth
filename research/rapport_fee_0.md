# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0% per order · richting: alleen kopen · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -33.1% | -38.8% | 4/8 | −35.3% | 144 |
| RSI terugkeer | -7.8% | -38.8% | 5/8 | −29.8% | 62 |
| Bollinger terugkeer | +46.9% | -38.8% | 6/8 | −35.6% | 275 |
| Breakout (Donchian) | -6.9% | -38.8% | 5/8 | −32.2% | 160 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -15.7% | -39.3% | 5/8 | −25.9% | 38 |
| RSI terugkeer | -3.9% | -39.3% | 5/8 | −25.4% | 23 |
| Bollinger terugkeer | -16.7% | -39.3% | 4/8 | −41.1% | 20 |
| Breakout (Donchian) | -31.0% | -39.3% | 3/8 | −34.9% | 39 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +131.0% | +256.0% | 9/18 | −60.8% | 43 |
| RSI terugkeer | -47.9% | +256.0% | 8/18 | −74.7% | 53 |
| Bollinger terugkeer | -57.3% | +256.0% | 7/18 | −79.9% | 44 |
| Breakout (Donchian) | +394.3% | +256.0% | 8/18 | −54.7% | 52 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 0, SL 3%) | 7/8 | +10.3% | +9.9% | -39.3% | 51 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +9.3% | -1.8% | -38.8% | 16 |
| 3 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 65, SL 3%) | 7/8 | +8.4% | +40.5% | -38.8% | 268 |
| 4 | 1 uur | Bollinger terugkeer (periode 10, k 1, SL 0%) | 7/8 | +7.3% | +8.2% | -38.8% | 1013 |
| 5 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 10%) | 7/8 | +7.3% | +21.9% | -38.8% | 187 |
| 6 | 1 uur | Bollinger terugkeer (periode 10, k 1, SL 10%) | 7/8 | +7.1% | +5.9% | -38.8% | 1016 |
| 7 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +6.7% | +13.2% | -38.8% | 23 |
| 8 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 0%) | 7/8 | +6.6% | +16.3% | -38.8% | 182 |
| 9 | 4 uur | MA-kruising (snel 20, traag 75, rsi_max 0, SL 0%) | 7/8 | +6.6% | +1.8% | -39.3% | 38 |
| 10 | 1 uur | Bollinger terugkeer (periode 10, k 1, SL 3%) | 7/8 | +6.5% | +9.2% | -38.8% | 1076 |
| 11 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 0%) | 7/8 | +6.5% | +5.4% | -38.8% | 52 |
| 12 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 5%) | 7/8 | +6.5% | +4.9% | -38.8% | 52 |
| 13 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 10%) | 7/8 | +6.5% | -0.3% | -38.8% | 52 |
| 14 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 65, SL 0%) | 7/8 | +6.4% | +24.1% | -38.8% | 211 |
| 15 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 65, SL 10%) | 7/8 | +6.4% | +19.0% | -38.8% | 215 |
