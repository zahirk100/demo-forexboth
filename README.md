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

## De strategie
- **Kopen:** MA 20 kruist omhoog door MA 50, en de RSI staat onder 70.
- **Verkopen:** MA 20 kruist omlaag, of de stop-loss (5% onder je instapprijs) wordt geraakt.
- Elke order kost 0,25% fee.

## Instellingen aanpassen
Bewerk `config.json` op GitHub (potloodje → Commit). De bot draait dan meteen opnieuw.

| Instelling | Betekenis |
|---|---|
| `bron` | `kraken` (standaard), `coinbase`, `bitvavo` (alleen EUR-markten) of `simulatie` |
| `markt` | bv. `BTC-USD`, `ETH-USD`, `SOL-USD` (voor Bitvavo: `BTC-EUR`) |
| `valuta_symbool` | `$` of `€` |
| `interval` | `15m` `30m` `1h` `4h` `1d` (de bot checkt elk uur, dus `1h` of hoger werkt het best) |
| `start_kapitaal` | nepgeld waarmee je begint |
| `fee_procent` | kosten per order |
| `inzet_procent` | welk deel van je cash per koop wordt ingezet |
| `ma_snel` / `ma_traag` | lengtes van de gemiddelden |
| `rsi_max_bij_kopen` | niet kopen boven deze RSI |
| `stop_loss_procent` / `take_profit_procent` | `0` = uit |

Wijzig je `markt`, `interval` of `bron`, dan begint de demo-portemonnee opnieuw.
Opnieuw beginnen kan ook via **Actions → Paper-trading bot → Run workflow → "reset" aanvinken**.

## Lokaal draaien (optioneel)
```
python bot/bot.py backtest
python bot/bot.py step
cd docs && python -m http.server 8000   # open http://localhost:8000
```

## Eerlijke tips
- Vergelijk altijd met **"gewoon vasthouden"**. Verslaat de bot dat niet, dan voegt hij niets toe.
- Een mooie backtest is geen garantie. Laat de demo minstens een paar weken draaien.
- GitHub start geplande runs soms een paar minuten tot een half uur te laat. Bij `1h`-candles maakt dat weinig uit.
