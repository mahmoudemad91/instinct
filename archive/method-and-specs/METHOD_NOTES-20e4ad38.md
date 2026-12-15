# Method notes: the setup sweep

Living document for the programme. One copy only, at systems/METHOD_NOTES.md. The recorder's owner
keeps its own notes for recorder conventions and standing checks; the two cross-reference and do not
merge.

## 1. Drawdown before mean
Per-trade expectancy is not the deciding number. The shape of the loss is. Every candidate that
survives validation is reported on one line with: n, net R per trade, total R, max drawdown in R,
drawdown as a % of account at 0.75% risk a trade, the risk per trade that keeps a 10% drawdown limit,
return-to-drawdown, and the annual return at that risk.

Convention for the annual figure: COMPOUNDED. Total R times the 10%-budget risk per trade is the
growth over the ten-year window, and the annual figure is that growth to the power one tenth. The
linear version (total R times risk, divided by years) is not used anywhere, because the two are about
a third apart at these magnitudes and a percent-a-year that gets repeated out loud has to have one
meaning.

Three numbers looked like findings on 9 Dec until their drawdown was computed: the yen book twice and
the unfiltered cable arm once.

## 2. A rule that removes trades is a filter
Any coverage, data-quality, minimum-bar, holiday or session rule that can remove a trade is a filter.
It is stated before the run, with the count it removes and the net of what it removes. It is not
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

## 6. Panel checks, before any result is believed
- Frame test: the last Friday bar prints 16:59 in New York time in both January and July. If it prints
  17:59 or 15:59 the archive is not stamped in New York local time with DST and the conversion is
  wrong.
- Session-window test: a London 08:00-16:00 session reads 08:00-16:00Z in January and 07:00-15:00Z in
  July, 480 bars in both. Any other pair of windows means the panel is being read in the wrong frame.
- Busy/quiet test: median hourly range by London hour should peak in the London and New York
  overlap and be thinnest in the small hours. On GBPUSD, 08:00 is 19.5bp against 03:00 at 7.7bp, a
  ratio of 2.53, with 08:00 the fifth busiest of twenty-four hours; on USDJPY 16.6bp against 10.8bp,
  ratio 1.53, fourth busiest. A panel that fails this is misaligned even if it passes the first two.

## Survivors as of 9 Dec 2026, 02:35. Validation 2016-2025, one trade a day, ten-year window.
| arm | n | net R | total R | max DD | DD at 0.75% | risk for 10% | ret/DD | CAGR at that risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cable gated prior_R>0.9074 | 724 | +0.5508 | +398.8 | -23.1 | 17.3% | 0.43% | 17.3 | 10.6% |
| cable unfiltered | 2459 | +0.0581 | +142.8 | -50.6 | 38.0% | 0.20% | 2.8 | 2.5% |
| USDJPY unfiltered | 2571 | +0.1072 | +275.7 | -45.3 | 34.0% | 0.22% | 6.1 | 4.9% |
| GBPJPY unfiltered | 2571 | +0.0734 | +188.8 | -29.2 | 21.9% | 0.34% | 6.5 | 5.1% |
| cable 30m unfiltered | 2467 | +0.1070 | +264.0 | -38.6 | 28.9% | 0.26% | 6.8 | 5.3% |

## Conclusion of the sweep so far
The gate is the asset. On cable it is worth a return-to-drawdown of 17.3 against 2.8 unfiltered, more
than everything else found tonight combined. Every other arm on the table, including the yen pairs and
the 30-minute screen, sits between 6 and 7 and would be a downgrade to the live book. Any further
entry-family work has to clear 17.3, not 2.8, to be worth a line in the ledger.

## 7. The pattern: how candidates die
Four candidates looked like findings on 9 Dec and died on four different robustness checks. The
pattern matters more than any of the post-mortems, because it is what stops the fifth one reaching
the user.
- The yen book died on its drawdown. +0.1072R per trade at t 3.14, and a -45.3R drawdown that needs
  0.22% risk a trade to fit a 10% budget, three years underwater. Return-to-drawdown 6.1 against the
  live book's 17.3.
- The 30-minute cable screen died on its paired difference. Monotone across twelve cells in both
  halves, then disappeared on a second instrument, and the paired comparison against the live book
  carried t 1.50 with a confidence interval through zero.
- The New York session arm died on its return. The gate transferred, the excluded set was negative
  in both sessions, and the arm still made 5.3R a year against the London arm's 40R.
- RSI(2) on the Nasdaq died on its era. +87.0bp per trade at t 8.31 in validation, a clean crash
  record, and -49.5bp a year for the twenty-nine years before 2000.

Two things recur. First, every one of them was a real effect that failed on the basis that decides,
not on its own mean. Second, the drawdown almost never came from the famous event: the RSI(2) worst
stretch was five trades in February 2025, not March 2020 and not 2022, and the yen's was a slow
2017-2019 grind rather than a crash. A drawdown measured on the events you remember is a drawdown
measured on the wrong events.

## 8. What survives a crash, and what the daily limit does to sizing
The crash test on RSI(2) came back clean and the reason is structural rather than lucky: dip buying
does not die in a crash, it buys the crash and sells the bounce, and the violent bounces of 2000 and
2008 are what made those years profitable (+160.8bp and +143.5bp per trade). The thing that kills
this family is a long low-volatility trend, not a panic.

Sizing, however, is set by the gap and not by the historical drawdown. With no stop and an overnight
hold, an index day of -X% costs N times X of the account for notional N, and the hard constraint is
the daily limit, not the equity curve:
  -12.32% (worst day in 55 years)  notional 40.6% for a 5% limit, about 16.6% a year
  -13%                             notional 38.5%, about 15.8% a year
  -15%                             notional 33.3%, about 13.6% a year
  -20%                             notional 25.0%, about 10.2% a year
  -25%                             notional 20.0%, about  8.2% a year
So a 13% day is survivable at a notional that still produces a return worth having, and a 1987-scale
20% day leaves it at roughly the live book's return. What it does not survive is a 13% day at the
notional the historical drawdown would allow, which is why the drawdown-based sizing was wrong.

## 9. The benchmark check for anything long-biased
Any strategy that is long most of the time is benchmarked against buy-and-hold on the same
instrument over the same months, in the same row, or it is not a survivor. The signal has to beat the
drift, not ride it.
- RSI(2) passed: +87.0bp a trade against a +27.7bp unconditional three-day drift, excess +59.3bp at
  t 5.67.
- Time-series momentum failed: +75.0bp a month against buy-and-hold's +98.2bp, excess -23.2bp at
  t -0.82, and negative on four of the five instruments tested (T540). It passed the era test that
  killed RSI(2) and still died here, which is why this check comes before the era table rather than
  after it.
A long-only rule on a rising asset has to clear a high bar to be worth anything, and most of them
will not.

## 10. What every row carries, from 9 December

Three columns are compulsory on every grid row from now on, not just on survivors: the long share,
the buy-and-hold return of the same window on the same days, and the instrument's own coverage
window. The first two because a directional arm on an asset with a drift has to be read against
owning it on the same line, and the third because a cross that starts in 2008 must not appear to
win on a different period than the book it is being compared with.

A row that dies on cost is not dead if the cost charged is above the measured one. The measured
FundingPips numbers, priced 8 December: cable 0.59bp round trip at the tight hour and 0.80 weekly,
EURUSD 0.52 and 0.72, USDJPY 0.56, EURGBP 0.94, GBPJPY 0.91, gold 0.55 London and 0.72 weekly,
US30 0.28, NAS100 0.38 live and 1.15 weekly, SPX500 0.83 unconfirmed. Our charge on FX is within a
few percent of those and stands. Our charge on SPX500 is 2.4x, on NAS100 1.8x and on gold 2.0-2.9x,
so an index or gold cell that dies on cost is UNPROVEN, not dead, and is re-run at 0.83bp and
0.72bp before the verdict is written. The measured numbers are quoted spreads, not realised fills,
so they are a floor: a stop-heavy intraday system pays more, and no revival may depend on the floor
being exact.

## 11. Cost per R is a pre-run filter, not a post-mortem

Before a grid runs, compute the round turn as a share of R for the stop that cell implies, and drop
the cells where it is above about a tenth of R. Two leads have now died on the same mechanism after
the fact: the New York FVG, where a 6.9-pip stop made the round turn 0.17R, and the AUDNZD fade,
where a 10bp opening range made a 0.95bp charge 0.103R and turned a +0.11R gross fade into -0.030R
net. A tight range makes every rule on that instrument expensive, and the tighter the stop the worse
it gets, so an effect that looks large in R on a narrow-range instrument is usually a statement
about the cost of trading it. The screen is: cost_bp / (median risk in bp) <= 0.10, printed per cell
before the cells are read.

## 12. Drawdown depth before edge, the second pre-run filter

Cost per R (section 11) decides whether a cell can pay for itself. Drawdown depth per
trade decides whether it can be added to a book at all, and it is checked in the same
breath, before the edge is quoted.

The rule: an arm is judged on the depth of its own drawdown per trade before its edge,
because the depth is what moves the drawdown-fail share, and a failed challenge costs a
reset fee whatever the pass rate was. An arm whose own max drawdown is deeper than the
book's imports the book's worst property instead of diversifying it, and no pass-rate
lift pays for that.

Measured case, T561. The USDCAD intraday-reversion cell has a max drawdown of -48.5R
against the cable book's -23.1R. Added to the two-arm book at 0.50 of the risk unit, the
pass rate goes from 38.3 to 45.0 percent and the drawdown-fail share from 5.8 to 15.0
percent. The pass-rate lift is the smaller number, and it is the one that would have been
quoted if this filter did not exist.

What a candidate has to show before a marginal test: its own max drawdown per trade no
deeper than the book's, or a stated reason why its drawdown is uncorrelated with the
book's, and the fail share of the blend at the proposed weight. Then the marginal test
runs with a bootstrap of the DIFFERENCE, not two pass rates side by side, because the
starts overlap and a few points of lift is not distinguishable from zero.

Recorded 9 December 2026 after T561.

## 13. A symmetric loss is a statement about the construction, not a signal to mirror

A large negative t on a construction that can be run in either direction does not mean the
mirror is profitable. It usually means the construction itself loses whichever way it is
pointed. The only way to tell the two apart is to run the mirror on instruments the
original grid never touched, with its own stated grid.

Measured case, T562 and T564. Fading an outsized hourly move lost 0.075R a trade on AUDCAD
(t -3.43) and 0.069R on CADJPY (t -3.04) in both halves, which reads like a continuation
effect. Following the same move on eight pairs the fade grid never touched lost about as
much: NZDCAD -0.0829R (t -3.75), CHFJPY -0.0641R (t -3.45), EURCHF -0.0621R (t -3.33), zero
of 32 cells positive in both halves. So the negative on AUDCAD was a property of the
construction, not a signal, and the mirror died the same way the original did.

Recorded 9 December 2026.

## 14. Frequency is a gate, not a preference

A 60-day clock cannot be moved by a family that trades a couple of times in it, however
good each trade is. Three families have now died on this shape in one night: the cable gate
at the round-number cut (0.64R a trade at 522 trades passes less often than 0.55R at 724),
the Donchian 20/10 across the panel (10.5 trades a year per pair, 1.7 per 60 days, T565),
and the Elliott proxy (2.6 trades per 60 days at 0.05 to 0.13R, T566). The check is
arithmetic, not judgement: trades per 60 days x R a trade, against the 8 percent a phase
needs. A family whose product is far below that does not get a grid; it gets a line saying
its frequency rules it out.

Recorded 9 December 2026.

## 15. Judge the process sequentially, because overlapping starts never charge a slow attempt

Overlapping monthly starts answer "if I began here, would I have passed inside the window". They
leave a slow start in the censored column and never bill it. The challenge process is not that:
an attempt that does not pass is a purchase that expired, and the next attempt starts the day
after. So the headline frame from 9 December is sequential and non-overlapping: one challenge at
a time, run on the actual trade sequence, next challenge the next trading day after any terminal
outcome, fresh balance each time, fees counted per attempt.

The two frames agree unclocked (96.0 percent sequential against 91.5 percent on 117 monthly starts
of the same series) and disagree under a clock (24.2 against 33.3), which is exactly the size of
the censored column the monthly frame does not bill. Believe the sequential rate for the process
question and keep the monthly-start frame as the distribution of a single attempt.

Two mechanical conventions that have to be stated or the numbers are not comparable: count days in
trading days on a real trading calendar, not calendar days on a zero-filled index (T570's 119-day
median was calendar days; the same cell is 76 trading days), and apply the daily limit to the
day's starting equity.

Sequential counts are small, 26 to 79 challenges over ten years, so one challenge moves a pass
rate by 2 to 4 points. Say so next to the rate.

Two day statistics, and say which every time. A challenge sequence tiles the calendar, so the
per-challenge day column sums to the calendar length and its mean over all attempts is
calendar days divided by attempts. That unconditional median answers "how long does an
attempt take". The median over the attempts that passed answers "how long does a pass take".
On the cable book at 1.25 percent they are 74 and 63 days, and both are correct readings of
the same column. Report both, label them "all attempts" and "among passes", and assert the
column sums to the calendar length before printing either.

Recorded 9 December 2026.

## 16. Measure the cross-sectional correlation before believing a count

A panel that fires many times a day is not many bets. Before any edge is read, report the mean
pairwise correlation of same-day trade R and the ratio of daily portfolio sd to single-trade sd.
Independence would put that ratio at the square root of the trades a day; the multi-pair panel
came in at 3.4 to 6.5 against 3.05, so 9.3 signals a day carried the information of about 2
independent bets.

This is a gate because frequency is how a family is argued into the book: "15 trades per 60 days
at 0.13R" is arithmetic on a count, and if the count is 4.5 times smaller in information the
argument fails before the edge is measured. Measure it first, print it above the edge table, and
put the number in the row.

Recorded 9 December 2026.

## 17. The four checks, and the bar for promotion, from 9 December 2026

A row that does not carry all four is not a result.

1. **Held out.** The cut, weight or cell is chosen on the earlier window and scored untouched on
   the later one. Training 2005-2015, validation 2016-2025 unless a family's panels start later,
   in which case say so and say what it costs.
2. **Shuffled control.** Relabel the feature across dates, rescan the identical grid, and report
   where the real best cell sits against the distribution of best cells under the shuffle. A real
   best cell below the 95th percentile of that distribution is not a finding. This is the check
   that would have caught the night of 8-9 December, where the best cell of every feature was
   beaten by a shuffled version of the same feature.
3. **Sequential challenge frame**, non-overlapping, one attempt at a time on the actual sequence,
   with the day column asserted to tile the calendar. Overlapping monthly starts are a supporting
   distribution, never the headline.
4. **Cost per R before the edge.** Median round turn in R per cell, printed above the edge table.
   A cell whose median cost is above about a tenth of R is dropped and reported as dropped on cost.

**The bar for a forward test:** the family beats the ungated book on the held-out period, its best
cell sits above the 95th percentile of the shuffled distribution, and its mean R after cost is
positive. Nothing else is promoted. The ungated cable book's validation mean is +0.0581R a trade
and its full-sample mean +0.0842R; that is the number a candidate has to beat, not zero.

Report the whole curve, never the best cell alone. A headline that is one cell on six attempts is
not a result, it is a coincidence with a table around it.

Negatives go into the ledger in batches and are not narrated one at a time.

**The 2023 hole.** The HistData 2023 archive for both GBPUSD and USDJPY is short inside the days,
not missing days: 105,513 session bars against about 124,300 in every other recent year, which
leaves 142 GBPUSD sessions at or above the 470-bar eligibility threshold against 258 or 259 in
every other year, and 142 cable trades in 2023 against about 257 elsewhere. Every result produced
before the hole is patched inherits it, including the ungated book's own numbers. Nothing is tested
on this data until the auditor's second-source pull lands.

Recorded 9 December 2026.

## 20. The patched baseline (9 Dec 2026), which replaces the baseline inside 17

The 2023 hole is patched with FXCM public M1 bid data (`/downloads/data/fxcm2023/`, 53 week files a pair, builder `fxcm2023.py`), clock at offset 0 (August 2023 return correlation 0.9755 GBPUSD, 0.9865 USDJPY; every other offset 0.01 or below). The 2023 cable book on it is 252 trades, 34.52% net-positive, +0.0514R, +12.96R, reproducing the auditor's cross-check to the digit.

**The bar every candidate must beat, per trade on the patched book:**

| window | n | win | mean R | total R | PF |
|---|---|---|---|---|---|
| held out 2016-2025 | 2,569 | 39.51% | +0.0678 | +174.14 | 1.119 |
| full 2005-2025 | 5,046 | 40.03% | +0.0886 | +446.86 | 1.158 |
| training 2005-2015 | 2,477 | 40.57% | +0.1101 | +272.72 | 1.198 |

**Sequential frame, 1.25% risk, 3% daily cap, patched calendar (4,898 days 2005-2025; 2,585 from 2016):**

| window | clock | started | pass | floor-fail | daily | pass% | floor share | median days | fees | fees/pass |
|---|---|---|---|---|---|---|---|---|---|---|
| 2005-2025 | unclocked | 107 | 48 | 54 | 4 | 45.3% | 50.9% | 42.5 | $3,424 | $71 |
| 2005-2025 | 60-day | 159 | 31 | 46 | 4 | 19.6% | 29.1% | 22 | $5,088 | $164 |
| 2016-2025 | unclocked | 57 | 27 | 29 | 0 | 48.2% | 51.8% | 39 | $1,824 | $68 |
| 2016-2025 | 60-day | 81 | 20 | 26 | 0 | 25.0% | 32.5% | 21 | $2,592 | $130 |

Any earlier quote of the ungated book at about +0.058R with 37.5% pass and 61.7% floor-fail was measured across the hole and is superseded.

**Early-year coverage.** Eligible sessions (>=470 bars in the 08:00-16:00 London window): GBPUSD 2005:161 2006:138 2007:147, then 249-259 every year except 2023:142. USDJPY 2005:34 2006:30 2007:70 2008:191 2009:144 2010:58 2011:25, then 250+ from 2012. The yen arm is effectively absent before 2012; anything leaning on 2005-2014 for the two-arm book rests on cable alone and must say so.

The patched trade list is `/downloads/systems/book_gbpusd_patched.csv` (5,046 rows) and replaces `exit_paths.csv` in future runs.

## 21. The clock input, and the mirror test that settles it (9 Dec 2026)

The EA converts a clock hour into a range boundary through its server-DST input. The build that ran assumed a fixed UTC+2 server. FundingPips' server follows the European rule (his own entry-hour switches place the change at 2019-03-29 to 04-02 and 2024-03-22 to 04-01), so in summer the server is UTC+3 and the build computed London an hour late, opening the range an hour early and entering an hour early. Winter was correct. The fix is one input, `InpServerDSTRule = SERVER_DST_EU`, which is already in the enum.

**The mirror.** A book built on the early window (range 07:00-08:00 London, first break from 08:00, exit 15:00) reproduces his side on 94.9% of the 554 days where the intended reconstruction disagrees with him (summer 96.3% of 482, winter 86.1% of 72). It earns -14.66 pips at a 14.6% win rate there, against his -16.58 at 11.0%. His summer entry minus the early-rule entry is a median +0.10 pips, within 1 pip on 69.9% of trades; against the intended rule the same difference is a median +0.20 and only 28.8% within 1 pip. The intended rule reproduces his side on 0.0% of the 554.

**His results split by season as a mis-timed summer predicts.** Summer 1,520 trades, 35.92% win, +$1.36 a trade; winter 1,058 trades, 38.19% win, +$0.49.

**Rebuilt as built** (winter 08:00-09:00 exit 16:00, summer 07:00-08:00 exit 15:00), 2016-2025: 2,575 trades, 37.90% win, average win 41.67 pips, average loss -22.25, +1.98 pips, +0.0732R gross, +111.4R net. His live: 2,578 positions, 36.66% win, average win 42.02, average loss -22.89. Intended rule on the same sample: 2,569 trades, 39.94% win, +2.68 pips, +0.1020R gross, +174.1R net. The clock error is worth about 63R over ten years at fixed risk, roughly 0.025R a trade.

**It is not a rescue.** By year, intended minus as-built: 2016 -7 vs -2, 2017 +54 vs -8, 2018 +15 vs -8, 2019 +34 vs +47, 2020 +47 vs +45, 2021 -6 vs -26, 2022 +41 vs +30, 2023 +13 vs +18, 2024 -8 vs -7, 2025 -9 vs +21. The fix restores the design and the ten-year total; it makes 2017 much better and 2025 much worse.

**A failed guess, recorded.** A 09:00-10:00 London window was tested first and failed (39.4% summer opposite, 62.2% summer matched). The shift is one hour earlier, not one hour later.

Rows T609 (mirror) and T610 (rerun forecast). The forecast is a range: +0.045R to +0.068R a trade after cost, 38-40% win, about 255 trades a year, with four of ten model years negative.

## 22. Say which clock a per-60 number is on (9 Dec 2026, my defect)

Every per-60 figure in the ledger up to T622 divided the trade count by the row count of the
daily index, `mp_daily/EURUSD.csv` from 2005-01-03: 4,852 rows across 7,667 calendar days, 231
rows a year, 88.6 percent of the weekdays in the span. So those numbers are per 60 **trading
days**, not per 60 calendar days, and they overstate the calendar rate by a factor of 1.58.

The gate is 15 trades per 60 days because 60 days is the challenge window, and the challenge
window is calendar days. `check4._seq` already measures it that way, breaking on
`(dts[i] - dts[s]).days > cutoff`. So a frequency figure only means something on the calendar
clock, and every trading-day figure must be multiplied by 0.633 before it is compared to 15.

Calendar rates for the EURUSD block: pooled 14.3 (held out 13.2), reclaim k10 5.3, fade L10
9.0, reclaim k0 14.7, fade L3 16.2. The pool therefore does not clear the frequency gate, and
the only cell in the block that does is fade L3 at +0.0376R, under the bar.

Two rules from here. Every frequency row prints both clocks, calendar first. And the same day
set must carry the count and the challenge frame: 236 of the 1,823 pooled trades (12.9 percent,
worth -2.48R, mostly 2005-2007 and 2023) fall on dates the frame calendar does not hold, so the
frame ran on 1,587 of them and reads slightly better than the book it is meant to describe.

The lesson generalizes past this row: a denominator that is convenient to compute is not the
denominator the claim is about. Name the clock next to the number, every time.

## 23. The frontier hunt is closed, and what stands (9 Dec 2026)

Main closed it at 06:32: three families, a pooled reversion book and the combined three-arm
book all hit the same wall from different sides, and another family will not double the edge
per trade. No more frontier arithmetic, no more allocations, no more challenge frames.

What stands as the project result is the three-arm book at cable 1.0 / yen 0.5 / EURUSD 1.0:
95.4 trades per 60 calendar days, +0.0887R a trade, 6.17R per 60 calendar days against the
6.4R the 8 percent needs, and a 60-calendar-day pass rate of 30.6 to 34.3 percent at 1.00 to
1.25 percent risk with an 11 to 19 percent floor-fail share. The cleanest single cell is the
EURUSD reclaim at k10, +0.1071R held out on 678 trades, which fails only the frequency gate.

Both answers are written down in `ANSWER_no_deadline.md` so they can be given without
reconstruction. The background search continues from `backlog_prereg.md`, one pre-registered
idea per cycle, and nothing is reported unless it clears the held-out bar and the
calendar-clock frequency gate.

## 24. Handover artefacts for the EURUSD arm (9 Dec 2026)

Written for the MT5 EA agent, and worth knowing about if the arm is ever revisited:
`SPEC_eurusd_arm.md` is the frozen rule set for both legs, `eurusd_pool_detail.csv` is the per-trade
detail (side, entry, stop, target, exit price and reason, risk in bp, depth in bp) in the pool file's own
order, and `eurusd_fxcm2023.zip` is the 53 weekly FXCM files that replace HistData 2023. The detail file
was rebuilt from the raw minute data and reproduces the delivered trade files exactly, so it is safe to
treat as the acceptance fixture.

The spec's section 8 lists what the record does not pin. The material one, found while writing it: the
reclaim leg is **short-only**, because the depth filter's sign keeps upside sweeps only. Every reclaim
number in T622, T625, T627 and T628 is a short-side number.

## Standing limitation: daily-loss rule counts are understated

Every daily-rule failure count we quote comes from a daily series of exit-day realised P&L. Intraday
floating drawdown is not in that series, so a day that dipped through the daily loss limit and
recovered before the close is counted as a pass. Any daily-rule figure we report is therefore a lower
bound on the true failure count, and this applies wherever the daily rule is mentioned, not only to
the 9 Dec 2026 funding table. The 5-minute mark-to-market engine (intraday_engine.py) is the tool that
would measure it properly; until a table is built from that, say "at least" rather than "zero".

## Standing limitation: realised-equity only

Every excursion, cushion and floor figure we quote from the daily R series is measured on REALISED
equity: a trade contributes its full R at its exit day and nothing while it is open. The max-loss
clause counts floating losses from open trades, so a 0% floor-hit rate from that series means "no
start reaches the floor on a realised-equity basis", not "the floor is never touched". Quote it that
way, with the cushion and the words "floating drawdown unmeasured", until a minute-level equity path
is built over the trade set.

Measured 9 December 2026, T740, two-leg EURUSD book. A minute-level equity path now exists over the
802 legs (M1 highs and lows, 2016-01-03 to 2025-12-31, every open leg marked at that minute's adverse
extreme, realised R booked at exit). The worst start-relative excursion is -16.92R against -15.41R on
realised equity, so the cushion at 0.50 percent per R is 1.54 points, not 2.29, and the size that
exactly touches the floor is 0.591 percent per R, not 0.649. The cushion line for this book reads
"1.54 points at 0.50 percent, marked on mid prices, with spread and swap not charged to open legs".
Clipping every leg's floating at -1R leaves the excursion exactly unchanged, so the whole extra 1.51R
is legs open and adverse together, not gaps through stops: one leg of 800 reached -1.17R and none
reached -1.5R. The realised-equity limitation still stands for every other book in the record; this
book is the one it has been lifted for.

## Standing limitation: start-date medians are conditional and biased short

A median days-to-target from the start-date table is the median among starts that REACHED the target,
not among all starts, so it is a lower bound on the typical wait: a start late in the data cannot take
a long path and still be counted as having reached. Quote it as "median among starts that reached,
with N% not yet reached". Where the share reaching is small the conditional median says little, and
the drift estimate (total R divided by years, at the same risk) is the cleaner central figure.

## A concurrency cap is descriptive until it runs on data it never saw

Measured 9 December 2026, T744. Halving every leg opened while another is already open, which is 42
percent of the 802 legs, improves the worst floating excursion from -16.92R to -11.77R and the cushion
at 0.50 percent from 1.54 to 4.12 points, and costs 12.11R of the book's 49.61R, 24.4 percent. Per
unit of return given up it buys 0.2126 points of cushion against 0.1705 for a uniform size cut of the
same cost, so it is a slightly better way to buy room than cutting size: the same 12.11R bought by a
uniform 24.4 percent cut gives 3.61 points against the cap's 4.12. But the entire gain is in
2016-2020. In 2021-2025 the capped book's excursion is -11.77R against -11.71R uncapped while its
return falls from +25.00R to +15.05R. At 0.50 percent it also cuts the pass rate from 63.4 to 42.0
percent to buy room the book does not need, because the floor is not touched at that size on either
basis. The rule was designed and measured on the same decade, so it stays descriptive and does not
enter the funding case until it runs on data it never saw.

## An absence is never established by a filename search

Standing check, recorded 9 December 2026 after T748. Any claim that something cannot be built, found
or reproduced must come from a content search for the thing itself, and where that claim would strike
a result, the search has to be shown. A filename or keyword scan is not evidence of absence.

Measured case, T738 and T748. The G1 series was reported missing and its figures struck as unverified
on the strength of a search for gap generators by filename, which found weekend_gap.py and
weekend_gap2.py and nothing else. The threshold was in eurusd_clock.py, inside a loop over k, in a
file whose name does not contain the word gap. Reloaded, it reproduces the struck row to the decimal:
114 fires, +14.66R, 55.3% win rate, +11.27R after the top 1% cut. The row was never wrong; it was
unlocated. A content search for atr and gap would have found it in one step.

The failure mode is worse than a wrong number, because it removes evidence rather than adding noise,
and a strike reads as verification to everyone downstream.

## A reconciliation asserts its coverage before it reports anything (12 December 2026)

**The rule, one sentence: before a join, a reconciliation or a scan reports a result, it prints the non-null
count of every field it joins on and of every field it computes from, and if any required field comes back with
more than a small fraction null the run is a failure that says so, rather than a report of the rows that did
join.**

The failure this exists to stop has one shape and five instances on 12 December alone. A tool returns something
plausible: a number, an empty list, or a clean-looking join. The empty one is the dangerous version because it
looks like success.

- A searchsorted returned 549 legs where the correct answer was 1,145.
- A grouping produced 11,142 pseudo-days.
- An off-by-one-R in an adverse-excursion test found 26 of 163 stop exits and reported a shortfall wrong by an
  order of magnitude.
- A gap signed inverted for shorts reported 98 percent of stops gapping and flipped a family's sign.
- A timezone-aware column left behind after the index was localised made every risk lookup null, and the
  reconciliation printed all-NaN in a shape that nearly read as a clean join.

**A join that finds nothing and a join that finds everything must not look the same in the output.** The control
is one sentence of code and it would have caught three of the five.

## An instrument with a baseline indistinguishable from zero cannot test a mapping (12 December 2026)

**The rule: before an instrument enters a transfer set, its baseline mean must be distinguishable from zero. If it
is not, it is excluded with the reason stated, and it is never reported as a pass or a fail.**

The occasion was the Monday transfer test of 12 December (T1032), where AUDUSD's baseline mean was +0.0014R and
AUDJPY's +0.0024R. Any ratio of drawdown to a mean that small is noise divided by noise, so both instruments
produced indices in the hundreds or no index at all depending on the variant applied, and counting them either way
would have been measuring the denominator. Two of six transfer instruments were therefore not testing anything,
which is why the verdict rests on the four that did.

This is the same shape as the coverage rule above: a number that cannot carry the inference it appears to support
must be excluded loudly rather than included quietly.

## A barrier hit rate cannot exceed the share of trades that reach the barrier (12 December 2026)

**The rule: before believing any rule built on a barrier, check its hit rate against the maximum favourable
excursion distribution. If the rule claims to hit a level more often than the trades ever reach that level, the
rule is broken.**

On 12 December an exit map produced a 1R target at +1.02R a trade and t 51.6, which would have been the best
result in the programme's history. The maximum favourable excursion distribution said only 46.8 percent of trades
ever reach +1R, while the rule claimed a 69.9 percent hit rate. Two sign errors sat under it: a short's target
hit was booked as a loss, and a short's target level was written so that it fired on almost every bar. Both were
invisible in the mean and the t, and neither would have been caught by looking harder at the result.

The check is cheap, it needs no second implementation, and it is the only thing that caught this one.

## Name the column on every figure (12 December 2026)

Every quoted mean and every quoted t carries the name of the column it came from, and no figure is quoted beside a
statistic computed on a different window or a different sample. The occasion: the RSI divergence row quoted
full-sample means beside out-of-window t values, which made two lines read the wrong way round, GBPJPY appearing
positive when its out-of-window mean is negative and AUDJPY appearing to carry +0.2962R when its out-of-window mean
is +0.0126R. The register caught it, the conclusion did not change, and the correction is T1063.

A table column is not a label. `net_v` and `net_all` sit one column apart and mean different decades.

## A family's held-out decade and the programme's look count are two axes (12 December 2026)

**2016-2025 is untouched by the USDJPY cell's parameters, which is why it is held out for that cell. The same
window has been read by enough families that it is spent at programme level, which is why a pass there is weaker
than a pass on virgin data.** Both statements are true at once. A reader who learns one and infers the other is
wrong in the direction that flatters us.

The case that settled it: orb_grid.py line 86, `tr=D[D.year<=2015]; va=D[D.year>=2016]`, is the grid that chose
`orb=90, eh=16`, so the parameters were chosen on 2005-2015 and 2016-2025 is the cell's validation window. Against
that, prereg_forward_two_arm_12dec.md line 116 records that 2016-2025 is development data at programme level and
that nothing in that record is out of sample. Neither sentence is wrong; they answer different questions.

From here every family registration states its own split **and** whether that window is spent at programme level,
as two fields, never one.

## Recurrence, exclusions and coverage are one family: a count that cannot carry the inference (12 December 2026)

**The user's definition, adopted here: an edge is a statistical advantage based on behaviour that repeats over
some time horizon. Power comes from how often the behaviour repeats, not from how long a position is held.**

Three rules follow, and they are the same rule three times. A number that cannot carry the inference it appears to
support must be excluded loudly rather than included quietly.

1. **Coverage.** Before a join or reconciliation reports a result, it prints the non-null count of every field it
   joins on. A join that finds nothing and a join that finds everything must not look the same.
2. **Exclusions.** Every cell reports, with its result, the number of candidate occurrences it excluded and the
   reason breakdown: half sessions, holidays, missing bars, gaps that jump the entry or the stop. A clean count and
   a count that dropped a fifth of the tape must not be able to look the same in the register.
3. **Recurrence.** Every cell reports fires per year and the number of independent repetitions behind its verdict.
   **Anything under about a hundred independent repetitions per decade is marked underpowered regardless of its
   numbers**, and an underpowered cell is not tested and failed, it is not tested.

The occasion for the third: the EURUSD clock G1 leg fires about 13 times a year, 134 repetitions a decade, and its
t of 1.68 on our list and 0.81 in the port are both consistent with anything at that recurrence. Its recorded
closure was withdrawn on 12 December and re-tagged underpowered (T1037).

## An out-of-decade claim must name the construction it was run on

Standing check, recorded 9 December 2026 after T749. Every claim that a result survives or fails on a
window outside its design decade must state which construction was tested and whether it is the same
object as the book. If the construction differs, the claim does not travel.

Measured case. "The book is not falsified on older data" was repeated for hours. The window tests ran
on the daily six-pair fade, which takes one position at a time on daily bars. The book's fade leg is
the same breakout signal but enters every breakout day regardless of an open position, which is why it
has 515 legs against the daily book's 236 and why the book can hold four legs at once. The verdicts
were real, the object was different, and the two-leg intraday book has no out-of-sample evidence at
all. The sentence is withdrawn.

The check costs one line: name the construction, name the object, say whether they match.

## An external audit's control must land at zero before its verdict counts

Recorded 9 Dec 2026 (T753). An auditor reported the nine USDJPY opening-range cells at about -0.54R
against a stored +0.10R. The same auditor's driftless control also came out at -0.54R, where a
driftless walk entered at a range extreme with a symmetric stop must average about zero.

A control that misses zero by the same amount as the finding has measured the auditor's own bias,
not the strategy. Its number is not evidence against the row until the control lands at zero, and
the fix belongs in the exit accounting: here the book is an almost exact 50/50 split between stop
exits averaging -1.006R and clock exits averaging +1.312R, so any engine that counts the stop share
at 80 percent, or the clock leg at -0.08R, will reproduce -0.54R from the same entries.

The same rule runs the other way: when handing work to an auditor, hand over the per-trade file with
entry, stop, risk, exit reason and exit price on every row, plus the cost charged, so the exit
accounting can be checked line by line instead of inferred from a summary.

## The challenge objective never relaxes the evidence threshold, and a 60-day target is not evidence

The owner's standing instruction, set while closing the RSI(2) index mean reversion and the USDJPY
opening-range cells (relayed by main, 9 Dec 2026 20:03; recorded as T754 and T755).

Two things follow, and both are rules rather than preferences:

1. **The objective is not a reason to lower the bar.** A funding challenge is a 60-day target, and a
   construction that clears a 60-day target has shown nothing about whether it has an edge. The
   statistical bar is set by the evidence question and stays where it is, whatever the clock on the
   account says. A 4.3 t-bar does not become 3.87 because the target is 8 percent in 60 days.
2. **A 60-day target is not evidence.** Passing a challenge is a single draw from a distribution,
   often a favourable one, and it is not a measurement of the construction. The unit of evidence is
   the registered test on the untouched window, not a funded account that survived two months.

The corollary for how rows are written: a rejection names the registered metric it failed on, and a
pass names the frame it passed on. "It would probably pass a challenge" is neither.

## Three wording rules that keep a rejection from being read as a pass

Recorded 9 December 2026, on the owner's corrections before the ledger was finalised (T756, T757, T758).

1. **Non-overlapping is not independent.** A count of non-overlapping trades is a count of
   observations, not of independent draws: the trades remain serially dependent through regime and
   through volatility clustering. Write "non-overlapping trade observations" and say which standard
   errors handled the dependence.

   Then label every number with the statistic it is. A method that reports an estimate, a standard
   error and a t is three numbers, and "0.27, 0.27, 0.25" across three methods is unreadable without
   saying whether each is an error or a ratio: the same figure cannot be both, and a bar stated in t
   cannot be checked against a standard error. Report the paired daily difference, its standard error
   and its t separately for each method, and where an output does not establish one of them, say so
   rather than filling it in from the others. The agreement between methods is only worth reporting
   once the thing being compared is named.
2. **The acceptance bar is one-sided in the predicted direction.** t at least 4.3 in favour of the
   strategy, never |t| at least 4.3. A large negative t fails regardless of magnitude, and the
   absolute-value form invites the reading that a strong result against the strategy would pass.
3. **A plateau is a sensitivity check, not a count of evidence.** Cells that share the same days,
   mostly the same entry bar and the same stop construction are one result seen through two
   parameters. Nine of them positive bounds how knife-edge the result is; it does not multiply the
   evidence. A family whose only support is a plateau is one cell wide.

## The cable prior_R gate is closed (9 December 2026)

The owner closed it on the point-in-time retest (T760, T761, T762). The gate is not to be reopened, the
0.9074 cut is not to be moved, and a reversed gate is not to be tested: a gate keeping the low end of
prior_R would be a new construction with its own registration, its own cut and its own four checks.

**Why it closed.** At the frozen cut, on a series whose every input is known at least nine hours before the
entry, the gate keeps the worse half of the book. Gated +0.0425R against +0.0862R ungated, return-to-drawdown
1.34 against 8.56, and held out 2016-2025 +0.0033R a trade, +4.44R in ten years, ret/DD 0.05, against a
claimed 17.3. Held out, the excluded set averages +0.1362R. All three substantive checks fail: held out,
shuffled (0.9th percentile of 1,000 relabellings, bar above the 95th) and sequential (14.5 percent against
34.1 at 60 days and 1.50 percent risk). Cost passes at 0.0300R and is not the explanation.

**The provenance caveat that travels with it.** 0.9074 was frozen on the look-ahead series, where it kept
about 34 percent of days; on the clean series the same number sits at the 47.8th percentile and keeps 52.5
percent. It does not transfer as a percentile, so the retest tested the frozen number and not the rule's
best level. A fail is clean evidence and a pass would not have been. It was a fail.

**What this does not touch.** The ungated cable book and the patched baseline in section 20 stand as a
separate result. The gold and index gates were local backward reconstructions on their own instruments and
are unaffected. T575 to T599 stay withdrawn. The cross-market holdout is untouched and parked rather than
rejected.

**How the gate is to be described from here.** Not as a filter that failed to add, but as one that removed
the better half of the book on a clean series. The stored ladder that made it look like a filter, top
quintile +0.591R, was ranking days by the trade day's own range, which is the outcome it was predicting.

## The evidence bar, and where the number comes from (9 December 2026)

The 4.3 bar is a calculation, not a convention, and it has never been written down here with its formula.
It is the one-sided normal quantile at a family-wise 5 percent across the programme's trial count M:

    bar(M) = Phi^-1 (1 - 0.05/M)

| M | 0.05/M | bar |
|---|---|---|
| 5,771 (8 Dec, first tranche) | 8.664e-06 | 4.2968 |
| 6,214 (9 Dec 00:05) | 8.046e-06 | 4.3132 |
| 6,654 (T543) | 7.514e-06 | 4.3283 |

Two-sided would give 4.45 at the same M and is not the number in the record. T426 corroborates it from a
different construction, a max-|t| bootstrap of 4.31 over 2,000 year-resamples on an 18-cell family.

Two properties are worth keeping in view. The bar is strictly decreasing in M alone, so it cannot be fitted
to the sign or size of any result: moving it to 4.0 would need M of about 1,150. And M counts tests, not
outcomes, so the bar responds to how much was tested and not to what any test returned. A design that
inherits this bar inherits both properties; a design that sets its own bar has to justify the number.

Recorded 9 December 2026, on the owner's precondition that the provenance of the bar be established
independently of 2016-2025 outcomes (T763).

### The bar has to be recomputed at the count in force, and the number 4.30 was not (10 December 2026)

The formula above is right and the number 4.30 stopped being right. 4.30 is the correct two-decimal threshold
for a family of 5,854 cells: it was stated on 8 December at M 5,771, where the calculation gives 4.2968, and
it was still correct at 5,804. By 9 December the count was 6,214, where the calculation gives 4.3132, and by
that evening it was about 6,654, where it gives 4.3283. Those later reports quoted the bar only as "about
4.3", which is a correct rounding of 4.3283, while the two-decimal form 4.30 was never restated.

So the bar in force was 0.0283 t-units too lax at the last documented count, and more than that at the count
in force today, which no record states. A threshold that becomes more stringent as the count grows preserves
the family-wise rate only if the number is recomputed at the count actually reached. No verdict in the ledger
was affected: no row was promoted on a positive t inside the 4.30 to 4.3283 band. That is luck, not
calibration.

Two documentary defects sit under it. The count is hand-carried and is not reproducible: it began as a
documented floor of 407 cells plus an estimate of 300, it was reported as 950 and 660 two minutes apart on
7 December, and it rose by about 4,500 cells between 7 and 8 December from a predecessor register that is not
on disk. And the level moved without a recorded decision: every statement up to 7 December 03:22 fits a 10
percent one-sided level, including the first, which is labelled 5 percent; every statement from 09:30 onward
fits 5 percent.

From here, quote the bar as the formula evaluated at the count, and quote the count beside it. The choice
between restating the bar, keeping 4.30 by explicit decision, or adopting the formula as the rule belongs to
the owner and is open. Every option needs an auditable cell register first. Audit and evidence:
`/downloads/bar_calibration_audit_10dec.md` (T764).
