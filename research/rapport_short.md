# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.25% per order · richting: alleen short · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -9.3% | -38.8% | 4/8 | −31.3% | 55 |
| RSI terugkeer | -16.5% | -38.8% | 4/8 | −38.5% | 19 |
| Bollinger terugkeer | -27.0% | -38.8% | 4/8 | −42.4% | 73 |
| Breakout (Donchian) | -48.4% | -38.8% | 4/8 | −53.0% | 98 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +1.9% | -39.3% | 3/8 | −32.9% | 41 |
| RSI terugkeer | +20.2% | -39.3% | 6/8 | −23.4% | 17 |
| Bollinger terugkeer | -0.8% | -39.3% | 5/8 | −23.8% | 27 |
| Breakout (Donchian) | -5.5% | -39.3% | 4/8 | −38.1% | 30 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -38.9% | +256.0% | 8/18 | −68.9% | 24 |
| RSI terugkeer | -100.0% | +256.0% | 7/18 | −100.0% | 52 |
| Bollinger terugkeer | -49.3% | +256.0% | 8/18 | −61.0% | 82 |
| Breakout (Donchian) | -76.0% | +256.0% | 9/18 | −82.1% | 40 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 5%) | 6/8 | +16.6% | +39.1% | -39.3% | 20 |
| 2 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 0%) | 6/8 | +16.5% | +25.3% | -39.3% | 13 |
| 3 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 10%) | 6/8 | +16.5% | +18.5% | -39.3% | 16 |
| 4 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 80, SL 3%) | 6/8 | +13.9% | +41.2% | -39.3% | 44 |
| 5 | 4 uur | RSI terugkeer (periode 14, laag 40, hoog 75, SL 0%) | 6/8 | +12.5% | +0.8% | -39.3% | 16 |
| 6 | 4 uur | RSI terugkeer (periode 14, laag 40, hoog 75, SL 10%) | 6/8 | +12.5% | -3.6% | -39.3% | 17 |
| 7 | 1 uur | RSI terugkeer (periode 14, laag 20, hoog 80, SL 10%) | 6/8 | +12.3% | -2.3% | -38.8% | 14 |
| 8 | 4 uur | RSI terugkeer (periode 14, laag 40, hoog 75, SL 5%) | 6/8 | +12.2% | +3.8% | -39.3% | 22 |
| 9 | 4 uur | RSI terugkeer (periode 14, laag 35, hoog 75, SL 5%) | 6/8 | +12.1% | +9.1% | -39.3% | 21 |
| 10 | 1 uur | RSI terugkeer (periode 14, laag 20, hoog 80, SL 5%) | 6/8 | +11.9% | +11.3% | -38.8% | 18 |
| 11 | 4 uur | RSI terugkeer (periode 14, laag 35, hoog 75, SL 0%) | 6/8 | +11.8% | -2.3% | -39.3% | 14 |
| 12 | 4 uur | RSI terugkeer (periode 14, laag 35, hoog 75, SL 10%) | 6/8 | +11.8% | -6.8% | -39.3% | 16 |
| 13 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 3%) | 6/8 | +11.5% | -6.4% | -38.8% | 96 |
| 14 | 1 uur | RSI terugkeer (periode 21, laag 35, hoog 70, SL 0%) | 6/8 | +10.8% | +39.3% | -38.8% | 44 |
| 15 | 1 uur | RSI terugkeer (periode 21, laag 35, hoog 70, SL 10%) | 6/8 | +10.8% | +30.8% | -38.8% | 48 |
