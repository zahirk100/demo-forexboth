/*
 * Walk-forward onderzoek over alle strategieën en timeframes.
 * Draait in GitHub Actions (research.yml) en schrijft research/rapport.md + research/resultaten.json.
 * Gebruikt exact dezelfde engine als het lab en de bot (docs/engine.js).
 */
const fs = require('fs'), path = require('path');
const E = require('../docs/engine.js');
const ROOT = path.join(__dirname, '..');
const FEE = parseFloat(process.env.FEE || '0.25');
const RICHTING = process.env.RICHTING || 'long';
const SUFFIX = (FEE === 0.25 ? '' : `_fee_${FEE}`) + (RICHTING === 'long' ? '' : `_${RICHTING}`);
const SLS = [0, 3, 5, 10];
const MONTH = 30.44 * 864e5;

function load(iv) {
  const j = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/data', `history_${iv}.json`)));
  return j.c;
}
function columnar(rows) { return { t: rows.map(r => r[0] * 1000), o: rows.map(r => r[1]), h: rows.map(r => r[2]), l: rows.map(r => r[3]), c: rows.map(r => r[4]) }; }
function aggregate(rows, sec) {
  const out = []; let cur = null;
  for (const r of rows) {
    const b = Math.floor(r[0] / sec) * sec;
    if (!cur || cur[0] !== b) { if (cur) out.push(cur); cur = [b, r[1], r[2], r[3], r[4]]; }
    else { cur[2] = Math.max(cur[2], r[2]); cur[3] = Math.min(cur[3], r[3]); cur[4] = r[4]; }
  }
  return out; // laatste (mogelijk onvolledige) bucket valt weg
}
const idxAt = (cd, t) => { let lo = 0, hi = cd.t.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (cd.t[m] < t) lo = m + 1; else hi = m; } return lo; };

function folds(cd, trainM, testM) {
  const out = [], t0 = cd.t[0], tEnd = cd.t[cd.t.length - 1];
  for (let ts = t0 + trainM * MONTH; ts + testM * MONTH * 0.5 <= tEnd; ts += testM * MONTH) {
    const a = Math.max(1, idxAt(cd, ts - trainM * MONTH)), s = idxAt(cd, ts), b = Math.min(cd.t.length - 1, idxAt(cd, ts + testM * MONTH) - 1);
    if (b - s > 10) out.push({ a, s, b });
  }
  return out;
}
const cfgOf = (strat, params, sl) => ({ strategie: strat, params, start_kapitaal: 1000, inzet_procent: 100, fee_procent: FEE, stop_loss_procent: sl, take_profit_procent: 0, richting: RICHTING });
const score = r => r.rendement / Math.max(r.maxdd, 1);
const median = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
const label = (k, p, sl) => `${E.STRATEGIES[k].naam} (${Object.entries(p).map(([a, b]) => `${a} ${b}`).join(', ')}, SL ${sl}%)`;
const fmt = (v, d = 1) => (v > 0 ? '+' : '') + v.toFixed(d) + '%';
const dstr = t => new Date(t).toISOString().slice(0, 10);

const SETUPS = [
  { tf: '1h', naam: '1 uur', cd: () => columnar(load('1h')), train: 12, test: 3 },
  { tf: '4h', naam: '4 uur', cd: () => columnar(aggregate(load('1h'), 14400)), train: 12, test: 3 },
  { tf: '1d', naam: '1 dag', cd: () => columnar(load('1d')), train: 24, test: 6 },
];

const results = { gemaakt: new Date().toISOString(), fee_procent: FEE, richting: RICHTING, setups: [] };
const robust = [];

for (const S of SETUPS) {
  const cd = S.cd(); E.resetCache();
  const F = folds(cd, S.train, S.test);
  const holdTest = F.map(f => (cd.c[f.b] / cd.c[f.s] - 1) * 100);
  const setup = { tf: S.tf, naam: S.naam, candles: cd.t.length, van: dstr(cd.t[0]), tot: dstr(cd.t[cd.t.length - 1]),
    folds: F.map((f, i) => ({ test_van: dstr(cd.t[f.s]), test_tot: dstr(cd.t[f.b]), vasthouden: holdTest[i] })), strategieen: [] };
  console.log(`\n=== ${S.naam}: ${cd.t.length} candles, ${F.length} folds ===`);

  for (const k of Object.keys(E.STRATEGIES)) {
    const st = E.STRATEGIES[k];
    const list = E.combos(st.grid, st.valid).flatMap(p => SLS.map(sl => ({ p, sl })));
    // per combinatie: resultaat in elk train- en testvenster
    const table = list.map(({ p, sl }) => {
      const cfg = cfgOf(k, p, sl);
      return { p, sl, cfg, tr: F.map(f => E.run(cd, cfg, f.a, f.s - 1)), te: F.map(f => E.run(cd, cfg, f.s, f.b)) };
    });
    // 1) walk-forward: per fold beste op training kiezen, dan test
    let cap = 1000, peak = 1000, mdd = 0, wins = 0, trades = 0; const picks = [];
    F.forEach((f, i) => {
      const cand = table.filter(r => r.tr[i].trades >= 3);
      const best = (cand.length ? cand : table).reduce((x, y) => score(y.tr[i]) > score(x.tr[i]) ? y : x);
      const te = E.run(cd, best.cfg, f.s, f.b, true);
      te.equity.forEach(v => { const val = cap * v / 1000; peak = Math.max(peak, val); mdd = Math.max(mdd, (peak - val) / peak * 100); });
      cap *= 1 + te.rendement / 100; trades += te.trades;
      if (te.rendement > holdTest[i]) wins++;
      picks.push({ test_van: dstr(cd.t[f.s]), gekozen: label(k, best.p, best.sl), test: te.rendement, vasthouden: holdTest[i] });
    });
    const holdChain = (holdTest.reduce((m, r) => m * (1 + r / 100), 1) - 1) * 100;
    const wf = { totaal: (cap / 1000 - 1) * 100, vasthouden: holdChain, folds_beter: wins, folds: F.length, max_daling: mdd, trades, picks };
    // 2) robuustheid van vaste instellingen (niet heroptimaliseren)
    for (const r of table) {
      const ex = r.te.map((x, i) => x.rendement - holdTest[i]);
      const beat = ex.filter(e => e > 0).length, n = F.length;
      const tot = (r.te.reduce((m, x) => m * (1 + x.rendement / 100), 1) - 1) * 100;
      const tr = r.te.reduce((s, x) => s + x.trades, 0);
      if (tr >= n) robust.push({ tf: S.tf, tfNaam: S.naam, strategie: k, params: r.p, sl: r.sl, label: label(k, r.p, r.sl),
        beter: beat, folds: n, beter_pct: beat / n * 100, mediaan_extra: median(ex), totaal: tot, vasthouden: holdChain,
        max_daling: Math.max(...r.te.map(x => x.maxdd)), trades: tr, positief: r.te.filter(x => x.rendement > 0).length });
    }
    setup.strategieen.push({ strategie: k, naam: st.naam, combinaties: list.length, walk_forward: wf });
    console.log(`${st.naam.padEnd(22)} WF ${fmt(wf.totaal).padStart(9)} vs vasth. ${fmt(holdChain).padStart(9)} | beter in ${wins}/${F.length} | max daling ${mdd.toFixed(1)}%`);
  }
  results.setups.push(setup);
}

robust.sort((x, y) => y.beter_pct - x.beter_pct || y.mediaan_extra - x.mediaan_extra);
results.robuust_top = robust.slice(0, 25);
fs.writeFileSync(path.join(__dirname, `resultaten${SUFFIX}.json`), JSON.stringify(results, null, 1));

// ---------- rapport ----------
let md = `# Onderzoek: welke strategie werkt op BTC/USD?\n\nGemaakt: ${results.gemaakt.slice(0, 16).replace('T', ' ')} UTC · fee ${FEE}% per order · richting: ${({ long: 'alleen kopen', short: 'alleen short', beide: 'kopen én short' })[RICHTING]} · startkapitaal $1000 · alles nepgeld.\n\n`;
md += `**Methode (walk-forward):** optimaliseer op een trainingsvenster, test de gekozen instellingen op de periode erna die de optimalisatie niet zag, schuif op en herhaal. Uur/4-uur: 12 mnd training → 3 mnd test. Dag: 24 mnd → 6 mnd. Selectie op rendement ÷ max. daling, minimaal 3 trades.\n\n`;
for (const s of results.setups) {
  md += `## ${s.naam} (${s.van} t/m ${s.tot}, ${s.folds.length} testperiodes)\n\n| Strategie | Walk-forward | Vasthouden | Beter dan vasthouden | Max. daling | Trades |\n|---|---:|---:|---:|---:|---:|\n`;
  for (const x of s.strategieen) { const w = x.walk_forward; md += `| ${x.naam} | ${fmt(w.totaal)} | ${fmt(w.vasthouden)} | ${w.folds_beter}/${w.folds} | −${w.max_daling.toFixed(1)}% | ${w.trades} |\n`; }
  md += '\n';
}
md += `## Meest robuuste vaste instellingen\nZonder heroptimaliseren: hoe vaak versloeg deze ene set instellingen gewoon vasthouden in de testperiodes?\n\n| # | Timeframe | Instellingen | Beter dan vasth. | Mediaan extra per periode | Totaal (testperiodes) | Vasthouden | Trades |\n|---|---|---|---:|---:|---:|---:|---:|\n`;
results.robuust_top.slice(0, 15).forEach((r, i) => { md += `| ${i + 1} | ${r.tfNaam} | ${r.label} | ${r.beter}/${r.folds} | ${fmt(r.mediaan_extra)} | ${fmt(r.totaal)} | ${fmt(r.vasthouden)} | ${r.trades} |\n`; });
fs.writeFileSync(path.join(__dirname, `rapport${SUFFIX}.md`), md);
console.log('\nKlaar: research/rapport.md');
