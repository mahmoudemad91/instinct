# Method notes: the setup sweep

Living document. Rules here bind every row in trial_ledger.csv from T535 onward, and apply
retrospectively to anything that survived validation.

## 1. Drawdown before mean
Per-trade expectancy is not the deciding number. The shape of the loss is. Every candidate that
survives validation is reported with, on one line:
  n, net R per trade, total R, max drawdown in R, drawdown as a % of account at 0.75% risk a trade,
  the risk per trade that keeps a 10% drawdown limit, return-to-drawdown, and the annualised return
  at that risk.
Three numbers looked like findings on 9 Dec until their drawdown was computed: the yen book twice
and the unfiltered cable arm once.

## 2. A rule that removes trades is a filter
Any coverage, data-quality, minimum-bar, holiday or session rule that can remove a trade is a filter.
It is stated before the run, with the count it removes and the net of what it removes. It does not get
applied silently as plumbing. (Learned from the 470-of-480-bar skip on the yen arm, which was
excluding 119 losing trades and flattering the mean by 0.016R.)

## 3. One preregistered spec per idea
Written before the run: entry, exit, stop, session, filter, parameter grid, split. Tune on training
only, headline the validation number, one parameter set per idea, no re-tuning after seeing
validation. A second cut or a second variant is a second test with its own count, not a ladder.

## 4. The count is the correction
Every idea tested gets a row, including the dead ones and the ones rejected by the pre-screen. The
pre-screen: an idea whose expected move is under about three times its own round turn on its own
instrument gets a row with the ratio shown and no run.

## 5. Harness checks, every time
- Target tested on the favourable extreme of the bar, stop on the adverse extreme.
- Forward walk starts at signal close + 300s; no credit for a target reached after the stop.
- Fill at the level or worse, never better.
- Exit mix printed by side; mirror arms checked to be exact mirrors.
- Any new panel: verify its frame and stamp convention before trusting a result. Friday last bar
  prints NY 16:59 in both January and July; the session window is 08:00-16:00Z in January and
  07:00-15:00Z in July for a London 08:00-16:00 session.

## Survivors as of 9 Dec 2026, 02:35, validation 2016-2025, one trade a day
| arm | n | net R | total R | max DD | DD at 0.75% | risk for 10% | ret/DD | %/yr at that risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cable gated prior_R>0.9074 | 724 | +0.5508 | +398.8 | -23.1 | 17.3% | 0.43% | 17.3 | 17.3 |
| cable unfiltered | 2459 | +0.0581 | +142.8 | -50.6 | 37.9% | 0.20% | 2.8 | 2.8 |
| USDJPY unfiltered | 2571 | +0.1072 | +275.7 | -45.3 | 34.0% | 0.22% | 6.1 | 6.1 |
| GBPJPY unfiltered | 2571 | +0.0734 | +188.8 | -29.2 | 21.9% | 0.34% | 6.5 | 6.5 |
| cable 30m unfiltered | 2467 | +0.1070 | +264.0 | -38.6 | 28.9% | 0.26% | 6.8 | 6.9 |

The table says the gate is the asset: on cable it is worth 17.3 against 2.8 unfiltered, more than
everything else found tonight combined. No arm here is an upgrade to the live book.
