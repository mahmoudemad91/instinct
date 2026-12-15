# Register: the three registered books on a second feed (QQQ), and the cross-feed agreement test

Frozen 2026-12-11 05:42 EET, BEFORE any rule was run on QQQ. Nothing in this file changes after the
first QQQ number is seen. Hash of this file is recorded at the end and is the timestamp.

## 0. What this run is, and what it is not

This is **not** a search and it is not a new candidate set. It is the same three constructions that
were run on NDX100 tonight, with the same parameters, on a second feed: the three that already
failed on NDX100. Their purpose is breadth, not depth.

- If a construction that fails on NDX100 also fails on QQQ, that is the expected result and it
  strengthens the rejection: the failure is not an artefact of one broker's feed.
- If one of them passes on QQQ, that is a **contradiction between two feeds** and it must be
  reported as one, not as a discovery.
- Either way, no rule can be promoted out of this run. There is no holdout in either panel.

The second, and in the owner's view more valuable, test is the **cross-feed agreement check**: the
two feeds overlap from 2019-01 to 2024-01, so each book is run on the same window on both feeds and
the trade counts, win rates and mean R are compared. That tests whether the CFD feed is trustworthy.
It is registered as its own test with its own pass condition, below.

## 1. Trial count, stated before the run

| Item | Count | Status |
|---|---|---|
| Programme-wide tests before tonight | about 6,654 | the register's own family count, bar \|t\| 4.3 |
| The 126-cell USDJPY ORB grid | 126 | best-of-126 bar \|t\| 3.3; rejected |
| RSI(2) NDX100 holdout | 1 | failed, direction closed |
| Tonight on NDX100: ORB 90/16, reclaim k=10bp, close book | 3 | all failed |
| **New in this run: the same three on QQQ, full file** | **3** | instrument changed, so each is a new trial |
| **New in this run: the same three on the NDX100 overlap window** | **3** | agreement check; cannot produce a pass |
| ORB context cells reported (5 non-decision cells per feed) | 10 | reported as context only, never selectable |

Running total after this run: **about 6,670 tests** across the programme. The ORB grid cells on QQQ
are computed and printed because withholding them would be a different kind of dishonesty, but the
register names one decision cell (90/16) in advance and no other cell can pass anything.

## 2. Data

**Feed A, NDX100 cash index CFD, M1, server clock.** 2,369,529 rows, 2019-01-02 to 2025-12-31, from
the owner's own broker. Verified this session: 390 regular-hours bars a session, median 390, 24
sessions under 380, 23 under 325. 09:30 ET is the 16:30 server bar all year; the session ends about
16:38 ET, so there are no 17:00 ET bars. The spread column is zero before 2023-07-17 and live after.

**Feed B, QQQ (Invesco Nasdaq-100 ETF), 1-minute, regular hours only.** 981,936 bars, 2,523
sessions, 2014-01-02 to 2024-01-10, timestamps naive US/Eastern wall clock, bars stamped at the start
of the minute. Verified this session: minute range 09:30-15:59 only, median 390 bars a session, 24
sessions under 380 and 16 under 325, no duplicate timestamps, no missing OHLC values, no non-positive
prices, price 80.15 on 2014-01-02 and 408.53 on 2024-01-10.

Four facts about feed B that are recorded here because they change how a result must be read:

1. **Prices are dividend back-adjusted, anchored at 2024-01-10.** 2014 sits about 8.5% below the raw
   tape. Percentage moves are unaffected and a fraction-of-price cost is unaffected. No QQQ price
   level from this file may be quoted as a real price.
2. **Regular hours only.** No pre-market, no overnight, no 17:00 roll. The 23-hour CFD day and the
   6.5-hour ETF day are different objects.
3. **No spread column.** Cost on feed B is modelled, never measured. Every QQQ net figure is a
   modelled cost, and it is labelled that way in every table.
4. **It is an ETF, not a CFD.** It pays (back-adjusted) dividends, it has a real exchange spread and
   real borrow, and it is not the same instrument as the index. A construction that behaves
   differently on it has not thereby been shown to work or fail on the index.

## 3. The three constructions, as run, unchanged

The code is the same file that produced tonight's NDX100 numbers, recovered rather than rewritten.
Every parameter below is carried over unchanged; the only substitution is the cost model (section 5).

**3.1 ORB, registered cell 90/16.** Range = high-low of the 90 bars from 09:30 (bars 0-89). Skip the
session if fewer than 88 of the 90 bars are present. Entry on the first later bar that trades through
either extreme, filled at the level or at the bar open if it gapped through. Both extremes touched in
one minute is unresolvable from M1 and is resolved to the extreme nearest the bar's open (the
treatment used tonight; it bound on zero bars on NDX100). Stop at the opposite extreme, 1R = range
width, no target, no trailing, no filter, one trade a day, exit at the stop or at the last close at
or before 16:00 ET. Decision cell 90/16 only. Context cells 30 and 60 wide at 15:00 and 16:00 exits
are printed and cannot pass anything.

**3.2 Reclaim, decision cell k = 10bp.** Prior session's regular-hours high and low (H1, L1). In the
next session, the first bar whose high takes out H1 or whose low takes out L1 is the sweep; skip the
session if the sweep does not clear the extreme by strictly more than 10bp of price. Then the first
later bar closing back inside (L1 < close < H1) is the reclaim: enter at that close, short if the
sweep was above, long if below. Stop at the extreme between sweep and reclaim, target 1R, otherwise
exit at the last close at or before 16:00 ET. Sessions with fewer than 325 of 390 bars are skipped
(the registered 400-of-480 fraction). k = 5 and k = 20 are context only.

**3.3 Close book, transposed block.** Short at the open of the 14:00 ET bar, stop at entry plus 1.0 x
ATR20, exit at the stop or at the last close at or before 16:00 ET. ATR20 is the 20-day mean true
range on the instrument's own daily bars, lagged one day.

## 4. What is different on QQQ, and what that costs the test

Stated here rather than discovered in the results:

1. **The close book is a second application of a mapping that already weakened the rule.** Its
   registered block is 15:00-17:00 ET with the exit at the 17:00 roll. Neither feed has a 17:00 ET
   bar, so on QQQ the block is again 14:00-16:00 ET with the exit at the cash close. This is not a
   test of the registered 15:00-17:00 block and must not be reported as one. It is the weakest of
   the three by construction, and a QQQ result on it says nothing about the FX book.
2. **ATR20 is built on different daily bars.** On NDX100 the daily bar includes the overnight
   (18:00-16:38 ET), because that is the feed's own day and it is the analogue of the FX
   17:00-17:00 day. On QQQ there is no overnight in the file, so the daily bar is regular hours
   only and ATR20 is smaller. 1R is therefore smaller on QQQ, which mechanically inflates the
   absolute R of every close-book trade in both directions. This is a real difference in the
   denominator and it is not corrected, because correcting it would mean importing a parameter.
3. **The ORB and the reclaim are unaffected by that**, because their 1R is the range width or the
   sweep-to-reclaim distance, both measured inside the session.
4. **2019-2024 overlap.** The two feeds share 2019-01 to 2024-01. Feed A's own day includes the
   overnight, so a prior-session range on feed A includes the overnight high and low while feed B's
   does not. That is expected to make the reclaim trade counts differ, and the comparison below
   names it in advance so it cannot be offered as an excuse afterwards.

## 5. Cost model, fixed before the run

Measured on feed A over the live-spread window, 2023-07-17 to 2025-12-31, regular hours, as
spread in price divided by price on the same bar:

| Anchor | bars | median spread | median price | median ratio |
|---|---|---|---|---|
| 09:30 open | 635 | 100 pts | 19,733.4 | 0.00513% |
| 11:00 range end | 635 | 100 pts | 19,743.1 | 0.00514% |
| 14:00 ET | 612 | 100 pts | 19,701.7 | 0.00516% |
| 15:00 ET | 612 | 100 pts | 19,725.8 | 0.00514% |
| 15:45-15:59 close | 9,165 | 100 pts | 19,741.1 | 0.00515% |
| all regular hours | 243,485 | 100 pts | 19,733.1 | 0.00514% |

The ratio is flat because the spread is a constant 1.00 index point. Charged per rule at the anchor
each rule fills on:

- **ORB**: entry at the all-regular-hours median, 0.00514% of price; exit at the close anchor,
  0.00515%. Both fills full (bid-side feed).
- **Reclaim**: entry 0.00514%, exit 0.00515%.
- **Close book**: entry at the 14:00 anchor, 0.00516%, exit 0.00515%.

Applied to QQQ as a fraction of the QQQ price on the fill bar, converted to R by the trade's own 1R.
Sensitivity: every book is also run at **2x** and **4x** the modelled spread. 2x is a registered pass
item; 4x exists because the fraction is a 2023-2025 ratio and a fixed 1.00-point spread was about
0.029% of the index in 2014, roughly six times the fraction used here, so the early QQQ years are
charged lighter than his broker would have charged then. No commission, no swap, no financing.

## 6. The pass bar, as registered, plus the replication item

A book passes only if all five registered items hold on the feed in question, unchanged from the
register: (1) median net R > 0; (2) mean net R with the best 1% of trades removed > 0; (3) mean net R
> +0.0678R; (4) beats its own zero-edge shuffle, 95th percentile of 200 replicates; (5) frequency
reported per cell, never gated per cell. Added by the owner for this run: (6) the result holds at 2x
the modelled spread.

**Cross-feed agreement test, its own condition, registered now.** On the 2019-01 to 2024-01 overlap,
for each book, feed A and feed B are compared on trade count, win rate and mean net R. Agreement is
declared if trade counts are within 10% of each other, win rates within 5 percentage points and mean
net R within 0.05R. A miss is reported as a miss with the size and the likely cause, and the reclaim's
prior-range difference (section 4.4) is the first candidate cause, not an excuse.

## 7. What this run cannot support

- No holdout exists in either panel. Feed B's 2014-2018 years are earlier in time than feed A but
  they are the same instrument family and the same era of the same market; they are not an untouched
  holdout for a rule designed on this market.
- A QQQ result is not an index result, and an index result is not a QQQ result.
- Three constructions on two feeds is six tests, and six tests at a 5% level produce a false
  positive about a quarter of the time. The registered bars exist because of that arithmetic, and
  they do not move.

## 8. Outputs

`qqq_backtest.py`, `qqq_results.json`, per-trade CSVs, `overlap_agreement.csv`, and a write-up
`QQQ_second_feed_11dec.md`. Nothing is deployed, nothing is ordered, no account is simulated.

---
Frozen at 2026-12-11 05:42 EET. SHA-256 recorded in `REGISTER_qqq_second_feed_11dec.sha256`.
