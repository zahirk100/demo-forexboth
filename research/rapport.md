# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:45 UTC · fee 0.25% per order · richting: alleen kopen · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -41.8% | -38.8% | 4/8 | −45.7% | 79 |
| RSI terugkeer | -27.4% | -38.8% | 5/8 | −42.7% | 21 |
| Bollinger terugkeer | -18.1% | -38.8% | 6/8 | −41.2% | 50 |
| Breakout (Donchian) | -33.0% | -38.8% | 5/8 | −36.8% | 55 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -20.8% | -39.3% | 4/8 | −28.8% | 26 |
| RSI terugkeer | -19.3% | -39.3% | 5/8 | −33.0% | 18 |
| Bollinger terugkeer | -11.6% | -39.3% | 5/8 | −35.2% | 20 |
| Breakout (Donchian) | -34.3% | -39.3% | 3/8 | −40.8% | 30 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +62.7% | +256.0% | 9/18 | −66.3% | 40 |
| RSI terugkeer | -62.3% | +256.0% | 8/18 | −75.5% | 38 |
| Bollinger terugkeer | -21.1% | +256.0% | 8/18 | −65.4% | 28 |
| Breakout (Donchian) | +192.1% | +256.0% | 8/18 | −58.0% | 48 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +7.8% | -10.7% | -38.8% | 16 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +5.1% | -0.6% | -38.8% | 23 |
| 3 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 3%) | 6/8 | +9.4% | -23.8% | -39.3% | 45 |
| 4 | 4 uur | RSI terugkeer (periode 21, laag 35, hoog 60, SL 10%) | 6/8 | +9.1% | -8.2% | -39.3% | 27 |
| 5 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 5%) | 6/8 | +9.1% | -32.9% | -39.3% | 45 |
| 6 | 4 uur | Bollinger terugkeer (periode 30, k 3, SL 3%) | 6/8 | +8.7% | -8.6% | -39.3% | 26 |
| 7 | 4 uur | MA-kruising (snel 50, traag 75, rsi_max 70, SL 5%) | 6/8 | +8.5% | -13.2% | -39.3% | 24 |
| 8 | 4 uur | MA-kruising (snel 40, traag 100, rsi_max 70, SL 0%) | 6/8 | +8.5% | +19.8% | -39.3% | 14 |
| 9 | 4 uur | MA-kruising (snel 40, traag 100, rsi_max 70, SL 10%) | 6/8 | +8.5% | +19.8% | -39.3% | 14 |
| 10 | 4 uur | MA-kruising (snel 40, traag 100, rsi_max 70, SL 5%) | 6/8 | +8.3% | +19.8% | -39.3% | 14 |
| 11 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 0%) | 6/8 | +8.2% | -31.7% | -39.3% | 44 |
| 12 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 10%) | 6/8 | +8.2% | -31.7% | -39.3% | 44 |
| 13 | 4 uur | Bollinger terugkeer (periode 30, k 3, SL 5%) | 6/8 | +8.1% | -1.8% | -39.3% | 25 |
| 14 | 4 uur | MA-kruising (snel 50, traag 75, rsi_max 70, SL 3%) | 6/8 | +7.9% | -8.0% | -39.3% | 24 |
| 15 | 4 uur | RSI terugkeer (periode 21, laag 35, hoog 60, SL 5%) | 6/8 | +7.9% | -11.3% | -39.3% | 36 |
