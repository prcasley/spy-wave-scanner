# Handoff — $1 newsletter launch

Written 10 Dec 2026 for the next agent (running on the owner's computer, with their
logged-in Chrome). Goal: first paid subscriber by Sunday 13 Dec 2026.

## Where things stand

- Sales page: `docs/umbra/index.html`. Built and checked at phone/tablet/desktop widths.
  Goes live at `https://prcasley.github.io/spy-wave-scanner/umbra/` once PR #5
  (`claude/sharp-fermi-f0fzat` -> `main`) is merged. **Not merged yet.**
- The subscribe button is **off** until a checkout link is set (step 3).
- Free sample issue is in `docs/umbra/`. The two paid books are **not** in the repo
  (it is public). Rebuild them with the commands in `README.md`.
- The owner rejected the name "UMBRA". Rename first (step 1).

## Decisions the owner still has to make — ask, do not guess

1. **Name.** Research recommendation: **Swing Scorecard**. Alternatives: Graded Setups,
   The Loss Column. Trademark, domain and handle availability were NOT checked.
2. **Renewal price.** Page says $5/month as a placeholder. Market norm is $17–$97.
3. **Platform.** Whop (closest buyer match, ~3% fee) or Substack (best newsletter
   discovery; $1 first month unverified) for the subscription. Gumroad handles $1 first
   month + recurring + file delivery in one place and is the simplest.

## Steps, in order

1. **Rename.** Replace "UMBRA" / "UMBRA Weekly" / "UMBRA Research" in
   `docs/umbra/index.html`, `weekly_t.html`, `template2.html`, `build_journal.py`,
   `build2.py`, `build_weekly.py`, and the PDF filenames in `render.js`. Consider
   renaming the `docs/umbra/` folder (it is the public URL) and update `CLAUDE.md`.
   Keep the dark terminal look in `DESIGN.md`; only the name changes.
2. **Re-export.** Run the three build commands in `README.md`; check `overflow` is empty.
   Copy the new sample issue into the site folder. Regenerate the page images in
   `docs/umbra/img/` (screenshots of `.page` elements, saved as WebP, same filenames).
3. **Checkout.** On the chosen platform create a membership: $1 first month, then the
   renewal price; attach the playbook and journal PDFs as files every member gets.
   The owner must create the account and enter payout details themselves.
   Then set `SUBSCRIBE_URL` and `RENEWAL_PRICE` at the bottom of `docs/umbra/index.html`.
4. **Publish.** Run `pytest tests/ --ignore=tests/test_api.py`, commit, push to
   `claude/sharp-fermi-f0fzat`, ask the owner to merge PR #5, confirm the live page
   loads and the button opens checkout.
5. **Reddit post** (owner's account, in their Chrome). See rules below.

## Reddit post

Show the owner the exact text and subreddit and get a yes before posting. One post per
subreddit. No promotional comments on other people's threads.

- Read each subreddit's rules first. r/investing bans self-promotion outright. The rules
  for r/swingtrading and r/Daytrading were not retrieved; check them, and message the
  mods if self-promotion needs permission.
- Lead with the data, say plainly that it is the poster's own project, and put the link
  in a comment or profile only if the rules allow it.

Title: `I backtested 112 chart patterns on 503 S&P 500 stocks (4.29M trades). 67% show no edge after costs.`

Body (edit to taste, keep the numbers):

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

## Numbers you may quote (all checked against `data/ledger.csv` and `docs/patterns/validation/`)

| Fact | Value |
|---|---|
| Backtest | 503 tickers, 4,289,088 trades, validated 6 Dec 2026 |
| Verdicts (319) | Confirmed 74 (all long), Promising 13, Watchlist 14, Faded 7, Costs kill it 3, No edge 199, Too few 9 |
| Live, closed signals | 2,121 |
| Confirmed setups, live | 201 closed, 11% hit target, −0.77R avg |
| No-edge setups, live | 1,805 closed, 39%, +0.07R |
| Stocks long / short, live | 697, 28%, −0.27R / 727, 50%, +0.34R |
| This week's issue | 76 signals: 6 Confirmed, 3 Promising, 1 Faded, 66 No edge |

## Hard rules

- Never promise profits or say the picks win. The live record for the top-rated setups
  is negative. A refund guarantee is fine; a performance guarantee is not.
- Always show the renewal price next to the $1.
- Keep the "educational research, not advice" line on every page and issue.
- No names, characters or art from existing franchises.
- Never commit the paid PDFs to this repo.
- Do not put the owner's email address or name into third-party forms without asking.
