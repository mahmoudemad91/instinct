# Pre-registration: volatility normalisation and break dating of the Breedon-Ranaldo intraday drift

Registration ID: FX-DRIFT-BREAK-2026-12-17
Frozen (UTC): see FREEZE.txt for the sha256 and the freeze timestamp of this file.
Author: task agent, delegated by main.

## 0. Question

The Breedon-Ranaldo intraday drift, measured on two narrow windows, held its sign in
both samples on both pairs but collapsed in magnitude between the 2011-2015 and
2016-2020 five-year blocks. Question: is the collapse a change in the effect, or a
change in volatility, and if it is a change in the effect, when did it happen?

## 1. Data

- Source: HistData.com free 1-minute bar ASCII exports, EURUSD and GBPUSD, calendar
  years 2003-2025 inclusive (46 annual files). 2000-2002 are excluded, as in the two
  preceding grids.
- Timestamp convention, verified before this registration and not assumed:
  the file stamps are US Eastern local time with daylight saving, not the fixed
  EST (UTC-5) convention that HistData documents. Evidence, all from the EURUSD 2016
  file: (a) the Friday close is stamped 16:59 and the Sunday open 17:00 in both
  January and July, which a fixed UTC-5 stamp cannot produce, since the real Sunday
  open is 17:00 ET all year; (b) in the 14-25 March 2016 window, when US daylight
  saving is on and European is not, the London-open volatility spike moves from
  stamp hour 03 to stamp hour 04 and moves back on 28 March when European daylight
  saving begins. Consequence: the stamp hour *is* the ET hour, so the ET windows are
  read directly off the stamp with no DST conversion.
- Bars: 1-minute OHLC aggregated to hourly OHLC per pair (open = first, high = max,
  low = min, close = last), with the count of one-minute bars in the hour retained.
- Pip: 0.0001 for both pairs. All price differences divided by 0.0001.

## 2. Calendar definitions

- FX day: runs 17:00 ET to 17:00 ET, labelled by the calendar date of its 17:00 ET
  close. Implemented as fx_date = date(stamp + 7 hours).
- H4 bars: six per FX day, anchored 17:00 ET: 17-21, 21-01, 01-05, 05-09, 09-13,
  13-17. Built from hourly bars; a bucket that is not fully populated still
  contributes a bar if it has at least one hourly bar, and the day is flagged.
- True range of an H4 bar: max(high, previous H4 close) - min(low, previous H4 close),
  chained across days.
- ATR(14): simple mean of the true ranges of the 14 most recent H4 bars whose end time
  is at or before the evaluation time. This is the programme's existing risk unit.
- Daily realised range: max hourly high minus min hourly low over the FX day's bars,
  in pips.

## 3. Windows and legs

- European window: 03:00-09:00 ET. Entry price P(03:00) = open of the hourly bar
  stamped 03:00; exit P(09:00) = open of the hourly bar stamped 09:00.
- US window: 11:00-15:00 ET, same construction at 11:00 and 15:00.
- European leg = short the base currency over the European window:
  leg_pips = (P(03:00) - P(09:00)) / 0.0001.
- US leg = long the base currency over the US window:
  leg_pips = (P(15:00) - P(11:00)) / 0.0001.
- Composite = European leg + US leg, pips per FX day, gross, no cost.
- A day enters the composite only if all four boundary hours (03, 09, 11, 15) are
  present in the hourly data and ATR(14) is available at both opens. A leg is dropped
  (day excluded from the composite) if its own boundary bars are missing. No other
  filtering, no outlier trimming, no winsorising.

## 4. Normalisations (all reported by five-year block and by calendar year)

1. Pips: leg_pips and composite_pips as defined above.
2. ATR units: leg_norm = leg_pips / ATR14_pips at that leg's own open.
   composite_norm = European leg_norm + US leg_norm. Sensitivity (reported, not used
   for the verdict): composite_pips / ATR14_pips at the European open.
3. Realised-range units: composite_pips / daily_range_pips.

Realised volatility is also reported by calendar year: mean and median ATR(14) in
pips, mean daily realised range in pips, and the standard deviation of daily
17:00-to-17:00 close-to-close changes in pips, so the volatility path is visible
rather than inferred.

Five-year blocks: 2003-2007, 2008-2012, 2013-2017, 2018-2022, 2023-2025 (the last is
three years; it is labelled as such). The two comparison windows used in the decision
rule are 2003-2015 and 2016-2025, which is the split the pip-based block table
pointed at.

## 5. Step 1 and its decision rule

Report all three normalisations by block and by year for both pairs and both legs,
with plain t statistics (mean / standard error of the mean) and Newey-West t
statistics (lag 5) as a robustness column.

Primary quantity: the ATR-normalised composite mean, by pair.

Ratio rho = mean(2016-2025) / mean(2003-2015), with a 95% confidence interval from a
stationary block bootstrap of the daily series (block length 20 trading days, 5000
replications, seeded at 20261217).

Verdict, per pair:
- FLAT: the 95% interval for rho contains 1.0. The effect is unchanged in volatility
  units; the pip-level collapse is a volatility story.
- DECLINED: the whole 95% interval for rho lies below 1.0. The effect weakened even
  after normalisation.

Overall verdict requires both pairs to agree; if they disagree the report says so and
reports both, with no pooled claim.

Gate for step 2: step 2 runs only if the verdict is DECLINED on the ATR-normalised
composite. If the verdict is FLAT, the report stops after step 1 plus the cost
comparison of section 8, and says so.

## 6. Step 2, break dating

Run on the ATR-normalised composite daily series, per pair, and on the pip series as
a secondary column.

1. Rolling means: 2-year and 3-year trailing windows, evaluated monthly from 2005-01
   to 2024-12, with 95 percent bands (mean plus or minus 1.96 standard errors). Report
   the months whose band excludes zero, and the last such month.
2. Single break in the mean: sup-F over candidate break dates with 15 percent
   trimming at each end, computed on the full daily sample. p-value from a wild
   bootstrap (Rademacher weights, 2000 replications) under the null of a constant
   mean. Break date estimate = argmax F. 95 percent confidence set = candidate dates
   whose F is at or above the 95th percentile of the bootstrap sup-F distribution.
3. Two breaks in the mean: grid over monthly candidate pairs, minimum 24 months per
   segment, 15 percent trimming at the ends, minimising the residual sum of squares.
   p-value by the same bootstrap, 1000 replications.
4. Shape: BIC comparison among constant mean; single level shift; two level shifts;
   linear trend; linear trend with level shift; broken linear trend (level and slope
   change at the single best break). Lower BIC wins. If the break models win by more
   than 10 BIC points over the trend models, the report calls it a level shift; if
   the trend models win, a gradual decline; if neither wins clearly, the report says
   the shape is unresolved and shows the rolling means.

## 7. Step 3, candidate explanations, only if step 2 dates a break

Candidates, each with its date: negative euro-area policy rates from 2016; FX Global
Code published May 2017 with the last-look and pre-hedging reforms around it; MiFID II
preparation 2016-2017 and entry into force January 2018; Basel liquidity rules, NSFR
January 2018 and the LCR phase-in through 2019; publication decay from the 2013
journal article. For each: the observable that would distinguish it, and whether the
data in hand can test it. No mechanism is asserted where it cannot be tested.

The one test the data can run, fixed here in advance: publication decay predicts a
decline that begins around 2013 and completes over a few years, so the decline should
start before a 2016 break rather than at it. Test: (a) fit the broken-trend model with
the break imposed at 2013-01-01 and compare its BIC and residual sum of squares with
the model broken at the estimated date; (b) test whether the pre-2013 slope is
significantly negative at 5 percent; (c) report means for 2003-2012, 2013-2015 and
2016-2025. Verdict words are fixed: "decline begins before the break", "decline
begins at the break", or "no detectable pre-break slope".

## 8. Cost comparison (assumption stated, not tested)

Round-turn cost charged as a modern constant across the whole sample: 0.7 pips
EURUSD, 1.0 pips GBPUSD, commission included, from the broker tick study of
2026-12-17; sensitivity at the 0.6 pip median. Because historical spreads were wider
than 2026 spreads, this flatters the older blocks and is stated as such: the 2003-2015
net figures are an upper bound on what was achievable then. The modern cost is applied
to the modern ATR to express the break-even drift in ATR units:
break-even ATR-normalised composite = cost / ATR(2023-2025 median).

## 9. What will not be done

No parameter sweep, no search over window definitions, no alternative pairs, no
in-sample selection of a rule. No mechanism claims from date coincidence. No claim
that a break date proves a cause. Results that are inconvenient to the story are
reported in the body, not moved to an appendix.

## 10. Outputs

Report (markdown), tables (CSV), this registration with its hash and freeze time, and
the code that produced the numbers.
