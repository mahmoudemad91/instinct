# The registered books on NDX100 cash, M1, 2019-2025

Written 2026-12-11. Data: the owner's own broker feed, NDX100 cash index CFD, one-minute bars,
2,369,529 rows, 2019-01-02 to 2025-12-31, 258 sessions a year. Mapping decision fixed before the
first run in `MAPPING_ndx_transposition_11dec.md`. Code in `ndx_backtest.py` and `analyze.py`, trade
lists beside this file. Nothing here is deployed, nothing is ordered, no account is simulated.

---

## The answer in five lines

- **Opening-range breakout, registered cell 90/16: fails.** Mean net +0.0214R a trade, t 1.13,
  and the best 1% of trades account for +54.2R of a +34.0R total. Remove that 1% and the book is
  -20R. The edge is sixteen trades out of 1,589.
- **Reclaim, registered decision cell k=10bp: fails, and negatively.** Mean net -0.1081R a trade,
  t -2.66, negative in six of seven years. This one is not a null result, it is a loss.
- **Close book, transposed: fails.** Mean net -0.0120R, t -1.75, one positive year out of seven.
  Its gross edge is a coin flip (-0.0029R) and the spread turns it negative.
- **None of the three clears the register's own pass bar.** The ORB clears two of five items, and
  neither of them is a bar that survives its own tail.
- **RSI(2) was not run.** It is a closed direction under its own pre-registration, and this window
  is the regime where it was already known to look best.

---

## 1. What the feed is, measured

Four facts, from the data rather than from a summary. They decide every mapping below.

1. **09:30 ET is the 16:30 bar, all year.** The average volume profile steps up 3-5x at 16:30 and
   the average absolute one-minute return triples there, in January-February and in July-August, in
   every year 2019-2025. A second, smaller step sits at 16:00 (the 09:00 ET pre-market) and the
   closing burst peaks at 22:59-23:00. So the server is New York + 7 hours year-round and it
   carries US daylight saving. No DST conversion is needed anywhere in this work.
2. **Regular hours are 16:30-22:59 server = 09:30-16:00 ET, 390 one-minute bars.** 1,804 sessions
   carry regular-hours bars; median 390 per session, 130 under 380 bars and 123 under 325.
3. **The feed's session ends at about 23:38 server, which is 16:38 ET. There are no 17:00 ET bars.**
   The day runs 01:00-23:38 server, i.e. 18:00 ET to 16:38 ET. This is the one fact that changes a
   registered rule rather than just its clock.
4. **The spread column is zero on every bar before 2023-07-17 and populated after.** Where it is
   populated the regular-hours median is 100 points, which is 1.00 index point, at every anchor
   tested: the open, the range end, 14:00 ET, 15:00 ET and the close. After the cash close the
   median is 160 points.

Two corrections to figures carried into this run. The median five-minute opening range is **43.8
index points** across 2019-2025, not 51, and it ranges from 17.5 points in 2019 to 62.4 in 2022, so
2019 is labelled rather than pooled silently. And the "busiest minute" test for the open is
ambiguous on its own, because the 17:00 bar carries the 10:00 ET data releases and there is a
pre-market ramp from 16:25; the volume-profile step is the test that settles it, and it settles at
16:30 without exception.

---

## 2. What was run, and what was not

The mapping principle, fixed before any run: **the London cash session 08:00-16:00 is replaced by
the US cash session 09:30-16:00 ET, and every clock anchor is expressed as an offset from the
session open or the session close.** One principle applied three times, rather than a decision per
rule, because deciding per rule is how a mapping becomes a search.

| Book | Transposed to | Decision cell |
|---|---|---|
| ORB (USDJPY 90/16, hard-coded in the EA) | 09:30-11:00 ET range, entry on first break, stop at opposite extreme, exit 16:00 ET close | 90 min / 16:00 ET |
| Reclaim (multi-instrument pre-registration) | prior cash session 09:30-16:00 ET range, sweep then reclaim inside the next cash session, 1R target, exit at the close | k = 10bp |
| Close book v1.0 | block moved to 14:00-16:00 ET, the last two hours of the cash day | 1x ATR20 stop |

Not run, with reasons:

- **RSI(2).** Direction closed. It failed its own pre-registered holdout at t -0.25 against a bar
  of 4.3, and the freeze's words are that it does not become a candidate under any outcome.
  Re-running it on 2019-2025 would be re-testing a closed direction on the window the results
  document itself names as the post-2003 regime, so it would be in-sample for the only reading
  available. No new number is reported for it.
- **Frozen Strategy A.** Its threshold, prior_R > 0.9074, is the 60th percentile of a 2005-2014
  GBPUSD/GBPJPY distribution. Importing a fitted FX quantile onto an index with a different
  volatility regime is a fit looking for a home, and what I have of it states no intraday entry
  rule, so reproducing it means inventing the entry.
- **OpenStrats USDJPY z-momentum.** An external publisher's EA replicated as a second-book
  candidate, not a registered construction. Full history +3.0% with a -61.7% drawdown and Sharpe
  0.07; rejected for portfolio fit.

**The close book's block had to move.** Its registered window is 15:00-17:00 ET and its exit is the
17:00 roll. This feed has no 17:00 ET bars, so the literal block cannot be run. Rather than truncate
the exit to the last available bar, which silently changes the trade, the block became the last two
hours of the cash day, 14:00-16:00 ET, entry at the open of the 14:00 bar and exit at the close of
the 15:45 bar. That preserves the mechanism, which is "the final two hours of the day, flat at its
close", and it loses the specific 17:00 roll pressure the book was built to harvest, because this
instrument does not have one here. That is a real weakening and it is the main reason to read the
close book's number as the weakest of the three.

---

## 3. Opening-range breakout, 90 minutes, exit at the close

1,589 trades over 1,804 sessions, 88% of days.

| year | n | win rate | gross R | net R | total net R | cost R | dd (float) | stop exits |
|---|---|---|---|---|---|---|---|---|
| 2019 | 168 | 0.446 | -0.0220 | **-0.0707** | -11.9 | 0.0487 | 13.2 | 17.3% |
| 2020 | 238 | 0.550 | +0.0214 | -0.0019 | -0.5 | 0.0233 | 7.9 | 21.0% |
| 2021 | 232 | 0.560 | +0.0728 | **+0.0529** | +12.3 | 0.0200 | 6.4 | 9.9% |
| 2022 | 237 | 0.595 | +0.1117 | **+0.0991** | +23.5 | 0.0126 | 6.4 | 15.6% |
| 2023 | 238 | 0.529 | +0.0487 | +0.0302 | +7.2 | 0.0185 | 7.3 | 17.2% |
| 2024 | 240 | 0.475 | +0.0465 | +0.0300 | +7.2 | 0.0165 | 14.9 | 15.0% |
| 2025 | 236 | 0.492 | -0.0022 | -0.0160 | -3.8 | 0.0138 | 19.4 | 15.7% |
| **all** | **1,589** | **0.524** | **+0.0422** | **+0.0214** | **+34.0** | **0.0208** | **19.4** | **15.9%** |

Mean net +0.0214R, standard deviation 0.758R, **t 1.13**, Newey-West lag 5 t 1.14. The 95%
interval on the mean is -0.016R to +0.059R, so the sign is not established.

**The tail, which is the whole story.** The 16 best trades, 1% of the sample, sum to **+54.2R**
against a total of +34.0R. Drop them and the book is **-20.2R**, and the mean net R with the best 1%
removed is **-0.0128R**. The register already made exactly this finding about this rule on USDJPY,
where the top 1% carried 62.8% of total R and dropping it took +0.106R to +0.013R. The same thing
happens on the NDX100. The mean is not an edge per trade; it is a small number of large days.

**A difference from the FX cell worth naming.** On USDJPY the stop was hit on 49.6% of trades. Here
it is hit on 15.9%, and 84% of trades exit at the close, because a 90-minute range on this index is
about 141 index points wide against a session that moves more than that. So the transposed trade is
mostly "enter on the breakout and hold to the bell", not "break out and get paid 1R before the stop
comes back". That is a real change in the trade's character, and it follows from keeping the
registered 90-minute width rather than scaling it.

**Regime, descriptively.** The two best years, 2021 and 2022, are the two widest-range years, and
the worst, 2019, is the narrowest at 47 points median 1R. That is consistent with the rule needing
range to travel, and it is also consistent with the result being a volatility-regime effect rather
than a structural one. Nothing observable tells you which regime you are in at the time.

**The other five cells, as context only, never used to select.** The registered cell is 90/16 and
that is the decision. But it would be dishonest not to show the grid, because the grid says the
shorter range looks better:

| cell | n | mean net R | t | best 1% removed |
|---|---|---|---|---|
| 30 / 15:00 ET | 1,719 | +0.0592 | 2.19 | +0.0152 |
| 30 / 16:00 ET | 1,726 | +0.0638 | 2.17 | +0.0114 |
| 60 / 15:00 ET | 1,645 | +0.0109 | 0.56 | -0.0201 |
| 60 / 16:00 ET | 1,673 | +0.0260 | 1.20 | -0.0118 |
| 90 / 15:00 ET | 1,530 | +0.0077 | 0.46 | -0.0194 |
| **90 / 16:00 ET** | **1,589** | **+0.0214** | **1.13** | **-0.0128** |

Two things follow, and the second is the one that matters. Picking 30/16 after seeing this table
would be exactly the selection step that got the USDJPY ORB rejected, out of a grid whose own
pre-stated bar for the best of 126 cells was |t| 3.3 and 4.3 family-wide. And even if you picked it,
**it does not clear that bar either**: t 2.17 against 3.3, and a mean that falls from +0.0638R to
+0.0114R when 1% of the sample is removed. There is no cell here that survives its own tail, so the
choice between them does not rescue anything.

---

## 4. Reclaim, decision cell k = 10bp

455 trades over 1,804 sessions, 25% of days. This is the cell the pre-registration named before the
book was run, so it is the only one that counts.

| year | n | win rate | gross R | net R | total net R | cost R | dd (float) |
|---|---|---|---|---|---|---|---|
| 2019 | 43 | 0.488 | -0.0921 | -0.1684 | -7.2 | 0.0763 | 9.3 |
| 2020 | 82 | 0.561 | +0.0884 | **+0.0467** | +3.8 | 0.0417 | 6.7 |
| 2021 | 64 | 0.484 | -0.1206 | -0.1568 | -10.0 | 0.0362 | 13.3 |
| 2022 | 87 | 0.471 | -0.0568 | -0.0882 | -7.7 | 0.0314 | 13.6 |
| 2023 | 62 | 0.468 | -0.0661 | -0.0991 | -6.1 | 0.0330 | 7.3 |
| 2024 | 50 | 0.420 | -0.1926 | -0.2199 | -11.0 | 0.0273 | 14.2 |
| 2025 | 67 | 0.403 | -0.1408 | -0.1629 | -10.9 | 0.0222 | 13.7 |
| **all** | **455** | **0.475** | **-0.0715** | **-0.1081** | **-49.2** | **0.0366** | **51.7** |

Mean net -0.1081R, t **-2.66**, Newey-West -2.84, 95% interval -0.188R to -0.028R. Negative in six
of seven years. Median net R -0.0797R, and -0.1203R with the best 1% removed. This is not a rule
that failed to prove itself; it loses money, and it loses it significantly.

Context cells, unchanged from the registration: k=5 gives -0.1073R on 630 trades, k=20 gives
-0.0554R on 319 trades. Deeper sweeps lose less, which is the direction the mechanism predicts and
the opposite of what the rule needs.

**The transposition's own weakness.** The prior range window is 6.5 hours here against 8 hours in
London, so the range is narrower and sweeps clear it more often: 25% of sessions trade against a
lower rate on FX. I did not scale the depth threshold to compensate, because that would be a new
parameter fitted to the session length. The result is a fair test of the registered rule on a
shorter session, and it fails.

---

## 5. Close book, transposed to the last two hours of the cash day

1,723 trades, 95% of sessions, short every day.

| year | n | win rate | gross R | net R | total net R | cost R | dd (float) |
|---|---|---|---|---|---|---|---|
| 2019 | 229 | 0.441 | -0.0053 | -0.0243 | -5.6 | 0.0191 | 6.0 |
| 2020 | 250 | 0.404 | -0.0106 | -0.0197 | -4.9 | 0.0090 | 6.6 |
| 2021 | 250 | 0.448 | -0.0139 | -0.0230 | -5.8 | 0.0092 | 8.8 |
| 2022 | 250 | 0.444 | -0.0072 | -0.0127 | -3.2 | 0.0055 | 6.6 |
| 2023 | 248 | 0.472 | -0.0054 | -0.0137 | -3.4 | 0.0083 | 5.2 |
| 2024 | 249 | 0.446 | +0.0189 | **+0.0117** | +2.9 | 0.0072 | 3.4 |
| 2025 | 247 | 0.445 | +0.0028 | -0.0030 | -0.7 | 0.0058 | 3.9 |
| **all** | **1,723** | **0.443** | **-0.0029** | **-0.0120** | **-20.6** | **0.0090** | **25.6** |

Mean net -0.0120R, t -1.75, Newey-West -1.91, interval -0.0255R to +0.0015R. One positive year out
of seven.

**The gross number is the interesting one.** Before cost the book is -0.0029R a trade, which is a
coin flip, and the spread is 307% of that gross. In other words the end-of-day short on this
instrument has no gross edge to charge costs against. That is a cleaner failure than a small
negative would be: there is nothing here for a cost model to hide or reveal, because the underlying
effect is absent. The register's FX version had a real if thin net edge of about 0.0087R; the
transposed version has none, and the most likely reason is the one already named, that the block
moved off the 17:00 roll onto a cash close that this instrument does not treat the same way.

---

## 6. Cost, and which years carry a measurement

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| spread used | assumed | assumed | assumed | assumed | part assumed, part measured | **measured** | **measured** |
| ORB cost, R | 0.0487 | 0.0233 | 0.0200 | 0.0126 | 0.0185 | 0.0165 | 0.0138 |
| Reclaim cost, R | 0.0763 | 0.0417 | 0.0362 | 0.0314 | 0.0330 | 0.0273 | 0.0222 |
| Close cost, R | 0.0191 | 0.0090 | 0.0092 | 0.0055 | 0.0083 | 0.0072 | 0.0058 |

Measured means the spread recorded on the bar the fill happened on, charged full on both fills,
which is correct for a bid-side feed. Assumed means 100 points, 1.00 index point, at both fills,
which is the measured regular-hours median from the period where the column is live. 2023 is split:
the column starts on 17 July, so roughly the first 55% of that year's sessions are assumed and the
rest measured.

Sensitivity, run at 60 points and at 160 points on every book:

| | 60pt (low) | 100pt (base) | 160pt (high) |
|---|---|---|---|
| ORB 90/16 net R | +0.0274 | +0.0214 | +0.0124 |
| Reclaim k=10 net R | -0.0967 | -0.1081 | -0.1252 |
| Close book net R | -0.0093 | -0.0120 | -0.0160 |

No verdict moves between the low and high cost ends. The cost assumption does not decide any of
these three answers, and that is worth saying plainly because it usually does. What cost does decide
is the ORB's margin: it eats 49% of the gross, so the rule has to be right about the breakout by
more than twice what it looks like.

---

## 7. The register's pass bar, applied as registered

The pre-registration states five items per instrument. They were written for the reclaim book, and
I am applying them unchanged to all three books as the programme's own bar rather than inventing a
separate one for each. Where a book has its own registered bar, section 3 and section 7's last
paragraph say so.

| Bar | ORB 90/16 | Reclaim k=10 | Close book |
|---|---|---|---|
| 1. median net R > 0 | **+0.0251 pass** | -0.0797 fail | -0.0261 fail |
| 2. mean net R with best 1% removed > 0 | -0.0128 **fail** | -0.1203 fail | -0.0246 fail |
| 3. mean net R > +0.0678R | +0.0214 **fail** | -0.1081 fail | -0.0120 fail |
| 4. beats its own zero-edge shuffle (95th pct of 200 replicates) | +0.0214 vs +0.0106 **pass**, p 0.016 | -0.1081 vs +0.0266 fail, p 0.958 | -0.0120 vs +0.0027 fail, p 0.665 |
| 5. frequency reported per cell, never gated per cell | pass | pass | pass |
| **Result** | **2 of 5, fails** | **0 of 5, fails** | **0 of 5, fails** |

Item 1's wording is "on held out 2016-2025" and I cannot honour the word held out: this panel has no
holdout inside it, so every number here is in-sample against itself. That is recorded rather than
papered over, and it makes the pass on item 1 weaker than it reads.

The ORB's two passes are the two weakest items on the list. It beats a direction shuffle, which says
the breakout direction carries some information, and its median trade is positive, which says the
middle of the distribution is fine. It fails on the two items that ask whether the mean is real:
remove 1% of trades and it is negative, and it is a third of the way to the registered bar even
before that. On its own pre-stated standard for a grid cell, |t| 3.3, it is at 1.13.

---

## 8. What this sample can and cannot support

**Can support:** a fair test of three registered constructions on one instrument over seven calendar
years, 2019-2025, with 258 sessions a year and a measured spread for the last two and a half of
them. Enough to reject: the reclaim and the close book are negative with t of -2.66 and -1.75, and
the reclaim's negativity holds in six of seven years, which is not a sample-size problem.

**Cannot support:** any claim that the ORB works. Seven years is about 1,600 trades and the standard
error on the mean is 0.019R, so the interval on +0.0214R runs from -0.016 to +0.059. Sixteen of those
1,600 trades carry the result. A rule whose sign depends on 1% of its sample is not established in
either direction, and no amount of re-slicing these seven years will fix that; only more independent
time will.

**Two further limits, both structural.**

*There is no holdout in this panel.* Every number here is out of sample against the FX work and in
sample against nothing else. That is the weaker of the two positions, not the stronger one. A pass
here would have been a single-instrument, single-era result that a later window can overturn, and a
failure here is correspondingly more informative than a pass would have been.

*Two and a half of seven years carry a measured cost.* 2019-2022 are an assumption of 1.00 index
point, which is the measured median from the years where the column is live. The direction of the
likely error is worth naming: 2019-2022 is the older half of the panel, a retail CFD spread was
probably wider then than it is now, so the assumption is more likely to understate cost in those
years than to overstate it. That matters most for the close book, where the cost line is larger than
the gross and where the assumption is doing the most work.

---

## 9. What I would do next, if anything

Nothing on this evidence justifies deploying any of the three. In order of what would actually
change a decision:

1. **More independent time on the ORB, or nothing.** The one open question is whether the 90/16
   breakout has a per-trade edge or only a tail. That question is answered by forward sessions, not
   by another slice of these seven years. A prospective record of the registered cell, logged
   before the fact and never re-fitted, is the only honest route, and it is the user's decision to
   start one, not mine.
2. **The 30-minute range should not be adopted on the strength of this table.** It is the best cell
   of six, its t is 2.17 against a pre-stated bar of 3.3, and it survives trimming by 0.0114R. If
   it is ever to be tested, it needs to be registered as its own cell before the fact, on data that
   has not been looked at, and not picked out of a grid that has.
3. **The reclaim should be left closed on this instrument.** A construction that loses 0.108R a
   trade over 455 trades and six of seven years is not a candidate for a different session mapping
   or a different depth. It is a construction that does not work on this index.
4. **The close book's FX version is untouched by this.** It was registered on four dollar majors and
   its forward record is a separate question. This run says the transposition does not work, which
   is not the same as saying the FX book does not work, and it should not be read that way.

---

## Files

- `MAPPING_ndx_transposition_11dec.md` - the transposition decision, written before the first run.
- `ndx_backtest.py` - the three constructions, the cost model and the floating-path drawdown.
- `analyze.py` - per-year tables, the grid, and the diagnostics.
- `ndx_orb_90_16_trades.csv`, `ndx_reclaim_k10_trades.csv`, `ndx_close_book_trades.csv` - one row
  per trade, with entry and exit index, price, 1R, gross R, cost R and net R.
- `ndx_tables.json`, `ndx_results.json` - the tables at full precision, including the 60-point and
  160-point cost runs.

Every number in this document was computed from the parquet files in this folder in this session,
not recalled.
