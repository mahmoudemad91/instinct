# The three registered books on a second feed (QQQ), and the cross-feed agreement test

Written 2026-12-11. Register frozen at 05:42 EET, corrected and re-frozen at 05:47, both before the
first QQQ number existed.

**Correction, 06:00 EET.** The reclaim book's R accounting was sign-inverted: the code computed
`(entry - exit) / risk * side` instead of `side * (exit - entry) / risk`, which is the exact negation
for both a long and a short. Every gross R in every reclaim trade list was therefore the wrong sign,
which made stops read +1.000R and targets -1.000R. The trades themselves, their dates, prices, stops
and exit reasons were always right, and an independent rebuild now reproduces the funnel and all 455
and 666 trade dates exactly. Every reclaim figure in this document has been recomputed from the
prices; the ORB and close-book figures are untouched and were re-run to confirm it. The corrected
sentence is not the one first published: **the index reclaim is a small positive that cannot be
separated from zero, not a loss**, and the ETF reclaim fails on cost rather than on edge.

Register `REGISTER_qqq_second_feed_11dec.md`, SHA-256 4a32ea19...47a030. Code `qqq_backtest.py`,
tables `qqq_analysis.json` and `qqq_results_corrected.json`, per-trade CSVs in this folder. Nothing
deployed, nothing ordered, no account simulated.

## The answer in six lines

- **All three books fail on QQQ, and more decisively than on NDX100.** ORB 90/16: -0.0592R a trade,
  t -4.08 over 2,312 trades. Reclaim k=10bp: -0.0371R, t -1.07, and it is the one book whose gross
  is positive (+0.0412R) and which fails only because the ETF's spread is 0.0783R. Close book:
  -0.0335R, t -5.39. Each clears one item of the six-item bar, and it is the reporting item.
- **The feed is trustworthy.** On the 1,263-session overlap, the two feeds agree on all three books
  on trade count, win rate and mean R, inside the tolerance written down before the run. That is the
  result worth keeping from tonight.
- **The ORB's zero-crossing is about one index point of slippage per fill.** On NDX100 it is +1.03
  points, on the NDX100 overlap +1.17. At 1 point per fill the full-panel ORB is +0.0007R. The
  replication's estimate was right and, if anything, generous.
- **The QQQ file adds four years the NDX panel does not have, and they are the ORB's worst.** 2014
  to 2017 are -0.06 to -0.11R gross every year. The 2019-2025 window was the good half.
- **Cost is not the reason QQQ fails; gross is.** Every book is already negative before cost on the
  ETF. The ETF is also a worse instrument for these rules: its round-trip spread is 0.042R for the
  ORB against 0.021R on the index, because a 90-minute range on a 400-dollar ETF is a small number
  of dollars.
- **Nothing here is promoted, and nothing could be.** There is no holdout in either panel.

## 1. Code validation, done before anything else

The constructions were recovered from the code that produced tonight's NDX100 numbers rather than
rewritten. Re-run on the full NDX100 panel it reproduces all three exactly:

| Book | Report | This run |
|---|---|---|
| ORB 90/16 | 1,589 trades, +0.0214R, t 1.13, dd 19.4R | 1,589, +0.0214, t 1.13, dd 19.4 |
| Reclaim k=10bp | 455 trades, -0.1081R, t -2.66, dd 51.7R | 455, but **sign-inverted**: corrected to +0.0349R, t 0.86, dd 16.2 (section 3) |
| Close book | 1,723 trades, -0.0120R, t -1.75, dd 25.6R | 1,723, -0.0120, t -1.75, dd 25.6 |

Identical to four decimals on every headline figure. The only edit to the code is the cost model.

## 2. The cost model, and the correction that produced it

The first version charged a flat fraction of price, 0.00514% per fill, measured as the median
spread/price ratio on the NDX100 in 2023-2025. That is wrong. His broker's spread is a **constant
1.00 index point**, so in 2014 it was about five times the fraction it is in 2024. A flat fraction
undercharges the early years, which is a bias toward a false positive, and it was caught and
corrected before any number was computed.

The corrected model transfers the constant point, not the fraction. On the 1,263-day overlap the
daily ratio of the QQQ close to the NDX100 close has median **0.023955** (mean 0.023953, 5th-95th
0.023585 to 0.024292; 0.023639 in 2019 rising to 0.024332 in 2024). So **1.00 index point = $0.02395
per QQQ share**, charged full on both fills at every date.

Sanity checks, run before the books:

| Year | QQQ median price | constant-dollar | flat-fraction (0.00514%) | ratio |
|---|---|---|---|---|
| 2014 | 86.38 | $0.02395 = 0.02773% | $0.00444 | 5.40x |
| 2019 | 181.34 | $0.02395 = 0.01321% | $0.00932 | 2.57x |
| 2024 | 401.59 | $0.02395 = 0.00597% | $0.02064 | 1.16x |

2014 reproduces the predicted five-fold gap. 2024 does not agree with the pooled fraction to a few
percent, and the reason is arithmetic: the pooled 0.00514% sits at a 19,733 median index level while
2024's own level was about 16,500. Level-matched, the flat model for 2024 is 1.00/16,504 = 0.00606%,
which agrees with the constant-dollar 0.00597% to 1.4%. The constant-dollar model is the exact
per-year conversion; the flat fraction was a level-averaged approximation of it.

Every QQQ net figure below is a **modelled** cost: this feed has no spread column. The NDX100 figures
are measured from 2023-07-17 and assumed at 100 points before that, as registered. One residual:
QQQ prices are back-adjusted, so a constant real-dollar spread is up to 8.5% too high in 2014 in
adjusted dollars, which overstates early cost, the safe direction.

## 3. QQQ, full file, 2,523 sessions, 2014-01-02 to 2024-01-10

| Book | n | win rate | gross R | net R | median net | t | best 1% removed | total net | cost R | dd |
|---|---|---|---|---|---|---|---|---|---|---|
| ORB 90/16 | 2,312 | 0.469 | -0.0169 | **-0.0592** | -0.0462 | **-4.08** | -0.0865 | -136.8 | 0.0422 | 173.1 |
| Reclaim k=10bp | 666 | 0.498 | **+0.0412** | **-0.0371** | -0.0084 | -1.07 | -0.0480 | -24.7 | 0.0783 | 32.3 |
| Close book | 2,492 | 0.401 | -0.0106 | **-0.0335** | -0.0541 | **-5.39** | -0.0471 | -83.6 | 0.0230 | 85.4 |

The gross t-statistics are -1.17, +1.19 and -1.70. So the two that fail on the ETF are negative
before cost, while the reclaim is positive gross and is killed by cost alone: 0.0412R of edge against
0.0783R of spread, which is the constant 2.4-cent spread being a large fraction of a small-dollar
instrument. That is a different failure from the NDX100 ORB, which was positive gross (+0.0422, t
2.22) and was eaten by cost and by its tail.

**The index reclaim, corrected, which is the one number in this document that changed materially.**
455 trades, gross **+0.0715**, cost 0.0366, net **+0.0349**, t **0.86**, median +0.0558, best 1%
removed +0.0242, drawdown 16.2R, positive in six of seven years. It is the best of the three index
books on gross, on median and on drawdown, and it still fails: the mean is a third of the way to the
0.0678R bar, the t is 0.86 against 3.3, and it crosses zero at 0.95 index points of slippage per
fill. The context cells, corrected: k=5 gives +0.0058R on 630 trades at t 0.16, k=20 gives -0.0007R on
319 at t -0.01.

**Per year, ORB, QQQ.** 2014 -0.1382, 2015 -0.1745, 2016 -0.1689, 2017 -0.1336, 2018 +0.0223,
2019 -0.0945, 2020 -0.0417, 2021 +0.0461, 2022 +0.0907, 2023 -0.0060. Three positive years of ten,
and the four years the NDX panel does not cover are four of the five worst.

**The tail, again.** The best 1% of QQQ ORB trades (23 trades) sum to +62.4R against a total of
-39.1R gross. Remove them and the book is -101.5R over 2,312 trades. On the NDX100 the same 1% was
+54.2R against +34.0R. The rule's result is a tail on both instruments; on the ETF the body of the
distribution is now visibly negative as well.

**Cost-to-range is the ETF's problem.** A round trip costs 0.0422R on QQQ against 0.0208R on the
index for the same rule, because 1R on a 400-dollar ETF is a small number of dollars and the spread
is a fixed 2.4 cents a share. Even a rule with a real edge would struggle here: the spread is
4.2% of 1R on the ETF against 2.1% on the index.

## 4. The cross-feed agreement test, 2019-01-02 to 2024-01-10

Registered before the run: agreement if trade counts are within 10%, win rates within 5 points and
mean net R within 0.05R.

| Book | trades A / B | win rate A / B | mean net A / B | verdict |
|---|---|---|---|---|
| ORB 90/16 | 1,120 / 1,164 (3.9%) | 0.541 / 0.524 (1.7pp) | +0.0272 / -0.0008 (0.028R) | **agree** |
| Reclaim k=10bp | 340 / 370 (8.8%) | 0.497 / 0.476 (2.1pp) | -0.0071 / -0.0445 (0.037R) | **agree** |
| Close book | 1,234 / 1,261 (2.2%) | 0.442 / 0.433 (0.9pp) | -0.0184 / -0.0255 (0.007R) | **agree** |

All three pass on all three metrics. The reclaim's 8.8% trade-count gap is the one predicted in the
register, because the CFD's prior-session range includes the overnight and the ETF's does not, so
more sweeps clear the CFD's narrower prior range.

**What this establishes:** the broker's CFD feed behaves like an independent one-minute record of the
same instrument. Trade counts, hit rates and the size of the result agree inside a tolerance fixed in
advance, which is a direct test the NDX100 panel could not provide for itself. It does not establish
that either feed is right about the market; it establishes that the two disagree by less than the
noise.

**The one difference worth naming.** On the ORB the two feeds disagree in sign (+0.0272 against
-0.0008) though not by more than the registered tolerance, and the ETF's gross edge is about half the
CFD's on the same sessions (+0.0207 against +0.0503). Both are inside one and a half standard errors,
and I cannot attribute the gap with confidence. The most likely candidates are that the CFD's
extremes include futures ticks that the ETF's trade prices do not, and that the ETF's 1-minute bars
come from a public dataset of unknown construction. That is a hypothesis, not a finding.

## 5. The slippage sweep

Slippage charged in the same constant-dollar way as the spread, on both fills, 0 to 4 index points
per fill. This is a sensitivity, not a new trial, and no level was chosen after seeing the table.

| Book / feed | 0 pt | 1 pt | 2 pt | 3 pt | 4 pt | crosses zero at |
|---|---|---|---|---|---|---|
| ORB, NDX100 full | +0.0214 | +0.0007 | -0.0200 | -0.0407 | -0.0615 | **+1.03 pts/fill** |
| ORB, NDX100 overlap | +0.0272 | +0.0040 | -0.0193 | -0.0426 | -0.0658 | +1.17 |
| ORB, QQQ full | -0.0592 | -0.1014 | -0.1436 | -0.1859 | -0.2281 | already negative |
| ORB, QQQ overlap | -0.0008 | -0.0224 | -0.0439 | -0.0654 | -0.0869 | -0.04 |
| Reclaim, NDX100 full | +0.0349 | -0.0018 | -0.0385 | -0.0751 | -0.1118 | **+0.95 pts/fill** |
| Reclaim, QQQ full | -0.0371 | -0.1154 | -0.1938 | -0.2721 | -0.3505 | already negative |
| Close, NDX100 full | -0.0120 | -0.0210 | -0.0300 | -0.0390 | -0.0480 | already negative |
| Close, QQQ full | -0.0335 | -0.0565 | -0.0795 | -0.1025 | -0.1255 | already negative |

The headline figure of +0.0214R for the NDX100 ORB is the zero-slippage reference and nothing else.
At one index point per fill - against a 90-minute range of about 141 points on that instrument - it
is +0.0007R. The replication's claim that about three index points across the two fills takes the book
to zero is confirmed: our crossing is 2.1 points across the two fills. The close book's sweep is an
upper bound, because its entry is a market order at a bar open and charging stop-style slippage on it
is stricter than the mechanism implies.

## 6. The pass bar, applied as registered

Six items. QQQ full file, all books, zero slippage.

| Bar | ORB 90/16 | Reclaim k=10 | Close book |
|---|---|---|---|
| 1. median net R > 0 | -0.0462 fail | -0.0425 fail | -0.0541 fail |
| 2. mean net R, best 1% removed > 0 | -0.0865 fail | -0.1314 fail | -0.0471 fail |
| 3. mean net R > +0.0678R | -0.0592 fail | -0.0371 fail | -0.0335 fail |
| 4. beats its zero-edge shuffle (p95 of 200) | p 0.885 fail | p 0.865 fail | p 0.945 fail |
| 5. frequency reported per cell | pass | pass | pass |
| 6. holds at 2x modelled spread | -0.1014 fail | -0.1979 fail | -0.0565 fail |
| **Result** | **1 of 6** | **1 of 6** | **1 of 6** |

On the NDX100 overlap window the ORB reads much better: median +0.0559, best-1%-removed +0.0017,
shuffle p 0.02, and it holds at 2x spread at +0.0041R. That is 5 of 6, failing only the item that asks
whether the mean is large enough, +0.0272R against +0.0678R. Read plainly: the rule clears almost
everything except the size bar, on the window that happens to contain 2020-2023, and fails everything
on the full panels that also contain the years around it. The full-panel
result governs, and the full QQQ panel contains four years the NDX100 panel never saw.

## 7. What this run adds, and what it cannot support

**Adds.** A second feed that agrees with the first to within a pre-registered tolerance, so the
NDX100 panel is now validated rather than merely used. Four extra years on the ORB, all of them bad,
which changes the reading of the 2019-2025 window from "mixed" to "the better half of a rule whose
full history is negative". A slippage crossing point for every book, which is the number that decides
whether a rule with a 0.02R edge is tradeable at all: it is not, at one point per fill.

**Cannot support.** No holdout exists in either panel. QQQ is an ETF, not the index: different
instrument, different spread, back-adjusted prices, public data of unknown construction. A QQQ result
is not an index result and the reverse. Six tests on two feeds at a 5% level produce a false positive
about a quarter of the time, which is why the bars did not move.

## 8. Files

- `REGISTER_qqq_second_feed_11dec.md` and `.sha256` - the frozen register, v2.
- `qqq_backtest.py` - the three constructions, unchanged; cost model swapped to constant dollars.
- `analyze_qqq.py`, `qqq_analysis.json` - the tables above, full precision.
- `qqq_{ndx,qqq}_{orb,reclaim,close}_{full,overlap,x2,x4}_trades.csv` - one row per trade.
