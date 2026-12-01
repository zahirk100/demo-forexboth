# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.025% per order · richting: alleen kopen · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -37.4% | -38.8% | 4/8 | −39.3% | 130 |
| RSI terugkeer | -12.5% | -38.8% | 5/8 | −32.6% | 40 |
| Bollinger terugkeer | -10.5% | -38.8% | 4/8 | −44.5% | 195 |
| Breakout (Donchian) | -14.1% | -38.8% | 5/8 | −34.4% | 160 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -17.3% | -39.3% | 5/8 | −26.2% | 38 |
| RSI terugkeer | -13.5% | -39.3% | 5/8 | −29.1% | 19 |
| Bollinger terugkeer | -17.6% | -39.3% | 4/8 | −41.3% | 20 |
| Breakout (Donchian) | -32.4% | -39.3% | 3/8 | −36.1% | 39 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +134.5% | +256.0% | 9/18 | −59.6% | 43 |
| RSI terugkeer | -49.4% | +256.0% | 8/18 | −75.0% | 53 |
| Bollinger terugkeer | -56.1% | +256.0% | 7/18 | −80.1% | 41 |
| Breakout (Donchian) | +381.0% | +256.0% | 8/18 | −55.0% | 52 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 0, SL 3%) | 7/8 | +10.1% | +7.1% | -39.3% | 51 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +9.2% | -2.7% | -38.8% | 16 |
| 3 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +6.5% | +11.7% | -38.8% | 23 |
| 4 | 4 uur | MA-kruising (snel 20, traag 75, rsi_max 0, SL 0%) | 7/8 | +6.3% | -0.2% | -39.3% | 38 |
| 5 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 0%) | 7/8 | +6.2% | +2.7% | -38.8% | 52 |
| 6 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 5%) | 7/8 | +6.2% | +2.2% | -38.8% | 52 |
| 7 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 10%) | 7/8 | +6.2% | -2.9% | -38.8% | 52 |
| 8 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 10%) | 7/8 | +5.9% | +10.9% | -38.8% | 187 |
| 9 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 0%) | 7/8 | +5.8% | -1.5% | -39.3% | 49 |
| 10 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 5%) | 7/8 | +5.8% | -2.1% | -39.3% | 49 |
| 11 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 10%) | 7/8 | +5.8% | -1.5% | -39.3% | 49 |
| 12 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 3%) | 7/8 | +5.3% | -3.4% | -38.8% | 52 |
| 13 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 0%) | 7/8 | +5.2% | +6.1% | -38.8% | 182 |
| 14 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 65, SL 0%) | 7/8 | +4.9% | +11.6% | -38.8% | 211 |
| 15 | 1 uur | RSI terugkeer (periode 7, laag 25, hoog 65, SL 10%) | 7/8 | +4.9% | +6.8% | -38.8% | 215 |
