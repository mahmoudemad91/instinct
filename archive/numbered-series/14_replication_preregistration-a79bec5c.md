# Preregistration: does the frozen Strategy A construction transfer to three new crosses

8 December 2026. Written before any strategy code touches the new data. Nothing in this document
has been run. The rule set, the instruments, the cost model, the bar and the correction are fixed
here and do not move afterwards.

## 1. The question

Strategy A is a London opening-range breakout on GBPUSD and GBPJPY, filtered to days whose prior
day was wide relative to its own recent volatility. It has 3,596 filtered pair-days over
2005-2024 at +0.4119R per trade and a daily Sharpe of 2.53. The question is whether that
construction, unchanged, has an edge on EURUSD, EURGBP and GBPCHF.

The test is on the **portfolio** of the three, not on the best of them.

## 2. Instruments and why they are the ones asked for

EURUSD, EURGBP, GBPCHF. Two are the deepest crosses in the world and one is the natural
volatility leg of the same sterling complex the incumbent book trades. They were named in the
brief and are not being substituted.

UK100 and GER40 are **excluded from this experiment**. Their cash opens coincide with the range
start, so the mapping changes what the number means, and the choice between a cash index series
and a broker CFD series changes it again. If they are authorised later it will be as a separate
preregistered amendment, and their results will not be pooled with this one.

## 3. The construction, frozen

- **Session**: range from 08:00 to 09:00 Europe/London, DST-aware, on the minute panel.
- **Entry**: a stop order at the range high (long) and the range low (short), live from 09:00.
  The first one touched fills; if both are touched in the same minute the trade is dropped as
  ambiguous and counted.
- **Stop**: the opposite extreme of the opening range. 1R is the range width in price terms.
- **Exit**: 16:00 London, or the stop, whichever comes first. No target, no trailing stop.
- **One trade per instrument per day.** No pyramiding, no re-entry after a stop.
- **Cost**: a constant per instrument in basis points, deducted per trade, stated in section 6.

This is the incumbent rule set with the instrument changed and nothing else.

## 4. The filter, stated exactly, because this is where it can silently invert

For each instrument, from its own daily bars 00:00-24:00 UTC:

    TR(t)    = max(H(t)-L(t), |H(t)-C(t-1)|, |L(t)-C(t-1)|)
    ATR20(t) = simple mean of TR over the 20 bars ending at t   (no Wilder smoothing)
    R(t)     = (H(t)-L(t)) / ATR20(t)

`prior_R` for a trade on day D is R of the last bar with date strictly before D.

**The normalisation is per instrument against its own volatility.** R is dimensionless: a range
divided by that instrument's own average true range. It is not a level in pips, not a level in
basis points, and not normalised by price. A GBPCHF range of 0.012 and a EURUSD range of 0.0060
can carry the same R.

**The threshold is a cross-sectional percentile, not an absolute level.** The cut is the 60th
percentile of the **pooled** distribution of prior_R across the three instruments over the fit
period 2005-2024, computed once and frozen. Each instrument is then eligible on days above that
single number. There is no per-instrument threshold, no per-instrument percentile and no
re-fitting.

The reason for insisting on this: an absolute threshold in basis points would select wide days on
the volatile instrument and almost nothing on the quiet one, which is the failure mode that made
another harness's first filter attempt look like it inverted the edge. If any instrument cannot
be normalised this way, it is dropped rather than given its own rule.

## 5. Sample, and what is held back

- Fit period: 2005-01-01 to 2024-12-31. The percentile and every statistic that decides anything
  come from here.
- **2025 is held back entirely** and opened once, after the portfolio result is computed. It is not
  used to choose instruments, to choose the threshold, to check whether a result "looks right", or
  to decide whether to include a cross.

  **Open, and the only design question still unresolved**: 2025 has already been seen on the
  incumbent book by the exit study, by candidate 1 and by the rebuild of the 2025 pair-days. It is
  therefore not a virgin year for the project, only for these three instruments. Two options, and
  the choice belongs to him: hold back a different period for the crosses, or keep 2025 as the
  confirmation year and state plainly in the result that it was already used on the incumbent book.
  Nothing runs until this is settled.
- The threshold is estimated on 2005-2024 and applied to the same years for the in-sample number.
  That overlap is stated rather than hidden: the out-of-sample claim rests on 2025 and on the
  period split (2005-2014, 2015-2024), which is exactly how the incumbent book was judged.

## 6. Cost model, and what it is not

There is no bid/ask tick data for any of these instruments at any date, and this experiment will
not be described as a tick-level test.

- **EURUSD**: a measured mean spread is available from the 2020-2026 15-minute panel, which
  carries a per-bar spread in pips. The constant will be that measured mean plus the
  commission-equivalent the incumbent book pays, applied across all years. Using the modern spread
  on 2005-2019 is conservative in the wrong direction only if spreads were tighter then, which
  they were not.
- **EURGBP and GBPCHF**: no measured spread exists. The constant is set at the incumbent GBPUSD
  level of 0.58bp for EURGBP and at 0.89bp, the GBPJPY level, for GBPCHF, with a **1.5x sensitivity
  run reported alongside**. If the 1.5x case kills the portfolio, the result is reported as
  failing on cost.
- Every result is reported net of cost, and the gross figures are shown beside them so the cost
  drag is visible rather than buried.

## 7. The test, and the bar

One run. No variants. The preregistered outputs:

1. Per instrument: trades, mean net R per trade, daily mean and standard deviation over all
   trading days, Sharpe, and the same split by 2005-2014 and 2015-2024.
2. **The portfolio**: the three instruments at equal 1R risk per instrument per day, which is the
   allocation the incumbent book uses between its two pairs. Daily mean, daily standard deviation,
   Sharpe, worst day, and the 60-calendar-day pass probability at the 0.75% ceiling on the same
   fresh-account structure used for the incumbent, with the sizing divisor taken from the
   portfolio's own daily standard deviation.
3. The same portfolio with the incumbent GBPUSD and GBPJPY book added, which is the number that
   actually answers the brief's question about the probability of passing.

**The bar.** The portfolio must beat the incumbent two-pair book on the 60-day pass probability at
the ceiling by more than the width of its own interval, and its daily Sharpe must exceed the
incumbent's 2.53 on 2005-2024. Failing either one, the experiment fails.

**The correction, stated in the body and not in a footnote.** A single experiment across three
instruments means the correction is on the **portfolio result**, not on the best instrument. One
instrument looking good does not rescue a failed portfolio; if the portfolio fails its bar the
experiment is reported as failed and the per-instrument table is presented as description only.
The correction is sized for the whole project's trials, not this experiment's three, and the
ledger count is stated in the result.

## 8. What would make me call it a failure

- The portfolio's 60-day pass probability is not above the incumbent's by more than the interval.
- The portfolio Sharpe is below 2.53 on 2005-2024.
- The result depends on one instrument: if dropping any single cross removes the improvement, the
  improvement is one instrument's, not the construction's.
- The result reverses under the 1.5x cost sensitivity.
- The result does not appear in 2015-2024, the period the incumbent book is strongest in.

Any of those, and the honest answer to his question is that replication adds nothing to the
probability of passing inside 60 days.

## 9. Data already in hand and validated

Minute data pulled and checked before this document was written, so the sample is not at risk:

| instrument | files | bars | dates | bad OHLC | duplicate stamps |
|---|---|---|---|---|---|
| EURUSD | 21 yearly archives | 7,489,230 | 2005-01-03 to 2025-12-31 | 0 | ~20 a year |
| EURGBP | 21 | 7,205,692 | 2005-01-03 to 2025-12-31 | 0 | ~20 a year |
| GBPCHF | 21 | 7,663,981 | 2005-01-03 to 2025-12-31 | 0 | ~20 a year |

Duplicate minute stamps are removed on load, keeping the first. Every year is served; no
instrument needs its sample shortened. EURGBP carries 245k to 267k bars a year in 2005-2007
against about 310k later, which is thin early coverage and will be reported as such if it matters.

## 10. What is not in this document

No parameters are chosen here beyond the ones fixed above. No session variant, no alternative
stop, no per-instrument threshold, no exit experiment. If the construction fails, it fails as
specified, and the next question is a new preregistration rather than an adjustment to this one.
