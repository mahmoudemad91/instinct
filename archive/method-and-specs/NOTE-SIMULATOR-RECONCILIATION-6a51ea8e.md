# Note: the two account simulators, reconciled on the same trade file

13 December 2026. Ledger row T1209. Book: four cells, NSXUSD A3 trailed, XAUUSD A2, A3 and B1 trailed. Window: 60 blocks of 60 calendar days from 1 January 2016. Rules: scenario S1, fresh phase 2 at the initial balance, both floors at 4,500, both targets as a percentage of the initial size.

## 1. The result

The verified engine and my independent re-implementation of the same rules agree on the outcome of every block, in every configuration, under two different adverse-excursion assumptions. 720 block outcomes, zero disagreements.

My engine as written in 08 does not agree, because it books profit at the exit date and measures the daily limit from the phase's initial balance. Those conventions account for every disagreement.

| risk | daily | verified pass / breach / open | my 08 engine | blocks disagreeing |
|---|---|---|---|---|
| 0.25 pct | 3 pct | 7 / 1 / 52 | 6 / 1 / 53 | 3 of 60 |
| 0.25 pct | 5 pct | 7 / 1 / 52 | 6 / 1 / 53 | 3 of 60 |
| 0.50 pct | 3 pct | 21 / 18 / 21 | 19 / 20 / 21 | 5 of 60 |
| 0.50 pct | 5 pct | 21 / 18 / 21 | 20 / 19 / 21 | 4 of 60 |
| 1.00 pct | 3 pct | 20 / 40 / 0 | 11 / 49 / 0 | 11 of 60 |
| 1.00 pct | 5 pct | 22 / 38 / 0 | 19 / 41 / 0 | 5 of 60 |

Minimum-trading-days disqualifications: zero in every cell, both variants.

## 2. Every block where the two engines disagree

| risk | daily | blocks | blocks, engine outcome verified then mine |
|---|---|---|---|
| 0.25 pct | both | 3 | 2021-08-05 open then pass; 2024-09-18 pass then open; 2025-09-13 pass then open |
| 0.50 pct | 3 pct | 5 | 2016-12-29 breach then open; 2019-04-18 open then breach; 2021-08-05 pass then breach; 2022-07-31 open then breach; 2025-03-17 pass then open |
| 0.50 pct | 5 pct | 4 | 2016-12-29 breach then open; 2019-04-18 open then breach; 2022-07-31 open then breach; 2025-03-17 pass then open |
| 1.00 pct | 3 pct | 11 | 2016-01-04 pass then breach; 2017-02-27 breach then pass; 2017-12-24 pass then breach; 2019-12-14 pass then breach; 2020-08-10 pass then breach; and six more |
| 1.00 pct | 5 pct | 5 | 2017-02-27 breach then pass; 2021-02-06 pass then breach; 2021-08-05 pass then breach; 2022-04-02 pass then breach; 2025-07-15 pass then breach |

The disagreements run in both directions, which is the signature of a timing convention rather than a bias in one engine.

## 3. Which rule each disagreement turns on

I isolated the cause with a third runner, which implements the verified rules with three conventions changed to match the verified engine and nothing else:

1. **Profit is booked on the entry day, not the exit day.** The verified engine has no notion of an open position: a trade's result lands on the day it opens. My engine carries the position across days and books at the exit, which shifts when equity crosses the target and therefore which trades fall into the phase-2 window. This is the largest single cause.
2. **The daily baseline is the day's opening balance, not the phase's initial balance.** I had written the higher of the phase initial and the day's opening equity. The rule is the higher of opening balance and opening equity at midnight, both of which are the day's opening values. Using the phase initial makes the daily floor too low when equity is above the initial and too high when it is below.
3. **Phase 2 starts the day after phase 1 passes.** My engine reset the balance to 5,000 and continued on the same day.

With those three changed and nothing else, the third runner reproduces the verified engine exactly: 0 disagreements in 720 block outcomes, every risk level, both daily variants, both adverse-excursion assumptions.

## 4. The floating-drawdown rule cannot be tested on the real trades

The verified engine tests the static floor and the daily limit against the worst point inside each trade, using an adverse excursion in R. The audit pack does not contain one: it stores the risk distance in basis points and the result in R, and its README states that entry, stop and exit prices were not stored. Every run in section 1 therefore used an adverse excursion of zero, so the floating check never binds and the comparison above tests the closing-balance rules only.

To size what is missing I re-ran both engines with a declared adverse excursion: 1.0R on every trade that ended at the stop, and the smaller of 0.6R and the eventual loss otherwise. Both engines still agreed to the block, and the outcomes moved:

| risk | daily | pass, no excursion | pass, declared | breach, no excursion | breach, declared |
|---|---|---|---|---|---|
| 0.25 pct | 3 pct | 7 | 7 | 1 | 1 |
| 0.50 pct | 3 pct | 21 | 21 | 18 | 18 |
| 1.00 pct | 3 pct | 20 | 8 | 40 | 52 |
| 1.00 pct | 5 pct | 22 | 22 | 38 | 38 |

The floating rule changes nothing at a quarter or a half percent per trade and changes the outcome by 12 blocks in 60 at one percent. The excursion figure is a declared assumption, not a measurement, and it is the one number here that a re-run of engine5 could replace with a measurement.

## 5. What this establishes, and what it does not

It establishes that the verified engine and an independent implementation of the same rules agree to the block on the real four-cell trades, and that the differences between the verified engine and the simulator in 08 are fully explained by three declared conventions rather than by a defect in either.

It does not establish the floating-drawdown result, because the trade files do not carry the adverse excursion. Until engine5 is re-run with that field stored, the honest statement is that the account rules are reconciled at closing balances and untested at floating equity.

The verified engine's own published figures, 70.5 percent pass at a 60-day ratio of 2.0 and 93 percent at 3.0, were produced on a parametric stream with an assumed trade shape, not on this book. They are a statement about the rule set, not about the programme's trades, and should be quoted as such.

## 6. What 08 should say instead

Section 3a of 08 quotes my engine's four-cell rows. They should be replaced with the verified engine's, which are the authoritative figures for the four-cell book:

| book | window | risk per trade | pass | breach | still open |
|---|---|---|---|---|---|
| four cells | decade, 60 blocks | 0.25 pct | 7 | 1 | 52 |
| four cells | decade | 0.50 pct | 21 | 18 | 21 |
| four cells | decade | 1.00 pct | 20 | 40 | 0 |

The clean-six and all-eight rows in 08 have not been run through the verified engine and remain my engine's figures. They should be labelled as such.
