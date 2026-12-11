# Handoff — Swing Scorecard, the $1 newsletter

Written Thursday 10 Dec 2026. Goal: first paid subscriber by Sunday 13 Dec 2026.
Three readers: the owner, the agent on the owner's computer, and any later cloud session.

## 1. What is done

| Thing | Where | State |
|---|---|---|
| Sales page | `docs/scorecard/index.html` | Built. Checked at 390 / 768 / 1440 px: no overflow, no console errors. Subscribe button is **off** until a checkout link is set. |
| Free sample issue (4 pages) | `docs/scorecard/Swing-Scorecard-001.pdf` | Built, linked from the page |
| Pattern Terminal playbook (62 pages) | built by `build2.py`, not in the repo | Built this session and sent to the owner in chat |
| Trading Journal (13 printable pages) | built by `build_journal.py`, not in the repo | Same |
| Promo video (57 s, 1080×1920, silent, captions on screen) | `docs/scorecard/swing-scorecard-promo.mp4`, built by `video/record.js` | Built. Follows problem → proof → product. Shows "$5 a month": change `RENEWAL` in `video/promo.html` and re-render if the price changes. Not yet posted anywhere. |
| Live record | `data/ledger.csv` | 2,121 closed signals scored, 12 Oct to 8 Dec 2026 |
| Name | "Swing Scorecard" | **Confirmed by the owner 10 Dec.** Trademark, domain and handles NOT checked. |
| Renewal price | $5 a month | **Confirmed by the owner 10 Dec.** |
| Tests | `pytest tests/ --ignore=tests/test_api.py` | 89 pass (`test_api.py` fails to import for an unrelated, older reason) |
| Branch / PR | `claude/sharp-fermi-f0fzat`, PR #5 into `main` | **Merged 10 Dec** (merge commit `c5e561a`). The Pages deployment for it reported success. Live page confirmed loading by the owner's desktop session on 11 Dec. |

Live URL: `https://prcasley.github.io/spy-wave-scanner/docs/scorecard/` (verified from the owner's computer on 11 Dec:
the page, `Swing-Scorecard-001.pdf` and `swing-scorecard-promo.mp4` all load). GitHub Pages serves the root of
`main`, not the `docs` folder, so the address includes `/docs/`. The short address `https://prcasley.github.io/spy-wave-scanner/scorecard/` redirects there (`scorecard/index.html`
at the repo root); use the short one in posts and captions.

## 2. What the owner has to do (the minimum)

1. ~~Name~~ and 2. ~~renewal price~~: done (Swing Scorecard, $5 a month).
**Selling plan (owner, 11 Dec): Gumroad for the subscription, Etsy for the two books as one-off downloads.**
Etsy listing text, prices, tags and image order are in `LISTING.md`; the images are in `etsy/`.

3. **Create one seller account and connect a payout method.** Gumroad is the simplest:
   it does $1 first month, then recurring, and delivers the files. Only the owner can do
   this: it needs their identity and bank details.
4. ~~Merge PR #5~~: done. The checkout-link change will need one more small merge.
5. **Open an Etsy shop** (identity and payout details are the owner's to enter), then the agent can create the two listings from `LISTING.md`.
6. **Approve the Reddit post text** before it goes up under their account.

## 3. What the agent on the owner's computer can do that the cloud session could not

The cloud session had no browser logged in as the owner and no outside accounts.

- **Set up the product on the seller platform** in the owner's logged-in Chrome: create
  the membership ($1 first month, then the renewal price), upload the two paid PDFs
  (rebuild them with `README.md`, or use the copies the owner got in chat), write the
  listing from `LISTING.md`. Stop before any identity, tax or bank field: the
  owner fills those.
- **Wire the checkout link**: set `SUBSCRIBE_URL` and `RENEWAL_PRICE` at the bottom of
  `docs/scorecard/index.html`, commit, push to `claude/sharp-fermi-f0fzat`.
- **Check the checkout** once the link is set: the button opens it and a purchase delivers the files.
  (Page, sample PDF and video were already confirmed loading on 11 Dec.)
  Do one real $1 test purchase with the owner if they agree, to see the files arrive.
- **Post on Reddit** from the owner's account, after they approve the text (section 5).
- **Check the name**: search the trademark register, the .com, and the handle on
  Reddit / X / Gumroad for "Swing Scorecard". Report before anything is registered.
- **If the owner changes the name**: replace "Swing Scorecard" / "SWING SCORECARD" in
  `docs/scorecard/index.html`, `weekly_t.html`, `template2.html`, `build_journal.py`,
  `build2.py`, `render.js`, `DESIGN.md`; rebuild with `README.md`; optionally rename the
  `docs/scorecard/` folder (it is the public URL) and update `CLAUDE.md`.

## 4. What comes next (after the first sale)

1. Issue 002 for Sunday 20 Dec: needs fresh candles in `data/charts.json`, a re-run of
   `score.py`, and the issue number, which is hard-coded as 001 in `weekly_t.html`.
2. Automate the weekly build in GitHub Actions and send it to subscribers through the
   platform.
3. Add the playbook and journal as $2–5 stand-alone listings (Gumroad / Etsy) that point
   to the subscription. Chart-pattern cheat sheets demonstrably sell there.
4. `patternscope/LAUNCH.md` is from the older pay-what-you-want report card and is out of
   date. Use section 5 below instead.

## 5. Reddit post

Show the owner the exact text and subreddit and get a yes first. One post per subreddit.
No promotional comments on other people's threads.

- Read each subreddit's rules first. r/investing bans self-promotion outright. The rules
  for r/swingtrading and r/Daytrading were not retrieved; check them, and message the
  mods where self-promotion needs permission.
- Lead with the data, say plainly it is the poster's own project, and put the link in a
  comment or the profile only where the rules allow it.

Title: `I backtested 112 chart patterns on 503 S&P 500 stocks (4.29M trades). 67% show no edge after costs.`

> I built an open-source scanner that trades 112 chart patterns by fixed rules on every
> S&P 500 stock, on hourly, daily and weekly bars, with costs.
>
> - 319 pattern/timeframe combinations tested. 74 held up. 199 showed no edge. The rest
>   were marginal or had too few trades.
> - Not one of 157 short setups held up over the long history.
> - Slow charts did better: 46 weekly setups held up, against 1 hourly.
>
> Then I published every live signal for eight weeks (12 Oct to 8 Dec) and scored them.
> The market fell, and the setups the backtest rated highest lost: 201 closed, 11% hit
> target, about −0.77R per trade. Shorts made money over the same stretch. Eight weeks on
> 16 tickers is a small sample, but the lesson I took is that the backtest needs a trend
> filter in front of it.
>
> Code and full results are public. I also write this up as a weekly letter that grades
> its own signals. Happy to answer questions about the method.

## 6. Numbers you may quote (checked against `data/ledger.csv` and `docs/patterns/validation/`)

| Fact | Value |
|---|---|
| Backtest | 503 tickers, 4,289,088 trades, validated 6 Dec 2026 |
| Verdicts (319) | Confirmed 74 (all long), Promising 13, Watchlist 14, Faded 7, Costs kill it 3, No edge 199, Too few 9 |
| Live, closed signals | 2,121 |
| Confirmed setups, live | 201 closed, 11% hit target, −0.77R avg |
| No-edge setups, live | 1,805 closed, 39%, +0.07R |
| Stocks long / short, live | 697, 28%, −0.27R / 727, 50%, +0.34R |
| Issue 001 | 76 signals: 6 Confirmed, 3 Promising, 1 Faded, 66 No edge |

## 7. Hard rules

- Never promise profits or say the picks win. The live record for the top-rated setups
  is negative. A refund guarantee is fine; a performance guarantee is not.
- Always show the renewal price next to the $1.
- Keep the "educational research, not advice" line on every page and issue.
- No names, characters or art from existing franchises.
- Never commit the paid PDFs to this repo (it is public).
- Do not put the owner's name or email address into third-party forms without asking.
- A paid signal letter can fall under financial-promotion rules. This one is general
  research sent to everyone alike; keep it that way. Not legal advice: if it grows, the
  owner should ask a lawyer.
