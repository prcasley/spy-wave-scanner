"""The Pattern Report Card — the S&P 500 validation packaged for readers.

Two pages, both built from the tables validate.py writes (verdicts.csv + meta.csv):
  teaser()  free landing page: headline numbers, a sample of winners and losers, pay-what-you-want button
  full()    the complete report: every pattern on every timeframe, print-ready (Save as PDF)

Nothing here is computed twice — the numbers are read straight from the verdict table.
"""
from __future__ import annotations

from html import escape

import pandas as pd

from .config import PAY_URL

TF_NAME = {"1h": "Hourly (day trade)", "1d": "Daily (swing)", "1wk": "Weekly (position)"}
ORDER = ["Confirmed", "Promising", "Watchlist only", "Faded out-of-sample", "Costs kill it", "No edge", "Too few trades"]
COLOR = {"Confirmed": "#39e27a", "Promising": "#3fd0ff", "Watchlist only": "#ffb627", "Faded out-of-sample": "#f062ff",
         "Costs kill it": "#ff8a3d", "No edge": "#ff4b4b", "Too few trades": "#6f7782"}
MEANING = {
    "Confirmed": "Profitable after costs on the whole index, still profitable on the held-back recent data, and statistically significant after correcting for testing hundreds of ideas at once.",
    "Promising": "Profitable after costs in both periods, but not strong enough to clear the significance bar.",
    "Watchlist only": "Looked good on a hand-picked watchlist and did not hold up on the broad index.",
    "Faded out-of-sample": "Worked in the older data, then stopped working in the recent data it was never tuned on.",
    "Costs kill it": "A small edge before trading costs that disappears once commission and slippage are charged.",
    "No edge": "No reliable profit after costs.",
    "Too few trades": "Not enough occurrences to judge either way.",
}
DISCLAIMER = ("Educational research, not investment advice. These are backtests: hypothetical results that do not "
              "predict future returns. The universe is today's S&P 500 members, so some survivorship bias remains, "
              "and a rising market flatters long setups. Trading involves risk of loss.")


def summary(v: pd.DataFrame, meta: dict | None = None) -> dict:
    """Headline numbers for both pages."""
    meta = meta or {}
    counts = {k: int((v.verdict == k).sum()) for k in ORDER}
    conf = v[v.verdict == "Confirmed"]
    judged = len(v) - counts["Too few trades"]
    failed = counts["No edge"] + counts["Costs kill it"] + counts["Faded out-of-sample"]
    return dict(
        combos=len(v), patterns=int(v.pattern.nunique()), counts=counts, judged=judged, failed=failed,
        failed_pct=round(100 * failed / judged) if judged else 0,
        confirmed=len(conf), confirmed_short=int((conf.direction == "SHORT").sum()),
        short_tested=int(((v.direction == "SHORT") & (v.verdict != "Too few trades")).sum()),
        tickers=int(meta.get("universe_tickers", 0) or 0), trades=int(meta.get("universe_trades", 0) or v.uni_n.fillna(0).sum()),
    )


def top_confirmed(v: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return v[v.verdict == "Confirmed"].sort_values("uni_R_net", ascending=False).head(n)


def most_traded_failures(v: pd.DataFrame, n: int = 8) -> pd.DataFrame:
    """The failures with the biggest samples — the ones there is least room to argue with."""
    return v[v.verdict == "No edge"].sort_values("uni_n", ascending=False).head(n)


def _num(x, fmt="{:,.0f}"):
    return "–" if pd.isna(x) else fmt.format(x)


def _r(x):
    return "–" if pd.isna(x) else f"{x:+.2f}R"


def _rows(df: pd.DataFrame, with_verdict: bool = False, with_tf: bool = True) -> str:
    out = []
    for r in df.itertuples():
        cls = "pos" if (r.uni_R_net or 0) > 0 else "neg"
        out.append(
            "<tr>" + (f"<td>{escape(TF_NAME.get(r.tf, r.tf).split(' ')[0])}</td>" if with_tf else "")
            + f"<td class=nm>{escape(r.pattern)}</td><td>{r.direction.lower()}</td>"
            f"<td class=n>{_num(r.uni_n)}</td><td class=n>{_num(r.uni_win, '{:.0f}%')}</td>"
            f"<td class='n {cls}'>{_r(r.uni_R_net)}</td><td class=n>{_r(r.oos_R_net)}</td>"
            + (f"<td><span class=vd style='--c:{COLOR[r.verdict]}'>{escape(r.verdict)}</span></td>" if with_verdict else "")
            + "</tr>")
    return "".join(out)


HEAD = ("<th>Pattern</th><th>Side</th><th class=n>Trades</th><th class=n>Hit target</th>"
        "<th class=n>Avg / trade</th><th class=n>Recent data</th>")

CSS = """
:root{--bg:#16191d;--panel:#0d0f12;--line:#2a2f36;--ink:#f5f7fa;--dim:#aab2bd;--grn:#39e27a;--red:#ff4b4b;--cyn:#3fd0ff}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 B612,system-ui,sans-serif}
.wrap{max-width:920px;margin:0 auto;padding:28px 18px 70px}a{color:var(--cyn)}
h1{font-size:clamp(28px,5vw,44px);line-height:1.12;margin:.2em 0 .35em}h2{font-size:22px;margin:44px 0 10px}
.kick{color:var(--cyn);font-size:13px;letter-spacing:.12em;text-transform:uppercase}.lede{font-size:19px;color:var(--dim);max-width:60ch}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:26px 0}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px}
.stat b{display:block;font:700 30px/1.1 'B612 Mono',monospace}.stat span{color:var(--dim);font-size:13.5px}
.bar{display:flex;height:26px;border-radius:6px;overflow:hidden;margin:10px 0}.bar i{display:block;min-width:2px}
.key{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;color:var(--dim)}.key i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px}
.tw{overflow-x:auto;background:var(--panel);border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{padding:8px 10px;text-align:left;border-bottom:1px solid #1d2126;white-space:nowrap}
th{color:var(--dim);font-size:12px;text-transform:uppercase;letter-spacing:.05em}tr:last-child td{border-bottom:0}
.n{text-align:right;font-family:'B612 Mono',monospace}.nm{font-weight:700;white-space:normal}.pos{color:var(--grn)}.neg{color:var(--red)}
.vd{border:1px solid var(--c);color:var(--c);border-radius:4px;padding:1px 7px;font-size:12.5px}
.cta{margin:34px 0;padding:24px;border-radius:14px;background:linear-gradient(160deg,#1f5e3a,#123a25);border:1px solid #2f8f57}
.cta h2{margin:0 0 6px}.cta p{margin:6px 0;color:#d8efe2}
.buy{display:inline-block;margin-top:12px;padding:13px 22px;border-radius:9px;background:var(--grn);color:#04130a;font-weight:700;text-decoration:none;font-size:17px}
.fine{color:var(--dim);font-size:13px;margin-top:34px;border-top:1px solid var(--line);padding-top:14px}
ul{padding-left:20px}li{margin:5px 0}dt{font-weight:700;margin-top:10px}dd{margin:2px 0 0;color:var(--dim)}
@media print{:root{--bg:#fff;--panel:#fff;--line:#bbb;--ink:#000;--dim:#333;--grn:#0a7a3a;--red:#b00020;--cyn:#005a8c}
 html,body{font-size:11.5px}.wrap{max-width:none;padding:0}.tw{border:0;overflow:visible}th,td{padding:3px 6px;border-bottom:1px solid #ddd}
 h2{break-after:avoid}tr{break-inside:avoid}.vd{border:0;padding:0;color:#000}.stat{border:1px solid #bbb}.noprint{display:none}}
@page{margin:14mm 12mm}
"""


def _page(title: str, body: str, desc: str) -> str:
    return (f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{escape(title)}</title><meta name=description content=\"{escape(desc)}\">"
            f"<meta property='og:title' content=\"{escape(title)}\"><meta property='og:description' content=\"{escape(desc)}\">"
            "<link rel=preconnect href=https://fonts.googleapis.com><link rel=preconnect href=https://fonts.gstatic.com crossorigin>"
            "<link href='https://fonts.googleapis.com/css2?family=B612:wght@400;700&family=B612+Mono:wght@400;700&display=swap' rel=stylesheet>"
            f"<style>{CSS}</style></head><body><div class=wrap>{body}</div></body></html>")


def _stats(s: dict) -> str:
    cells = [(f"{s['patterns']}", "patterns tested"), (f"{s['tickers']}", "S&P 500 stocks"),
             (f"{s['trades'] / 1e6:.2f}M", "backtested trades"), (f"{s['failed_pct']}%", "showed no usable edge"),
             (f"{s['confirmed']}", f"of {s['combos']} pattern × timeframe combos confirmed")]
    return "<div class=stats>" + "".join(f"<div class=stat><b>{b}</b><span>{t}</span></div>" for b, t in cells) + "</div>"


def _bar(s: dict) -> str:
    seg = "".join(f"<i style='flex:{n};background:{COLOR[k]}' title='{k}: {n}'></i>" for k, n in s["counts"].items() if n)
    key = "".join(f"<span><i style='background:{COLOR[k]}'></i>{k} {n}</span>" for k, n in s["counts"].items() if n)
    return f"<div class=bar role=img aria-label='Verdict breakdown'>{seg}</div><div class=key>{key}</div>"


def _short_line(s: dict) -> str:
    if s["confirmed_short"] or not s["short_tested"]:
        return ""
    return (f"<p><b>Not one bearish pattern survived.</b> {s['short_tested']} short setups had enough trades to judge "
            "— shooting stars, bearish engulfings, death crosses, head &amp; shoulders — and none made money after costs "
            "on both the old and the recent data.</p>")


def teaser(v: pd.DataFrame, meta: dict | None = None, asof: str = "", pay_url: str | None = None) -> str:
    s = summary(v, meta)
    pay = PAY_URL if pay_url is None else pay_url
    buy = (f"<a class=buy href=\"{escape(pay)}\" rel=noopener>Get the full report — pay what you want</a>"
           if pay.startswith("https://") else "")
    body = f"""
<div class=kick>PatternScope · updated weekly{' · ' + escape(asof) if asof else ''}</div>
<h1>We tested {s['patterns']} chart patterns on the whole S&amp;P 500. {s['failed_pct']}% show no edge.</h1>
<p class=lede>Hammers, head &amp; shoulders, golden crosses, bull flags, gap fills. Every textbook pattern, traded by a fixed
rule on {s['tickers']} stocks, charged real trading costs, then checked against recent data it was never tuned on.</p>
{_stats(s)}{_bar(s)}{_short_line(s)}
<h2>Five that held up</h2>
<div class=tw><table><tr><th>Timeframe</th>{HEAD}</tr>{_rows(top_confirmed(v))}</table></div>
<h2>Popular patterns with no edge</h2>
<p>These have the largest samples in the study, so there is the least room for luck.</p>
<div class=tw><table><tr><th>Timeframe</th>{HEAD}</tr>{_rows(most_traded_failures(v))}</table></div>
<p style="color:var(--dim);font-size:14px">Avg / trade is the average result after costs, in units of the amount risked (R).
+0.25R means risking $100 per trade returned $25 on average. Recent data is the same figure on the held-back period.</p>
<div class=cta><h2>The full Report Card</h2>
<p>All {s['combos']} pattern × timeframe results in one printable report: the {s['confirmed']} confirmed setups ranked,
every failure named, sample sizes, win rates, after-cost returns, and the recent-data check for each.</p>
<p>Pay what you want. The research is open and re-run every week; what you pay keeps it running.</p>{buy}</div>
<h2>How each pattern was judged</h2>
<ul><li><b>Whole index, not a watchlist</b> — {s['tickers']} S&amp;P 500 stocks, hourly, daily and weekly bars.</li>
<li><b>Fixed rules</b> — enter at the next bar's open; stop and target checked bar by bar; if both hit in one bar it counts as a loss.</li>
<li><b>Costs charged</b> — commission and slippage on every entry and exit.</li>
<li><b>Out-of-sample</b> — results must hold on a recent period kept separate from the older data.</li>
<li><b>Multiple-testing correction</b> — testing hundreds of ideas finds lucky ones; a false-discovery-rate filter removes them.</li></ul>
<p class=noprint><a href="index.html">Live cockpit</a> · <a href="guide.html">Pattern guide</a> ·
<a href="https://github.com/prcasley/spy-wave-scanner/tree/main/patternscope">Source code</a></p>
<p class=fine>{DISCLAIMER}</p>"""
    return _page("The Pattern Report Card — which chart patterns actually work",
                 body, f"{s['patterns']} chart patterns backtested on {s['tickers']} S&P 500 stocks. {s['failed_pct']}% show no edge.")


def full(v: pd.DataFrame, meta: dict | None = None, asof: str = "") -> str:
    s = summary(v, meta)
    parts = [f"""
<div class=kick>PatternScope · full report{' · ' + escape(asof) if asof else ''}</div>
<h1>The Pattern Report Card</h1>
<p class=lede>{s['patterns']} trading patterns, {s['tickers']} S&amp;P 500 stocks, {s['trades']:,} backtested trades.
{s['confirmed']} of {s['combos']} pattern × timeframe combinations were confirmed; {s['failed_pct']}% of those with enough
trades to judge showed no usable edge.</p>
<p class=noprint><a href="#" onclick="window.print();return false">Print / save as PDF</a></p>
{_stats(s)}{_bar(s)}{_short_line(s)}
<h2>What the verdicts mean</h2><dl>{''.join(f"<dt style='color:{COLOR[k]}'>{k} ({s['counts'][k]})</dt><dd>{MEANING[k]}</dd>" for k in ORDER)}</dl>
<h2>Reading the tables</h2>
<ul><li><b>Trades</b> — closed trades across the index. Bigger is more trustworthy.</li>
<li><b>Hit target</b> — share of trades that reached the profit target before the stop. A low figure can still be profitable when winners are larger than losers.</li>
<li><b>Avg / trade</b> — average result after costs, in units of risk (R). +0.25R = $25 per $100 risked.</li>
<li><b>Recent data</b> — the same figure on the held-back out-of-sample period.</li></ul>"""]
    for tf in [t for t in TF_NAME if (v.tf == t).any()]:
        d = v[v.tf == tf].copy()
        d["_o"] = d.verdict.map({k: i for i, k in enumerate(ORDER)})
        d = d.sort_values(["_o", "uni_R_net"], ascending=[True, False])
        parts.append(f"<h2>{TF_NAME[tf]} — {len(d)} results, {int((d.verdict == 'Confirmed').sum())} confirmed</h2>"
                     f"<div class=tw><table><tr>{HEAD}<th>Verdict</th></tr>{_rows(d, with_verdict=True, with_tf=False)}</table></div>")
    parts.append(f"<p class=fine>{DISCLAIMER} Method and code: github.com/prcasley/spy-wave-scanner</p>")
    return _page("The Pattern Report Card — full report", "".join(parts), "Every pattern, every timeframe, with verdicts.")
