# Two tests, two rejections

Written 2026-12-09, after both runs. Every number here was computed from the data named in each
section, not recalled. Both directions are closed and neither is being rescued.

- **RSI(2) on the NDX100, one pre-registered holdout test: FAILED.** It is declared unsuccessful
  under the freeze's own words.
- **USDJPY opening-range breakout: REJECTED.** The positive number reproduces on a close
  independent accounting rebuild, the exit engine is sound, and the rejection rests on selection and
  tail dependence.

---

# Part 1 - RSI(2) on the NDX100

## 1.1 The untouched period, and why it qualifies

**Test window: 1985-10-01 to 2005-12-31**, NDX100 daily cash closes, 5,111 trading days.

Three separate reasons this stretch was never used in the lead's development:

1. The lead's own panel is `m1_NSXUSD_utc.npz` and begins 2010-11. Ledger entry T538 states the start
   date. Nothing before 2010-11 was in the lead's development.
2. My own reproduction work on this direction used 2006-12 onward only. I computed no NDX RSI(2)
   statistic before 2006-12 at any point, before the freeze.
3. The 2017+ period and the M1 panels are excluded from the holdout because both have been seen.

A prior that was declared in the freeze before the run, and that bears on how to read the result:
ledger T539 tested this family on the Nasdaq Composite (not the NDX100) back to 1971 and found
1971-1999 at -49.5bp per trade, t -7.86, against +69.0bp in 2000-2002 and positive in every era after.
The published record already said the pre-2000 era is negative for dip buying on Nasdaq. A pass on
1985-2005 was therefore unlikely, and that was written down before the number existed.

## 1.2 The freeze

- File: `prereg_rsi2_ndx_10dec.md`
- SHA-256: `890fc3252dec72237730b69d00820cb1bc7241d52c409b1dded601d2617ca55a`
- Frozen at 2026-12-09T17:59Z, 19:59 Cairo, before any holdout number was computed.
- Nothing in it changed after the first number was seen. One run, one configuration.

## 1.3 The benchmark, stated precisely

Matched on everything except the signal:

| | Strategy | Benchmark |
|---|---|---|
| Instrument | NDX100 daily cash close | same series |
| Entry | at the close of the signal day | at every close where flat |
| Signal | RSI(2) below 10 | none |
| Exit | first close above the 5-day MA, or 10 days | identical rule |
| Positions | one at a time | one at a time |
| Cost | per round turn, charged on both | per round turn, charged on both |
| Trades | 546 | 1,632 |
| Average hold | 3.50 days | 2.13 days |
| Days invested | 1,908 of 5,111 (37.3%) | 3,468 of 5,111 (67.9%) |

Primary metric: mean daily net return of the strategy minus mean daily net return of the benchmark,
paired by calendar day, in basis points of notional. The two series sit on the same calendar and both
are zero when flat, so the pairing is exact. The difference series carries its own standard error.

## 1.4 Trade count beside non-overlapping trade observations

- Trades: **546**
- Non-overlapping trade observations: **546**

They are equal because the specification holds one position at a time, so no two trades overlap in
time. The average hold of 3.50 days is what makes the lead's figure different: 546 trades times 3.50
days is 1,911 days of exposure against 1,908 actual days in the market, and the lead's 424
overlapping three-day trades are the equivalent of about 141 non-overlapping trades, not 424.

Non-overlapping is not the same as independent. All 546 trades sit in one market, and they share
serial dependence through regime and volatility clustering. That is exactly why the inference had to
handle serial dependence separately, and the three standard errors in 1.5 are that handling. The
freeze's own phrase for this count was "independent-observation count"; the count is the same, and
the label here says what it actually is.

## 1.5 Every declared reading rule, with its outcome

| Frozen rule | Outcome |
|---|---|
| Instrument NDX100 only | honoured |
| RSI(2) below 10 at the cash close, 2-period simple average gains/losses | honoured |
| One position at a time | honoured, 546 non-overlapping trades |
| Exit at first close above the 5-day MA or after 10 days | honoured |
| Entry at the close of the signal day | honoured |
| No parameter search, no alternative instruments, no exit changes, no secondary candidates | honoured, one run |
| **Primary metric: incremental net return over the matched benchmark** | **-0.351bp/day at 0.5bp cost; -0.033bp/day at 2.0bp cost** |
| **Threshold: t >= 4.3, one-sided in the predicted direction** | **t = -0.27. Failed by a wide margin.** |
| Inference must account for serial dependence | three standard errors, most conservative used (below) |
| Cost measured, not guessed; both ends of the range shown | no index CFD sample exists; charged in bp at 0.5 and 2.0 (below) |
| Untouched chronological holdout | 1985-10-01 to 2005-12-31, declared |
| Matched benchmark with its own SE, paired by day | 1,632 trades, all three SEs reported |
| Report everything including negatives | this document |
| **If it fails the threshold, the test is declared unsuccessful** | **declared unsuccessful** |

The three standard errors on the paired daily difference, 0.5bp cost: plain 0.27, Newey-West lag 5
0.27, month-block bootstrap (2,000 replications) 0.25. The most conservative is 0.25. At 2.0bp cost
they are 0.03, 0.03 and 0.02. The measured t is -0.27, so the strategy is behind the benchmark; the
largest magnitude any of the three gives it is 0.25, and it fails the bar under all three.

The acceptance rule is one-sided in the predicted direction: t >= 4.3 in favour of the strategy,
because the hypothesis has a direction. A large negative t does not clear the bar and would not have
cleared it here. The freeze's literal wording was "|t| >= 4.3"; the one-sided reading was directed
by Mahmoud after the run, and it is recorded here as a clarification made after the number was seen.
It cannot change the outcome, which is a failure under either reading.

Cost was charged in basis points rather than points because a fixed point cost is not
scale-invariant: one index point was 0.9% of the index level in 1985 and 0.005% today. The cost
assumption did not decide the answer. The result is the same at both ends of the range.

**Pass or fail line: FAIL. The test is unsuccessful and the direction is closed.**

## 1.6 The full result, including what points the other way

At 0.5bp round turn:

- Strategy: +23.1bp net per trade, per-trade standard deviation 287bp. Cumulative +14,583bp.
- Benchmark: +8.9bp net per trade, per-trade standard deviation 224bp. Cumulative +16,379bp.
- Paired daily difference: -0.351bp/day, |t| 0.25 (most conservative).
- Drawdown: strategy -7,701bp, benchmark -11,928bp.

At 2.0bp round turn: strategy +21.6bp, benchmark +7.4bp, cumulative +13,766bp against +13,932bp,
difference -0.033bp/day, |t| 0.02. Drawdowns -7,875bp and -12,160bp.

**The parts that point the other way, stated plainly.** Per trade the signal does add: +23.1bp
against the benchmark's +8.9bp, a 14bp edge on identical exits. It loses the registered metric because
it is invested only 37.3% of the time against the benchmark's 67.9%, so the total return is lower. An
exposure-matched benchmark would have flattered the strategy. The frozen benchmark governs, and it is
not being swapped after the number was seen.

**Era split** (paired daily difference, no cost, so the shape is visible):

| Era | Difference | t | Days |
|---|---|---|---|
| 1985-1994 | -3.186bp/day | -2.27 | 2,340 |
| 1995-1999 | -4.499bp/day | -1.67 | 1,263 |
| 2000-2002 | +16.649bp/day | +3.13 | 752 |
| 2003-2005 | -2.277bp/day | -0.82 | 756 |

Positive in exactly one window, the 2000-2002 bear market. That is the same shape the declared prior
predicted from the Nasdaq Composite record, and it is the reading the data supports: dip buying on the
Nasdaq is a post-2000 regime effect, not a stable edge.

## 1.7 What would have made it a candidate

In his terms, the comparison that matters is the difference in net return, and it had to clear the
pre-stated 4.3 threshold on an untouched period with nothing changed after the freeze.

On this data that meant an incremental **+5.51bp per day, about +1,389bp per year**, over the matched
benchmark, surviving the most conservative of the three standard errors, at both ends of the cost
range. The test delivered -0.351bp/day, about -88bp per year.

What did not happen, in order of weight: the increment was negative at both cost ends; it was negative
in three of the four eras; the one positive era is a crash window that the live post-2010 panel is not;
and the strategy earned less in total than the benchmark while being in the market half as often.

If he wants a clean test of this rule, a prospective forward record is now the only honest route. That
was always his decision to make, and this result does not make it for him.

---

# Part 2 - USDJPY opening-range breakout, rejected

## 2.1 What the claim was

A nine-cell USDJPY opening-range breakout book: widths 30, 60 and 90 minutes from 08:00 London,
exits at 15:00, 16:00 and 17:00 London, stop at the opposite side of the range, +0.10R net per trade.

## 2.2 The positive number reproduces on a close independent rebuild

I rebuilt the construction from raw HistData M1 minutes with my own session conversion, my own range,
entry, stop and exit accounting, and no access to their engine logic beyond reading it.

| | Their file | My rebuild |
|---|---|---|
| Trades | 35,994 | 39,900 |
| Gross R per trade | +0.1506 | +0.1506 |
| Net R per trade | +0.1052 | +0.1062 |
| Stop share | 0.501 | 0.496 |
| Stop fill mean | -1.0063R | -1.0065R |
| Clock leg mean | +1.3119R | +1.2887R |

Read this as a close independent accounting reproduction, not an exact aggregate one. What is exact is
the trade level: on the 1,288 (date, direction) pairs that join by label, R agrees to within 0.001R,
with correlation 1.00000 and a mean difference of -0.00000. What is not exact is the aggregate, and
the reason is a different day-completeness filter (39,900 trades against their 35,994). The aggregates
differ in the second decimal: net +0.1062 against +0.1052, stop share 0.496 against 0.501, clock leg
+1.2887 against +1.3119. All nine per-cell gross figures agree within 0.005R, and the stop share
within 0.003 in every cell.

**Their exit engine is sound and does not flatter the clock leg.** That was the specific question.
My accounting is independent and reproduces the stop share to within 0.005 in every cell and the clock
leg to within 0.03R. The -1.0063 average stop is gap slippage, charged correctly.

## 2.3 Why it is rejected anyway

**Selection.** The nine cells are not a finding. They are the complete USDJPY slice of a 126-cell grid:
14 instruments, three widths, three exits. The programme's own pre-stated bar for the best of 126 was
|t| 3.3, and against the programme-wide family of about 6,654 tests it was 4.3. Five cells cleared 3.3
and all five were USDJPY; the best was t 3.87. Nine-of-nine agreement across a grid slice is not
evidence, because an edgeless construction also agrees in all nine cells. What decides it is the cell
count, the pre-stated bar, and whether the instrument was picked by the search. It was.

**The yen result was already in the ledger an hour before the grid ran.** Ledger T525 at 02:21 has the
yen opening-range edge; the grid was launched at 03:28. T543 then records that this is the edge already
in the ledger at T525/T534, not a new finding, and calls the family dead. T544 calls it a research
result and not a candidate, on a return-to-drawdown of 10.5 against the book's 17.3.

**Tail dependence.** The whole result sits in a thin tail.

- Drop the top 1% of trades (399 of 39,900): net falls from +0.106R to +0.013R.
- Drop the top 5% (1,995 trades): net goes to -0.178R.
- On the sweep's own file, the top 1% (359 trades) carry 62.8% of total R.
- The largest trades are days with 6 to 11 pip opening ranges: 2020-11-09 at +31.8R on a 6.5-pip
  range, 2022-08-10 at +26.2R on an 11-pip range. R is the range, so a small range makes a large
  multiple out of an ordinary move.

A mean of +0.15R per trade that becomes +0.013R when 1% of the sample is removed is not an edge per
trade. Per-cell net t across the nine cells runs 3.15 to 4.70, and four cells clear 4.3, which means
nothing for a cell chosen after the grid ran.

**Verdict: rejected. The positive number is real as an accounting fact, it reproduces on an
independent rebuild, and it is not a candidate.**

## 2.4 The rebuild's own history, for the record

The first rebuild reported the nine cells at -0.50 to -0.58R and a control at -0.54R, and that was
wrong. The cause was an indexing error in my exit loop: it read bar k of the whole 2.6-million-row
panel instead of the k-th bar of the day, so every exit price came from an unrelated day in 2005. A
DST correction to the session clock was real and separate, but it was not the cause. Two nulls built
along the way were discarded as invalid: demeaning and shuffling each day's returns pins the day's
total return to zero, which turns every day into a bridge, and the pull-back gives -0.736R; rebuilding
bars as high = max(open, close) strips the wicks, which makes the level fill always sit favourably,
and gives +0.164R. The control became valid only when the day's minute returns were resampled i.i.d.
and the empirical wicks were kept, and then it landed at zero: +0.0165R (t 0.59), +0.0223R (t 1.14),
+0.0165R (t 0.95) on the three cells run.

Every build variant I ran, all nine cells aggregated the same way, so the record reconciles to one set
of numbers. Variant D is the only one the document quotes anywhere else.

| Variant | What was wrong with it | Trades | Gross R | Net R | Stop share | Stop fill | Clock leg |
|---|---|---|---|---|---|---|---|
| A | buggy exit indexing, fixed UTC-5 clock | 39,999 | -0.4933 | -0.5405 | 0.514 | -1.0006 | +0.0429 |
| B | buggy exit indexing, corrected clock | 39,900 | -0.4833 | -0.5277 | 0.519 | -1.0005 | +0.0752 |
| C | fixed indexing, fixed UTC-5 clock | 39,999 | +0.1176 | +0.0704 | 0.517 | -1.0064 | +1.3216 |
| D | **final: fixed indexing, corrected clock** | 39,900 | **+0.1506** | **+0.1062** | **0.496** | **-1.0065** | **+1.2887** |

B is superseded by D: with the indexing bug in place, the exit price was an arbitrary bar, so the
clock leg collapsed to +0.0752 and the whole book read as negative. The clock correction on its own,
holding the bug fixed, is worth +0.0331R of gross and +0.0364R of net on the aggregate (C to D). An
earlier draft quoted 0.075R for the clock correction, which was the single 30/16 cell (gross +0.1107
to +0.1809, net +0.0491 to +0.1246) and not the nine-cell aggregate. The aggregate figures above are
the ones to use.

The valid control landed at zero before the rebuild was used for anything. The rebuild was
nevertheless withdrawn as evidence for the ORB verdict, because the rejection rests on selection and
tail dependence and does not need it. Nothing in the rebuild changes the earlier conclusion, and the
rebuild no longer stands in the way of it.

---

## How to check this

- Pre-registration: `prereg_rsi2_ndx_10dec.md`, hash above.
- Holdout daily series, 5,111 rows: `rsi2_ndx_holdout_series.csv` (date, close, RSI(2), 5-day MA,
  strategy daily return in bp, benchmark daily return in bp).
- Holdout trades, 546 rows: `rsi2_ndx_holdout_trades.csv` (entry date, exit date, gross bp, hold days).
- RSI(2) and the 5-day average are computed on the cash close, two-period simple average gains and
  losses, no adjustment.
- Index data: Yahoo Finance daily bars for ^NDX.
