"""PatternScope smoke + lookahead tests (synthetic data, no network)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "patternscope"))

from patternscope.config import TIMEFRAMES
from patternscope.core import Ctx
from patternscope.data import synthetic
from patternscope.pipeline import analyze, combine

from patternscope import candles, chart, setups


def _sigs(df, tf):
    c = Ctx(df, tf, TIMEFRAMES[tf], "X")
    return {(s.pattern, s.end, round(s.stop, 4)) for s in candles.detect(c) + chart.detect(c) + setups.detect(c)}


def test_pipeline_runs_all_timeframes():
    res = combine([analyze(synthetic(tf, 1500, seed=3), "X", tf, TIMEFRAMES[tf]) for tf in TIMEFRAMES], TIMEFRAMES)
    assert len(res["trades"]) > 500 and len(res["stats"]) > 50


def test_no_material_lookahead():
    df = synthetic("1d", 1500, seed=5)
    full = _sigs(df, "1d")
    past = [s for s in full if s[1] < 1000]
    trunc = _sigs(df.iloc[:1000], "1d")
    missing = [s for s in past if s not in trunc]
    assert len(missing) <= 0.01 * len(past)


def test_validation_and_excel(tmp_path):
    from patternscope.validation import verdicts

    from patternscope import excel

    res = combine([analyze(synthetic(tf, 1500, seed=4), "W", tf, TIMEFRAMES[tf]) for tf in TIMEFRAMES], TIMEFRAMES)
    uni = analyze(synthetic("1d", 2500, seed=9), "U", "1d", TIMEFRAMES["1d"])["trades"]
    tbl = verdicts(res["trades"], uni, res["stats"])
    assert {"verdict", "uni_R_net", "oos_R_net"} <= set(tbl.columns)
    out = tmp_path / "t.xlsx"
    excel.build(str(out), res, tbl)
    assert out.stat().st_size > 10_000


def test_cockpit_renders():
    from patternscope import cockpit

    res = combine([analyze(synthetic("1d", 1500, seed=6), "X", "1d", TIMEFRAMES["1d"])], TIMEFRAMES)
    html = cockpit.build(res, TIMEFRAMES)
    assert "Flight display" in html and "/*__DATA__*/" not in html


def test_feed_schema():
    from patternscope import feed

    res = combine([analyze(synthetic("1d", 1500, seed=8), "BTC-USD", "1d", TIMEFRAMES["1d"])], TIMEFRAMES)
    d = feed.build(res)
    assert d["schema_version"] == 1
    for s in d["signals"]:
        assert s["market"] == "crypto" and len(s["id"]) == 16 and s["entry_rule"] == "next bar open"


def test_mixed_timezones_combine():
    a = synthetic("1d", 1200, seed=2)
    a.index = a.index.tz_localize(None)  # Yahoo daily: naive
    b = synthetic("1d", 1200, seed=3)    # exchange daily: tz-aware
    res = combine([analyze(a, "SPY", "1d", TIMEFRAMES["1d"]), analyze(b, "BTC-USD", "1d", TIMEFRAMES["1d"])], TIMEFRAMES)
    assert len(res["stats"]) > 0


def _verdict_table():
    import pandas as pd
    rows = [("1d", "Bull Flag", "LONG", 900, 30.0, 0.30, 0.28, "Confirmed"),
            ("1d", "Cup & Handle", "LONG", 400, 35.0, 0.20, 0.10, "Confirmed"),
            ("1d", "Shooting Star", "SHORT", 5000, 29.0, -0.16, -0.18, "No edge"),
            ("1wk", "Hammer", "LONG", 3000, 36.0, 0.02, 0.01, "No edge"),
            ("1h", "Morning Star", "LONG", 300, 33.0, -0.02, 0.02, "Costs kill it"),
            ("1h", "Bullish Kicker", "LONG", 12, 40.0, 0.5, None, "Too few trades")]
    return pd.DataFrame(rows, columns=["tf", "pattern", "direction", "uni_n", "uni_win", "uni_R_net", "oos_R_net", "verdict"])


def test_reportcard_summary_counts():
    from patternscope import reportcard
    s = reportcard.summary(_verdict_table(), {"universe_tickers": 503, "universe_trades": 1000})
    assert s["confirmed"] == 2 and s["combos"] == 6 and s["judged"] == 5
    assert s["failed"] == 3 and s["failed_pct"] == 60
    assert s["confirmed_short"] == 0 and s["short_tested"] == 1
    assert list(reportcard.top_confirmed(_verdict_table()).pattern) == ["Bull Flag", "Cup & Handle"]
    assert list(reportcard.most_traded_failures(_verdict_table()).pattern) == ["Shooting Star", "Hammer"]


def test_reportcard_pages_render_and_pay_button():
    from patternscope import reportcard
    v, meta = _verdict_table(), {"universe_tickers": 503, "universe_trades": 1000}
    off = reportcard.teaser(v, meta, pay_url="")
    assert "class=buy" not in off and "Cup &amp; Handle" in off
    assert "class=buy" not in reportcard.teaser(v, meta, pay_url="javascript:alert(1)")
    on = reportcard.teaser(v, meta, pay_url="https://example.com/pay")
    assert 'href="https://example.com/pay"' in on
    page = reportcard.full(v, meta)
    for name in v.pattern:
        assert name.replace("&", "&amp;") in page
    assert "Too few trades" in page and "not investment advice" in page
