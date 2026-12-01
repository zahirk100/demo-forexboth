# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:45 UTC · fee 0.1% per order · richting: alleen kopen · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -38.9% | -38.8% | 5/8 | −45.5% | 106 |
| RSI terugkeer | -31.9% | -38.8% | 5/8 | −43.5% | 20 |
| Bollinger terugkeer | -15.9% | -38.8% | 4/8 | −43.3% | 80 |
| Breakout (Donchian) | -26.2% | -38.8% | 5/8 | −36.1% | 71 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -22.0% | -39.3% | 4/8 | −27.6% | 38 |
| RSI terugkeer | -14.5% | -39.3% | 5/8 | −29.6% | 18 |
| Bollinger terugkeer | -22.4% | -39.3% | 4/8 | −41.9% | 21 |
| Breakout (Donchian) | -36.3% | -39.3% | 3/8 | −39.7% | 39 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +93.8% | +256.0% | 9/18 | −65.0% | 42 |
| RSI terugkeer | -52.7% | +256.0% | 8/18 | −74.6% | 44 |
| Bollinger terugkeer | -55.7% | +256.0% | 7/18 | −79.8% | 40 |
| Breakout (Donchian) | +343.2% | +256.0% | 8/18 | −56.0% | 52 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +8.7% | -5.4% | -38.8% | 16 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +6.0% | +7.5% | -38.8% | 23 |
| 3 | 4 uur | MA-kruising (snel 20, traag 75, rsi_max 0, SL 0%) | 7/8 | +5.6% | -5.9% | -39.3% | 38 |
| 4 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 0%) | 7/8 | +5.0% | -5.1% | -38.8% | 52 |
| 5 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 5%) | 7/8 | +5.0% | -5.6% | -38.8% | 52 |
| 6 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 10%) | 7/8 | +5.0% | -10.3% | -38.8% | 52 |
| 7 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 3%) | 7/8 | +4.4% | -10.7% | -38.8% | 52 |
| 8 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 0%) | 7/8 | +3.6% | +22.3% | -39.3% | 23 |
| 9 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 5%) | 7/8 | +3.6% | +22.3% | -39.3% | 23 |
| 10 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 10%) | 7/8 | +3.6% | +22.3% | -39.3% | 23 |
| 11 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 0%) | 7/8 | +3.1% | -16.3% | -38.8% | 61 |
| 12 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 5%) | 7/8 | +3.1% | -16.3% | -38.8% | 62 |
| 13 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 10%) | 7/8 | +3.1% | -20.8% | -38.8% | 61 |
| 14 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 3%) | 7/8 | +2.1% | -19.8% | -38.8% | 62 |
| 15 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 3%) | 6/8 | +10.8% | -12.7% | -39.3% | 45 |
