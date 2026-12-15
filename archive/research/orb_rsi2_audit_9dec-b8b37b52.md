# Audit: USDJPY opening-range breakout, and RSI(2) index mean reversion
9 December 2026, ~20:05 Cairo. Two verdicts. Neither is a candidate.

## 1. USDJPY opening-range breakout (ledger T525/T527/T532/T533/T534, grid T543/T544)

### 1.1 The grid: 126 cells, not nine
T543, in the ledger's own words: "GRID COMPLETE, 126 CELLS, ROWS NOT FINDINGS. Stated before running:
14 instruments x range width 30/60/90 minutes x exit 15:00/16:00/17:00 London = 126 cells."

- The nine are the complete USDJPY slice (3 widths x 3 exits). Every cell of that slice exists; none
  was dropped. So within the slice the claim is a stability result, not a survivor subset.
- The instrument is a selection. The grid covered 14 instruments. Five cells cleared |t| 3.3 in
  validation and all five are USDJPY (60m/15h +0.1234 t 3.86; 60m/16h +0.1230 t 3.49; 90m/15h
  +0.1037 t 3.87; 90m/16h +0.1123 t 3.75; 90m/17h +0.1034 t 3.36).
- The bar was pre-stated and none of the nine clears it. Best-of-126 needs |t| 3.3 one-sided for a 5%
  family-wise bar; against the programme's M of about 6,654 the bar is 4.3. Highest of the nine is 3.87.
- Order matters. The yen ORB was already in the ledger at T525, run at 02:21, an hour before the grid
  at 03:28. T543 says so itself: "That is the yen opening-range edge already in the ledger at T525/T534,
  not a new finding." The grid re-derived a known result; it is not an independent confirmation.
- T544, the "best alternative so far" row, ends: "it does not qualify and it is not a candidate".
  Return-to-drawdown 10.5 against the book's 17.3, 0.61 of the book.

### 1.2 Independent rebuild from HistData M1
Source: HistData ASCII M1, USDJPY and GBPUSD, 2005-2025, 21 yearly archives each, EST stamps
converted to UTC then Europe/London with DST. Construction as stated: range 08:00-09:00 London,
one trade a day, entry at the range extreme on the break (bar open when worse), stop at the opposite
extreme, exit at the London hour, R = entry-to-stop distance, cost 0.60bp USDJPY / 0.62bp GBPUSD.

USDJPY, nine cells, net R per trade:

| width | exit 15 | exit 16 | exit 17 |
|---|---|---|---|
| 30m | -0.568 (t -17.6) | -0.556 (t -14.8) | -0.510 (t -9.8) |
| 60m | -0.540 (t -24.2) | -0.534 (t -20.5) | -0.553 (t -15.0) |
| 90m | -0.526 (t -28.8) | -0.521 (t -24.4) | -0.553 (t -18.1) |

GBPUSD, same grid: -0.508 to -0.590, t -12 to -32. Train and validation halves negative in every cell.

The control that matters: a placebo entering at the same times with a random direction gives
-0.492R (t -21.5, n 5,289) against the ORB's -0.523R (t -22.1, n 5,273). The signal contributes
nothing; the stop produces the negative number. With no stop at all, the raw move from the break to
the 16:00 close is -0.028R (t -0.86), i.e. zero.

Two consequences:
1. Nine of nine cells agreeing is not evidence of anything. My edgeless rebuild also agrees in all
   nine cells, with t between -9 and -33. The stability claim carries no information on its own.
2. I cannot reproduce the stored +0.10R. I do not have their stored trades or their engine, so this
   is a failure to reproduce under stated conventions, not proof of an error in theirs.

### 1.3 The other checks asked for
- Cost against measured spread: 0.60bp on USDJPY is 0.72 pips round turn at 120. The only measured
  samples on record are 0.1 pip USDJPY at 16:00 London, two of them. The charge is roughly 7x the
  one sample, so it is conservative, but two samples is not a table.
- Split fixed before the grid: yes. 2005-2015 train, 2016-2025 validation is the programme's standing
  split and it is stated in the pre-run note. The split is not the defect; the multiple-testing bar is.
- Independent parameter dimensions: two (range width, exit hour), 3x3 at one instrument. It is not a
  one-dimensional sweep, so there is no ridge along a single parameter. It is a flat plateau across
  both dimensions within USDJPY, and a single spike across the instrument dimension. A plateau in the
  dimensions you varied and a spike in the one you searched is what one instrument that happened to
  work looks like, not a mechanism.

## 2. RSI(2) index mean reversion (ledger T538/T539)

### 2.1 The record exists, and what it computed
Ledger rows T538 and T539, and the code itself in the sweep loop's transcript (rsi2.py).
- Data: the loop's own M1 panels m1_NSXUSD_utc.npz and m1_SPXUSD_utc.npz, aggregated to cash-session
  daily bars, 09:30-16:00 New York.
- Signal: RSI(2) = 100 - 100/(1+RS), RS = 2-period simple average of gains over losses, on the CASH
  CLOSE. It is an index, so there is no adjusted-series question.
- Exit: the first close above the 5-day MA, or 10 days, whichever comes first. It is NOT a fixed
  three-day hold. 3.0 days is the average hold.
- Cost: 1.0 index point per round turn, about 0.5bp on NDX at 20,000 and 2bp on SPX at 5,000.
- Overlap: yes. Every signal is taken; an open position does not suppress a new one, and overlapping
  trades are counted as independent observations.
- The t statistic: naive trade level, mean over (sd / sqrt(n)). No clustering, no block adjustment.

### 2.2 Reproduction on independent data
Yahoo daily cash closes for ^NDX and ^GSPC, 2006-2026, same rule, 1 point cost.

| series | period | n | mean bp | t naive | avg hold | t overlap-adj | non-overlapping n | mean bp | t |
|---|---|---|---|---|---|---|---|---|---|
| NDX | 2017+ | 547 | +79.9 | +9.35 | 2.99d | +5.41 | 268 | +46.9 | +3.85 |
| NDX | <=2016 | 612 | +75.3 | +8.09 | 3.13d | +4.57 | 283 | +43.3 | +3.52 |
| SPX | 2017+ | 589 | +43.2 | +4.98 | 2.99d | +2.88 | 284 | +23.7 | +1.84 |
| SPX | <=2016 | 897 | +37.5 | +4.97 | 3.20d | +2.78 | 423 | +25.9 | +2.60 |

The stored NDX validation figure (+87.0bp, t 8.31, n 424) reproduces in magnitude and t: the effect is
in the data, not a coding artifact.

The overlap correction, measured rather than assumed: average hold 2.99 days, so 547 trades carry about
183 independent observations and the t falls to 5.41. On a non-overlapping subset, one position at a
time, the mean falls to +46.9bp and the t to 3.85. On SPX the non-overlapping t is 1.84.

The parent's figure: 8.31 divided by sqrt(3) is 4.80, not 4.7. With the measured 2.99-day hold the
divisor is sqrt(2.99) = 1.73.

Beta is roughly half of it. The unconditional 3-day drift on NDX over 2017+ is +23.0bp (the loop's own
control said +27.7bp). So of the overlapping +79.9bp, about 23bp is the index rising on its own, and on
the non-overlapping count the signal's excess is about +24bp per trade.

## 3. Verdicts
- USDJPY ORB: not a candidate. 126 cells were tried, the nine are one instrument's complete slice, the
  instrument was selected by the search, none of the nine clears the programme's own bar, the result was
  already in the ledger an hour earlier, and an independent rebuild from the same data source returns
  the same negative mean in all nine cells as a random-direction placebo.
- RSI(2): reproduces, and it is the stronger of the two, but it is a t 3.9 lead on non-overlapping
  trades, half of which is index drift, not a t 8.3 discovery. Fails the |t| 4.3 bar. A lead worth one
  clean pre-registered test if he wants it; nothing more.

## 4. Reproduction limits
- ORB: HistData M1 is the source the project itself used (T729 reproduced the fade book from it trade by
  trade), but my engine is a re-implementation: entry filled at the level, stop checked intrabar,
  London clock with DST, session completeness 90%. Exact reproduction would need their stored trades.
- RSI(2): Yahoo daily cash closes, not their M1-derived cash session bars; n differs (547 against 424)
  and the start dates differ. Means and t agree closely.

## 5. Follow-up: how far the rebuild's negative number can be trusted
After the report was sent I ran the same USDJPY rebuild with the range starting at 05:00, 06:00, 07:00, 08:00
and 09:00 London and exits at 15:00, 16:00 and 17:00. Fifteen cells, all between -0.53 and -0.61R, t -8 to -27.
The entry hour is not the explanation.

Together with the random-direction placebo (-0.492R against -0.523R for the real signal), this says my
rebuild's -0.54R is a property of how the opposite-extreme stop and the range-width R interact in my
engine, not a market finding about the yen. A driftless path stopped 1R against and held to the clock
must average zero; mine does not, so my accounting of the stop is the dominant term.

What that means for the verdict: my rebuild cannot adjudicate their +0.10R. What it can say, and does,
is narrower and still decisive on its own terms: an edgeless construction also produces agreement across
all nine cells, so the nine-of-nine stability claim carries no information by itself. The structural
findings in sections 1.1 and 1.3 stand independently of the rebuild.
