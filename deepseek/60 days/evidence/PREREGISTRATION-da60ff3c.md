# Pre-registration: does a volatility-compression gate change expectancy per trade?

registration_id: FX-H4-EMAPB-GATE-2026-12-17
created_at_utc: (written by the hash step)
status: FROZEN BEFORE ANY GATE STATISTIC WAS COMPUTED

One question: applied to an entry whose per-trade economics are already measured,
does a volatility-compression gate change expectancy per trade, or does it only
remove trades?

No cell below was added after a result was seen. No parameter is tuned. If a cell
cannot run for a mechanical reason it is reported NOT RUN, never replaced.

## 1. Base entry (unchanged; the specification that produced the measured base)

Instruments: EURUSD and GBPUSD, separately.
Timeframe: H4 only. Signal on bar close, entry at the next bar's open.
Indicators: EMA(20) on close, EMA(50) on close, ATR(14).
Long: EMA20 > EMA50 and close > EMA20 and previous close < previous EMA20.
Short: EMA20 < EMA50 and close < EMA20 and previous close > previous EMA20.
Stop: 1.5 x ATR(14) from the entry fill. Target: 2R. Break-even: stop to entry once
1R is reached, armed once, applied from the next one-minute bar.
One position per instrument at a time. No reversal, no pyramiding.

Frozen implementation of the base (identical to the run that produced the
reproduction targets below):
- Data: HistData.com free M1 ASCII quotes, EURUSD and GBPUSD, one file per
  instrument-year, 2001-2025 (50 files). Vendor stamp is New York local time with
  DST; the offset is resolved per year and per DST regime by scoring candidate
  offsets -6/-5/-4/-3 against the 08:30 New York minute on employment-report days,
  which returns winter -5 and summer -4 in every year. All times UTC.
- Cleaning: drop duplicate timestamps, non-finite or non-positive prices,
  high < low, and any M1 bar whose close deviates from its centred 721-bar rolling
  median by more than 50 percent (one print on EURUSD).
- H4: fixed 4-hour UTC buckets (00, 04, 08, 12, 16, 20 UTC), labelled by open, a
  bucket is a bar only with at least 60 one-minute bars.
- EMA: recursive, seeded with the SMA of the first n closes. ATR: Wilder, seeded
  with the mean of the first 14 true ranges. Signals use only bars t and t-1.
  No entry before 100 H4 bars have closed.
- Guards, at entry: flat and signal present; fewer than 2 entries already that UTC
  day; realised equity that day above -2.5 percent of the day's opening equity;
  entry strictly before Friday 20:00 UTC; entry not within +/-30 minutes of a
  US high-impact event (jobs, cpi, ppi, retail-sales, gdp, pce, durable-goods,
  FOMC at 14:00 New York on the last meeting day; economyfacts.us archive).
- 8 percent maximum-loss halt DISABLED for every cell in this study. Reason: it
  halts permanently, which would truncate a cell and make expectancy comparisons
  meaningless. This is the same measurement vehicle (the base run's cell O) that
  produced the reproduction targets. Every other guard stays on.
- Costs: spread EURUSD 1.0 pip, GBPUSD 1.5 pips; slippage 1.0 pip per side (entry
  and exit); commission $5 per lot round turn; swap per night at the overnight
  rate differential (ECBDFR or IUDSOIA minus DFF, FRED), a night being a crossing
  of 17:00 New York, weekends charged. Path decisions on M1 mid prices; costs
  applied to fills only. Gross = pure price result on the same trades.
- Sizing: initial equity $5,000, risk 0.75 percent of equity at entry, lots
  floored to 0.01. R is the trade's own initial risk in USD.
- Sample: primary 2003-01-01 to 2025-12-31 (2001-2002 excluded: the vendor's files
  for those years are missing whole weekdays, so they are not used at all here).
  In sample 2003-2016, out of sample 2017-01-01 to 2025-12-31.

## 2. Reproduction gate (checked before any gated cell is run)

The base configuration above, unmodified, must produce, over 2003-2025:

  EURUSD: n = 1282, win rate 25.8 percent, expectancy -0.017 R gross, -0.081 R net
  GBPUSD: n = 1250, win rate 25.8 percent, expectancy -0.016 R gross, -0.070 R net

Tolerance: trade counts exact; win rate and expectancy to the reported 1 and 3
decimals. If the unmodified base does not reproduce those figures, the comparison
is void: no gated cell is run and the answer is VOID with the discrepancy stated.

## 3. The gate, fixed now

On signal bar t, with EMA9, EMA20, EMA50 and ATR14 all evaluated on that bar:

  spread_t   = max(EMA9_t, EMA20_t, EMA50_t) - min(EMA9_t, EMA20_t, EMA50_t)
  COMPRESSED_t = spread_t < ATR14_t

Gate A (the author's stated intent, trade the expansion): take the entry only when
COMPRESSED_t is FALSE.
Gate B (the control): take the entry only when COMPRESSED_t is TRUE.

Both gates are applied to the same base entries: the same entry rule, the same
stop, target, break-even, guards and costs. The gate is an additional entry veto
evaluated at the same moment as the other guards (signal bar t, before the entry
fill). A vetoed signal is discarded, not carried forward.

## 4. Cells (four, as registered)

1. EURUSD, gate A
2. EURUSD, gate B
3. GBPUSD, gate A
4. GBPUSD, gate B

Each cell is reported on the full sample 2003-2025 and on the hold-out 2017-2025,
gross and net. The ungated base is reported on the same periods as the reference.
No other gate definition, no other EMA set, no other timeframe, no retuning of the
base entry.

## 5. Two implementations, both registered, primary named in advance

Primary (what a trader applying the gate would get): the gate is a veto inside the
engine and the strategy is re-simulated. Trade sequence can differ from the base
because one-position-at-a-time, the two-per-day cap and the daily loss guard are
path dependent.

Secondary (pure selection, no path effects): the ungated trade list is filtered
post hoc by the compression state of its signal bar, so the kept trades are a
strict subset of the base trades. This isolates what the gate selects, holding the
entry set fixed.

The headline answer uses the primary. The secondary is reported next to it because
a difference between the two would mean path effects, not selection, are doing the
work.

## 6. Statistics, fixed now

Per cell: trade count, trades per year (count divided by years in the period, 23
for the full sample and 9 for the hold-out), win rate (share of trades with net R
above zero), expectancy in R gross and net, standard deviation of net R, and
t = mean(R_net) / (sd(R_net) / sqrt(n)) for net expectancy against zero.

The difference that matters, per instrument and per period:
  delta = E[R_net | gated] - E[R_net | ungated base]
with the change in trade count. Test of delta against zero: two-sample
difference-in-means on R_net with a heteroskedasticity-robust (HC1) standard
error, t reported with its two-sided p value; and, for the secondary
implementation, Welch's t on kept versus excluded trades. Also reported: the same
delta on gross R, and a 10,000-draw bootstrap percentile interval for delta on net
R. The samples share trades (the gated set is nested in the base), so the
difference test is read as a description of the contrast, not as a test on
independent samples; this is stated rather than corrected, because the nested
design is the design.

## 7. Decision bar, fixed now

"Gate improves per-trade economics" requires all of:
  (i)  delta on net R > 0 in the full sample for gate A on BOTH instruments, with
       |t| >= 2.0 on both;
  (ii) delta on net R > 0 in the hold-out 2017-2025 on BOTH instruments.
If (i) holds but (ii) fails on one or both instruments, the finding is
"gate improves expectancy in sample but not out of sample" and that is the answer.
If |t| >= 2.0 on one instrument only, the finding is "inconclusive, one instrument
only". Otherwise the answer is "gate only cuts count".

Gate B is a control, not a candidate. Whatever it shows is reported as a fact about
compression states, never as evidence that the author's gate works.

## 8. Reporting

First line: the answer, gate improves expectancy or gate only cuts count, with the
two numbers that support it. Then the four cells, then the two differences per
instrument with the trade-count change, then the hold-out, then limitations.
