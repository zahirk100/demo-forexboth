# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.05% per order · richting: kopen én short · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -62.9% | -38.8% | 3/8 | −66.7% | 325 |
| RSI terugkeer | -58.9% | -38.8% | 4/8 | −72.1% | 41 |
| Bollinger terugkeer | -11.7% | -38.8% | 4/8 | −44.9% | 180 |
| Breakout (Donchian) | -55.7% | -38.8% | 4/8 | −58.4% | 203 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -33.6% | -39.3% | 4/8 | −45.9% | 91 |
| RSI terugkeer | -15.3% | -39.3% | 5/8 | −51.1% | 87 |
| Bollinger terugkeer | +10.3% | -39.3% | 6/8 | −26.0% | 51 |
| Breakout (Donchian) | -35.8% | -39.3% | 3/8 | −51.3% | 62 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +362.5% | +256.0% | 7/18 | −60.4% | 53 |
| RSI terugkeer | -84.4% | +256.0% | 8/18 | −93.1% | 102 |
| Bollinger terugkeer | -99.5% | +256.0% | 7/18 | −100.0% | 98 |
| Breakout (Donchian) | +188.0% | +256.0% | 8/18 | −72.3% | 57 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 5%) | 7/8 | +7.6% | +11.9% | -39.3% | 53 |
| 2 | 4 uur | MA-kruising (snel 5, traag 200, rsi_max 70, SL 3%) | 7/8 | +7.1% | +47.1% | -39.3% | 41 |
| 3 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +7.0% | +18.7% | -38.8% | 32 |
| 4 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +6.7% | -15.9% | -38.8% | 25 |
| 5 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 0%) | 7/8 | +3.5% | +25.7% | -38.8% | 105 |
| 6 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 5%) | 7/8 | +3.5% | +25.5% | -38.8% | 105 |
| 7 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 70, SL 10%) | 7/8 | +3.5% | +18.8% | -38.8% | 105 |
| 8 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 0%) | 7/8 | +2.1% | +10.8% | -38.8% | 119 |
| 9 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 5%) | 7/8 | +2.1% | +16.7% | -38.8% | 120 |
| 10 | 1 uur | MA-kruising (snel 40, traag 200, rsi_max 0, SL 10%) | 7/8 | +2.1% | +4.3% | -38.8% | 119 |
| 11 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 70, SL 10%) | 6/8 | +24.5% | +70.5% | -39.3% | 82 |
| 12 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 70, SL 0%) | 6/8 | +22.1% | +55.0% | -39.3% | 68 |
| 13 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 0, SL 3%) | 6/8 | +17.5% | +29.3% | -39.3% | 92 |
| 14 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 10%) | 6/8 | +17.0% | +26.8% | -38.8% | 108 |
| 15 | 4 uur | RSI terugkeer (periode 21, laag 35, hoog 60, SL 5%) | 6/8 | +17.0% | +75.6% | -39.3% | 74 |
