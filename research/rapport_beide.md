# Onderzoek: welke strategie werkt op BTC/USD?

Gemaakt: 2026-12-01 00:46 UTC · fee 0.25% per order · richting: kopen én short · startkapitaal $1000 · alles nepgeld.

**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.

## 1 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -63.1% | -38.8% | 2/8 | −71.5% | 146 |
| RSI terugkeer | -65.5% | -38.8% | 4/8 | −77.1% | 27 |
| Bollinger terugkeer | -18.2% | -38.8% | 4/8 | −46.6% | 96 |
| Breakout (Donchian) | -81.2% | -38.8% | 2/8 | −81.4% | 200 |

## 4 uur (2023-12-01 t/m 2026-11-30, 8 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | -16.4% | -39.3% | 3/8 | −37.2% | 59 |
| RSI terugkeer | -27.4% | -39.3% | 5/8 | −49.2% | 19 |
| Bollinger terugkeer | -20.0% | -39.3% | 6/8 | −37.5% | 41 |
| Breakout (Donchian) | -55.9% | -39.3% | 3/8 | −65.9% | 50 |

## 1 dag (2016-01-01 t/m 2026-11-30, 18 testperiodes)

| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |
|---|---:|---:|---:|---:|---:|
| MA-kruising | +323.0% | +256.0% | 8/18 | −61.7% | 43 |
| RSI terugkeer | -93.2% | +256.0% | 7/18 | −95.1% | 91 |
| Bollinger terugkeer | -99.7% | +256.0% | 7/18 | −100.0% | 80 |
| Breakout (Donchian) | +16.6% | +256.0% | 8/18 | −75.0% | 51 |

## Meest robuuste vaste instellingen
Zonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?

| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 3%) | 7/8 | +5.9% | +3.0% | -38.8% | 32 |
| 2 | 1 uur | RSI terugkeer (periode 21, laag 25, hoog 80, SL 5%) | 7/8 | +5.7% | -24.9% | -38.8% | 25 |
| 3 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 75, SL 5%) | 7/8 | +5.1% | -10.6% | -39.3% | 53 |
| 4 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 0, SL 3%) | 6/8 | +13.6% | -11.8% | -39.3% | 92 |
| 5 | 4 uur | RSI terugkeer (periode 21, laag 35, hoog 60, SL 10%) | 6/8 | +13.3% | +24.5% | -39.3% | 55 |
| 6 | 4 uur | Bollinger terugkeer (periode 50, k 3, SL 5%) | 6/8 | +13.3% | -7.1% | -39.3% | 41 |
| 7 | 4 uur | RSI terugkeer (periode 21, laag 35, hoog 60, SL 5%) | 6/8 | +13.2% | +28.7% | -39.3% | 74 |
| 8 | 4 uur | Bollinger terugkeer (periode 50, k 3, SL 10%) | 6/8 | +12.6% | -1.7% | -39.3% | 38 |
| 9 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 5%) | 6/8 | +12.2% | -33.8% | -39.3% | 84 |
| 10 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 65, SL 5%) | 6/8 | +11.8% | -9.9% | -39.3% | 80 |
| 11 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 3%) | 6/8 | +11.7% | -31.5% | -39.3% | 83 |
| 12 | 4 uur | RSI terugkeer (periode 14, laag 30, hoog 65, SL 10%) | 6/8 | +11.7% | -0.0% | -39.3% | 60 |
| 13 | 4 uur | Bollinger terugkeer (periode 30, k 3, SL 5%) | 6/8 | +11.5% | -6.0% | -39.3% | 43 |
| 14 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 0%) | 6/8 | +11.0% | -31.8% | -39.3% | 83 |
| 15 | 4 uur | MA-kruising (snel 30, traag 50, rsi_max 70, SL 10%) | 6/8 | +11.0% | -31.8% | -39.3% | 83 |
