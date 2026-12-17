# Pre-registration: H4 EMA pullback, EURUSD and GBPUSD

registration_id: FX-H4-EMAPB-2026-12-17
created_at_utc: (filled by hash step)
status: FROZEN BEFORE ANY STRATEGY RESULT WAS COMPUTED

No cell below was added after a result was seen. No parameter was tuned. If a cell
fails to run for a mechanical reason it is reported as NOT RUN, never replaced.

## 1. Specification (as given by the requester, not altered)

Instruments: EURUSD and GBPUSD, separately.
Timeframe: H4 only. Signal evaluated on bar close, entry at the next bar's open.
Indicators: EMA(20) on close, EMA(50) on close, ATR(14).
Long entry: EMA20 > EMA50 and close > EMA20 and previous close < EMA20.
Short entry: EMA20 < EMA50 and close < EMA20 and previous close > EMA20.
Stop loss: 1.5 x ATR(14). Take profit: 2R = twice the stop distance.
Break-even: move stop to entry once the trade reaches 1R.
One position per instrument at a time, no pyramiding.

Risk and guards:
- Risk 0.75% of equity per trade.
- Maximum 2 trades per day.
- Personal daily loss stop 2.5% (stops new trades for the rest of that day).
- Maximum loss guard 8% (halts the strategy).
- No new trades after Friday 20:00 UTC.
- News filter: no new entries within 30 minutes either side of a high-impact event.

Pass criterion (as given): positive net expectancy in R, same sign on both
instruments, holding in the 2017-2025 out-of-sample period, and large enough to
matter against the account arithmetic: an 8% phase-one target inside a sensible
number of trades.

## 2. Data

- Source: HistData.com free M1 ASCII quotes, one file per instrument-year,
  EURUSD and GBPUSD, 2001 through 2025 (50 files). Vendor format:
  `YYYYMMDD HHMMSS;open;high;low;close;volume`, semicolon separated.
- Sample window: all bars with UTC timestamp from 2001-01-01 00:00 to
  2025-12-31 23:59. Nothing before or after.
- Cleaning: drop duplicate timestamps (keep first), sort, drop bars with
  non-positive or non-finite prices, drop bars where high < low. No other
  filtering, no outlier removal, no smoothing.

### 2.1 The timestamp trap (vendor documents fixed EST; brief says NY local with DST)

Offset is derived per week from the market open/close boundaries, not assumed:

1. For each instrument, find every gap of more than 24 hours between consecutive
   M1 bars. That is the weekend gap.
2. The FX week opens Sunday 17:00 America/New_York and closes Friday 17:00
   America/New_York. Convert both to UTC using the IANA America/New_York rules
   (so 22:00 UTC in EST weeks, 21:00 UTC in EDT weeks).
3. For each week, offset_week = stamped_first_bar - expected_utc_open, rounded to
   whole hours. Classify the week: offset -5h in a winter week and -4h in a summer
   week = "NY local with DST" (the brief's claim); -5h in both = "fixed EST" (the
   vendor's claim). Weeks where the gap is not a clean weekend gap (holiday
   short weeks, early closes, missing data) are classified from the nearest
   resolved week in the same DST regime, and counted and reported.
4. If more than 5% of weeks in any calendar year cannot be classified, the year
   is flagged and its classification is reported rather than silently defaulted.
5. Validation on NFP days: for every high-impact employment report date in the
   calendar (section 4), the single largest 1-minute high-low range of that day
   must fall on the 08:30 New York minute (13:30 UTC in EST, 12:30 UTC in EDT).
   The pass rate is reported. This tests the derived offset independently of the
   gap method.

All times in the engine are UTC epoch seconds.

### 2.2 H4 bar alignment (primary)

Primary alignment: fixed 4-hour buckets on the UTC epoch, boundaries at
00:00, 04:00, 08:00, 12:00, 16:00, 20:00 UTC. Bars are labelled by their opening
timestamp; a bar's close is the close of its last M1 bar. Empty buckets produce
no bar.

Why: it is deterministic, DST-free, identical on both instruments, and
reproducible by anyone from the same M1 files. The alternative conventions in
circulation are broker server time (GMT+2/+3, which shifts H4 boundaries by two or
three hours and therefore changes which bar closes where relative to the session)
and NY-17:00 anchored bars (22:00/21:00 UTC). Because the brief warns that the
boundary choice changes the signal, the NY-17:00 anchored alignment is
pre-registered as diagnostic cell K, reported alongside, and explicitly NOT part
of the verdict.

### 2.3 Cost model

All path decisions (stop, target, break-even trigger) are evaluated on the raw
M1 mid/last prices. Costs are applied to fills:

- entry_fill = mid_entry + (spread/2 + slip) for a long, minus the same for a short.
- exit_fill  = mid_exit  - (spread/2 + slip) for a long, plus the same for a short.
- Round-turn cost is therefore spread + 2 x slip in price terms.
- spread: EURUSD 1.0 pip, GBPUSD 1.5 pips. These are assumptions, stated as such:
  the brief fixes "spread plus one pip of slippage" but does not give a spread
  level, so a conservative retail spread is used and the cost drag per trade is
  reported in R so the reader can see what spread would be needed for break-even.
- slip: 1.0 pip per side (entry and exit), as specified.
- commission: $5 per lot round turn (primary, swap-charged account).
  Diagnostic cell J uses $10 per lot round turn and no swap (swap-free account).
- swap: charged per night on both legs using the overnight differential, no
  broker markup (an optimistic assumption for a swap-charged account):
  EURUSD differential = ECBDFR - DFF, GBPUSD differential = IUDSOIA - DFF
  (FRED, daily). A long position receives base and pays quote, so per night
  P&L += sign * (r_base - r_quote)/365 * notional_usd, with sign +1 long,
  -1 short. A "night" is a crossing of 17:00 America/New_York; every calendar
  day crossed is charged once, so a position held over a weekend is charged for
  Saturday and Sunday as well.
- pip value: $10 per pip per lot for both pairs (USD-quoted). 1 lot = 100,000.

### 2.4 Position sizing and account

- Initial equity $5,000 (the FundingPips $5,000 evaluation).
- risk_usd = 0.75% of equity at entry. R (the trade's initial risk) = risk_usd.
- lots = risk_usd / (stop_pips * 10), rounded DOWN to the 0.01 lot step,
  minimum 0.01 lot. No leverage or margin constraint is modelled; this is
  reported as a simplification (at 0.75% risk with a ~40 pip stop the notional is
  well inside any 1:100 leverage on $5,000).

## 3. Engine decisions (fixed here, before results)

- Indicators are computed on H4 closes. EMA(n): standard recursive EMA seeded
  with the SMA of the first n closes, alpha = 2/(n+1). ATR(14): Wilder smoothing
  of true range (TR = max(high-low, |high-prev_close|, |prev_close-low|)), seeded
  with the mean of the first 14 TRs, alpha = 1/14.
- Signals use only bar t (close, EMA20_t, EMA50_t) and bar t-1 (close). No value
  from bar t+1 or later enters the decision.
- Warmup: no entry is taken until 100 H4 bars have closed on that instrument.
- Entry: at the open of bar t+1. Entry price = the open of the first M1 bar at or
  after that timestamp. If the instrument is flat and a signal fires, the entry is
  attempted; all guards below can veto it and the signal is then discarded (it is
  not carried forward).
- Stop distance = 1.5 * ATR14 at bar t, measured from the entry fill. Target =
  entry +/- 2 * stop distance.
- One position per instrument. A signal that fires while a position is open is
  ignored. No reversal, no pyramiding, no re-entry after a stop within the same
  signal.
- Intrabar resolution on M1 bars inside the trade: for each M1 bar in order,
  the stop is tested before the target (worst case), and the break-even trigger
  is tested before the stop in the same bar only if the bar's high (long) is at
  least entry+1R; the moved stop is applied from the NEXT M1 bar, never within the
  bar that triggered it. This is the pessimistic reading in both directions.
- Gap handling: if an M1 bar opens beyond the stop, the exit is at that open
  (worse than the stop). Same for a target gap.
- Break-even: when the M1 high (long) or low (short) reaches entry +/- 1R, the
  stop moves to the entry fill price and stays there. Diagnostic cell I reruns
  identical entries with break-even switched off.
- Guards, all evaluated at the moment of entry, in this order:
  1. Instrument flat, signal present, warmup complete.
  2. Equity above the halt floor (8% guard) - otherwise no new trades ever again.
  3. Fewer than 2 entries already taken on that instrument in the current UTC
     calendar day.
  4. Realised equity for the current UTC day is above -2.5% of the day's opening
     equity. (Unrealised P&L is not included: the daily stop is measured on
     realised equity at the entry decision.)
  5. Entry timestamp strictly before Friday 20:00 UTC.
  6. Entry timestamp not within +/-30 minutes of a high-impact event timestamp
     (inclusive of the 30-minute boundaries).
- "Day" for the two-per-day and daily-loss rules = UTC calendar day. This is
  stated because broker server days differ; UTC is chosen as the DST-free
  reference the whole model already uses.
- Equity: initial 5000, updated by realised P&L. Positions are sized off equity
  at entry, so sizing compounds (and de-compounds) through the sample.
- 8% maximum loss guard: static floor at 0.92 * 5000 = $4,600. If equity touches
  or falls below it, the strategy halts permanently for that instrument (no new
  entries), and the halt date is reported. Open trades are still managed to exit.
- Trades still open at the end of the sample are closed at the last available M1
  close and marked as forced exits.

## 4. News filter source

Source: economyfacts.us economic calendar archive
(https://economyfacts.us/data/economic-calendar-history.csv, CC BY 4.0), which
carries scheduled release times in UTC (start_utc). This is the high-impact
calendar available to this run; the brief refers to "the calendar we already
hold", and this is the archive that is reachable and dated to 2026-12-15.

High-impact set, fixed now, by `kind`:
jobs (employment situation / NFP), cpi, ppi, retail-sales, gdp, pce,
durable-goods, and FOMC rate decisions.

FOMC rows in this archive are all-day meeting records with no clock time. For
those, the event timestamp is taken as 14:00 America/New_York on the meeting's
last day (the standard statement time), converted to UTC with DST rules.

Rows with no start_utc are dropped from the filter (they cannot place a 30-minute
window). Per-year counts of the high-impact set over 2001-2025 are reported so any
year with thin coverage is visible rather than silently unfiltered. The archive is
US-only: the filter therefore covers US high-impact events and does not cover
euro-area or UK releases. That limitation is reported, not hidden.

## 5. Cells (every cell that will be run)

Primary (these decide the verdict):
A. EURUSD, full sample 2001-2025, break-even on, primary costs.
B. GBPUSD, full sample 2001-2025, break-even on, primary costs.
C. Combined A+B pooled, full sample.
D. EURUSD, in sample 2001-2016.
E. GBPUSD, in sample 2001-2016.
F. EURUSD, out of sample 2017-2025.
G. GBPUSD, out of sample 2017-2025.
H. Combined, in sample and out of sample.

Diagnostics (reported, never used to choose the headline result):
I. Break-even switched off, identical entries and exits: EURUSD and GBPUSD,
   full sample and out of sample.
J. Swap-free account: $10 per lot round turn and no swap, break-even on:
   EURUSD and GBPUSD, full sample and out of sample.
K. NY-17:00 anchored H4 alignment (bars starting 22:00 UTC in EST weeks, 21:00
   UTC in EDT weeks), break-even on, primary costs: EURUSD and GBPUSD, full
   sample and out of sample.
L. Data diagnostics: per-week offset classification counts, NFP-minute pass
   rate, gap counts, bars per year per instrument, count of entries vetoed by
   each guard.

Per cell statistics, for each instrument and pooled: trade count, win rate,
expectancy in R gross and net, mean R, standard deviation of R, average trades
per calendar day and per trading day, daily P&L distribution (mean, sd, worst
day, 1st/5th/25th/50th/75th/95th/99th percentiles, count of days below -2.5% and
below -5%), maximum drawdown on closed equity, whether the 5% daily loss limit or
the 10% total loss floor is ever breached, and the cost drag in R per trade.
R for a trade is its own initial risk in USD (0.75% of equity at entry), so R
multiples are comparable across the sample even as equity compounds.

Gross = before spread, slippage, commission and swap (pure price result on the
same trades). Net = after all of them. Net is the result.

## 6. Decision rule (fixed)

PASS requires all of:
1. Net expectancy in R > 0 in F (EURUSD 2017-2025) and in G (GBPUSD 2017-2025).
2. Net expectancy in F and in G each >= 0.053 R per trade. Derivation, fixed now:
   "a sensible number of trades" is defined as 200 trades per instrument. To gain
   8% at 0.75% risk per trade needs 0.08 / 0.0075 = 10.67 R of profit, so the
   required per-trade net expectancy is 10.67 / 200 = 0.0533 R.
3. Net expectancy > 0 in the full sample A and B (sign consistency with the
   out-of-sample period).
4. No guard halt (8% floor) and no breach of the 5% daily limit or the 10% total
   floor in the out-of-sample period.

Anything else is NO. A NO is reported as NO in the first line, and no variant is
searched for afterwards. Cells I, J and K do not change the verdict; they are
diagnostics the brief asked for or that the data section makes necessary.

## 7. Reporting rule

First line: YES or NO, with net expectancy in R for EURUSD and GBPUSD (out of
sample, the period the verdict rests on). Then the tables. Then the traps caught.
