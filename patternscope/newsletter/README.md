# Swing Scorecard — product generators

Builds the three PDFs that go with the $1 newsletter and the images on the sales page.
**Read `HANDOFF.md` first** if you are picking this work up.

## Rebuild (run from this folder)

Needs Python with pandas and Pillow, and Node with Playwright + Chromium
(`npm i playwright && npx playwright install chromium`).

```bash
python build_weekly.py  && node rj.js weekly.html  1056 816  Swing-Scorecard-001.pdf             11in  8.5in ""
python build2.py        && node render.js 1 pdf    # -> Swing-Scorecard-Pattern-Terminal.pdf (62 pages)
python build_journal.py && node rj.js journal.html 816  1056 Swing-Scorecard-Trading-Journal.pdf 8.5in 11in  ""
node shots.js && python towebp.py                  # refresh docs/scorecard/img/*.webp
cp Swing-Scorecard-001.pdf ../../docs/scorecard/   # the free sample issue
```

Each renderer prints a page count and an `overflow` list; the list should be empty
(the playbook reports `[[1,0,20,0]]`: the cover chart bleeds off the page on purpose).
Built HTML, PDFs and PNGs in this folder are git-ignored: this repo is public, so the
paid PDFs must never be committed. Only the free sample issue lives in `docs/scorecard/`.

## Files

| File | What it is |
|---|---|
| `build_weekly.py` + `weekly_t.html` | 4-page weekly issue, from `docs/patterns/latest.json` |
| `build2.py` + `template2.html` + `render.js` | Pattern Terminal playbook |
| `build_journal.py` + `rj.js` | Trading Journal |
| `shots.js` + `towebp.py` | Page images for the sales site |
| `video/promo.html` + `video/record.js` | 57-second vertical promo video (problem → proof → product). `node video/record.js` writes `docs/scorecard/swing-scorecard-promo.mp4`; needs ffmpeg. No sound. |
| `score.py` | Rebuilds `data/ledger.csv` (live record; single results capped at +3R, raw kept in `R_raw`) |
| `data/ledger.csv` | Every published signal, scored. 2,121 closed, 12 Oct to 8 Dec 2026 |
| `data/charts.json` | Candles for the charts, taken from the cockpit page on 9 Dec 2026 |
| `data/signals_all.json` | Signals collected from the git history of `docs/patterns/latest.json` |
| `DESIGN.md` | Visual rules for every page and the site |
| `LISTING.md` | Paste-ready Gumroad listing, Etsy listings, video captions and a group-chat message |
| `etsy/` | Etsy listing images (2000×1500 JPG). `node etsy/shots.js` rebuilds the two hero images and writes raw page shots to `etsy/_p/`; the other JPGs were made from those page shots with a one-off Pillow resize that is not saved as a script. |

`score.py` has not been re-run from this folder; everything else has.
The weekly issue number ("001") and `data/charts.json` are fixed: issue 002 needs fresh
candles and a re-run of `score.py` first.
