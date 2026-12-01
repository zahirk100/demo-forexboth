# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.05% per order · richting: alleen short · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -18.3% | -38.8% | 3/8 | −45.5% | 135 |
| RSI terugkeer | -4.3% | -38.8% | 4/8 | −30.5% | 26 |
| Bollinger terugkeer | +7.2% | -38.8% | 4/8 | −18.4% | 109 |
| Breakout (Donchian) | +4.9% | -38.8% | 4/8 | −21.5% | 95 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -17.5% | -39.3% | 4/8 | −35.4% | 48 |
| RSI terugkeer | +59.5% | -39.3% | 6/8 | −25.5% | 28 |
| Bollinger terugkeer | -9.0% | -39.3% | 4/8 | −33.6% | 57 |
| Breakout (Donchian) | +11.6% | -39.3% | 4/8 | −33.7% | 30 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -36.4% | +256.0% | 8/18 | −67.0% | 25 |
| RSI terugkeer | -81.1% | +256.0% | 8/18 | −86.8% | 80 |
| Bollinger terugkeer | -35.9% | +256.0% | 8/18 | −53.5% | 88 |
| Breakout (Donchian) | -79.7% | +256.0% | 9/18 | −85.1% | 43 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 70, SL 3%) | 6/8 | +18.1% | +63.4% | -39.3% | 74 |
| 2 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 0%) | 6/8 | +18.1% | +31.8% | -38.8% | 48 |
| 3 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 5%) | 6/8 | +17.7% | +51.1% | -39.3% | 20 |
| 4 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 0%) | 6/8 | +17.3% | +32.3% | -39.3% | 13 |
| 5 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 10%) | 6/8 | +17.3% | +26.5% | -39.3% | 16 |
| 6 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 10%) | 6/8 | +17.3% | +30.2% | -38.8% | 56 |
| 7 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 3%) | 6/8 | +17.0% | +38.2% | -38.8% | 96 |
| 8 | 1 uur | RSI terugkeer (periode 14, laag 25, hoog 70, SL 5%) | 6/8 | +16.5% | +35.2% | -38.8% | 74 |
| 9 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 80, SL 3%) | 6/8 | +16.1% | +68.5% | -39.3% | 44 |
| 10 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 80, SL 0%) | 6/8 | +14.5% | +38.8% | -39.3% | 23 |
| 11 | 4 uur | RSI terugkeer (periode 7, laag 20, hoog 80, SL 5%) | 6/8 | +14.4% | +39.1% | -39.3% | 37 |
| 12 | 4 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 3%) | 6/8 | +14.2% | +60.4% | -39.3% | 88 |
| 13 | 4 uur | RSI terugkeer (periode 14, laag 40, hoog 75, SL 5%) | 6/8 | +13.7% | +13.5% | -39.3% | 22 |
| 14 | 1 uur | RSI terugkeer (periode 21, laag 35, hoog 70, SL 3%) | 6/8 | +13.6% | +60.4% | -38.8% | 65 |
| 15 | 4 uur | RSI terugkeer (periode 7, laag 25, hoog 70, SL 0%) | 6/8 | +13.5% | +40.6% | -39.3% | 49 |
