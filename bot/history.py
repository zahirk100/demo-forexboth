"""
Haalt jaren aan historische koersdata op voor het strategie-lab.

    python bot/history.py

Schrijft docs/data/history_1h.json (~3 jaar uurcandles) en docs/data/history_1d.json (dagcandles sinds 2016).
Bestaande bestanden worden aangevuld (alleen nieuwe candles ophalen).
Bronnen: Coinbase, met Bitstamp als reserve.
"""
import json, os, sys, time, datetime
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "docs", "data")
SETS = {"1h": (3600, 3 * 365), "1d": (86400, None)}   # stapgrootte (s), aantal dagen terug (None = vanaf 2016)
START_1D = int(datetime.datetime(2016, 1, 1, tzinfo=datetime.timezone.utc).timestamp())


def http_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-bot/3.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def coinbase_chunk(mkt, step, start, end):
    rows = http_json(f"https://api.exchange.coinbase.com/products/{mkt}/candles"
                     f"?granularity={step}&start={iso(start)}&end={iso(end)}")
    if isinstance(rows, dict):
        raise RuntimeError(rows.get("message", rows))
    return [[int(r[0]), float(r[3]), float(r[2]), float(r[1]), float(r[4])] for r in rows]


def bitstamp_chunk(mkt, step, start, end):
    pair = mkt.replace("-", "").lower()
    d = http_json(f"https://www.bitstamp.net/api/v2/ohlc/{pair}/?step={step}&limit=1000&start={start}&end={end}")
    return [[int(r["timestamp"]), float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"])]
            for r in d["data"]["ohlc"]]


def fetch_range(mkt, step, start, end):
    out, t = {}, start
    per = 300
    while t < end:
        stop = min(t + step * (per - 1), end)
        rows = None
        for fn in (coinbase_chunk, bitstamp_chunk):
            for attempt in range(3):
                try:
                    rows = fn(mkt, step, t, stop)
                    break
                except Exception as e:
                    print(f"  {fn.__name__} {iso(t)}: {e}")
                    time.sleep(1.5 * (attempt + 1))
            if rows is not None:
                break
        if rows is None:
            raise RuntimeError("Geen bron beschikbaar voor historische data")
        for r in rows:
            if start <= r[0] <= end:
                out[r[0]] = r
        t = stop + step
        time.sleep(0.25)
    return out


def update(mkt, iv):
    step, days = SETS[iv]
    path = os.path.join(DATA, f"history_{iv}.json")
    now = int(time.time())
    last_closed = now // step * step - step           # begintijd van de laatst afgesloten candle
    first = START_1D if days is None else last_closed - days * 86400
    rows = {}
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
            if d.get("markt") == mkt:
                rows = {r[0]: r for r in d["c"] if r[0] >= first}
        except Exception as e:
            print(f"Bestaand bestand onleesbaar ({e}), opnieuw ophalen.")
    begin = (max(rows) + step) if rows else first
    if begin <= last_closed:
        print(f"{mkt} {iv}: ophalen vanaf {iso(begin)} ...")
        rows.update(fetch_range(mkt, step, begin, last_closed))
    else:
        print(f"{mkt} {iv}: al actueel.")
    data = sorted((r for r in rows.values() if r[0] <= last_closed), key=lambda r: r[0])
    data = [[r[0]] + [round(x, 2) for x in r[1:]] for r in data]
    os.makedirs(DATA, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"markt": mkt, "interval": iv, "step": step, "bijgewerkt": now, "c": data}, f, separators=(",", ":"))
    print(f"{mkt} {iv}: {len(data)} candles, {iso(data[0][0])} t/m {iso(data[-1][0])}")


if __name__ == "__main__":
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        mkt = json.load(f).get("lab_markt") or "BTC-USD"
    ok = True
    for iv in SETS:
        try:
            update(mkt, iv)
        except Exception as e:
            ok = False
            print(f"FOUT bij {iv}: {e}")
    sys.exit(0 if ok else 1)
