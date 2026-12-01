# PaperBot — paper-trading bot voor BTC/USD

Een tradingbot die met **nepgeld** traded op **echte BTC/USD-koersen** (Kraken, met Coinbase als reserve).
Hij draait elk uur gratis op GitHub Actions, dus je laptop hoeft niet aan te staan. Het dashboard staat op GitHub Pages en installeer je als app op je telefoon.

Er worden **nooit echte orders** geplaatst. Er zijn geen API-sleutels of accounts nodig.

## Hoe het werkt
1. GitHub Actions start elk uur `bot/bot.py step`.
2. De bot haalt de koersen op en kijkt naar de laatst **afgesloten** candle(s). Gemiste uren haalt hij in.
3. Hij beslist (kopen, verkopen of wachten), boekt dat in zijn demo-portemonnee en slaat alles op in `docs/data/`.
4. Het dashboard (`docs/index.html`) leest die data en wordt opnieuw gepubliceerd.

## Eenmalig instellen
1. **Settings → Pages → Build and deployment → Source: "GitHub Actions"**.
2. **Actions-tab →** schakel workflows in als GitHub daarom vraagt → kies "Paper-trading bot" → **Run workflow**.
3. Na 1–2 minuten staat je dashboard op `https://<gebruikersnaam>.github.io/<repo-naam>/`.
4. Op je telefoon zet je die pagina op je beginscherm. iPhone: Safari → Deel → "Zet op beginscherm". Android: Chrome → ⋮ → "App installeren".

## Strategie-lab
In de app staat onder **Strategie-lab** een tester die met ongeveer 3 jaar uurcandles en dagcandles sinds 2016 werkt. De workflow haalt die data zelf op.
- **Backtest:** test één set instellingen.
- **Zoek beste instellingen:** probeert honderden combinaties, maar **alleen op het trainingsdeel**. Daarna zie je hoe elke combinatie het deed op het **testdeel**, de periode die de optimalisatie nooit gezien heeft.
- Werkt iets alleen op de training en niet op de test, dan is het overfit: de bot heeft het verleden uit zijn hoofd geleerd.
- Ben je tevreden, kopieer dan de config onderaan en plak die in `config.json`. De bot start dan een nieuwe demo met precies die strategie. Het lab en de bot gebruiken identieke rekenregels.

## Strategieën
| `strategie` | Idee | `params` |
|---|---|---|
| `ma_cross` | Koop als het snelle gemiddelde omhoog kruist, verkoop bij de kruising omlaag | `snel`, `traag`, `rsi_max` (0 = uit) |
| `rsi` | Koop als de RSI onder `laag` komt, verkoop boven `hoog` | `periode`, `laag`, `hoog` |
| `bollinger` | Koop onder de onderste band, verkoop boven het midden | `periode`, `k` |
| `breakout` | Koop boven de hoogste koers van `in` candles, verkoop onder de laagste van `uit` | `in`, `uit` |

Daarbovenop gelden altijd `stop_loss_procent` en `take_profit_procent` (`0` = uit).

## Overige instellingen (config.json)
| Instelling | Betekenis |
|---|---|
| `bron` | `kraken` (standaard), `coinbase`, `bitvavo` (alleen EUR) of `simulatie` |
| `markt` | bv. `BTC-USD` |
| `interval` | `1h`, `4h` of `1d` (de bot checkt elk uur) |
| `start_kapitaal`, `fee_procent`, `inzet_procent` | nepgeld, kosten per order, deel van je cash per koop |

Wijzig je de strategie, markt, interval of bron, dan begint de demo-portemonnee opnieuw. Zo meet je elke strategie zuiver.

## Lokaal draaien (optioneel)
```
python bot/history.py      # historische data voor het lab
python bot/bot.py step
cd docs && python -m http.server 8000   # open http://localhost:8000
```

## Eerlijke tips
- Vergelijk altijd met **"gewoon vasthouden"**. Verslaat de bot dat niet, dan voegt hij niets toe.
- Een mooie backtest is geen garantie. Laat de demo minstens een paar weken draaien.
- GitHub start geplande runs soms een paar minuten tot een half uur te laat. Bij `1h`-candles maakt dat weinig uit.
