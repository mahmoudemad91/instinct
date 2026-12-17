# Amendment 2 to FX-H4-EMAPB-2026-12-17

Written before any strategy result was computed. Reasons and time recorded in
PREREG_HASH.txt.

## A2.1 Primary sample becomes 2003-2025; 2001-2025 becomes the declared secondary

Reason: the vendor's one-minute files for 2001 and 2002 are not randomly thin.
From October 2001 to December 2002 the file is Monday to Wednesday only, so
Thursday and Friday are absent for fifteen months, and 2001 carries 37 Fridays out
of 52 and 2002 carries 24. Missing whole weekdays removes two of the five days on
which an H4 entry could fire. That is a systematic hole in the input, not a
sampling wobble, so the primary sample is the one without it.

- Primary sample: 2003-01-01 to 2025-12-31.
- In sample: 2003-01-01 to 2016-12-31. Out of sample: 2017-01-01 to 2025-12-31.
  The out-of-sample window is unchanged, so the verdict still rests on the same
  pre-registered period.
- Secondary sample (cell M): 2001-01-01 to 2025-12-31, identical configuration,
  in sample 2001-2016 and out of sample 2017-2025. Reported next to the primary so
  the effect of the thin years is visible rather than argued about.

Cells A to H are computed on the primary sample. Cell M is the secondary.

## A2.2 Long and short reported separately

For every cell: trade count, win rate and net expectancy in R split by side, in
addition to the pooled figures. The specification is symmetric by construction, so
a material difference between the two sides is a finding, not a detail.

## A2.3 News filter reporting

For every cell: the number of entry decisions the news filter vetoed, and the
number of event days that contained at least one H4 entry time inside a
+/-30 minute window. Stated plainly in the limitations: at H4 with entries only at
00, 04, 08, 12, 16 and 20 UTC, a 30-minute window around 08:30 New York can veto
at most one entry time per event day and only in the summer (12:00 UTC) half of
the year; in winter 08:30 New York is 13:30 UTC and no H4 entry time falls inside
the window at all. The filter is also US-only, so euro-area and UK releases are
not covered.

## A2.4 One ambiguity in the entry rule, resolved in advance

"the bar's close above EMA20, and the previous bar's close below EMA20" can be read
two ways, and they generate different signals:

- Primary reading (used for the verdict): a crossover of price through its own
  EMA20 series, i.e. close[t-1] < EMA20[t-1] and close[t] > EMA20[t]. This is the
  pullback-through-the-average reading the rule describes.
- Diagnostic cell N: both conditions measured against the current bar's EMA20,
  i.e. close[t-1] < EMA20[t] and close[t] > EMA20[t].

Cell N is reported for both instruments, full sample and out of sample. It does
not change the verdict.

## A2.5 ATR smoothing

ATR(14) is Wilder's smoothing (RMA, alpha = 1/14, seeded with the mean of the
first 14 true ranges). Stated because an SMA-based ATR would change every stop
distance. No alternative is run: this is the standard reading of ATR(14) and
running a second one would be tuning.
