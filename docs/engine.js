/* Strategie-engine voor het lab. Logica is identiek aan bot/bot.py (signals, decide, Paper). */
(function (root) {
  const STRATEGIES = {
    ma_cross: {
      naam: 'MA-kruising', uitleg: 'Koop als het snelle gemiddelde omhoog door het trage kruist (en RSI niet te hoog is), verkoop bij de kruising omlaag.',
      params: { snel: 20, traag: 50, rsi_max: 70 },
      labels: { snel: 'MA snel', traag: 'MA traag', rsi_max: 'Max RSI bij kopen (0 = uit)' },
      grid: { snel: [5, 10, 15, 20, 30, 40, 50], traag: [30, 50, 75, 100, 150, 200], rsi_max: [0, 70] },
      valid: p => p.snel < p.traag,
    },
    rsi: {
      naam: 'RSI terugkeer', uitleg: 'Koop als de RSI onder "laag" zakt (oversold), verkoop als hij boven "hoog" komt.',
      params: { periode: 14, laag: 30, hoog: 70 },
      labels: { periode: 'RSI-periode', laag: 'Koop onder', hoog: 'Verkoop boven' },
      grid: { periode: [7, 14, 21], laag: [20, 25, 30, 35, 40], hoog: [55, 60, 65, 70, 75, 80] },
      valid: p => p.laag < p.hoog,
    },
    bollinger: {
      naam: 'Bollinger terugkeer', uitleg: 'Koop als de koers onder de onderste band duikt, verkoop zodra hij weer boven het midden komt.',
      params: { periode: 20, k: 2 },
      labels: { periode: 'Periode', k: 'Bandbreedte (std)' },
      grid: { periode: [10, 20, 30, 50, 100], k: [1, 1.5, 2, 2.5, 3] },
      valid: () => true,
    },
    breakout: {
      naam: 'Breakout (Donchian)', uitleg: 'Koop als de koers boven de hoogste prijs van de laatste N candles breekt, verkoop onder de laagste van de laatste M.',
      params: { in: 20, uit: 10 },
      labels: { in: 'Uitbraak boven hoogste van N', uit: 'Uitstap onder laagste van M' },
      grid: { in: [10, 20, 30, 50, 75, 100, 150], uit: [5, 10, 20, 30, 50] },
      valid: () => true,
    },
  };

  function sma(v, n) {
    const out = new Array(v.length).fill(null); let s = 0;
    for (let i = 0; i < v.length; i++) {
      s += v[i]; if (i >= n) s -= v[i - n];
      if (i >= n - 1) out[i] = s / n;
    }
    return out;
  }
  function stdev(v, n, m) {
    const out = new Array(v.length).fill(null);
    for (let i = n - 1; i < v.length; i++) {
      let q = 0; for (let j = i - n + 1; j <= i; j++) q += (v[j] - m[i]) ** 2;
      out[i] = Math.sqrt(q / n);
    }
    return out;
  }
  function rsi(v, n) {
    const out = new Array(v.length).fill(null);
    if (v.length <= n) return out;
    let g = 0, l = 0;
    for (let i = 1; i <= n; i++) { const d = v[i] - v[i - 1]; g += Math.max(d, 0); l += Math.max(-d, 0); }
    let ag = g / n, al = l / n;
    for (let i = n; i < v.length; i++) {
      if (i > n) { const d = v[i] - v[i - 1]; ag = (ag * (n - 1) + Math.max(d, 0)) / n; al = (al * (n - 1) + Math.max(-d, 0)) / n; }
      out[i] = al === 0 ? 100 : 100 - 100 / (1 + ag / al);
    }
    return out;
  }
  // rolling max/min van de N candles vóór i (deque, O(n))
  function prevExtreme(vals, n, isMax) {
    const out = new Array(vals.length).fill(null), dq = [];
    for (let i = 0; i < vals.length; i++) {
      while (dq.length && dq[0] < i - n) dq.shift();
      if (i >= n) out[i] = vals[dq[0]];
      while (dq.length && (isMax ? vals[dq[dq.length - 1]] <= vals[i] : vals[dq[dq.length - 1]] >= vals[i])) dq.pop();
      dq.push(i);
    }
    return out;
  }

  const cache = new Map();
  function memo(key, fn) { if (!cache.has(key)) cache.set(key, fn()); return cache.get(key); }
  function resetCache() { cache.clear(); }

  function signals(cd, name, p) {
    const c = cd.c, n = c.length, buy = new Uint8Array(n), sell = new Uint8Array(n), sIn = new Uint8Array(n), sOut = new Uint8Array(n);
    if (name === 'ma_cross') {
      const f = memo('sma' + p.snel, () => sma(c, p.snel)), s = memo('sma' + p.traag, () => sma(c, p.traag)), r = memo('rsi14', () => rsi(c, 14));
      for (let i = 1; i < n; i++) {
        if (f[i] == null || s[i] == null || f[i - 1] == null || s[i - 1] == null) continue;
        const ok = !p.rsi_max || r[i] == null || r[i] <= p.rsi_max;
        buy[i] = f[i - 1] <= s[i - 1] && f[i] > s[i] && ok;
        sell[i] = f[i - 1] >= s[i - 1] && f[i] < s[i];
        sIn[i] = sell[i] && (!p.rsi_max || r[i] == null || r[i] >= 100 - p.rsi_max);
        sOut[i] = f[i - 1] <= s[i - 1] && f[i] > s[i];
      }
    } else if (name === 'rsi') {
      const r = memo('rsi' + p.periode, () => rsi(c, p.periode));
      for (let i = 0; i < n; i++) if (r[i] != null) { buy[i] = sOut[i] = r[i] < p.laag; sell[i] = sIn[i] = r[i] > p.hoog; }
    } else if (name === 'bollinger') {
      const m = memo('sma' + p.periode, () => sma(c, p.periode)), sd = memo('sd' + p.periode, () => stdev(c, p.periode, m));
      for (let i = 0; i < n; i++) if (m[i] != null) { buy[i] = c[i] < m[i] - p.k * sd[i]; sell[i] = c[i] > m[i]; sIn[i] = c[i] > m[i] + p.k * sd[i]; sOut[i] = c[i] < m[i]; }
    } else if (name === 'breakout') {
      const hi = memo('hi' + p.in, () => prevExtreme(cd.h, p.in, true)), lo = memo('lo' + p.uit, () => prevExtreme(cd.l, p.uit, false));
      const loIn = memo('lo' + p.in, () => prevExtreme(cd.l, p.in, false)), hiOut = memo('hi' + p.uit, () => prevExtreme(cd.h, p.uit, true));
      for (let i = Math.max(p.in, p.uit); i < n; i++) { buy[i] = c[i] > hi[i]; sell[i] = c[i] < lo[i]; sIn[i] = c[i] < loIn[i]; sOut[i] = c[i] > hiOut[i]; }
    }
    return { buy, sell, sIn, sOut };
  }

  /* Simuleer van index a t/m b (inclusief), start zonder positie.
     cfg.richting: 'long' (alleen kopen, standaard; identiek aan de bot), 'short' (alleen short) of 'beide'.
     Short = CFD-stijl: winst als de koers daalt. Swapkosten worden niet meegerekend. */
  function run(cd, cfg, a, b, wantEquity) {
    const sig = signals(cd, cfg.strategie, cfg.params), dir = cfg.richting || 'long';
    const c = cd.c, fee = cfg.fee_procent / 100, inzet = cfg.inzet_procent / 100, sl = cfg.stop_loss_procent, tp = cfg.take_profit_procent;
    let cash = cfg.start_kapitaal, qty = 0, cost = 0, entry = null, pos = 0, fees = 0, peak = cash, mdd = 0, wins = 0, sells = 0, inPos = 0;
    const trades = [], eq = wantEquity ? [] : null;
    const posValue = price => pos === 1 ? qty * price : pos === -1 ? Math.max(0, qty * (2 * entry - price)) : 0;
    const open = (side, i, price, reason) => {
      const spend = cash * inzet; if (spend < 1) return;
      const f = spend * fee; qty = (spend - f) / price; cash -= spend; cost = spend; fees += f; entry = price; pos = side;
      trades.push({ i, t: cd.t[i], type: side === 1 ? 'koop' : 'short', prijs: price, reden: reason });
    };
    const close = (i, price, reason) => {
      const gross = posValue(price), f = (pos === 1 ? gross : qty * price) * fee, net = gross - f, pnl = net - cost;
      cash += net; fees += f; sells++; if (pnl > 0) wins++;
      trades.push({ i, t: cd.t[i], type: pos === 1 ? 'verkoop' : 'dek', prijs: price, winst: pnl, winst_pct: cost ? pnl / cost * 100 : 0, reden: reason });
      qty = 0; cost = 0; entry = null; pos = 0;
    };
    for (let i = a; i <= b; i++) {
      const price = c[i];
      if (pos === 1) {
        if (sl && price <= entry * (1 - sl / 100)) close(i, price, 'stop-loss');
        else if (tp && price >= entry * (1 + tp / 100)) close(i, price, 'take-profit');
        else if (sig.sell[i]) { close(i, price, 'signaal'); if (dir === 'beide' && sig.sIn[i]) open(-1, i, price, 'omkeren'); }
      } else if (pos === -1) {
        if (sl && price >= entry * (1 + sl / 100)) close(i, price, 'stop-loss');
        else if (tp && price <= entry * (1 - tp / 100)) close(i, price, 'take-profit');
        else if (sig.sOut[i]) { close(i, price, 'signaal'); if (dir === 'beide' && sig.buy[i]) open(1, i, price, 'omkeren'); }
      } else if (dir !== 'short' && sig.buy[i]) open(1, i, price, 'signaal');
      else if (dir !== 'long' && sig.sIn[i]) open(-1, i, price, 'signaal');
      if (pos !== 0) inPos++;
      const v = cash + posValue(price);
      if (v > peak) peak = v;
      const dd = (peak - v) / peak * 100; if (dd > mdd) mdd = dd;
      if (eq) eq.push(v);
    }
    const end = cash + posValue(c[b]);
    return {
      rendement: (end / cfg.start_kapitaal - 1) * 100,
      vasthouden: (c[b] / c[a] - 1) * 100,
      trades: sells, winrate: sells ? wins / sells * 100 : null, maxdd: mdd, fees,
      blootstelling: (inPos / (b - a + 1)) * 100,
      eind: end, lijst: trades, equity: eq,
    };
  }

  function combos(grid, valid) {
    let out = [{}];
    for (const [k, vals] of Object.entries(grid)) out = out.flatMap(o => vals.map(v => ({ ...o, [k]: v })));
    return out.filter(valid);
  }

  const api = { STRATEGIES, sma, rsi, stdev, signals, run, combos, resetCache };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Engine = api;
})(typeof window !== 'undefined' ? window : globalThis);
