"""
Paper-trading bot (nepgeld) die via GitHub Actions elk uur draait.

    python bot/bot.py step       -> verwerk nieuwe afgesloten candles (1x per run)
    python bot/bot.py backtest   -> test de strategie op de recente historie

Er worden GEEN echte orders geplaatst. Instellingen: config.json
Resultaten: docs/data/state.json en docs/data/backtest.json (gelezen door het dashboard).
"""
import json, os, sys, time, math, random
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "docs", "data")
STATE_FILE = os.path.join(DATA, "state.json")
BACKTEST_FILE = os.path.join(DATA, "backtest.json")
MIN = {"1m": 1, "5m": 5, "15m": 15, "30m": 30, "1h": 60, "4h": 240, "1d": 1440}


def load_cfg():
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    if cfg["interval"] not in MIN:
        sys.exit(f"Onbekend interval '{cfg['interval']}'. Kies uit: {', '.join(MIN)}")
    cfg.setdefault("valuta_symbool", "$")
    if "strategie" not in cfg:   # oude config (versie 2)
        cfg["strategie"] = "ma_cross"
        cfg["params"] = {"snel": cfg.get("ma_snel", 20), "traag": cfg.get("ma_traag", 50),
                         "rsi_max": cfg.get("rsi_max_bij_kopen", 70)}
    return cfg


# ---------------------------------------------------------------- koersdata
def http_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-bot/2.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def from_kraken(mkt, iv):
    base, quote = mkt.split("-")
    pair = ("XBT" if base == "BTC" else base) + quote
    d = http_json(f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval={MIN[iv]}")
    if d.get("error"):
        raise RuntimeError(f"Kraken: {d['error']}")
    rows = next(v for k, v in d["result"].items() if k != "last")
    return [{"t": int(r[0]) * 1000, "o": float(r[1]), "h": float(r[2]), "l": float(r[3]), "c": float(r[4])} for r in rows]


def from_coinbase(mkt, iv):
    gran = {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "1d": 86400}.get(iv)
    if not gran:
        raise RuntimeError(f"Coinbase ondersteunt interval {iv} niet")
    rows = http_json(f"https://api.exchange.coinbase.com/products/{mkt}/candles?granularity={gran}")
    return [{"t": int(r[0]) * 1000, "o": float(r[3]), "h": float(r[2]), "l": float(r[1]), "c": float(r[4])} for r in rows]


def from_bitvavo(mkt, iv):
    rows = http_json(f"https://api.bitvavo.com/v2/{mkt}/candles?interval={iv}&limit=1000")
    return [{"t": int(r[0]), "o": float(r[1]), "h": float(r[2]), "l": float(r[3]), "c": float(r[4])} for r in rows]


def simulated(iv, n=720):
    """Willekeurige nepkoers, alleen om te testen zonder internet."""
    step = MIN[iv] * 60_000
    end = int(time.time() * 1000) // step * step
    rnd = random.Random(1)
    p, out, drift = 60000.0, [], 0.0
    for i in range(n + 400):
        if i % 80 == 0:
            drift = rnd.uniform(-0.002, 0.002)
        o = p
        p = p * math.exp(drift + rnd.gauss(0, 0.008))
        out.append({"t": end - (n + 400 - 1 - i) * step, "o": o, "h": max(o, p), "l": min(o, p), "c": p})
    return out[-n:]


SOURCES = {"kraken": from_kraken, "coinbase": from_coinbase, "bitvavo": from_bitvavo}


def fetch_candles(cfg):
    """Alleen AFGESLOTEN candles, oudste eerst. Valt terug op een andere bron bij fouten."""
    src, mkt, iv = cfg["bron"], cfg["markt"], cfg["interval"]
    if src == "simulatie":
        c = simulated(iv)
    else:
        order = [src] + [s for s in ("kraken", "coinbase") if s != src and src != "bitvavo"]
        err = None
        for s in order:
            try:
                c = SOURCES[s](mkt, iv)
                if s != src:
                    print(f"Let op: {src} faalde, data van {s} gebruikt.")
                break
            except Exception as e:
                err = e
                print(f"Bron {s} faalde: {e}")
        else:
            raise RuntimeError(f"Geen koersdata: {err}")
    c.sort(key=lambda x: x["t"])
    now = time.time() * 1000
    return [x for x in c if x["t"] + MIN[iv] * 60_000 <= now]


# ---------------------------------------------------------------- indicatoren
def sma(vals, n):
    out, s = [None] * len(vals), 0.0
    for i, v in enumerate(vals):
        s += v
        if i >= n:
            s -= vals[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def rsi(vals, n=14):
    out = [None] * len(vals)
    if len(vals) <= n:
        return out
    g = l = 0.0
    for i in range(1, n + 1):
        d = vals[i] - vals[i - 1]
        g += max(d, 0); l += max(-d, 0)
    ag, al = g / n, l / n
    for i in range(n, len(vals)):
        if i > n:
            d = vals[i] - vals[i - 1]
            ag = (ag * (n - 1) + max(d, 0)) / n
            al = (al * (n - 1) + max(-d, 0)) / n
        out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def stdev(vals, n, means):
    out = [None] * len(vals)
    for i in range(n - 1, len(vals)):
        m = means[i]
        out[i] = math.sqrt(sum((v - m) ** 2 for v in vals[i - n + 1:i + 1]) / n)
    return out


STRATEGIES = {
    # naam: standaardparameters (zelfde als in docs/engine.js)
    "ma_cross": {"snel": 20, "traag": 50, "rsi_max": 70},
    "rsi": {"periode": 14, "laag": 30, "hoog": 70},
    "bollinger": {"periode": 20, "k": 2},
    "breakout": {"in": 20, "uit": 10},
}


def signals(candles, cfg):
    """Geeft per candle (koop, verkoop)-signalen van de gekozen strategie. Identiek aan engine.js."""
    name = cfg["strategie"]
    p = {**STRATEGIES[name], **cfg.get("params", {})}
    c = [x["c"] for x in candles]
    n = len(c)
    buy, sell = [False] * n, [False] * n
    if name == "ma_cross":
        f, s, r = sma(c, int(p["snel"])), sma(c, int(p["traag"])), rsi(c, 14)
        for i in range(1, n):
            if None in (f[i], s[i], f[i - 1], s[i - 1]):
                continue
            ok = not p["rsi_max"] or r[i] is None or r[i] <= p["rsi_max"]
            buy[i] = f[i - 1] <= s[i - 1] and f[i] > s[i] and ok
            sell[i] = f[i - 1] >= s[i - 1] and f[i] < s[i]
    elif name == "rsi":
        r = rsi(c, int(p["periode"]))
        for i in range(n):
            if r[i] is not None:
                buy[i], sell[i] = r[i] < p["laag"], r[i] > p["hoog"]
    elif name == "bollinger":
        per = int(p["periode"])
        m = sma(c, per)
        sd = stdev(c, per, m)
        for i in range(n):
            if m[i] is not None:
                buy[i], sell[i] = c[i] < m[i] - p["k"] * sd[i], c[i] > m[i]
    elif name == "breakout":
        a, b = int(p["in"]), int(p["uit"])
        for i in range(max(a, b), n):
            buy[i] = c[i] > max(x["h"] for x in candles[i - a:i])
            sell[i] = c[i] < min(x["l"] for x in candles[i - b:i])
    else:
        sys.exit(f"Onbekende strategie '{name}'. Kies uit: {', '.join(STRATEGIES)}")
    return buy, sell


def overlay(candles, cfg):
    """Lijnen voor in de prijsgrafiek (twee gemiddelden / banden), passend bij de strategie."""
    name, c = cfg["strategie"], [x["c"] for x in candles]
    p = {**STRATEGIES[name], **cfg.get("params", {})}
    if name == "ma_cross":
        return sma(c, int(p["snel"])), sma(c, int(p["traag"])), f"MA {int(p['snel'])}", f"MA {int(p['traag'])}"
    if name == "bollinger":
        m = sma(c, int(p["periode"]))
        sd = stdev(c, int(p["periode"]), m)
        return m, [None if v is None else v - p["k"] * d for v, d in zip(m, sd)], "Midden", "Onderband"
    if name == "breakout":
        a, b = int(p["in"]), int(p["uit"])
        hi = [None] * len(c); lo = [None] * len(c)
        for i in range(max(a, b), len(c)):
            hi[i] = max(x["h"] for x in candles[i - a:i]); lo[i] = min(x["l"] for x in candles[i - b:i])
        return hi, lo, f"Hoogste {a}", f"Laagste {b}"
    return [None] * len(c), [None] * len(c), "", ""


def strategy_label(cfg):
    p = {**STRATEGIES[cfg["strategie"]], **cfg.get("params", {})}
    names = {"ma_cross": "MA-kruising", "rsi": "RSI", "bollinger": "Bollinger", "breakout": "Breakout"}
    return names[cfg["strategie"]] + " (" + ", ".join(f"{k} {v}" for k, v in p.items()) + ")"


# ---------------------------------------------------------------- portemonnee met nepgeld
class Paper:
    FIELDS = ("cash", "coin", "cost", "entry", "fees", "trades", "equity", "log", "p0", "gestart", "last_t")

    def __init__(self, cfg, saved=None):
        self.cfg = cfg
        s = saved or {}
        self.cash = s.get("cash", float(cfg["start_kapitaal"]))
        self.coin = s.get("coin", 0.0)
        self.cost = s.get("cost", 0.0)
        self.entry = s.get("entry")
        self.fees = s.get("fees", 0.0)
        self.trades = s.get("trades", [])
        self.equity = s.get("equity", [])
        self.log = s.get("log", [])
        self.p0 = s.get("p0")              # prijs bij start (voor 'gewoon vasthouden')
        self.gestart = s.get("gestart")
        self.last_t = s.get("last_t", 0)

    def value(self, price):
        return self.cash + self.coin * price

    def buy(self, price, t, reason):
        spend = self.cash * self.cfg["inzet_procent"] / 100
        if spend < 1:
            return
        fee = spend * self.cfg["fee_procent"] / 100
        self.coin += (spend - fee) / price
        self.cash -= spend
        self.cost += spend
        self.fees += fee
        self.entry = price
        self.trades.append({"t": t, "type": "koop", "prijs": round(price, 2), "bedrag": round(spend, 2),
                            "fee": round(fee, 2), "reden": reason})

    def sell(self, price, t, reason):
        if self.coin <= 0:
            return
        gross = self.coin * price
        fee = gross * self.cfg["fee_procent"] / 100
        net = gross - fee
        pnl = net - self.cost
        self.cash += net
        self.fees += fee
        self.trades.append({"t": t, "type": "verkoop", "prijs": round(price, 2), "bedrag": round(net, 2),
                            "fee": round(fee, 2), "winst": round(pnl, 2),
                            "winst_pct": round(pnl / self.cost * 100, 2) if self.cost else 0, "reden": reason})
        self.coin = self.cost = 0.0
        self.entry = None

    def process(self, i, candles, sig):
        """Neem een beslissing op afgesloten candle i en boek die."""
        price, t = candles[i]["c"], candles[i]["t"]
        act, reason = decide(i, price, sig, self.cfg, self.entry)
        if self.p0 is None:
            self.p0, self.gestart = price, t
        if act == "koop":
            self.buy(price, t, reason)
        elif act == "verkoop":
            self.sell(price, t, reason)
        self.equity.append({"t": t, "v": round(self.value(price), 2), "p": round(price, 2)})
        self.equity = self.equity[-5000:]
        self.log.append({"t": t, "prijs": round(price, 2), "actie": act or "-", "reden": reason})
        self.log = self.log[-100:]
        self.last_t = t
        return act, reason

    def dump(self):
        return {k: getattr(self, k) for k in self.FIELDS}


# ---------------------------------------------------------------- strategie
def decide(i, price, sig, cfg, entry):
    """Stop-loss / take-profit eerst, dan het signaal van de strategie. Identiek aan engine.js."""
    buy, sell = sig
    if entry is not None:
        sl, tp = cfg["stop_loss_procent"], cfg["take_profit_procent"]
        if sl and price <= entry * (1 - sl / 100):
            return "verkoop", f"stop-loss ({sl}%)"
        if tp and price >= entry * (1 + tp / 100):
            return "verkoop", f"take-profit ({tp}%)"
        if sell[i]:
            return "verkoop", "verkoopsignaal strategie"
        return None, "positie aanhouden"
    if buy[i]:
        return "koop", "koopsignaal strategie"
    return None, "wachten op signaal"


# ---------------------------------------------------------------- uitvoer voor dashboard
def stats(paper, candles, cfg):
    start = float(cfg["start_kapitaal"])
    last = candles[-1]["c"]
    p0 = paper.p0 or candles[0]["c"]
    sells = [t for t in paper.trades if t["type"] == "verkoop"]
    peak, mdd = -1, 0.0
    for e in paper.equity:
        peak = max(peak, e["v"])
        mdd = max(mdd, (peak - e["v"]) / peak * 100 if peak > 0 else 0)
    val = paper.value(last)
    return {
        "waarde": round(val, 2),
        "rendement_pct": round((val / start - 1) * 100, 2),
        "buyhold_pct": round((last / p0 - 1) * 100, 2),
        "aantal_trades": len(sells),
        "winrate_pct": round(sum(1 for t in sells if t["winst"] > 0) / len(sells) * 100, 1) if sells else None,
        "max_drawdown_pct": round(mdd, 2),
        "fees": round(paper.fees, 2),
        "laatste_prijs": round(last, 2),
    }


def snapshot(paper, candles, cfg, mode):
    fast, slow, la, lb = overlay(candles, cfg)
    rs = rsi([c["c"] for c in candles], 14)
    view = [{"t": c["t"], "c": round(c["c"], 2), "f": fast[i] and round(fast[i], 2), "s": slow[i] and round(slow[i], 2)}
            for i, c in enumerate(candles)][-300:]
    p0 = paper.p0 or candles[0]["c"]
    eq = [{"t": e["t"], "v": e["v"], "bh": round(cfg["start_kapitaal"] * e["p"] / p0, 2)} for e in paper.equity]
    return {
        "modus": mode, "bron": cfg["bron"], "markt": cfg["markt"], "interval": cfg["interval"],
        "valuta": cfg["valuta_symbool"], "bijgewerkt": int(time.time() * 1000), "gestart": paper.gestart,
        "strategie": cfg["strategie"], "params": {**STRATEGIES[cfg["strategie"]], **cfg.get("params", {})},
        "strategie_label": strategy_label(cfg), "lijnen": [la, lb],
        "instellingen": {k: cfg[k] for k in ("start_kapitaal", "fee_procent", "inzet_procent",
                                             "stop_loss_procent", "take_profit_procent")},
        "stats": stats(paper, candles, cfg),
        "positie": {"open": paper.coin > 0, "coin": paper.coin, "instap": paper.entry,
                    "cash": round(paper.cash, 2), "rsi": rs[-1] and round(rs[-1], 1)},
        "laatste_beslissing": paper.log[-1]["reden"] if paper.log else "",
        "candles": view, "equity": eq[-2000:], "trades": paper.trades[-200:], "log": paper.log[-50:],
    }


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"))
    os.replace(tmp, path)


# ---------------------------------------------------------------- commando's
def step(cfg):
    saved = None
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, encoding="utf-8") as f:
            old = json.load(f)
        if old.get("_sleutel") == wallet_key(cfg):
            saved = old.get("_wallet")
        else:
            print("Markt, interval, bron of strategie gewijzigd: nieuwe demo-portemonnee gestart.")
    paper = Paper(cfg, saved)
    candles = fetch_candles(cfg)
    if len(candles) < 60:
        sys.exit("Te weinig candles ontvangen.")
    sig = signals(candles, cfg)
    closes = [c["c"] for c in candles]
    new = [i for i, c in enumerate(candles) if c["t"] > paper.last_t]
    if not paper.last_t:
        new = new[-1:]          # eerste run: begin nu, niet in het verleden
    new = new[-72:]             # gemiste runs inhalen (max 72 candles)
    for i in new:
        act, reason = paper.process(i, candles, sig)
        stamp = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(candles[i]["t"] / 1000))
        print(f"[{stamp}] {cfg['valuta_symbool']}{closes[i]:,.2f}  {(act or '-').upper():8} {reason}"
              f"  waarde {cfg['valuta_symbool']}{paper.value(closes[i]):,.2f}")
    if not new:
        print("Geen nieuwe afgesloten candle; alleen status bijgewerkt.")
    snap = snapshot(paper, candles, cfg, "demo")
    snap["_wallet"] = paper.dump()
    snap["_sleutel"] = wallet_key(cfg)
    write_json(STATE_FILE, snap)


def wallet_key(cfg):
    return json.dumps([cfg["bron"], cfg["markt"], cfg["interval"], cfg["strategie"],
                       {**STRATEGIES[cfg["strategie"]], **cfg.get("params", {})},
                       cfg["stop_loss_procent"], cfg["take_profit_procent"], cfg["start_kapitaal"]], sort_keys=True)


def backtest(cfg, candles=None, start=1):
    candles = candles or fetch_candles(cfg)
    sig = signals(candles, cfg)
    paper = Paper(cfg)
    for i in range(start, len(candles)):
        paper.process(i, candles, sig)
    snap = snapshot(paper, candles, cfg, "backtest")
    snap["log"] = []
    write_json(BACKTEST_FILE, snap)
    s = snap["stats"]
    days = (candles[-1]["t"] - candles[0]["t"]) / 86_400_000
    print(f"Backtest {cfg['markt']} {cfg['interval']} over {len(candles)} candles (~{days:.0f} dagen): "
          f"bot {s['rendement_pct']:+.2f}% | vasthouden {s['buyhold_pct']:+.2f}% | "
          f"{s['aantal_trades']} trades | winrate {s['winrate_pct']}% | max daling -{s['max_drawdown_pct']}%")
    return paper


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    cfg = load_cfg()
    if cmd == "step":
        step(cfg)
    elif cmd == "backtest":
        backtest(cfg)
    else:
        print(__doc__)
