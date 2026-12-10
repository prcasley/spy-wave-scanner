import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__))
ROOT=_os.path.abspath(HERE+"/../..")
"""Build the Swing Scorecard Pattern Terminal playbook (HTML -> PDF) from PatternScope's published tables."""
import json, re, sys
import pandas as pd
REPO = ROOT
sys.path.insert(0, REPO + "/patternscope")
from patternscope.guide_content import G  # noqa

v = pd.read_csv(REPO + "/docs/patterns/validation/verdicts.csv")
meta = pd.read_csv(REPO + "/docs/patterns/validation/meta.csv").iloc[0].to_dict()
ps = pd.read_csv(REPO + "/docs/patterns/pattern_stats.csv")
led = pd.read_csv(HERE+"/data/ledger.csv")
done = led[led.outcome.isin(["target", "stop", "timeout"])]
js_src = open(REPO + "/patternscope/patternscope/guide.py", encoding="utf-8").read()
draw_js = js_src[js_src.index("const COL="):js_src.index("document.getElementById('candleIntro')")]

def f(x, nd=2):
    return None if pd.isna(x) else round(float(x), nd)

VD = {}
for r in v.itertuples():
    VD.setdefault(r.pattern, {})[r.tf] = dict(n=int(r.uni_n) if not pd.isna(r.uni_n) else 0, win=f(r.uni_win, 0),
                                              R=f(r.uni_R_net), oos=f(r.oos_R_net), v=r.verdict, d=r.direction)
RANK = {"Confirmed": 3, "Promising": 2}
cards = []
for g in G:
    names = [(n, 1) for n in g["bull"]] + [(n, -1) for n in g["bear"]]
    rows, score, bestR, conf = [], 0, -9, 0
    for n, d in names:
        cell = VD.get(n, {})
        rows.append(dict(name=n, d=d, tf={t: cell.get(t) for t in ("1h", "1d", "1wk")}))
        for c in cell.values():
            if c["v"] == "Confirmed":
                conf += 1; bestR = max(bestR, c["R"] or -9)
            score = max(score, RANK.get(c["v"], 0))
    tier = 1 if conf >= 2 else 2 if conf == 1 else 3 if score == 2 else 4
    # which stocks: per-ticker watchlist backtest for the strongest name on its busiest timeframe
    allnames = [n for n, _ in names]
    sub = ps[(ps.ticker != "ALL") & ps.pattern.isin(allnames)]
    stocks, slabel = [], ""
    if len(sub):
        def key(n):
            c = VD.get(n, {}); return max([RANK.get(x["v"], 0) * 10 + (x["R"] or -9) for x in c.values()] or [-99])
        lead = max(allnames, key=key)
        s2 = sub[sub.pattern == lead]
        if len(s2):
            tf = s2.groupby("tf").n.sum().reindex(["1d", "1wk", "1h"]).dropna().idxmax() if not (s2.tf == "1d").any() or s2[s2.tf == "1d"].n.sum() < 40 else "1d"
            s3 = s2[(s2.tf == tf) & (s2.n >= 5)].sort_values("expectancy_R", ascending=False)
            stocks = [dict(t=r.ticker, R=f(r.expectancy_R), n=int(r.n), win=f(r.target_pct, 0)) for r in s3.itertuples()]
            slabel = f"{lead} · {dict(zip(['1h','1d','1wk'],['hourly','daily','weekly']))[tf]} bars"
    lv = done[done.pattern.isin(allnames)]
    live = [dict(side=s, n=int(len(x)), win=f(100 * (x.outcome == "target").mean(), 0), R=f(x.R.mean()))
            for s, x in lv.groupby("direction")] if len(lv) else []
    cards.append(dict(id=g["id"], title=g["title"], family=g["family"], what=g["what"], means=g["means"], trade=g["trade"],
                      draw=g["draw"], rows=rows, tier=tier, bestR=bestR, conf=conf, stocks=stocks, slabel=slabel, live=live))
CH = {(c["ticker"], c["tf"]): c for c in json.load(open(HERE+"/data/charts.json"))}
HOLD = {"1h": 14, "1d": 20, "1wk": 26}
def example(names):
    for tf in ("1d", "1wk", "1h"):
        best = None
        for (tk, t), c in CH.items():
            if t != tf: continue
            ca = c["candles"]; idx = {k[0]: i for i, k in enumerate(ca)}
            for m in c["marks"]:
                if m["p"] not in names or m["t"] not in idx: continue
                i = idx[m["t"]]
                if i < 30 or len(ca) - 1 - i < 14: continue
                k = (not tk.endswith("-USD"), m["t"])
                if best is None or k > best[4]: best = (m, tk, i, ca, k)
        if best:
            m, tk, i, ca, _ = best; d = m["d"]; entry = ca[i + 1][1]; risk = abs(entry - m["stop"])
            out, ex, held = "open", None, 0
            ok = risk > 0 and ((d == 1 and m["stop"] < entry < m["tgt"]) or (d == -1 and m["tgt"] < entry < m["stop"]))
            end = min(len(ca) - 1, i + HOLD[tf])
            if not ok: continue
            for j in range(i + 1, end + 1):
                o, h, l, cl = ca[j][1:5]; held = j - i
                if (l <= m["stop"] if d == 1 else h >= m["stop"]): out, ex = "stop", m["stop"]; break
                if (h >= m["tgt"] if d == 1 else l <= m["tgt"]): out, ex = "target", m["tgt"]; break
            else:
                ex = ca[end][4]; out = "timeout" if end == i + HOLD[tf] else "open"
            a, b = i - 30, min(len(ca), i + 1 + max(held + 4, 16))
            return dict(ticker=tk, tf=tf, name=m["p"], d=d, date=pd.Timestamp(m["t"], unit="s").strftime("%Y-%m-%d"), candles=[k[1:5] for k in ca[a:b]],
                        i=i - a, stop=m["stop"], tgt=m["tgt"], entry=entry, out=out, held=held, R=round(d * (ex - entry) / risk, 2))
    return None
for c in cards:
    c["ex"] = example([r["name"] for r in c["rows"]])
cards.sort(key=lambda c: (c["tier"], -c["bestR"], c["title"]))

def tab(df):
    return [dict(tf=r.tf, p=r.pattern, d=r.direction, n=int(r.uni_n), win=f(r.uni_win, 0), R=f(r.uni_R_net), oos=f(r.oos_R_net)) for r in df.itertuples()]
counts = v.verdict.value_counts().to_dict()
judged = len(v) - counts.get("Too few trades", 0)
failed = counts.get("No edge", 0) + counts.get("Costs kill it", 0) + counts.get("Faded out-of-sample", 0)
def agg(x):
    return dict(n=int(len(x)), win=f(100 * (x.outcome == "target").mean(), 0), R=f(x.R.mean()), tot=f(x.R.sum(), 0))
mk = {}
for (t, tfk) in [("SPY", "1d"), ("QQQ", "1d"), ("NVDA", "1d"), ("TSLA", "1d"), ("BTC-USD", "1d")]:
    pass
payload = dict(
    cards=cards, counts=counts, combos=len(v), patterns=int(v.pattern.nunique()), tickers=int(meta["universe_tickers"]),
    trades=int(meta["universe_trades"]), failed_pct=round(100 * failed / judged), confirmed=counts.get("Confirmed", 0),
    ladder=[dict(tf=t, conf=int(((v.tf == t) & (v.verdict == "Confirmed")).sum()), n=int((v.tf == t).sum())) for t in ("1h", "1d", "1wk")],
    short_tested=int(((v.direction == "SHORT") & (v.verdict != "Too few trades")).sum()),
    top=tab(v[v.verdict == "Confirmed"].sort_values("uni_R_net", ascending=False).head(22)),
    grave=tab(v[v.verdict == "No edge"].sort_values("uni_n", ascending=False).head(22)),
    live=dict(period=[done.signal_time.min()[:10], done.signal_time.max()[:10]], total=agg(done),
              by_verdict={k: agg(x) for k, x in done.groupby("verdict")},
              by_side={f"{m} {d}": agg(x) for (m, d), x in done.groupby(["market", "direction"])},
              market=[["SPY", -5.5], ["QQQ (weekly)", -7.8], ["NVDA", -40.1], ["BTC", -42.8]]),
    curve={k: [[d, round(float(x), 1)] for d, x in done[done.verdict == k].assign(day=done.signal_time.str[:10]).groupby("day").R.sum().cumsum().items()] for k in ("Confirmed", "No edge")},
    cover=[k[1:5] for k in CH[('SPY','1d')]['candles'][-170:]],
    spy=[[pd.Timestamp(k[0], unit="s").strftime("%Y-%m-%d"), k[4]] for k in CH[("SPY", "1d")]["candles"] if k[0] >= pd.Timestamp("2026-10-12").timestamp()],
    built=pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d"), validated="2026-12-06",
)
html = open(sys.argv[1] if len(sys.argv)>1 else HERE+"/template2.html", encoding="utf-8").read().replace("/*__DRAW__*/", draw_js.replace("#22c55e","#0ecb81").replace("#ef4444","#f6465d").replace("#facc15","#f0b90b").replace("#a78bfa","#848e9c").replace("#8b5cf6","#eaecef").replace("#c4b5fd","#848e9c").replace("'Inter'","'IBM Plex Sans'").replace('font-family="Inter"','font-family="IBM Plex Sans"').replace('fill="#141418" stroke="#26262b"','fill="#0b0e11" stroke="#2b3139"').replace('rx="8"','rx="0"').replace('rx="2"','rx="0"')).replace("/*__DATA__*/null", json.dumps(payload))
open(sys.argv[2] if len(sys.argv)>2 else HERE+"/playbook2.html", "w", encoding="utf-8").write(html)
print("examples", sum(1 for c in cards if c["ex"]), pd.Series([c["ex"]["out"] for c in cards if c["ex"]]).value_counts().to_dict())
print("cards", len(cards), "tiers", pd.Series([c["tier"] for c in cards]).value_counts().sort_index().to_dict(),
      "max rows", max(len(c["rows"]) for c in cards), "max stocks", max(len(c["stocks"]) for c in cards))
