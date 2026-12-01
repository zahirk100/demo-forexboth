# GoudScalper (MT5 Expert Advisor)

Trendvolgende scalper voor XAUUSD. **Eerst testen in de Strategy Tester, daarna op een demo-account.**

## Installeren
1. MT5 → **Bestand → Open datamap** → `MQL5/Experts` → zet `GoudScalper.mq5` daarin.
2. Open hem in **MetaEditor** (F4) en druk op **Compileren** (F7). Onderaan moet "0 errors" staan.
3. Druk in MT5 op **Ctrl+R** voor de Strategy Tester.

## Backtesten (Strategy Tester)
- Expert: GoudScalper · Symbool: XAUUSD · Periode: M1
- Modellering: **"Elke tick gebaseerd op echte ticks"** (de meest realistische optie; dan rekent hij met de echte spread)
- Datum: minstens de laatste 6–12 maanden
- Storting: wat je echt zou inzetten (bv. 300 GBP)
- Druk op **Start**, en kijk daarna bij **Backtest** naar: nettowinst, max. drawdown, profit factor (>1,3 is redelijk) en het aantal trades.

## Optimaliseren zonder overfitting
- Zet in de tester **Optimalisatie** aan en kies bij **Forward** voor "1/3". MT5 optimaliseert dan op de eerste 2/3 en test de beste instellingen op de laatste 1/3, die hij niet gezien heeft. Dat is hetzelfde principe als in ons lab.
- Kijk vooral naar de **forward-resultaten**. Instellingen die alleen in de backtest goed zijn, zijn overfit.

## Belangrijkste instellingen
| Instelling | Standaard | Uitleg |
|---|---|---|
| Trend-timeframe / EMA's | M15, 20/50 | Alleen handelen mee met de trend |
| Instap-timeframe / EMA | M1, 20 | Instap na terugval naar de EMA |
| ATR-SL / ATR-TP | 1,5 / 2,0 | Stop en doel passen zich aan aan de beweeglijkheid |
| Vaste SL / TP | $6 / $9 | Gebruikt als "ATR gebruiken" uit staat |
| Lots / risico % | 0,01 / 0 | Bij risico % > 0 rekent de EA de lots uit op basis van je stop |
| Max. posities | 3 | Max. tegelijk open |
| Max. dagverlies | 3% | Daarna sluit alles en stopt de EA tot de volgende dag |
| Max. spread | 50 points | Niet handelen als de spread te breed is |
| Handelsuren | 8–20 (servertijd) | Rond de Londense en New Yorkse sessie |

## Laten draaien
MT5 moet daarvoor aan blijven staan. Gebruik dus je pc of een Windows-VPS. Sleep de EA op een XAUUSD M1-grafiek en zet **Algo Trading** aan.
