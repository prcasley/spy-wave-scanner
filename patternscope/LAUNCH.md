> **Out of date.** This kit was for the earlier pay-what-you-want report card. The current plan is the $1 newsletter: see `patternscope/newsletter/HANDOFF.md`.

# Pattern Report Card — launch kit

The product: a pay-what-you-want report built from the weekly S&P 500 validation.
Free page: `https://prcasley.github.io/spy-wave-scanner/patterns/report-card.html`
Full report (where buyers land after paying): `.../patterns/report-card-full.html`

## How it runs itself

1. `validate.yml` re-tests every pattern on the S&P 500 each Sunday.
2. `patterns.yml` rebuilds both report pages every weekday after the close and deploys them.
3. The checkout link sends the buyer straight to the full report. Nothing to fulfil by hand.

## One-time setup (the only manual part)

1. **Checkout link.** Stripe → Payment Links → New → "Customers choose what to pay".
   Minimum $2, suggested $5 (Stripe keeps 2.9% + $0.30, so $1 gross nets $0.67 and $2 nets $1.64).
   After payment → "Don't show confirmation page" → redirect to the full-report URL above.
   No Stripe account? A Ko-fi or Gumroad pay-what-you-want item works too: upload `Pattern-Report-Card.pdf` as the file.
2. **Switch the button on.** Repo → Settings → Secrets and variables → Actions → Variables →
   `PATTERNSCOPE_PAY_URL` = the checkout link. Then Actions → PatternScope → Run workflow.
3. **Post.** Copy below. The findings go in the post itself; the link goes last.

The full report sits in a public repo, so this is an honesty box, not a paywall. The page says so.

## Posts

### Reddit — r/algotrading, r/Daytrading, r/swingtrading (one per day, not all at once)

**Title:** I backtested 112 chart patterns on all 503 S&P 500 stocks (4.3M trades). 67% show no edge, and not one bearish pattern survived.

I got tired of pattern cheat-sheets with no numbers, so I coded every pattern I could find (candlesticks, chart
patterns, indicator setups) and ran them on the whole S&P 500 on hourly, daily and weekly bars.

Rules: enter at the next bar's open, stop and target checked bar by bar (both in one bar = loss), commission and slippage
charged, results split into an older period and a held-back recent period, and a false-discovery-rate correction because
testing 319 pattern/timeframe combos will always turn up lucky ones.

What came out:

- 74 of 319 combos confirmed. 199 flat-out no edge. 7 worked historically and then stopped. 3 are killed by costs alone.
- Zero of 157 short setups passed. Shooting star, bearish engulfing, death cross, head & shoulders: all negative after costs on every timeframe.
- Timeframe matters more than the pattern. Confirmed: 1 of 108 on hourly, 27 of 106 on daily, 46 of 105 on weekly.
- Best on weekly: bullish RSI divergence (+0.42R per trade, 1,241 trades), ascending triangle breakouts (+0.41R, 1,435), bull flags (+0.39R, 3,720).
- Biggest samples, no edge: daily gap-and-go (142k trades, −0.07R), gap fills (−0.11R), NR7 and inside-bar breakdowns (−0.16R).

Caveats before anyone says it: the universe is current S&P members, so there is survivorship bias, and a long bull
market flatters every long setup. I read the result as "bearish patterns on large caps are a losing trade and intraday
patterns mostly don't survive costs", not "bull flags print money".

Code is open source. Summary page with the tables: <report-card URL>

### X / Threads

I backtested 112 chart patterns on every S&P 500 stock. 4.3M trades, costs included, out-of-sample checked.

67% show no edge.
0 of 157 bearish setups survived.
Hourly: 1 of 108 patterns confirmed. Weekly: 46 of 105.

Full tables, free: <report-card URL>

### Hacker News

**Show HN: I backtested 112 chart patterns on the S&P 500 – most have no edge**
<report-card URL> — first comment: the method paragraph and caveats from the Reddit post, plus the repo link.

## What to watch

Stripe dashboard for payments; GitHub → Insights → Traffic for visits. If a post gets views but no payments,
drop the suggested price before changing the copy.
