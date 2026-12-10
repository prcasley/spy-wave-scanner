#!/usr/bin/env python3
"""Build the Pattern Report Card pages from the latest validation tables.

  python reportcard.py                                   # reads ../docs/patterns/validation, writes ../docs/patterns
  PATTERNSCOPE_PAY_URL=https://... python reportcard.py  # switches the pay-what-you-want button on
Writes  report-card.html (free landing page) and report-card-full.html (the complete report, print-ready).
"""
from __future__ import annotations

import argparse
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patternscope import reportcard

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--validation", default=os.path.join(HERE, "..", "docs", "patterns", "validation"))
    ap.add_argument("--out", default=os.path.join(HERE, "..", "docs", "patterns"))
    a = ap.parse_args(argv)
    path = os.path.join(a.validation, "verdicts.csv")
    if not os.path.exists(path):
        print(f"no verdicts at {path} — run validate.py first")
        return 1
    v = pd.read_csv(path)
    mp = os.path.join(a.validation, "meta.csv")
    meta = pd.read_csv(mp).iloc[0].to_dict() if os.path.exists(mp) else {}
    asof = "built " + pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    os.makedirs(a.out, exist_ok=True)
    for name, html in [("report-card.html", reportcard.teaser(v, meta, asof)),
                       ("report-card-full.html", reportcard.full(v, meta, asof))]:
        with open(os.path.join(a.out, name), "w", encoding="utf-8") as f:
            f.write(html)
    s = reportcard.summary(v, meta)
    print(f"report card: {s['confirmed']} confirmed / {s['combos']} combos, {s['failed_pct']}% no edge, "
          f"pay button {'ON' if reportcard.PAY_URL.startswith('https://') else 'OFF'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
