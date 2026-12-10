# UMBRA Weekly — product generators (PROTOTYPE)

Scripts that built the three PDFs sold with the $1 newsletter. They were written in a
one-off session and still read inputs from that session's temp folder, so they are
**not runnable as-is**: point the hard-coded paths at your own copies first.

| File | Builds |
|---|---|
| `score.py` | Live ledger: scores every published signal in `docs/patterns/latest.json` history (single results capped at +3R) |
| `build_weekly.py` + `weekly_t.html` | The 4-page weekly issue |
| `build2.py` + `template2.html` + `render.js` | Pattern Terminal playbook (62 pages) |
| `build_journal.py` + `rj.js` | Trading Journal (13 pages) |
| `DESIGN.md` | The visual rules every page and the site follow |

The sales page is `docs/umbra/index.html`. To switch checkout on, set `SUBSCRIBE_URL`
and `RENEWAL_PRICE` at the bottom of that file. The paid PDFs are deliberately not in
this public repo; only the free sample issue is (`docs/umbra/UMBRA-Weekly-001.pdf`).
