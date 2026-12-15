# Rebuild specification: CABLE-GATE + YEN90 and the challenge arithmetic

Written 9 December 2026 for an independent implementation. It is a specification, not a
description of any existing program: it names no code, no function and no file of the
original implementation. Everything needed is either in this document or in the input
data files it names.

The purpose is a trade-by-trade comparison against a result that already exists. Read
section 12 before starting: it lists the numbers the rebuild has to reproduce, and
section 11 lists the only places a correct rebuild is allowed to differ.

---

## 1. What is being built

Two independent daily trading rules on foreign exchange, each taking at most one trade a
day and both flat by 16:00 London, plus the arithmetic that turns their daily results
into pass and fail outcomes on a two-phase funded-account challenge.

- **Arm 1, CABLE-GATE.** GBPUSD. A 60-minute opening-range breakout inside the London
  session, taken only on days that pass a volatility gate.
- **Arm 2, YEN90.** USDJPY. A 90-minute opening-range breakout inside the same session,
  no gate, sized at half of arm 1.

The two arms are summed into one book. The challenge arithmetic is applied to that book's
daily results and to arm 1 alone.

## 2. Data sources, and the clock defect that governs everything

**Arm 1 minute bars.** HistData archives of GBPUSD one-minute bars, one zip per calendar
year, 2005 to 2025 inclusive, in `/downloads/data/hist/GBPUSD_<YEAR>.zip`. Each archive
holds one CSV: semicolon separated, no header, six columns in the order timestamp, open,
high, low, close, volume. The timestamp is `YYYYMMDD HHMMSS` and it is **New York local
time including United States daylight saving**.

**Arm 2 minute bars.** The same archive series for USDJPY,
`/downloads/data/hist/USDJPY_<YEAR>.zip`, same layout, same timestamp convention.

**The clock.** This is the single most important line in the document. Convert every
timestamp as follows and do nothing else:

    naive timestamp -> interpret as America/New_York -> convert to Europe/London

Do not add a fixed number of hours. Do not assume the source is UTC minus five with no
daylight saving; it is not, and a fixed offset puts the whole London session one hour
late from late March to late October. Do not read any other minute panel for these two
instruments, even one that looks equivalent: the numbers below were produced from these
archives under this conversion, and a different panel will move the session boundary and
therefore every entry.

Drop timestamps that fall in a daylight-saving gap or fold rather than guessing them.
They occur at 01:00 to 02:00 New York, which is 06:00 to 07:00 London at worst, outside
the trading session, so no trading bar is lost.

**Daily volatility series for the gate.** A separate stored file, described in section 6.
It is an input, not something to be derived.

**Two clocks in the output.** All rule times are London wall clock. Record entry and exit
timestamps in London time and also in UTC, because the comparison file uses UTC.

## 3. Bars, sessions, and the trading-day calendar

A **bar** is one minute: open, high, low, close of that minute.

A **session** is the bars whose London time of day is at or after 08:00 and before 16:00.
That is 480 minutes when the data is complete.

A session is **tradeable** if it contains at least 470 one-minute bars. Sessions below
that are dropped entirely: no trade, and no attempt to trade. Do not use a "at least 55 of
the first 60 bars" rule instead; on this data it admits 117 extra short sessions (half
days, 240 to 469 bars) that the 470-bar rule excludes, and those extra sessions change the
trade list.

The **trading-day calendar** for the challenge arithmetic is a separate and slightly wider
set: every date on which the GBPUSD minute series contains at least 900 bars with London
time of day before 17:00. From 2016-01-04 to 2025-12-31 that is 2,476 dates. It is wider
than the tradeable-session set (2,470) by seven dates, and the difference matters: a date
on the calendar with no trade is still a day inside a challenge, with zero profit and loss.

## 4. Arm 1: CABLE-GATE

Instrument GBPUSD. One trade a day at most.

**Opening range.** The first 60 bars of the session, 08:00 up to but not including 09:00
London. Range high is the maximum high over those bars, range low the minimum low. If the
range high equals the range low, the day is not traded.

**Break detection.** Walk the session's bars in time order starting with the bar at 09:00.
The first bar that satisfies either high > range high or low < range low is the break bar.
Stop at that bar: no second attempt, no waiting for a preferred direction, no trade if
neither condition is ever met.

If a single bar breaks both extremes, decide the direction from that bar's own open: long
if the open is at or above the midpoint of the range, short otherwise.

**Entry, and the fill assumption.** This is a stop order resting at the range extreme.

- Long: the entry price is the range high, unless the break bar opens above the range
  high, in which case the entry price is that bar's open. The open is worse, and the worse
  price is the honest fill.
- Short: the entry price is the range low, unless the break bar opens below the range low,
  in which case the entry price is that bar's open.

Entry time is the timestamp of the break bar, not the next bar.

**Stop.** The opposite extreme of the same range. A long carries its stop at the range low;
a short carries its stop at the range high. The stop is set at entry and never moved,
never trailed, never widened.

**R.** The entry-to-stop distance in price:

    R = |entry price - stop price|

Every result is quoted as a multiple of that trade's own R. If R is zero the day is
dropped.

**Exit.** Two ways out, and only two.

1. Stop. Scan the bars from the entry bar onward, inclusive, and take the first bar whose
   adverse extreme reaches the stop distance: for a long, low <= stop; for a short,
   high >= stop. The fill is the stop price, unless that bar opens beyond the stop, in
   which case the fill is that bar's open. Exit time is that bar's timestamp.
2. Session close. If the stop is never reached, the exit is the close of the last bar of
   the session, which is the 15:59 bar. Equivalently: the open of the first bar at or
   after 16:00 London, in continuous data the same price. Exit time is 16:00 London, and
   the trade is never held overnight.

There is no profit target, no trailing stop, no partial exit, no time stop other than the
session close, and no re-entry after a stop-out.

**Within-bar ambiguity.** Resolve it against the strategy: if a bar touches the stop, the
stop is taken at that bar, with no credit for anything favourable that happened in the same
minute. Bars are never inspected at finer resolution than one minute.

**Gross and net R.** Gross R is the signed price move divided by R:

    gross R = direction * (exit price - entry price) / R

with direction +1 for a long and -1 for a short. Net R is gross R minus the cost of
section 5, expressed in R.

## 5. Costs

Charge a round turn, both sides together, as a fixed number of basis points of the entry
price:

- GBPUSD: 0.62 basis points
- USDJPY: 0.60 basis points

One basis point is one ten-thousandth of the price. The round turn in price is therefore
0.62/10,000 times the entry price for GBPUSD. Expressed in R:

    cost in R = (round turn in price) / R

On the gated arm 1 series the cost averages 0.0312R a trade, because the stop distance is
30 to 40 pips and the round turn is a fraction of a pip. Narrow ranges cost more: 63 of the
522 trades cost above 0.05R, and one costs 0.1125R.

**Do not apply a cost skip if you want to match the reference series.** The reference series
keeps every trade, including the one above 0.10R; across the 4,936 ungated arm 1 trades, 36
cost more than 0.10R, the worst at 0.1743R. The 0.10R rule belongs to the forward recorder,
who skips such a trade and records the skip. It is stated here so the rule is not lost, and
kept out of the reference numbers so the comparison is like for like.

## 6. The gate on arm 1

The gate keeps days whose prior volatility is high. It is a filter on the day, not a signal.

**Formula.**

    prior_R = (H_prior - L_prior) / ATR

    TR_i  = max(H_i - L_i, |H_i - C_(i-1)|, |L_i - C_(i-1)|)
    ATR   = plain mean of the last 20 true ranges, no Wilder smoothing, ending on the prior bar
    prior = the last daily bar strictly before the trade date
    day   = the UTC calendar date of each daily bar's timestamp

A day is traded only if `prior_R` for that day is greater than the cut.

**Where the numbers come from.** The stored series, and nowhere else:

    /downloads/prior_R_2005_2025-59000922.csv
    columns: date, pair, prior_R, prior_atr, src
    filter: pair == 'GBPUSD'
    use the row whose date equals the trade date
    the series runs 2005-01-03 to 2025-12-31, 5,445 GBPUSD rows and 5,444 GBPJPY rows

The `src` column carries three values and does not mark a difference in the formula:
`hist_pairR` on 5,216 rows (2005 to 2019), `trade_list` on 5,159 rows (2020 to 2024) and
`m1_2025` on 514 rows (2025). Filter on pair and date, never on `src`.

**Never rebuild this series from daily bars aggregated out of the minute data.** Doing so
gives a different distribution: the 60th percentile of the rebuilt series is 1.0186 where
the stored series gives 0.9074, so the same rule keeps a different set of days and the
trade list no longer matches. The stored series is the input. The formula above is
documented so the rule can be understood and so the series can be extended past
2025-12-31 on a daily feed, and any such extension must first be validated against the
stored series over 2005 to 2025.

**The two cuts, both fixed constants.**

- **1.0** is the recorded arm: the round number chosen before any result was seen, the
  statement "the prior day's range was at least its own 20-day average". On the stored
  series it keeps 25.9% of trading days: 1,279 trades over 2005-2025, of which 522 fall in
  2016-2025.
- **0.9074** is the fitted shadow, what the historical ledger rows were measured at. It
  keeps 34.1% of trading days: 1,683 trades over 2005-2025.

Both constants are fixed. Do not re-derive either one from any rebuilt series, do not
optimise them, and do not mix trades from the two cuts in one series.

A day with no row in the stored series is not traded: the gate fails closed. Six of the
4,936 arm 1 dates are in that position, all of them early.

## 7. Arm 2: YEN90

Instrument USDJPY. One trade a day at most. Every rule is arm 1's except three:

- Opening range is 90 bars, 08:00 up to but not including 09:30 London; the break scan
  starts at 09:30.
- No gate. Every tradeable session is traded.
- Size is 0.50 of the risk unit.

Everything else is identical: same session, same break rule, same midpoint tie-break, same
stop at the opposite extreme, same two exits, same cost treatment at 0.60 basis points.

## 8. The daily series, and sizing

**Daily result in R.** For each calendar date, the sum of the net R of that date's trades.
A date with no trade has a result of exactly zero. There are no multi-trade dates in the
reference series: both arms take at most one trade a day, so a date carries one trade per
arm or none.

**The book.** Arm 1 at full weight, arm 2 at 0.50:

    book daily R = net R of arm 1 that day + 0.50 * net R of arm 2 that day

**Sizing.** The money risked on one trade is a fixed percentage of account equity read at
the moment of entry:

    size in lots = (risk percent * equity) / (stop distance in pips * pip value per lot)

rounded down to the nearest 0.01 lot. Compounding is on: equity is read at entry, not fixed
at the start of the challenge. At a 1.50% setting arm 1 risks 1.50% of equity a trade and
arm 2 risks 0.75%. At a 1.25% setting arm 1 risks 1.25% and arm 2 0.625%.

For the challenge arithmetic it is enough to work in R and compound: a day's result moves
equity by

    equity_after = equity_before * (1 + risk_percent/100 * R_day)

The two arms may hold positions at the same time; they are separate instruments and the sum
of the two risk units is the day's maximum exposure.

## 9. Challenge arithmetic

A challenge is one attempt at the two-phase program. Each challenge starts from a balance of
100 units with a fresh balance; challenges do not share equity.

**Phase 1.** Target: equity reaches 1.08 times the phase-1 starting balance, which is
+8%. Floor: 0.90 times that same starting balance, a 10% static drawdown that never moves.

**Phase 2.** Begins the next trading day after the phase-1 target is reached. Target:
equity reaches 1.05 times the balance at the moment phase 1 was cleared, which is +5%. Floor:
0.90 times that same new balance, again static and never moving.

**Daily limit.** If a single day's loss exceeds 3% of that day's starting equity, the
challenge ends as a daily-limit failure. This is the configuration being measured. The
vendor's alternative is 5%; report both if asked, but the reference numbers in section 12
are at 3%. On this book the daily rule never binds.

**Order of checks within a day.** Apply the day's profit and loss. Then test the daily
limit against the day's starting equity. Then test the floor. Then test the target. If a
day's loss would breach both the daily limit and the floor, record it as a daily-limit
failure.

**Terminal outcomes.** Exactly three: passed (both phases cleared), failed (the floor or
the daily limit was touched in either phase), censored (still running when the data ends).
A censored challenge counts as neither a pass nor a failure, and the pass rate is

    pass rate = passes / (passes + failures)

**The 60-day variant.** A challenge still open 60 calendar days after its first trading day
fails on time, and that failure is recorded separately from a floor failure. The clock is
measured in calendar days from the challenge's first trading day, not in trading days.

**The unclocked variant.** No time limit. A challenge runs until a barrier is touched or
the data ends. This is the program's real rule: the two-phase standard has no time limit,
and the 60-day window is the account holder's own objective rather than the vendor's.

**Minimum trading days.** The vendor requires three trading days a phase, waived under the
3% daily configuration. It does not bind on this book and is not part of the reference
numbers.

## 10. The two frames

**Sequential, non-overlapping.** This is the headline frame. One challenge at a time on the
actual daily sequence. When a challenge ends, by pass, failure or time, the next challenge
starts on the next trading day, from a fresh balance of 100. Every attempt is counted and
carries a challenge fee of 32 currency units. A challenge still open at the end of the data
is censored. Trading days are counted in trading days from the calendar of section 3, and a
day with no trade still counts as a day.

**Overlapping monthly starts.** The second frame, used only as the distribution of a single
attempt. Start a challenge on the first trading day of each month, run each independently
to a barrier or to the end of the data, and count it censored if neither barrier is reached
inside the window. Starts may overlap and share trades. Report it beside the sequential
frame, never instead of it.

## 11. Where a correct rebuild may legitimately differ

Check these before reporting a disagreement as a defect:

1. **Clock conversion.** A fixed-offset conversion instead of a true New York to London
   conversion moves the session by an hour for roughly seven months of each year. This is
   the known failure mode and it changes thousands of bars.
2. **Session bar filter.** 470 bars, not 55 of the first 60.
3. **Break bar inclusion.** The break bar itself is the entry bar, and the stop scan
   includes it.
4. **Within-bar resolution.** Stop first, no favourable credit in the same minute.
5. **Gap fills.** Entry at the bar's open when the open is beyond the extreme, exit at the
   bar's open when the open is beyond the stop. Skipping either makes results look better
   than they are.
6. **The gate series.** Read, never rebuild. If the 60th percentile of the rebuilt series
   comes out at 1.0186 rather than 0.9074, the rebuild is on the wrong series.
7. **Float storage.** The original caches bars as single precision. Expect differences in
   the fifth significant figure of a price, and in the last digit of a break test when a
   high sits within a fraction of a pip of the range extreme. Tolerate a handful of such
   days, and list them rather than hiding them.
8. **Trading-day calendar.** 900 bars before 17:00 London, not the tradeable-session set.
   Using the session set changes day counts by seven days across ten years.

## 12. Reference numbers the rebuild must reproduce

**Arm 1 trade count, 2005-2025:** 4,936 trades ungated, of which 1,279 pass the cut at 1.0
and 1,683 pass the cut at 0.9074. In 2016-2025: 2,459 ungated, 522 at the cut of 1.0.

**Arm 1, cut at 1.0, 2016-2025, 522 trades:** 295 exits at the session close and 227 at the
stop; 249 long and 273 short; mean gross R +0.6688; mean net R +0.6377.

**Trading-day calendar 2016-01-04 to 2025-12-31:** 2,476 days.

**Sequential board, arm 1 alone, cut 1.0, risk 1.25%, 3% daily limit, unclocked.** 26
challenges started, 24 passed, 1 failed on the floor, 1 censored. Pass rate 96.0%. Trading
days per challenge: mean 94.5, median 63, shortest 17, longest 281; the single failure took
125 days. Total challenge fees 832.

**The same book at other settings, unclocked, as pass rate and fee total.** Arm 1 cut 1.0 at
1.50%: 83.3%, 1,184. Blend cut 1.0 at 1.25%: 92.1%, 1,248. Blend cut 1.0 at 1.50%: 87.2%,
1,536. Arm 1 cut 0.9074 at 1.25%: 89.2%, 1,216. Arm 1 cut 0.9074 at 1.50%: 82.2%, 1,472.
Blend cut 0.9074 at 1.25%: 87.0%, 1,504. Blend cut 0.9074 at 1.50%: 84.2%, 1,856.

**With the 60-day cutoff, same order, pass rate and fees:** 24.2% and 2,016; 33.8% and
2,112; 36.4% and 2,144; 51.4% and 2,336; 32.3% and 2,112; 39.4% and 2,304; 46.5% and 2,304;
50.0% and 2,528.

**The per-trade ledger** that accompanies this specification is the arm 1 cut 1.0 at 1.25%
sequential run: 522 trades, each with the challenge it belongs to, and 26 challenge rows
with the phase-1 clearance date, the phase-2 start date, the terminal outcome and the peak
and low equity of each attempt.

## 13. Out of scope

The live broker record, the funded period after a pass, slippage beyond the fixed round
turn, any position sizing other than the two settings above, and any change to the rules in
this document. The point of the rebuild is to confirm or break the numbers in section 12,
not to improve them. A rebuild that produces better numbers has probably changed a rule.
