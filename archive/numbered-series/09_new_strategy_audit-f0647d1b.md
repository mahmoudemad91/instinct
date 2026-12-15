# A second strategy for the 60-day challenge: research coverage audit, shortlist, specifications, cost, recommendation

**Correction, 8 December 2026.** The filtered book's 2005-2025 row and the size arithmetic below
were computed on an earlier build. Corrected in place: 3,596 trades, +0.412R per trade, daily sd
1.7366R, Sharpe 2.47, 0.117% of equity per day at the ceiling, 2.7x the requirement. Nothing in
this audit's verdict changes.

Commissioned 8 Dec 2026 (Telegram 79031337, 79031351). Planning document only.
No candidate has been backtested, and nothing has been run through the harness. The one
calculation in here is a requirement calculation on Strategy A's own daily returns with a
synthetic second book, used to set the bar a candidate has to clear. It contains no candidate
data.

---

## 0. The two numbers everything is judged on

**Baseline, stated twice on purpose.** Your section 1 quotes the unfiltered twenty-one-year
book. The trading baseline for every benchmark in section 6 of your spec is the filtered book
(prior-day range above 0.9074), which is what the challenge work actually trades. Both are in
the table so the two conventions cannot meet in one column by accident.

| book | sample | trades | net R/trade | daily Sharpe (report convention) | daily Sharpe (business-day calendar) | annualised per-trade |
|---|---|---|---|---|---|---|
| unfiltered ORB | 2005-2025 | 10,375 pair-days | +0.0608 | 0.73 | 0.73 (day-clustered t 3.40) | n/a |
| filtered ORB | 2015-2024 | 1,519 | +0.499 | 4.09 | 2.58 | 3.03 |
| filtered ORB | 2005-2025 | 3,596 | +0.412 | n/a | 2.47 | n/a |

The filtered book trades 165 times a year. Its daily mean is 0.270R with a daily sd of 1.7366R
over 2005-2025, which at 0.75% per sd is 0.117% of equity per day. Over the 43 business days in
a 60-calendar-day window that is 4.7%, against the 13.4% the two phases need (8% then 5%). The
requirement is 0.312% a day, which is **2.7x** the book's average day on the full sample and
**2.6x** on the 2015-2024 sample (0.122% a day, using that sample's own daily sd of 1.7860R).
The 2.5x figure in your brief sits just under the 2015-2024 number, and the difference is only
which sample and which sd the average is divided by.

**The bar for a second book.** At the fixed 0.75% ceiling, combining two books at optimal
weights gives a portfolio Sharpe of sqrt(S_A^2 + S_B^2 + 2*rho*S_A*S_B). With A at 2.29, an
uncorrelated second book adds almost nothing until its own daily Sharpe approaches A's. I
measured it: A's real daily series 2005-2025, 251 start months, the same challenge rules
(8% then 5%, 3% daily on the day's opening balance, static -10%, 43 business days), second book
built by resampling A's own daily shape to a target Sharpe, weights proportional to Sharpe.

| second book daily Sharpe | rho 0.0 | rho 0.3 | combined Sharpe at rho 0 |
|---|---|---|---|
| 0.5 | 11.2% | 11.6% | 2.34 |
| 1.0 | 11.6% | 9.2% | 2.50 |
| 1.5 | 12.0% | 9.6% | 2.73 |
| 2.0 | 13.1% | 11.6% | 3.04 |
| 3.0 | 17.5% | 15.5% | 3.77 |
| 4.0 | 21.5% | 24.3% | 4.61 |
| A alone | 11.6% | | 2.29 |

251 starts, so a single cell is worth about +-3 points; read the shape, not the cells. The
shape says: **a candidate needs a daily Sharpe of roughly 3, at a correlation below 0.3, to move
the 60-day pass probability from 11.6% into the high teens.** Every family this project has
measured lands between 0.06 and 0.9 on that scale (IBS 0.24-0.36, carry 0.06-0.64,
cross-sectional momentum 0.03-0.30, 52-week 0.37, time-series trend 0.06-0.39). The filtered
ORB at 2.29 is the outlier of the whole record.

That is the honest bar, and it is the ranking criterion used in section B: not "is it
profitable", but "could this mechanism plausibly produce a Sharpe near 3 that is independent of
A". Nothing in the audit comes close, which is why the shortlist is short.

---

## A. Research coverage audit

### A.1 What the audit was built from

| source | coverage | size |
|---|---|---|
| `trial_ledger.csv` | every rule tested by this agent, wins and losses | 418 rows, 40 spec ids, T001-T418 |
| `ledger_results.csv` | the scored cells behind those rules | 533 rows |
| `08_findings.md` | Orders 1-40, including the winter diagnostic and the exit study | 1,357 lines |
| harness handoff (`bundle1/harness/harness/HANDOFF.md`) | the intraday and cross-family record from the range-break work | 47 rounds, 969 lines |
| Order 40 M1 work | GBPUSD and GBPJPY minute paths 2005-2025, 10,157 pair-day paths | validated to 0.99988 correlation against the live trade list |

One bookkeeping note: your item 9 refers to a 588-cell grid of 33 instruments by 6 windows by
4 mechanisms. No file in the record is named that way. The fixed-window intraday families it
describes are in the harness rounds 14, 15, 16, 25, 27 and 32 and in my S27a/S27b (45 rows).
The audit treats your item as covering all of those, which is the conservative reading: it
attributes more to the fixed-window grid, not less.

### A.2 The audit table

"Worth investigating" is judged against the bar in section 0, not against standalone
profitability.

| candidate mechanism | previously tested? | related rejected experiment | what is genuinely different | worth investigating? |
|---|---|---|---|---|
| Path-dependent intraday behaviour: the morning's shape predicts the afternoon | yes, in effect | S27a 40 cells of session range breakout; S39 controls on stop distance and entry delay; harness rounds 32 (9/21 MA cross, 96 cells) and 38 (anticipation vs confirmation, 72 cells) | a path statistic such as the efficiency ratio is not a window-by-mechanism cell, but every tradable version of it is "the London move continues", which is A's own hypothesis with a different trigger | **no: rename of A** |
| Liquidity sweep followed by acceptance or rejection | partly: hold rates counted, never built as a book | harness round 35 counted hold rates of a swept Asian level on index proxies (9 cells, London-New York gap 1-2 points, under the bar); S3 failed-breakout fade at daily scale (dead once tiny stops are rejected); the cable fades of the range break (gross -0.11 to -0.13R, t -4.3 and -6.9) and of the first touch (gross -0.03 to -0.10R, t -1.0 to -1.6) | a two-stage trigger: the level must be traded through and then reclaimed on a minute close. The tested versions enter on the first touch, which is a different event, and none of them was built as a book on GBP | **yes: candidate 1** |
| Failed auction and recovery after crossing a session extreme (daily scale) | yes, three times | S3 (16 rows, dead), S4 (8 rows, dead), harness round 47 (gold prior-day fill killed by its own null: +0.092R against a null of +0.092R), harness round 14 record correction | nothing: the daily-extreme version has been killed by three independent tests, and round 47 showed the apparent edge is the arithmetic of a widened day measured against a narrower prior day | **no: repetition** |
| Market microstructure and executable-price behaviour | not tested, and not testable on the data held | harness round 14/25 note: HistData M1 volume is all zeros; the 22:00 UTC rollover bid step (-1.66bp cable, -2.62 GBPJPY, -3.36 AUDNZD) was found and ruled out as a tradable artifact | the mechanism is real but the measurement needs a bid/ask tick series, which the record does not have | **no: data-blocked** |
| Conditional execution on spread, volatility and liquidity | volatility conditioning yes, spread conditioning impossible | S38 (19 rows of prior-range regime conditioning), S39 (23 rows of stop-distance, entry-delay and prior-range quintiles), harness selgate.py (both-extremes selection gate) | a spread-conditional filter would be new in kind, but HistData is bid-only, so there is no historical spread to condition on. It would also be a filter on A, not a second book | **no: data-blocked, and the wrong shape for the objective** |
| Round-number and big-figure barrier interaction | never tested anywhere in the record | none. The only "barrier" references are option-pricing arithmetic | a level effect on a fixed, pre-specified price grid, independent of any time window | **yes: candidate 2** |
| Harmonic and geometric pattern families (Gartley, ABCD) | never tested, and ranked last when previously offered | harness round 40b ranked it fifth of five (24 cells) and it was never run | nothing that helps: the ratio space is continuous, so the multiple-testing cost is unbounded relative to any plausible effect | **no: unbounded parameter space** |
| Cross-asset intraday lead-lag (FX to index) | no | harness round 14 killed index overnight and pre-FOMC as a feed artifact, not on edge | genuinely different in kind | **no: index M1 not held, and the feed's artifacts are the reason those families died** |
| Correlation spreads at intraday frequency | tested at daily frequency | harness round 41 test 2: 91 relationships, 51 positions held at once, 516R drawdown, 0.0% funded at drawdown-matched size, 73% of the P&L from CHF relationships and the SNB peg | horizon and position count would differ | **no: the failure was structural (position count, one-event concentration), not horizon-specific** |
| Overnight and session drift, weekend gap | yes | S5 (9 rows), S6 (3 rows), harness rounds on cable drift (gross +2.32bp t 4.30, net +0.63bp t 1.16), the rollover artifact, weekend gap fade never rebuilt | nothing | **no: repetition** |
| Trend, cross-sectional momentum, carry, 52-week proximity, reversion | yes | S1, S2, S15, S23, S30-S37, S01, S11, S12, S14b (about 150 rows) | nothing | **no: repetition** |
| Event windows (NFP, FOMC, CPI) | yes | S8 blocked for want of a release calendar; harness round 41 test 3: NFP fade -0.019R, FOMC fade -0.073R t -2.67 with the sign the wrong way | nothing | **no: repetition** |
| Seasonal and calendar conditioning of A | yes | S9 month-end flow, S39 calendar clustering, Order 40 seasonal cut (11.6% either way, and it cost money 2005-2019) | nothing | **no: repetition** |
| Exit and sizing variants of A | yes | Order 40: V1, V2, V3 (V1 +0.073R in the frozen block, no change to the pass probability; V2 and V3 negative everywhere), buffer sizing | nothing | **no: closed by Order 40** |

Two of fifteen mechanisms survive the audit, five are repetitions of rejected work, four are
blocked by the data, and four are closed by earlier orders.

### A.3 Apparent gaps that are actually repetitions

These are the four that look new and are not, in the order they are most likely to be proposed
again:

1. **"Liquidity sweep" as a first-touch entry.** That is S3/S4 at daily scale and the cable
   intraday fades, and both are dead. The only version that is not a repetition is
   the two-stage one: through the level, then back inside on a close.
2. **"Path-dependent" anything that ends up trading the London move.** That is A. The path
   statistic changes the trigger, not the bet, and the correlation with A would be near one.
3. **"Conditional execution on volatility" as a new strategy.** S38 and S39 already condition
   the ORB on prior-day range, stop distance and entry delay. A new conditioning variable on
   the same book is a filter, and your item 8 records forty of those already tested.
4. **"Failed auction at a session extreme" at daily scale.** S3, S4 and round 47 killed it three
   times, and round 47 explained why it looks positive: on a day whose range expands, the close
   sits beyond the prior extreme on a martingale, so entering at the extreme books half the
   expansion. Any level rule has to pass that null before it is believed.

### A.4 What the coverage does not reach

| limit | consequence for this assignment |
|---|---|
| no bid/ask history, HistData is bid-only | areas 4 and 5 of your section 4 cannot be tested at all, and every cost model in the record is a constant per pair (0.62bp GBPUSD, 0.89bp GBPJPY all-in round turn) |
| M1 volume is all zeros | no order-flow, no volume filter, no delta. The record's one attempt used a range proxy |
| 2026 is not issued by the source | independent confirmation is calendar 2025 only |
| 2023 is 55% complete for both pairs | any candidate leaning on those months inherits a GBPJPY selection bias (kept days +0.246R against dropped -0.247R) |
| intraday data on hand is GBPUSD and GBPJPY only, 2005-2025 | a candidate on any other instrument needs a fresh pull (HistData, one file per pair-year) |
| no dated trade list for cointegration, session effects, calendar and turn-of-month flows, weekend gap fade, cross-sectional momentum | those are "tested at aggregate level, not rebuilt". They are counted as tested, which is the conservative reading |

---

## B. Ranked shortlist

Ranked by the probability of improving the combined 60-day pass probability, which in practice
means ranked by the probability of a daily Sharpe near 3 at a correlation below 0.3. Both
candidates are time-disjoint from A by construction: A trades 08:00-16:00 Europe/London, and
both candidates trade 16:00-21:00. That is the only route to a low correlation that does not
depend on hoping.

**1. London-extreme sweep and reclaim, traded in the New York overlap (GBPUSD, GBPJPY).**
The only untested mechanism in the record whose independence from A is structural rather than
hoped for, and the only one whose mechanism is supported by this project's own path data: the
filtered book gives back 1.21-1.38R after its peak in every era, so extension beyond a session
extreme does not persist. Prior: against. Both adjacent tests fade the wrong side of this
mechanism and both are negative, which is exactly why the two-stage definition has to carry the
whole case.

**2. Big-figure barrier rejection in the same window (GBPUSD, GBPJPY).**
Never tested. The mechanism is dealer hedging and option barriers at round strikes, which is a
real microstructure effect in FX and is measurable without bid/ask because the figure grid is
fixed in price, not in time. Prior: unknown but small in magnitude, and the placebo-grid control
makes it cheap to kill.

**Rejected as a third: harmonic and geometric pattern families.** Never tested, and I am not
proposing to. The ratio space is continuous and the cell count is unbounded, so the multiple-
testing correction would swamp any effect smaller than the whole book, and there is no
mechanism story beyond pattern recognition being self-fulfilling.

I am not padding the list to three. Two candidates qualify, one does not.

---

## C. Detailed research specification

### C.1 Candidate 1: London-extreme sweep and reclaim

1. **Hypothesis.** When price trades beyond the London session extreme in the New York overlap
   and fails to hold there, the extension is exhausted and price reverts toward the London
   range's centre. The bet is that the overshoot is transient.
2. **Why the mechanism should exist.** Stop orders and intraday breakout systems sit within a
   few pips beyond a session extreme, and their execution produces a transient overshoot that
   decays once the resting flow is filled. The behavioural version is the failed auction: no
   acceptance beyond the level means no new value was established. The project's own evidence
   supports the premise: the filtered book's MFE is 1.56-2.08R and it gives back 1.21-1.38R
   after the peak in every era, and November-December's decay is a failure of extension, not of
   the opening range.
3. **Instruments and sessions.** GBPUSD and GBPJPY. Signal window 16:00-19:00 Europe/London.
   Hard flat by 21:00 London. No position may be open before 16:00, which is A's exit time.
4. **Signal definition.** Let H and L be the highest high and lowest low of 08:00-16:00 London.
   Let ATR15 be the 14-bar average true range on 15-minute bars, measured at 16:00. Upside
   event: the first minute t in the window with high[t] >= H + k*ATR15, where k is 0.10, 0.25 or
   0.50 (three pre-declared cells, not a grid search). Confirmation: a minute close back below H
   within 15 minutes of t. The signal fires at that close. The downside is the mirror image at
   L - k*ATR15.
5. **Decision timestamp and information set.** At the close of the confirming minute. Everything
   used (H, L, ATR15 at 16:00, the minute path to that point) is available at that instant. No
   future bar enters the signal.
6. **Executable entry.** Market at the next minute's open. If that open is already beyond
   H + k*ATR15 + 0.1*ATR15, the trade is skipped rather than filled at a price the signal did
   not imply.
7. **Stop and exit.** Stop at the sweep extreme plus 0.25*ATR15. R is entry to stop. Target:
   the London range midpoint. Time exit 21:00 London. Stop checked before target inside a
   minute, conservatively.
8. **Maximum holding period.** Five hours, hard, which is the length of the window.
9. **Expected number of trades.** The frequency is an output, not an assumption. If 10-15% of
   sessions produce a qualifying sweep, that is 25-38 trades a year per pair, 50-75 for the
   book. If it comes out below 15 a year per pair, the book is too thin to matter and that is
   itself the answer.
10. **Cost structure.** 0.62bp GBPUSD and 0.89bp GBPJPY all-in round turn, which against a
    20-30bp stop is 2-4.5% of R. Two-leg exits are not used, so no half-turn is paid.
11. **Why it might complement A.** It cannot overlap A in time: A is flat by 16:00 and this
    starts at 16:00. Same-day correlation with A should be near zero by construction, which is
    the property that matters under a combined 0.75% cap. Its losing days should be A's winning
    days if the mechanism is what I think it is, because it is paid when extension fails and A
    is paid when it succeeds.
12. **What would falsify it.** Any of: net expectancy at or below zero in development
    2005-2014; failure of the null gate (the same rule run on bars whose shapes are chained and
    whose order is shuffled, as round 47 did for the gold rule, must not reproduce the result);
    no improvement over a matched random-entry control in the same window with the same holding
    time and stop distance; negative validation or frozen blocks; daily correlation with A above
    0.3; or the whole result sitting in fewer than five years.

### C.2 Candidate 2: big-figure barrier rejection

1. **Hypothesis.** Price that tests a round figure and fails to hold beyond it reverts, because
   option barriers and dealer hedging concentrate flow at those strikes.
2. **Why the mechanism should exist.** Barrier options are struck at round figures, dealers
   hedge them as spot approaches, and stops cluster there too. The effect should be strongest
   when the test happens in thin liquidity, which is why the window is the late New York
   afternoon.
3. **Instruments and sessions.** GBPUSD (figures at 0.0100, half-figures at 0.0050) and GBPJPY
   (1.00 and 0.50). Same window, 16:00-21:00 London.
4. **Signal definition.** Let F be the figure grid. Upside event: the first minute in the window
   that trades within d pips below F, touches F, and then closes more than d pips back below F
   within 15 minutes, with d fixed at 3 pips GBPUSD and 5 pips GBPJPY. The signal fires at that
   close. The downside is the mirror at the next figure below.
5. **Decision timestamp and information set.** At the confirming minute close. The grid is fixed
   in advance from the instrument's price scale, not fitted.
6. **Executable entry.** Market at the next minute's open, skipped if it has already moved more
   than 0.1*ATR15 back toward the figure.
7. **Stop and exit.** Stop 0.25*ATR15 beyond the touched figure. Target: half the distance to the
   previous figure, or 21:00 London, whichever comes first.
8. **Maximum holding period.** Five hours, hard.
9. **Expected number of trades.** To be measured. If it is 1-3 touches a week per pair the book
   is 50-150 trades a year; if it is fewer than 30, it cannot carry the objective.
10. **Cost structure.** As candidate 1. This is the candidate most exposed to cost: a 3-5 pip
    trigger against a 0.62-0.89bp round turn leaves very little room.
11. **Why it might complement A.** Same structural reason: different window, so no simultaneous
    exposure, and the mechanism is a level effect rather than a momentum effect.
12. **What would falsify it.** Net expectancy at or below zero in development; **the placebo
    grid**: the identical rule run on figures displaced by 30 pips must be materially worse,
    otherwise what is being measured is not a barrier effect; failure of the chained-shape null;
    concentration in one year; or a frequency too low to trade.

---

## D. Estimated research cost

| item | candidate 1 | candidate 2 |
|---|---|---|
| data | none: GBPUSD and GBPJPY M1 2005-2025 already held and validated | none, same |
| new data if extended to four pairs | 2 pairs x 21 years = 42 more files, about 140MB, one pull plus prep and a coverage audit | same |
| compute | minute-path state machine over 10,157 pair-day paths; seconds per pass, the same engine as Order 40 | identical |
| cells before the bar applies | 2 pairs x 3 sweep depths x 3 exit variants = 18, plus 2 null arms | 2 pairs x 2 figure sets x 2 exits = 8, plus the placebo grid |
| bar for 18 cells | t about 3.0 at the project convention, on the frozen block, plus the null gate | t about 2.8, plus the placebo grid |
| wall-clock | one working day for the build, the run and the write-up | the same |
| his cost | the review time, and the risk of a fourth dead end on the record | the same |

Both are cheap in data and compute. The real cost is the one your section 8 warns about: another
family on the pile, and another correction for the whole project's trials.

---

## E. Recommendation

**Proceed with candidate 1, the London-extreme sweep and reclaim, on GBPUSD and GBPJPY, with the
falsifiers in C.1.12 written into the pre-registration before the first run.**

The reasons are narrow and I want them read as narrowly as they are meant. It is the only
mechanism in the audit that is both genuinely untested as a book and structurally independent of
A, and its premise is supported by this project's own path measurements rather than by a story.
It is also the only one whose failure would teach something usable: if a two-stage rejection at a
session extreme is worthless after costs on the pair set where we have the best data, then the
intraday reversal family is closed with evidence, not by assertion.

Three things he should have in front of him when he decides:

1. **The prior is against it.** Both adjacent tests point the other way on cable: fading the
   first touch of the range edge is -0.03 to -0.10R (t -1.0 to -1.6) and fading the break is
   -0.11 to -0.13R (t -4.3 to -6.9). The two-stage
   definition is the whole reason this is not a repetition, and if the reclaim condition adds
   nothing the result will be the same negative number with a smaller sample.
2. **The bar is far above anything measured here.** A candidate needs a daily Sharpe near 3 at a
   correlation below 0.3 to move 11.6% into the high teens. Nothing in 418 ledger rows and 47
   harness rounds has come within a factor of three of that except the filtered ORB itself. The
   honest expected outcome of testing candidate 1 is a clean negative.
3. **The ceiling is the binding constraint, as a measurement.** At 0.75%/sd, 88.4% of challenge
   paths are still open at day 60 with no loss limit breached, and the daily and static limits
   kill 0.0% of attempts. The 13.4% target needs 2.6-2.7x the book's daily return. No exit rule
   and no second book below a Sharpe of about 3 changes that arithmetic. That is not a
   recommendation to raise the ceiling; it is the reason the objective is hard to reach by
   adding strategies, and he has now been told it four times because it keeps being the answer.

If he would rather not spend on a low-prior test, then **stop searching** is the defensible
alternative on this same evidence, and I would not argue against it. What I would not do is
propose a third candidate to fill the space.

### What I would need from him

Nothing to start candidate 1. Two things would change the plan: if he wants the candidate tested
on more than two pairs, that is a data pull and a wider bar; and if he wants the spread-
conditional work in section A.4, that needs a bid/ask tick source, which is a separate
commission with its own data cost.
