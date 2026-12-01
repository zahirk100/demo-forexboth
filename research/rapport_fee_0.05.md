# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.05% per order · richting: alleen kopen · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -34.9% | -38.8% | 5/8 | −40.3% | 126 |
| RSI terugkeer | -14.3% | -38.8% | 5/8 | −33.2% | 40 |
| Bollinger terugkeer | +1.9% | -38.8% | 5/8 | −41.8% | 153 |
| Breakout (Donchian) | -20.9% | -38.8% | 6/8 | −34.3% | 83 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -18.9% | -39.3% | 4/8 | −26.5% | 38 |
| RSI terugkeer | -14.4% | -39.3% | 5/8 | −29.7% | 19 |
| Bollinger terugkeer | -18.5% | -39.3% | 4/8 | −41.5% | 20 |
| Breakout (Donchian) | -33.7% | -39.3% | 3/8 | −37.3% | 39 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +102.7% | +256.0% | 9/18 | −64.6% | 42 |
| RSI terugkeer | -37.1% | +256.0% | 8/18 | −73.9% | 49 |
| Bollinger terugkeer | -57.0% | +256.0% | 7/18 | −80.3% | 41 |
| Breakout (Donchian) | +368.1% | +256.0% | 8/18 | −55.4% | 52 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 0, SL 3%) | 7/8 | +9.9% | +4.3% | -39.3% | 51 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +9.0% | -3.6% | -38.8% | 16 |
| 3 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +6.4% | +10.3% | -38.8% | 23 |
| 4 | 4 uur | MA-kruising (snel 20, traag 75, rsi_max 0, SL 0%) | 7/8 | +6.1% | -2.1% | -39.3% | 38 |
| 5 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 0%) | 7/8 | +5.8% | +0.0% | -38.8% | 52 |
| 6 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 5%) | 7/8 | +5.8% | -0.5% | -38.8% | 52 |
| 7 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 10%) | 7/8 | +5.8% | -5.4% | -38.8% | 52 |
| 8 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 0%) | 7/8 | +5.4% | -3.9% | -39.3% | 49 |
| 9 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 5%) | 7/8 | +5.4% | -4.6% | -39.3% | 49 |
| 10 | 4 uur | MA-kruising (snel 20, traag 50, rsi_max 0, SL 10%) | 7/8 | +5.4% | -3.9% | -39.3% | 49 |
| 11 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 3%) | 7/8 | +5.0% | -5.9% | -38.8% | 52 |
| 12 | 4 uur | MA-kruising (snel 20, traag 75, rsi_max 0, SL 3%) | 7/8 | +4.6% | +0.1% | -39.3% | 39 |
| 13 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 0%) | 7/8 | +4.0% | +25.2% | -39.3% | 23 |
| 14 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 5%) | 7/8 | +4.0% | +25.2% | -39.3% | 23 |
| 15 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 10%) | 7/8 | +4.0% | +25.2% | -39.3% | 23 |
