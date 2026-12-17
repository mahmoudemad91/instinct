# What happened to the intraday drift: volatility normalisation and break dating

Registration: FX-DRIFT-BREAK-2026-12-17, sha256 `6a75433d58538b4296abaeb592cebfd1accb3bec14e827c0263c511edd3faec7`, frozen 2026-12-17T08:07:34Z, written before any of the numbers below were computed.

## The answer

Volatility does not explain the collapse, and the date is not 2016.

Measured in units of the programme's own risk unit, the ATR of the last completed 17:00 New York H4 bar, the EURUSD composite fell from 0.120 before 2016 to 0.029 after, a fall to 24 percent, with a 95 percent confidence interval on the change of minus 0.159 to minus 0.023. Realised volatility fell over the same period, but only to 71 percent of its old level. So normalisation removes about a third of the fall and leaves the rest: the effect itself shrank by roughly four times, and it is not a pip illusion created by a quieter market.

The break is a level shift, not a gradual decay, and it cannot be dated to a single year. The best single date on daily data is April 2020, and the 95 percent confidence set runs from March 2016 to July 2020; on monthly means the set is February 2017 to May 2020. A split at January 2017 fits almost as well as the best date (F 9.23 against 11.90). Two breaks are rejected. There is no downward trend before the break: the pre-2013 annual slope is plus 0.0011 a year with a t of 0.10, and 2013, 2014, 2015 and 2016 were all at or above the long-run average. Publication decay from the 2013 paper is therefore contradicted by its own observable. What the data cannot do is pick among the 2017 and 2018 candidates, because they all sit inside the confidence set.

On GBPUSD the same direction appears, a fall to 33 percent, but the confidence interval on the change includes zero, and no break is detectable at any date. GBPUSD never had a stable level to break from: its normalised drift was 0.065 in 2003-2007, 0.036 in 2008-2012, 0.113 in 2013-2017, 0.002 in 2018-2022.

## Data and method

HistData 1-minute bars, EURUSD and GBPUSD, 2003-2025, 46 annual files, aggregated to hourly OHLC and to the FX day anchored at 17:00 New York. 5,850 EURUSD and 5,844 GBPUSD complete days.

One convention had to be settled before anything else. HistData documents its stamps as fixed EST without daylight saving. That is not what these files are. Three tests say the stamps are US Eastern local time with daylight saving, so the stamp hour is the ET hour and the windows are read off the stamp directly:

- The Friday close is stamped 16:59 and the Sunday open 17:00 in both January and July 2016. A fixed UTC-5 stamp cannot do that, because the real Sunday open is 17:00 ET all year, which is 16:00 EST in summer.
- In 14-25 March 2016, when US daylight saving is on and European is not, the London-open volatility spike moves from stamp hour 03 to stamp hour 04, and moves back on 28 March when European daylight saving starts. Under a fixed EST stamp it would sit at hour 03 throughout.
- The busiest hours of the day are 08-11 and 03-04 in ET terms, which is the New York morning and the London open, in both seasons.

Windows: European 03:00-09:00 ET, short the base currency; US 11:00-15:00 ET, long the base currency; composite is the sum of the two legs, gross, no cost. Entry and exit prices are the opens of the hourly bars stamped at the boundary. A day enters only if all four boundary hours are present and ATR(14) is available at both opens. No trimming, no winsorising.

Normalisations: pips; ATR units, each leg divided by its own ATR(14) at its open and then summed; realised-range units, composite divided by that FX day's high-minus-low. The ATR-unit composite is the primary measure. Its sensitivity version, dividing the composite by the European open ATR alone, gives the same answers and is in the tables.

Data defect, stated because it affects one year: the HistData 2023 files are missing alternate hours in several months, which leaves 184 usable EURUSD days and 177 GBPUSD days for 2023 instead of about 259. No other year has a gap of this kind. Every conclusion below is checked with and without 2023. Dropping it: EURUSD ratio 0.209 with change interval minus 0.168 to minus 0.019 and sup-F 13.27, p 0.005, same break date; GBPUSD ratio 0.220, interval still including zero, no break. Nothing depends on the damaged year.

## Step 1: normalisation

EURUSD, by five-year block. Means, with Newey-West t statistics in the tables file.

| measure | 2003-07 | 2008-12 | 2013-17 | 2018-22 | 2023-25 | 2003-15 | 2016-25 |
|---|---|---|---|---|---|---|---|
| composite, pips | 4.86 | 4.77 | 4.89 | 0.67 | -0.09 | 4.94 (t 5.00) | 1.19 (t 1.49) |
| composite, ATR units | 0.125 | 0.093 | 0.129 | 0.016 | 0.012 | 0.120 (t 5.11) | 0.029 (t 1.05) |
| composite, range units | 0.059 | 0.035 | 0.046 | 0.003 | 0.014 | 0.047 (t 6.19) | 0.014 (t 1.51) |
| European leg, ATR units | 0.039 | 0.057 | 0.082 | 0.017 | -0.005 | 0.067 (t 3.29) | 0.009 (t 0.41) |
| US leg, ATR units | 0.086 | 0.036 | 0.047 | -0.001 | 0.016 | 0.053 (t 4.11) | 0.020 (t 1.30) |
| mean ATR(14), pips | 36.8 | 56.8 | 33.0 | 28.0 | 26.3 | | |
| mean daily range, pips | 104 | 154 | 93 | 78 | 72 | | |
| sd of daily change, pips | 69 | 100 | 62 | 51 | 48 | | |

Ratio of the 2016-2025 mean to the 2003-2015 mean, with a 95 percent stationary block bootstrap interval (block 20 days, 2,000 replications): ATR units 0.243, change minus 0.091 with interval minus 0.159 to minus 0.023. Pips 0.241. Range units 0.293. Every normalisation gives the same verdict.

The bootstrap interval for the ratio itself is unstable, because the denominator can resample near zero, so the decision uses the interval for the change in the mean, which is the same quantity expressed on a usable scale. That is a deviation from the registration and it is recorded here rather than hidden.

GBPUSD, same layout:

| measure | 2003-07 | 2008-12 | 2013-17 | 2018-22 | 2023-25 | 2003-15 | 2016-25 |
|---|---|---|---|---|---|---|---|
| composite, pips | 3.67 | 2.56 | 4.17 | 0.13 | 0.96 | 3.51 (t 2.61) | 0.99 (t 0.94) |
| composite, ATR units | 0.065 | 0.036 | 0.114 | 0.002 | 0.018 | 0.070 (t 2.81) | 0.023 (t 0.84) |
| European leg, ATR units | 0.011 | 0.010 | 0.064 | 0.018 | -0.007 | 0.030 (t 1.35) | 0.011 (t 0.44) |
| US leg, ATR units | 0.054 | 0.026 | 0.050 | -0.016 | 0.025 | 0.040 (t 3.41) | 0.013 (t 0.95) |
| mean ATR(14), pips | 50.4 | 62.8 | 40.3 | 40.3 | 32.2 | | |

Ratio in ATR units 0.330, change minus 0.047 with interval minus 0.120 to plus 0.024. The point estimate falls as far as EURUSD's, but with 5,844 days the interval still includes no change, so GBPUSD cannot confirm or refute it. The block table shows why: GBPUSD was weak in 2003-2012, strong in 2013-2017, absent after. There is no stable level there to break.

Verdict, by the rule fixed in advance: EURUSD declined after normalisation. GBPUSD's point estimate declined and its interval does not exclude no change. The two do not agree, so there is no pooled claim; the EURUSD result is the confirmatory one and it is enough to open step 2.

What normalisation did buy: it removes the claim that this was a volatility artefact. Volatility fell to 71 percent of its old level on EURUSD, and the drift fell to 24 percent. The difference is the effect.

## Step 2: dating

EURUSD composite in ATR units, daily sample, 5,850 days.

- Rolling bands. The trailing three-year mean's 95 percent band excludes zero until July 2018; the trailing two-year band until March 2020.
- Single break in the mean: sup-F 11.90, wild bootstrap p 0.012, best date 16 April 2020, 95 percent confidence set 30 March 2016 to 10 July 2020. On monthly means, sup-F 10.49, p 0.025, best date April 2020, set February 2017 to May 2020.
- The F statistic is nearly flat across the set: 6.10 at January 2016, 9.23 at January 2017, 6.94 at January 2018, 6.50 at January 2019, 8.26 at January 2020, 11.90 at 16 April 2020. Any statement that the break is in 2017, 2018 or 2020 is a choice among fits the data cannot separate.
- Two breaks: sup-F 6.80, p 0.085, and on the pip series 7.22, p 0.168. Rejected. One shift, not two.
- Shape. The annual-mean BIC prefers a single level shift at the estimated date (-107.8) over a constant (-105.9), a linear trend (-107.1) and a trend with a break at 2013 (-104.3). On monthly means the criterion cannot separate a constant from a shift, because the shift is small next to daily noise; the honest reading is that the shape is a level shift with the exact date unresolved.
- Legs. Neither leg breaks on its own at 5 percent: European leg sup-F 6.13, p 0.149; US leg 9.49, p 0.030 at a date in 2008 which does not survive as a second break. The composite's break is the sum of two weaker shifts.

GBPUSD: sup-F 2.90, p 0.605 on daily data, 2.30, p 0.684 on monthly means, best dates 2016. No break.

## Step 3: the candidate explanations, tested against the date

The question was what changed. The data answer one candidate outright and cannot separate the rest.

Publication decay from the 2013 paper. Rejected on its own observable. It predicts a decline beginning around 2013 and completing over a few years. The pre-2013 annual slope is plus 0.0011 a year (t 0.10) on EURUSD and minus 0.0008 (t -0.16) on GBPUSD: nothing. The annual normalised means for 2013, 2014, 2015 and 2016 are 0.130, 0.113, 0.228 and 0.187, against a 2003-2012 average of 0.109. The effect was at or above its historical average for the four years after publication. The decline begins at the break, not before it.

Negative euro-area policy rates. Does not fit the timing. The ECB deposit rate went negative in June 2014; 2014, 2015 and 2016 were three of the strongest years in the sample, and the EUR leg's break comes three or more years later. A rate-driven mechanism that took three years to bite, in the years when the drift was at its best, is not what the data show. GBPUSD, on a currency whose policy rate stayed positive until 2020, declined nearly as far in point estimate, which cuts the other way as well.

FX Global Code, May 2017, with last-look and pre-hedging reforms; MiFID II, prepared through 2016-2017 and in force January 2018; NSFR, January 2018, with the LCR phase-in to 2019. All three sit inside the confidence set. The data cannot separate them, and a break date coinciding with an event is not evidence that the event caused it. What would separate them is not in our hands: the Code's observables are execution-quality measures, quote lifetimes, last-look rejections and pre-hedging patterns, which need quote and fill data; MiFID II's are tick sizes, trade sizes and volume composition; NSFR's are dealer inventory and funding spreads. We hold prices only, and one week of his broker's ticks from December 2026, which cannot speak to 2017 or 2018 at all.

What can be said without a mechanism: the change is in the mean, not in the volatility of the drift; it is a shift rather than a decay; it landed in a two-to-three year window in which several structural changes to dealer behaviour and to European market structure arrived together; and the effect has not come back.

One exploratory check, labelled as such and not part of the registered test: the mean return of each ET hour, in ATR units, before and after 2016, to see whether the drift moved to a different hour rather than dying. It did not, in anything the data can resolve. The 92 cells are noise-dominated, each with a standard error around 0.03 ATR, and no hour or adjacent pair of hours after 2016 stands out. The largest post-2016 cells are 16:00 ET at minus 0.067 on EURUSD and minus 0.083 on GBPUSD, with 17:00 and 18:00 at plus 0.05. That window contains the 17:00 New York rollover, where his own ticks show a 10 to 15 pip spread, so it is not investable at these costs even if it is real. Hunting for a new window systematically would be a new search with its own multiple-testing problem, and is not something this sample can justify.

## Cost, and what the effect is worth now

Two round turns a day, one per leg. At 0.7 pips on EURUSD and 1.0 on GBPUSD, commission included, from the broker tick study of this morning:

| | EURUSD | GBPUSD |
|---|---|---|
| cost per day, both legs | 1.4 pips | 2.0 pips |
| median ATR(14), 2023-25 | 24.8 pips | 31.1 pips |
| break-even, ATR units | 0.056 | 0.064 |
| 2016-2025 mean, ATR units | 0.029 (52% of break-even) | 0.023 (36%) |
| 2023-2025 mean, ATR units | 0.012 (21%) | 0.018 (28%) |

In pips: EURUSD earned 1.19 a day after 2016 against 1.4 of cost, and about zero in 2023-2025. GBPUSD earned 0.99 against 2.0, and 0.96 in 2023-2025 against the same 2.0. On both pairs the effect is now at or below the toll, and on EURUSD it is a fifth of it in the last three years.

The 2026 cost is applied as a constant across the whole sample, which flatters the old blocks: spreads in 2003-2015 were wider than today's, so those net figures are upper bounds. That assumption does not touch the conclusion, which rests on the post-2016 period where the cost is measured rather than assumed.

## Limits

Two pairs, two window definitions, one effect. A break date inside a window of regulatory change is not evidence of cause, and this report does not assert one. The confidence set on the date is three years wide, so the honest statement is 2017 to 2020, not a year. The ATR-unit composite adds two legs each scaled by its own ATR, so it is not a single risk unit; the sensitivity measure that divides by one ATR gives the same answer. HistData 2023 is damaged and contributes 184 and 177 days rather than 259. Break tests assume a shift in the mean of a series whose daily noise is roughly fifteen times the size of the shift, which is why the date is imprecise; that is a property of the effect, not of the method.

## Where this leaves the question

The effect was not a volatility illusion and it did not fade after publication. It held at full normalised strength until 2016 and then stopped, in a level shift the data place between 2017 and 2020, with a best point estimate in April 2020 and a nearly equal fit at January 2017. It is now at half of break-even on EURUSD and a third on GBPUSD, and at a fifth and a quarter in the last three years.

The next question this raises, and it is a different one from the one answered here: whether the drift moved to a different instrument or a different part of the day, and whether any of that is measurable at a cost of 0.7 to 1.0 pips. That is a search, and a search needs its own registration and its own out-of-sample discipline before it produces a number anyone should act on.

## Files

- `tables_step1_blocks_EURUSD.csv`, `tables_step1_blocks_GBPUSD.csv`: every measure, every block, mean, t, Newey-West t, n.
- `tables_step1_by_year_EURUSD.csv`, `tables_step1_by_year_GBPUSD.csv`: the same by calendar year plus the realised-volatility series.
- `tables_step2_rolling2y_*.csv`, `tables_step2_rolling3y_*.csv`: monthly rolling means with 95 percent bands.
- `tables_step2_shape_*.csv`, `tables_step3_annualshape_*.csv`: BIC comparisons on monthly and annual means.
- `tables_extra_Fprofile.csv`: the F statistic at named candidate dates.
- `tables_exploratory_hourly_*.csv`: the hourly profile by period.
- `results_summary.json`: every headline number, machine readable.
