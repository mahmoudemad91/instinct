# Candidate B: XAUUSD M5 FVG retracement. The frozen specification.

Written 8 December 2026, 21:12 EET. **Nothing in this document has been run.** It is written to be
struck from before any performance test exists, and it is the only thing standing between the
candidate and a first run.

Revised 8 December 2026, 21:21 EET, in section 5 only: revision R1 records how the vendor's clock
actually behaves and the probe that settled it, gate 0 is added as the run's first job, and gate 7
records its result. No rule, parameter, judgement call or figure elsewhere in the document changed,
and the cost-per-R illustration in 4.10 stands exactly as written.

Read it as a contract, not a proposal. Every rule below is either his words, a measurement from the
record, an existing programme convention, or a judgement call. Judgement calls are tagged J1 to J21
and every one of them is listed with its alternative in section 10, so a strike is one line.

If an item is struck, the default stands until he says otherwise. A struck item is recorded in
section 12 with the time and the words used, and the specification is re-frozen at that point.

---

## 1. The data position, first, because it decides whether any of this can run

He asked for the specification before any performance test. The first question is not a rule, it is
whether M5 XAUUSD data of usable length exists at all. It does not exist in this environment today,
and no rule set changes that. Here is exactly what is held, what it can carry, and what it cannot.

**What is held now.**

| series | window | bars | can it carry an M5 study? |
|---|---|---|---|
| XAUUSD M15 (`xau_m15`, also `bundle1/XAUUSD_M15`) | 2020-01-01 23:00 UTC to 2025-12-31 00:45 UTC | 141,646 | **No.** M5 cannot be disaggregated from M15. |
| XAUUSD M1 (`xau_m1`) | 2025-01-03 to 2026-11-27 | 248,488 rows, 173,090 unique minutes | **No.** Mondays and Fridays only. |

The M15 file is structurally sound and it is not the problem: 92-bar sessions, a one-hour
maintenance break that moves with US DST, week open Sunday 22:00 UTC, median spread $0.208, median
ATR20 $2.45, realised vol 16% annualised. It is a good fifteen-minute series and it is simply the
wrong resolution.

The M1 file is the problem, and the record already established why on 7 December: 197 dates, only
Mondays and Fridays, 75,398 exact duplicate timestamps, spread exactly zero on 14.9% of rows, a
one-minute return sd of 4.43bps against an M15-implied 2.7, and no shared intraday path with the
M15 file (close-to-close changes on true fifteen-minute steps correlate -0.0065; the 0.78 pooled
figure is carried by the gap rows). Building M5 bars on that series and then studying five-minute
structure on it would be measuring the archive, not the market.

So the honest statement is: **there is no M5 XAUUSD series here, of any length.** Not a short one,
none.

**What a pull can carry.** The route that produced Strategy A's minute panel is the same route that
carries this: HistData XAU/USD M1, Generic ASCII, one archive per year. HistData publishes XAU/USD
from March 2009, so that route carries **2009-03 to the last complete month, about 17 years and
roughly 210 monthly starts**. It is bid-only, and its timestamps are EST with no daylight saving, so
they must be localised as a fixed UTC-5 and then converted, never localised as America/New_York.
That last point is the classic error on this vendor and it would shift every session boundary by an
hour for eight months a year.

**What that window cannot support, said plainly.**

- **No 2005-2008.** The vendor has no gold before March 2009. Candidate B cannot be tested on the
  same twenty-one years as Strategy A. It gets about seventeen.
- **A thinner comparison.** A's pass probabilities rest on 244 monthly starts and a bootstrap over
  21 start-year units. B would have about 210 starts and about 18 units. The interval will be wider
  and less stable than A's, and any B number quoted beside an A number has to say so.
- **No spread in the file.** HistData bars are bid only. Gold's spread has to be modelled from the
  measured FundingPips figures, which means every result is gross and net of a modelled cost, and
  the cost per R has to be reported before any expectancy (section 7).
- **Nothing about 2026.** The 2026 minute file is unusable, so the out-of-sample period ends at the
  last complete month of the pull, not today.

**The prerequisite, stated as a prerequisite (J1).** The first build step is the pull and its
quality gates (section 5). If the pull cannot be made, the family waits and this specification stays frozen
and unrun. No proxy, no substitution of M15, no synthetic bars, no interpolation. If M15 is ever
used, it is a different candidate and it will be labelled B-M15 and reported separately, never as
B.

---

## 2. The candidate as authorised

His words, restated: XAUUSD, M5 setup timeframe, H1 EMA 200 as a direction filter, longs only when
price is above the H1 EMA 200 and shorts only when below it, entry by limit order on an FVG
retracement, New York session only, and remaining positions closed at the end of the NY session.
Authorised at 21:09 on 8 December 2026 as a separate research family, on its own merits, not
combined with A.

Everything else in this document exists because those words do not yet determine a runnable rule.
Where his words do determine a rule, the rule is his and is marked HIS.

---

## 3. The frozen parameter set

One table, so a strike is a line number.

| # | Parameter | Value | Source |
|---|---|---|---|
| 1 | Instrument | XAUUSD, 1 lot = 100 oz | HIS |
| 2 | Setup timeframe | M5 bars, UTC clock boundaries, close-time stamped | HIS |
| 3 | Direction filter | H1 EMA 200 on H1 closes, last completed H1 bar only | HIS |
| 4 | EMA seed and smoothing | SMA of first 200 H1 closes, then alpha = 2/201 | J2 |
| 5 | Session | 08:00-17:00 America/New_York, mapped per date through the tz database | J3 |
| 6 | Formation cutoff | third bar of the gap closes at or before 16:30 ET | J4 |
| 7 | Order deadline | unfilled orders cancelled at 16:45 ET | J4 |
| 8 | Session exit | open of the 16:55 ET bar, or the last bar on an early close | J5 |
| 9 | FVG definition | three consecutive M5 bars, gap between bar t-2 and bar t | J6 |
| 10 | Minimum gap width | max(0.10 x ATR20(M5), 3 x one-way spread) | J7 |
| 11 | Entry level | 50% of the zone (consequent encroachment) | J8 |
| 12 | Stop | far edge of the zone minus a buffer of max(0.10 x ATR20, 2 x spread) | J9 |
| 13 | Profit target | none. Exit is the stop or the session close | J10 |
| 14 | Order life | until filled, invalidated, or 16:45 ET | J11 |
| 15 | Invalidation | an M5 close beyond the far edge of the zone before the fill | J11 |
| 16 | Entries per session | 2 maximum, at most one per direction | J12 |
| 17 | Concurrency | one position, one pending order, ever | J13 |
| 18 | Sizing | constant risk per trade. 1R = 0.75% of equity / sd_daily(R), sd measured on development only | CONVENTION |
| 19 | Round-turn cost, base | $21.00 per lot: $16.00 spread plus $5.00 commission (0.55 bp of notional) | MEASURED |
| 20 | Cost sensitivity rows | $27.20 (week average) and $33.10 (Asian live) per lot | MEASURED |
| 21 | Stop-fill slippage | 0.5 x one-way spread, adverse, plus gap-through at the bar open | J14 |
| 22 | Limit fill test | one tick ($0.01) of penetration, or an open through the level | J15 |
| 23 | ATR20 | simple mean of the 20 true ranges of completed M5 bars ending at t-1 | J16 |
| 24 | Periods | development 2009-03 to 2016-12, validation 2017 to 2021, out-of-sample 2022 to the last complete month | J17 |
| 25 | Bootstrap | resample start years with replacement, 10,000 reps, seed 7 | CONVENTION |
| 26 | Minimum sample | 200 trades before any conclusion is drawn | J18 |
| 27 | Kill criterion | net expectancy below zero, or day-clustered t below 2, on development only | J19 |

---

## 4. The rules, exactly

### 4.1 Bars and clocks

All timestamps are stored and processed in UTC. A bar is identified by its close time, so the bar
closing 08:05 covers 08:00 to 08:05. Every decision below is taken at a bar close using completed
bars only. No rule reads a bar that has not closed.

### 4.2 The session

The New York session is 08:00 to 17:00 in America/New_York, resolved per calendar date through the
IANA tz database. It is 13:00-22:00 UTC under EST and 12:00-21:00 UTC under EDT. A fixed UTC offset
is never used anywhere in the code, because the two changeover weeks a year would move the whole
strategy by an hour.

### 4.3 The fair value gap

For three consecutive M5 bars t-2, t-1, t, all closing inside the session and with no missing bar
between them:

- **Bullish gap** exists when `high[t-2] < low[t]`. The zone runs from `high[t-2]` (lower bound) to
  `low[t]` (upper bound).
- **Bearish gap** exists when `low[t-2] > high[t]`. The zone runs from `high[t]` (lower bound) to
  `low[t-2]` (upper bound).

No displacement requirement, no candle-colour requirement, no volume condition. The width filter in
parameter 10 is the only condition, and the reason for keeping it to one is that every extra
condition is a free parameter, and free parameters are how a family gets fitted to its own test
period.

The gap is eligible only if `t-2` is not the session's first bar and not the first bar after a
data gap of 30 minutes or more. That second clause exists because this vendor's session-first bar
is stale: on the M15 file it opens at its own low 20.9% of the time and at its own high 2.8%, with
a mean open-to-close of +0.312 ATR against +0.005 for every other bar. Any rule that trades off a
first print inherits that artefact.

### 4.4 The entry

At the close of bar `t` the order is placed, effective from bar `t+1`:

- Bullish: buy limit at `(high[t-2] + low[t]) / 2`, the midpoint of the zone.
- Bearish: sell limit at `(low[t-2] + high[t]) / 2`.

The midpoint is the standard retracement level inside a gap and it is symmetric between the two
directions. The near edge (first touch) and the far edge (full fill) are reported as execution
sensitivity rows, both pre-declared here, neither used to select anything.

### 4.5 The H1 filter, and the completed-candle rule

H1 bars are aggregated from the same M5 series, on the hour in UTC. The EMA 200 is computed on H1
closes, seeded with the simple mean of the first 200 H1 closes and then `ema = ema + (2/201) x
(close - ema)`. The first 200 H1 bars are warm-up and are excluded from the sample.

At any decision time inside hour H, the filter reads the H1 bar that ended at the start of hour H.
The H1 bar containing the decision is discarded, never used partially. This is his trap, closed
explicitly: no unfinished H1 candle is ever read.

A long requires the last completed H1 close to be strictly above the EMA 200 value at that close; a
short requires it to be strictly below. Equality is no trade.

The filter is evaluated once, at order placement. It is re-checked when the limit is touched: if the
last completed H1 close at that moment contradicts the direction, the order is cancelled instead of
filled. Entering against the filter is not the stated hypothesis, so it is not allowed to happen by
drift.

### 4.6 The stop and the size

- Bullish: stop at `high[t-2] - buffer`. Bearish: stop at `low[t-2] + buffer`.
- Buffer = max(0.10 x ATR20(M5), 2 x one-way spread), with ATR20 read at bar `t-1`.
- R is `entry - stop` for a long, `stop - entry` for a short, in price. One R is the trade's own
  risk; it is not a fixed dollar amount across trades.
- If R is smaller than 3 x one-way spread, the setup is skipped as untradable at that cost.

Position size is a constant risk fraction, never varied inside an evaluation. For the standalone
study everything is reported in R, which is unit-free. For the challenge simulation, one R in money
is `0.75% of equity / sd_daily(R)`, where `sd_daily(R)` is measured on the development period only
and then held fixed. Because the fraction is constant, no day can ever size above the cap, so the
pointwise reading of the ceiling is satisfied by construction rather than by inspection.

### 4.7 Order life, expiry and cancellation

An order is live from the close of bar `t` until the first of:

1. It fills.
2. 16:45 ET, at which point it is cancelled unfilled. No new fills are taken in the last fifteen
   minutes, because a position opened at 16:50 has no time to work and is an exit cost with no
   upside.
3. Invalidation: any M5 bar closes at or beyond the far edge of the zone (below `high[t-2]` for a
   bullish setup). A touch of the far edge does not invalidate; a close does. The gap has failed at
   that point and the setup is void.
4. The H1 filter flipping against the direction at a completed hour boundary.

There is no separate bar-count expiry. Session end, invalidation and the filter cover it, and a
fourth clock is another free parameter.

### 4.8 Trades per day, and overlapping gaps

- At most 2 entries per session, at most one per direction.
- One position and one pending order at a time, always. A second qualifying gap that forms while an
  order is pending or a position is open is ignored. No replacement, no queue, no re-entry after a
  stop-out in the same direction that day.
- The first qualifying gap per direction wins the session.

### 4.9 The exit

Exit at the open of the 16:55 ET bar, which is the last bar of the session. On an early close or a
day whose last bar is earlier, exit at the open of that last bar, and log the day as an early close.

16:55 ET is five minutes before the session ends and ahead of the 17:00 ET rollover, where the
record shows gold's spread widening. Exiting at 16:55 rather than 17:00 is a cost decision and it is
also the difference between a clean exit and an exit inside the roll.

### 4.10 Costs, fills, and the two lookahead traps

**Costs.** Base case $21.00 per lot round turn (J20): $16.00 of spread plus $5.00 of commission,
which is 0.55 bp of a $380,000 notional at $3,800/oz. Charged once per round turn, in full, following the
house convention that a short sells the bid at entry and buys the ask at exit and the exit spread is
never averaged away. Sensitivity rows at $27.20 (measured weekly average) and $33.10 (measured Asian
hours live) are reported for every headline number. No swap: nothing is held overnight.

**Cost per R.** Cost in R is `0.21 / R_price` per trade at the base case, where R_price is the stop
distance in dollars per ounce. This is the first number reported and it is reported before any
expectancy, because it decides whether the family can exist. For scale: at M15 the median ATR20 is
$2.45, which scales to roughly $1.40 on M5, so a zone-based stop will typically sit between $0.60
and $1.50. At $1.50 the round turn is 14% of R. At $0.60 it is 35%. That is arithmetic on an
estimate, not a measurement, but it is the size of the hurdle and it is why cost per R leads the
report.

**The limit fill.** A limit is filled only if the bar trades through the level: the bar's low is at
or below the limit minus one tick ($0.01) for a buy, or the bar opens through the level, in which
case the fill is at the open and the price improvement is kept. A bar whose low exactly equals the
limit does not fill. A bar with no underlying minute data never fills anything. Two sensitivity
rows are reported: a two-tick penetration requirement, and a stricter rule where the bar must also
close through the level. His trap, closed explicitly: a touch is not a fill, and the fill test is
written into the code as a condition rather than assumed from the range.

**Same-bar ambiguity.** If one bar both fills the entry and reaches the stop, the trade is recorded
as an entry and an immediate stop-out at the stop, which is the pessimistic reading. If the bar
opens already beyond the stop, the entry is void.

---

## 5. Data sources, aggregation, missing data and quality gates

**Source.** HistData XAU/USD, Generic ASCII, one archive per year, 2009-03 to the last complete
month. Bid prices only, no volume, and timestamps the vendor documents as EST without daylight
saving, a description the files do not follow. R1 below is what they do instead.

**Conversion, revision R1, 8 December 2026, 21:21 EET.** The first version of this paragraph said
to localise the stamps to a fixed UTC-5 and never to America/New_York. That was wrong, and the
probe that settles it belongs here rather than in the code.

The vendor's own documentation says the timestamps are Eastern Standard Time without daylight
saving. The files do not behave that way. Two probes on the stamps as delivered:

- The American 08:30 New York releases put the largest one-minute bar of the month at stamp 08:30 in
  January and again at stamp 08:30 in July. On a fixed UTC-5 clock the July one would read 07:30.
- The daily maintenance break sits at the same time on the stamp in every month, which after
  conversion falls at 22:00 to 23:00 UTC in winter and 21:00 to 22:00 UTC in summer, matching the
  break structure of the independent M15 file.

So the stamps are local time with daylight saving, and the calendar they follow is not the American
one throughout. Gold's mid-March Sunday open reads 18:00 on the stamp every year from 2010 to 2018
and 17:00 from 2019 onward. The same probe on GBPUSD from the same vendor reads 17:00 in March 2015
and 16:00 in March 2019, flipping back to 17:00 on 31 March 2019, the European changeover. The
vendor changed clock convention somewhere between 4 November 2018 and 10 March 2019, and no
discriminating date falls inside that gap.

**The rule adopted.** Localise as America/New_York before 1 January 2019. From 1 January 2019,
localise as Europe/London, convert to UTC, and shift forward five hours, which is the same thing as a
stamp clock that follows the European changeover at a minus five offset.

**What verifies it.** Against the independent M15 file over 2020 to 2025 the series is identical to
the cent: 138,103 shared fifteen-minute bars, 100.0% matching in every month, after this conversion
and not before it. Under the fixed UTC-5 rule the same comparison fails in March and in October.

**What it rests on before 2019.** The Sunday-open probe alone. There is no independent pre-2019 file
to check against, which is why gate 0 exists and why it runs before any rule touches a bar.

**Aggregation.** M1 to M5 on UTC clock boundaries. Open is the first M1 open in the bucket, high the
maximum, low the minimum, close the last, and a tick count records how many minute bars contributed.
A bucket with no minute bars is missing, never zero-filled. No interpolation, ever.

**Gates, all reported per year before any rule is run:**

0. The per-year break-hour check, first, before any rule touches a bar: for every year, the UTC
   clock time of the first bar after the daily break in March and in July. It must be 22:00 to 23:00
   UTC in the winter months and 21:00 to 22:00 UTC in the summer months, moving at the changeover
   and at no other date. A year that fails this stops the run and is reported; it is not corrected
   quietly.
1. Sessions present, against the expected count for that year's trading calendar.
2. Missing-bar rate inside the session, and the count of sessions excluded for falling below 80% of
   the 108 expected bars.
3. Duplicate timestamps in the raw minutes.
4. OHLC integrity: high at least max(open, close), low at most min(open, close), no negative ranges.
5. Zero-range bar share.
6. The stale-first-print statistic: the share of session-first bars that open at their own low or
   their own high, and their mean open-to-close in ATR units against every other bar. If it
   reproduces the M15 pattern, the first-bar exclusion in 4.3 is doing real work and it is stated
   as such.
7. Cross-check against the existing M15 file over 2020-2025: daily closes should agree to a median
   absolute difference near 0.03%, which is what the record found between two genuine feeds of this
   instrument. A materially worse figure means the pull is suspect and the study stops there.
   **Closed 8 December 2026, and closed much harder than the gate asked: 1,212 shared days, median
   absolute difference zero dollars, 95.6% of days within 0.03% and 98.0% within 0.10%, and at bar
   level 100.0% of shared fifteen-minute bars identical to the cent in every month of the overlap.**
8. Spread is absent from the source. It is modelled (parameter 19) and that is stated on every
   table, not in a footnote.

**Excluded series.** The 2026 M1 file is not used at all, for the reasons in section 1. The M15 file
is used only as the cross-check in gate 7, never as a trading series.

---

## 6. Periods, and the preregistration of looks

- **Development: 2009-03-01 to 2016-12-31.** Used for implementation validation, the cost-per-R
  measurement, and `sd_daily(R)` which sets one R. Any rule change made here is recorded, and after
  the first result exists no rule changes at all.
- **Validation: 2017-01-01 to 2021-12-31.** One pass of the frozen primary, reported whatever it
  says.
- **Out of sample: 2022-01-01 to the last complete month in the pull.** One pass, once, after the
  primary is frozen and the validation pass is reported.

Rules that bind the whole programme:

- No parameter search, anywhere. The candidate's parameters are his words plus the judgements in
  section 10, and nothing is tuned.
- No variant is ever selected on validation or out-of-sample results. A variant is reported with its
  period label and the number of times its period has been looked at.
- Every run is logged with its timestamp, period and the version of the code that produced it. If a
  bug is found after a run, the bug, the fix and the re-run are all reported together.
- The kill criterion in parameter 27 is applied on development only. If it triggers, the family
  closes there and never reaches validation. That is the point of writing it down in advance.

---

## 7. What is reported

His list, in his order, plus the two the programme always reports:

1. Trade count, and trades per session, and the share of sessions with a trade.
2. Expectancy in R, net and gross, with the day-clustered t statistic.
3. Profit factor.
4. Sharpe, on daily R.
5. Drawdown, peak to trough, in R and as a percentage of equity at the capped size.
6. The daily return distribution: mean, sd, 1st and 5th percentiles, skew, worst day in R and in
   percent of equity.
7. Execution sensitivity: the three cost levels, the two fill-penetration rules, the near-edge and
   far-edge entry rows, and the ATR-based stop alternative.
8. Performance by year, every year, with the trade count beside it.
9. Cost per R, median and by year, reported first.
10. The inactivity check: the longest gap between completed trades in calendar days, and the share
    of challenge runs containing a 30-day gap, because gold's session structure may well produce
    quiet stretches that a firm breaches an account for.

Below 200 trades the result is reported as an insufficient sample, not as a negative finding. The
two are different claims and the record has confused them before.

---

## 8. The ceiling, the sizing, and the comparison to A

**The ceiling.** 0.75% pointwise daily standard deviation of account return, binding at every point
and never on average. For B standalone it is applied by measuring `sd_daily(R)` on development only
and setting one R to `0.75% / sd_daily(R)` of equity. Sizing is constant thereafter, so the ceiling
cannot be exceeded at any point in the run. Risk is never increased to improve a result; the only
direction sizing can move is down.

**The firm's rules, as verified on 8 December.** Phase 1 at 8%, Phase 2 at 5% on a fresh account at
the purchased size, a static 10% floor of the purchased size that never moves, a daily loss limit of
3% or 5% of the higher of the day's opening balance or equity resetting at 00:00 platform time,
three minimum trading days, an inactivity breach after 30 consecutive days without a completed
trade, and no maximum time limit on either phase. B is simulated on the same configuration A uses,
including the 3% daily limit, so the two are comparable.

**The comparison.** B is judged on whether it raises the two-phase pass probability inside the same
60-day total clock and the same ceiling, on the same bootstrap: start years resampled with
replacement, 10,000 reps, seed 7. Three limits on that comparison, stated now rather than after the
number exists:

1. B's window is about 17 years against A's 21, so about 18 bootstrap units against 21. B's interval
   will be wider and any side-by-side has to carry that.
2. B's R is not A's R. One R for B is a stop distance that varies trade by trade; the daily sd is
   therefore measured, not assumed, and B's per-R percentage will differ from A's 0.4238%.
3. B is standalone. It is not combined with A, not weighted with A, and not used to modify A's book,
   until its own results and robustness have been independently judged. If B cannot clear its cost
   on a standalone basis, there is no portfolio question to ask.

**One consequence worth naming now.** Because both New York and the platform clock move with
daylight saving, a 16:55 ET exit lands at 23:55 platform time for most of the year and after the
00:00 rollover for a few weeks each November, when the US and EU changeovers are out of step. The
daily bucket that the ceiling is measured on is the platform day, not the NY day, so the code has to
use the platform clock and its own DST schedule. The platform's offset needs confirming on a live
account before the challenge simulation; GMT+2 winter and GMT+3 summer is the working assumption and
it is flagged as unconfirmed, not as fact.

---

## 9. The prior, stated before the runs

1. Gold costs $0.21 an ounce per round turn and a five-minute stop is small, so cost per R will be
   large. If the median cost per R lands above about 20%, this family needs an unusually large gross
   edge to survive, and it will probably not have one.
2. Gold's session structure has already been tested and closed net of cost: eight session rules, all
   inside their own random nulls. B is a different mechanism and is evaluated on its own merits, but
   the prior on gold intraday is not neutral.
3. A retracement limit inside a visible gap is the most crowded entry in this family of rules. If
   there is an edge, it is most likely to show up as a fill-rate asymmetry rather than as a positive
   expectancy after cost.
4. Given the above, the most likely outcome is that B fails on cost per R before it fails on
   anything else, and the report will say which.

If a result contradicts any of this, the result wins and the prior is recorded as wrong.

---

## 10. Judgement calls, each with the alternative

Everything here is a choice, not a fact. The default stands unless he strikes it.

| id | the choice | default | alternative if struck | why this default |
|---|---|---|---|---|
| J1 | Data prerequisite | pull HistData XAU/USD M1 from 2009-03 and build M5 from it | stop, or accept a different resolution as a separately labelled candidate | it is the only route that carries a usable window, and it is the route already proven on A |
| J2 | EMA seed | SMA of the first 200 closes, alpha 2/201 | seed at the first close with alpha 2/201 | the SMA seed is reproducible and matches the standard definition |
| J3 | NY session | 08:00-17:00 ET | 09:30-16:00 ET (equities), or 08:00-16:00 ET | 08:00-17:00 is the FX New York session and it contains the whole COMEX day |
| J4 | Formation and order cutoffs | formation by 16:30, orders dead at 16:45 | 16:00 and 16:30, or no cutoffs | a position needs time to work, and the last fifteen minutes are exit cost |
| J5 | Session exit | open of the 16:55 ET bar | 17:00 ET, or the last tick of the session | five minutes ahead of the rollover, where gold's spread widens |
| J6 | FVG definition | classic three-bar gap, no displacement filter | require the middle bar's range at least 1 x ATR20 | one fewer free parameter |
| J7 | Minimum gap width | 0.10 x ATR20 and 3 x spread | 0.25 x ATR20, or none at all | below three spreads the gap cannot pay for its own round turn |
| J8 | Entry level | 50% of the zone | near edge (first touch) or far edge (full fill) | symmetric between directions, and the standard retracement level |
| J9 | Stop | far edge minus max(0.10 x ATR20, 2 x spread) | displacement candle's extreme, or a flat 1 x ATR20 | the setup's own invalidation, and it keeps the stop out of the spread |
| J10 | Profit target | none, time exit only | fixed 2R or 3R target | his exit is the session close; a target would be an invented rule |
| J11 | Order life | until fill, invalidation by a close beyond the far edge, or 16:45 | invalidation on a touch, or a 12-bar expiry | a close is a real failure, a touch is noise, and a bar-count clock is another parameter |
| J12 | Entries per session | 2, one per direction | 1, or unlimited with the one-position rule only | it bounds the day's risk and it keeps both directions testable |
| J13 | Concurrency | one position, one pending order | allow one per direction simultaneously | with a single R budget, a second concurrent position doubles the day's risk |
| J14 | Stop slippage | 0.5 x one-way spread adverse | zero, or 1 x spread | stops are market orders and gold gaps through them |
| J15 | Limit fill test | one tick of penetration, or an open through the level | two ticks, or a close through the level | his trap: a touch is not a fill, and one tick is the smallest defensible penetration |
| J16 | ATR20 | simple mean of 20 true ranges | Wilder smoothing | simpler to reproduce exactly |
| J17 | Period split | development 2009-2016, validation 2017-2021, out-of-sample 2022 on | 2010-2017 / 2018-2022 / 2023 on | it gives development the older, thinner gold market and keeps five recent years untouched |
| J18 | Minimum sample | 200 trades | 100, or none | below that an expectancy is noise dressed as a result |
| J19 | Kill criterion | closes on development if net expectancy is negative or t is below 2 | no kill criterion, run all three periods regardless | a preregistered kill is the only thing that keeps the out-of-sample untouched |
| J20 | Cost basis for the headline | $21.00 London-hours round turn, with the other two rows beside it | weekly average $27.20 as the headline | the NY session is a liquid window, and it is the closest measured analogue |
| J21 | Platform day | platform clock with its own DST schedule, offset to be confirmed | NY day as the bucketing unit | the firm resets the daily limit at 00:00 platform time, so the ceiling has to be measured on that day |

---

## 11. What this document does not cover

- **Anything after the standalone study.** No portfolio weighting, no combination with A, no change
  to A's book or filter, no change to the ceiling, no change to the challenge configuration.
- **The data pull itself.** It is the first build step, not a decision in this document. If it
  fails, nothing else starts.
- **Gold's news windows and the firm's master-account news rule.** Evaluation phases carry no news
  restriction, so there is nothing to model here. If B ever reached a funded account that question
  reopens.
- **Any rule that is not written above.** If a case comes up that these rules do not decide, the run
  stops and the case comes back here rather than being decided in the code.

---

## 12. Strike log

Empty. This specification is frozen at 21:12 EET on 8 December 2026, unrun, and no result exists
against which any part of it could have been chosen.
