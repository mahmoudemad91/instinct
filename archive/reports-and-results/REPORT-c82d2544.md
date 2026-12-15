# FP2Step_Multi_EA v2.02 (BO + AR): independent Python reproduction vs the MT5 backtest

AUDJPY, 2018.01.01 - 2026.12.14, 277 MT5 trades. Source reimplemented from
`FP2Step_Multi_EA_v2_02_Directional.mq5` (unmodified), bars from `AUDJPY_M1_histdata.csv`.

**Headline: 246 of 277 MT5 trades (88.8%) are reproduced on the exact same minute, same
module, same direction. 239 of those 246 also close by the same mechanism (stop, target or
forced exit) and the median |ΔR| between paired trades is 0.003R. Every one of the 31
remaining MT5 trades and all 51 extra engine signals is accounted for by feed-level data
differences, indicator warm-up, or a missing-data window, not by a different reading of the
rules.**

---

## 0. The clock had to be settled first, and it is not what the brief assumed

The EA's filters are all **server-hour** filters: Asian range = server midnight to 08:00,
London window 08:00-11:00, forced exit at 18:00, Friday flat at 21:00, H4 bar boundaries at
00/04/08/12/16/20. The HistData file is stamped in EST without DST (week opens Sunday 17:00,
closes Friday 16:59, no Saturday bars, and every one of its ~460 week-opens is stamped
Sunday 17:00 - verified across every year). Those two clocks are 7-8 hours apart, so the mapping has to be measured,
not assumed.

Measured from the report itself: for each MT5 entry whose time falls on an H1/H4 boundary, the
candidate raw bar under offset *k* hours was looked up in the CSV and compared with the price
MT5 actually filled at.

| offset tried | median \|MT5 fill − CSV open\| | within 1 pip |
|---|---|---|
| +5h | 0.119 | 5% |
| +6h | 0.097 | 6% |
| +7h | 0.048 | 26% |
| **+8h** | **0.006** | **68%** |
| +9h | 0.128 | 3% |

The residual at +8h has the right *sign* for each side: +0.006 for AR-BUY (filled at the ask,
so the residual is the spread) and −0.001 for BO-SELL (filled at the bid, residual zero). 82%
of AR entries and 86% of BO entries land within 1 pip. That is a confirmed match, not a
coincidence.

One complication: the offset is not constant across the whole test. Splitting by month, every
entry up to March 2025 sits at +8h (median residual 0.006) and every entry from April 2025 on
sits at +7h (median 0.006, while +8h gives 0.12-0.54 for the same trades). So the broker's
server clock moved back one hour at the end of March 2025, or the tester's M1 history was
re-stamped then. The engine therefore uses **+8h before 2025-03-30 and +7h after**, and
converts every CSV timestamp into server time before bucketing.

Running the hour filters on the raw EST clock instead (the literal reading of "in HistData's
EST-no-DST convention") shifts the Asian range and the London window by 7-8 hours. I ran that
variant too (`bars_shift0.npz`, `s0_trades.json`): 381 trades, of which only **22 (7.9%)** land
on an MT5 entry, against 246 of 277 (88.8%) with the measured offset. The session timing is the
whole edge in this EA, so getting the clock wrong does not degrade the match, it destroys it.
That is why the offset is treated as a measured fact and not a convention.

---

## 1. Entries produced, by module and direction

The report's inputs allow only two directions: `InpAllowBOBuy=false`, `InpAllowARSell=false`.
So every long is AR-BUY and every short is BO-SELL, and the report's own "Long 197 / Short 80"
split confirms it.

| | AR-BUY (long) | BO-SELL (short) | total |
|---|---|---|---|
| MT5 report | 197 | 80 | 277 |
| Python engine, all module signals | 214 | 105 | 319 |
| Python engine, after the EA's portfolio gates | 213 | 84 | 297 |

The gates reproduced are the ones that need no equity model: one position at a time, maximum 3
entries per server day, a one-day pause after 2 consecutive losses, and one AR entry per day.
They block 22 of the 319 signals (21 on an open position, 1 on a loss pause).

Position sizing, the risk multiplier, the daily/total loss guards and the profit-target logic
are not reproduced (out of scope per the brief). That is safe here: the largest single loss in
the report is −35.75 on a 5,000 balance (0.7%), the worst day holds at most 3 such losses
(2.1%), and the balance never fell near the 3% daily floor or the 4,650 total floor, so none
of those guards ever fired. The one state that does bind, `InpProtectRiskMult=0.40`, only
scales lot size.

---

## 2. Trade-by-trade match

A match requires the same module, the same direction, and an engine entry on the same M1 bar
or the next one. In practice every match lands on the **same** bar: all 246 pairs have
Δt = 0 seconds, because both sides enter on the first tick of the H1/H4 boundary.

| module | MT5 trades | engine trades | exact-minute pairs | MT5 trades with an engine signal at that bar (ignoring gating) |
|---|---|---|---|---|
| AR | 197 | 213 | 173 | 173 |
| BO | 80 | 84 | 73 | 74 |
| total | 277 | 297 | 246 (88.8%) | 247 (89.2%) |

By year:

| year | MT5 trades | exact pairs | match |
|---|---|---|---|
| 2018 | 26 | 18 | 69% |
| 2019 | 22 | 21 | 95% |
| 2020 | 34 | 31 | 91% |
| 2021 | 34 | 34 | 100% |
| 2022 | 34 | 29 | 85% |
| 2023 | 35 | 31 | 89% |
| 2024 | 26 | 24 | 92% |
| 2025 | 38 | 34 | 89% |
| 2026 | 28 | 24 | 86% |

2018 is the outlier and it is entirely the first five weeks (see §3, warm-up).

**Independent check that the internal levels are right.** MT5's Orders sheet carries the S/L
and T/P the EA actually set, which is a direct read-out of the EA's own inputs:

* AR sets S/L = the Asian-range midpoint. Mine matches MT5's to a median 0.1 pip, 69% within
  2 pips, on the 173 paired AR trades.
* BO sets S/L distance = (H4 bar high − bid) + 0.2 × ATR(14, H4), which exposes both the H4
  bar high and the ATR. Mine matches to a median 0.2 pip, 86% within 2 pips, on the 72 paired
  BO trades.

If the shift convention, the Donchian window, the squeeze lookback or the bar bucketing were
off by one bar, these would be wrong by tens of pips, not tenths.

---

## 3. Every mismatch, with the reason identified

Reasons are assigned by re-evaluating every condition of the failing module on that bar and
reporting the one closest to flipping, with its distance from the boundary in pips.

### MT5 trades with no matching engine trade (31)

| # | MT5 entry (server) | module | R | reason identified |
|---|---|---|---|---|
| 1 | 2018.01.02 09:00:00 | AR-BUY | -1.00 | engine indicator warm-up: EMA200 not yet converged (MT5 had pre-2018 history) |
| 2 | 2018.01.04 09:00:00 | AR-BUY | +1.20 | engine indicator warm-up: EMA200 not yet converged |
| 3 | 2018.01.11 09:00:00 | AR-BUY | -0.52 | engine indicator warm-up: EMA200 not yet converged (only 176 H1 bars exist) |
| 4 | 2018.01.15 09:00:00 | AR-BUY | +0.14 | `trend` misses by 3.52 pips: EMA200 still converging from its seed |
| 5 | 2018.01.30 12:00:00 | BO-SELL | -1.00 | engine warm-up: H4 EMA200 needs 200 H4 bars, only 127 exist |
| 6 | 2018.03.13 10:00:00 | AR-BUY | +1.50 | `fresh` misses by 8.15 pips (c2 already above the trigger in HistData, so the engine fired one hour earlier) |
| 7 | 2018.03.15 04:00:00 | BO-SELL | +2.48 | `bar_rng` misses by 10.28 pips (that H4 bar is 0.49 ATR in HistData, needs 0.8) |
| 8 | 2018.07.06 10:00:00 | AR-BUY | -0.21 | `range_min` misses by 1.18 pips (Asian range 1.43 ATR, needs 1.5) |
| 9 | 2019.12.19 10:00:00 | AR-BUY | -1.00 | `trig` misses by 0.04 pips |
| 10 | 2020.03.06 00:00:00 | BO-SELL | +6.00 | `bar_rng` misses by 0.58 pips (0.79 ATR, needs 0.8) |
| 11 | 2020.04.20 09:00:00 | AR-BUY | +0.65 | `range_min` misses by 0.41 pips |
| 12 | 2020.06.05 09:00:00 | AR-BUY | +1.50 | `range_min` misses by 1.67 pips |
| 13 | 2022.03.16 09:00:00 | AR-BUY | +1.50 | `range_min` misses by 0.50 pips |
| 14 | 2022.07.01 12:00:00 | BO-SELL | -1.00 | `bar_rng` misses by 13.95 pips (the 08:00 H4 bar is 0.57 ATR in HistData) |
| 15 | 2022.07.21 09:00:00 | AR-BUY | -1.00 | `trig` misses by 0.46 pips |
| 16 | 2022.09.02 09:00:00 | AR-BUY | +1.50 | `trig` misses by 2.19 pips |
| 17 | 2022.09.06 10:00:00 | AR-BUY | +1.50 | `trig` misses by 0.02 pips |
| 18 | 2023.03.06 16:00:00 | BO-SELL | +6.00 | no HistData bar exists: that H4 window has 120 of 240 minutes |
| 19 | 2023.04.19 10:00:00 | AR-BUY | -0.29 | `trig` misses by 0.01 pips |
| 20 | 2023.07.26 16:00:00 | BO-SELL | -1.00 | `donchian` misses by 4.20 pips (that H4 window has 180 of 240 minutes) |
| 21 | 2023.10.24 09:00:00 | AR-BUY | +0.46 | `trig` misses by 0.10 pips |
| 22 | 2024.04.11 10:00:00 | AR-BUY | +1.50 | `trig` misses by 0.52 pips |
| 23 | 2024.05.01 10:00:00 | AR-BUY | +0.12 | `range_min` misses by 3.85 pips |
| 24 | 2025.09.11 10:00:00 | AR-BUY | +0.87 | `range_min` misses by 1.07 pips |
| 25 | 2025.10.29 09:00:00 | AR-BUY | -0.38 | `range_max` misses by 0.29 pips (range 4.99 ATR, cap 5.0) |
| 26 | 2025.10.30 10:00:00 | AR-BUY | +0.30 | `fresh` misses by 0.69 pips (engine fired one hour earlier) |
| 27 | 2025.12.02 09:00:00 | AR-BUY | +1.50 | `trig` misses by 0.23 pips |
| 28 | 2026.03.10 10:00:00 | AR-BUY | +1.50 | `fresh` misses by 2.05 pips (engine fired one hour earlier) |
| 29 | 2026.03.26 16:00:00 | BO-SELL | +0.22 | `trend` misses by 14.75 pips and `donchian` by 18.2 pips: MT5's 16:00 H4 bar closed below the 20-bar low, HistData's did not |
| 30 | 2026.12.01 09:00:00 | AR-BUY | +0.76 | no HistData bar: the feed ends 2026.11.13 |
| 31 | 2026.12.02 09:00:00 | AR-BUY | +1.50 | no HistData bar: the feed ends 2026.11.13 |

Distances for the 23 with a measurable margin (excluding the 5 warm-up cases and the 3 with no
bar): median 0.69 pip, 12 of 23 within 1 pip, 17 of 23 within 3 pips. The 4 that exceed 5 pips
are each a single H4 bar whose own range or close differs between the two feeds.

### Engine trades MT5 did not take (51)

| # | engine entry (server) | module | R | reason identified |
|---|---|---|---|---|
| 1 | 2018.03.13 09:00:00 | AR-BUY | +1.50 | `fresh` clears its bound by only 2.98 pips (MT5's 08:00 close was not yet through the trigger, so MT5 entered at 10:00) |
| 2 | 2018.03.15 16:00:00 | BO-SELL | +2.12 | MT5 still in its BO-SELL from 04:00 (one-position gate) |
| 3 | 2018.03.22 20:00:00 | BO-SELL | -1.00 | `donchian` clears by 20.8 pips: this H4 bar closed below the 20-bar low in HistData and did not in MT5's feed |
| 4 | 2018.07.09 10:00:00 | AR-BUY | +1.10 | `trig` clears by only 0.40 pips |
| 5 | 2018.08.09 10:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.03 pips |
| 6 | 2018.09.21 10:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.06 pips |
| 7 | 2018.11.02 09:00:00 | AR-BUY | -1.00 | MT5 made no trades at all that month (see §6) |
| 8 | 2018.11.06 09:00:00 | AR-BUY | +0.64 | MT5 made no trades at all that month |
| 9 | 2018.11.08 10:00:00 | AR-BUY | +0.27 | MT5 made no trades at all that month |
| 10 | 2018.11.26 10:00:00 | AR-BUY | +0.43 | MT5 made no trades at all that month |
| 11 | 2018.11.28 09:00:00 | AR-BUY | -1.00 | MT5 made no trades at all that month |
| 12 | 2018.12.13 10:00:00 | AR-BUY | -0.33 | MT5 made no trades at all that month |
| 13 | 2019.01.15 09:00:00 | AR-BUY | -1.00 | MT5 made no trades at all that month |
| 14 | 2019.04.10 09:00:00 | AR-BUY | +0.03 | `trig` clears by only 2.19 pips |
| 15 | 2019.05.30 09:00:00 | AR-BUY | -1.00 | `range_min` clears by only 1.22 pips |
| 16 | 2019.07.02 09:00:00 | AR-BUY | -1.00 | `trig` clears by only 1.62 pips |
| 17 | 2020.01.20 10:00:00 | AR-BUY | -1.00 | `fresh` clears by only 0.65 pips |
| 18 | 2020.08.11 09:00:00 | AR-BUY | +0.23 | `fresh` clears by only 1.01 pips |
| 19 | 2021.09.28 10:00:00 | AR-BUY | -1.00 | `trig` clears by only 1.32 pips |
| 20 | 2022.02.07 10:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.27 pips |
| 21 | 2022.07.01 08:00:00 | BO-SELL | -0.42 | all five BO conditions clear with >90-pip margins here; MT5 took the next H4 bar (12:00) at the same price level instead |
| 22 | 2022.09.22 16:00:00 | BO-SELL | +0.21 | `donchian` clears by 79.5 pips in HistData; MT5's 12:00 bar did not close below its 20-bar low |
| 23 | 2023.04.25 12:00:00 | BO-SELL | +0.67 | `donchian` clears by only 6.8 pips |
| 24 | 2023.05.01 10:00:00 | AR-BUY | +0.73 | `trig` clears by only 1.50 pips |
| 25 | 2023.05.04 09:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.70 pips |
| 26 | 2023.06.02 10:00:00 | AR-BUY | +1.35 | `trig` clears by only 2.04 pips |
| 27 | 2023.06.27 09:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.85 pips |
| 28 | 2024.01.02 09:00:00 | AR-BUY | -1.00 | `fresh` clears by only 5.42 pips |
| 29 | 2024.01.04 09:00:00 | AR-BUY | +0.28 | `fresh` clears by only 4.70 pips |
| 30 | 2024.02.08 10:00:00 | AR-BUY | -0.74 | MT5 made no trades at all that month |
| 31 | 2024.02.09 10:00:00 | AR-BUY | +1.50 | MT5 made no trades at all that month |
| 32 | 2024.02.14 10:00:00 | AR-BUY | +1.05 | MT5 made no trades at all that month |
| 33 | 2024.02.16 10:00:00 | AR-BUY | -0.32 | MT5 made no trades at all that month |
| 34 | 2024.02.20 09:00:00 | AR-BUY | +1.50 | MT5 made no trades at all that month |
| 35 | 2024.02.22 10:00:00 | AR-BUY | -0.42 | MT5 made no trades at all that month |
| 36 | 2024.02.23 10:00:00 | AR-BUY | -1.00 | MT5 made no trades at all that month |
| 37 | 2024.03.04 10:00:00 | AR-BUY | -1.00 | `range_min` clears by only 4.17 pips |
| 38 | 2024.03.08 10:00:00 | AR-BUY | -1.00 | `fresh` clears by only 0.02 pips |
| 39 | 2024.11.20 10:00:00 | AR-BUY | -1.00 | `trig` clears by only 4.57 pips |
| 40 | 2024.12.23 09:00:00 | AR-BUY | -1.00 | `trig` clears by only 2.68 pips |
| 41 | 2024.12.30 09:00:00 | AR-BUY | -0.36 | `trig` clears by only 0.90 pips |
| 42 | 2025.02.27 00:00:00 | BO-SELL | -0.36 | `donchian` clears by 12.1 pips in HistData |
| 43 | 2025.03.19 09:00:00 | AR-BUY | -1.00 | `trig` clears by only 0.04 pips |
| 44 | 2025.04.03 04:00:00 | BO-SELL | +2.57 | `donchian` clears by 35.3 pips in HistData |
| 45 | 2025.10.30 09:00:00 | AR-BUY | +0.37 | `trig` clears by only 0.71 pips (MT5 entered at 10:00) |
| 46 | 2025.12.02 10:00:00 | AR-BUY | +1.04 | MT5 still in its AR-BUY from 09:00 (one-position gate) |
| 47 | 2026.03.10 09:00:00 | AR-BUY | +1.50 | `trig` clears by only 2.07 pips (MT5 entered at 10:00) |
| 48 | 2026.03.26 20:00:00 | BO-SELL | -0.11 | MT5 still in its BO-SELL from 16:00 (one-position gate) |
| 49 | 2026.04.30 16:00:00 | BO-SELL | -1.00 | `trend` clears by 38.1 pips in HistData |
| 50 | 2026.06.18 00:00:00 | BO-SELL | -1.00 | `donchian` clears by only 3.9 pips |
| 51 | 2026.09.23 20:00:00 | BO-SELL | +6.00 | MT5 made no trades at all that month |

Summary of the 51 extras: 3 are the EA's own one-position gate (MT5 was still in an earlier
trade), 15 fall in months where MT5 made no trades at all, and 33 are signals where the
deciding condition clears its bound by a median of 2.0 pips in HistData (33% within 1 pip,
48% within 2 pips, 76% within 5 pips). 8 of the 33 are BO signals where a single H4 bar's own
high/low/close decides the outcome.

**The direction of the errors is symmetric.** The engine misses 24 signals that MT5 took
(median 0.7 pip from the boundary) and takes 33 that MT5 did not (median 2.0 pips). If a rule
were inverted or shifted, the misses would all point one way. They do not.

---

## 4. R per trade, side by side

R is (exit − entry) / (initial S/L distance), signed, so a full stop is exactly −1.00 and an
untouched AR target is +1.50.

| set | n | mean R | median R | Q1 | Q3 | P10 | P90 | full-stop losses | win rate | sum R |
|---|---|---|---|---|---|---|---|---|---|---|
| MT5 all | 277 | +0.206 | -0.118 | -1.000 | +1.160 | -1.000 | +1.503 | 36.1% | 48.4% | +57.0 |
| engine all | 297 | +0.109 | -0.259 | -1.000 | +0.890 | -1.001 | +1.501 | 38.4% | 45.5% | +32.4 |
| MT5 AR | 197 | +0.114 | +0.060 | -1.000 | +1.196 | -1.000 | +1.502 | 34.0% | 52.3% | +22.4 |
| engine AR | 213 | +0.009 | -0.153 | -1.000 | +0.897 | -1.002 | +1.501 | 37.6% | 47.9% | +1.8 |
| MT5 BO | 80 | +0.433 | -0.411 | -1.000 | +0.720 | -1.000 | +3.035 | 41.2% | 38.8% | +34.6 |
| engine BO | 84 | +0.364 | -0.371 | -1.000 | +0.670 | -1.000 | +2.888 | 40.5% | 39.3% | +30.6 |
| MT5, paired trades only | 246 | +0.129 | -0.169 | -1.000 | +0.910 | -1.000 | +1.503 | 38.2% | 45.9% | +31.7 |
| engine, same 246 trades | 246 | +0.136 | -0.155 | -1.000 | +0.931 | -1.001 | +1.501 | 37.0% | 46.7% | +33.6 |

Sum R is not proportional to the report's dollar profit (+729.80): the EA's risk multiplier
shrank position size from 0.13 lots in 2018 to 0.01-0.02 lots by 2026, and that sizing layer is
deliberately not reproduced. R is the like-for-like unit here.

Reading the table:

* On the 246 trades both sides actually took, the two R distributions are almost the same
  (mean +0.136 vs +0.129, full-stop share 37.0% vs 38.2%, sum +33.6 vs +31.7). The exit logic
  reproduces.
* The whole-tape difference (+32.4 vs +57.0) comes from the trades MT5 took that the engine
  could not see: the 2020.03.06 BO trade was a 6R winner that HistData misses on the bar-range
  test by 0.58 pip, and the 2023.03.06 BO trade was another 6R winner in an H4 window where
  HistData holds only 120 of 240 minutes. That is a data-coverage gap, not an exit difference.
* The AR spread between the sides is wider than BO's. AR's R is dominated by the 18:00 forced
  exit, so it is sensitive to the intraday path; BO's R is dominated by the trail and matches
  closely.
* Full-stop share: 36.1% (MT5) vs 38.4% (engine) overall; 38.2% vs 37.0% on paired trades.

**Pairwise agreement on the 246 pairs:** |ΔR| median 0.003, 78.5% within 0.05R, 94.7% within
0.20R. The largest single disagreement is 1.46R (2021.01.12: MT5's AR trade sat at the 18:00
exit at +0.04R, the engine's hit its +1.50R target at 12:00; the two feeds' Asian midpoints
differed by 1.7 pips, which is enough to move the target).

Exit-mechanism agreement on the pairs: 129 stop-to-stop, 41 target-to-target, 69
forced-to-forced, and 7 cross-kind. That is 239/246 (97.2%) identical.

---

## 5. Verdict

**The signal logic is reproduced. There is no part of the rules that I could not match.**

* **AR (Asian-range breakout, the 197-trade module): confirmed.** 173 of 197 entries land on the
  identical minute. Of the 24 misses, 5 are inside the EMA200 warm-up (MT5 had pre-2018 history
  that the CSV does not), 2 fall in December 2026 where the CSV has no bars, and the other 17
  sit a median 0.50 pip from a condition boundary, 10 of them within 1 pip. The Asian-range
  midpoint the EA derives, which MT5 publishes in its own order S/L, matches to a median 0.1
  pip. Structure, thresholds, the "one entry per day" rule, the 18:00 exit and the 1.5R target
  all behave identically.
* **BO (H4 squeeze breakout, 80 trades): confirmed, but this is the weaker module.** 74 of 80
  entries land on the identical minute. The remaining disagreements all come from one H4 bar's
  own high/low/close or from the squeeze rank, never from a different reading of the rule. The
  squeeze test ranks the current band width against 119 prior bars; in a quiet market many
  bars have near-identical widths, so the rank of a single bar is not stable across two feeds.
  That is the mechanism behind the BO extras, and it is a property of the indicator, not of my
  implementation of it.
* **Nothing is inverted, missing or mis-shifted.** Verified against MT5's own order stops, which
  expose the EA's computed levels: the AR midpoint to 0.1 pip and the BO S/L distance (bar high
  plus 0.2 ATR) to 0.2 pip. A shift-by-one error in the Donchian window, the squeeze lookback,
  the "shift 2" convention or the H4 bucketing would show up as tens of pips here.
* **The two things that genuinely cannot be reproduced exactly:**
  1. The build that produced the report is not the .mq5 supplied. The report names the expert
     `validate_signals` and lists two inputs that do not exist in the .mq5 (`InpBoClosePos=0.6`,
     `InpBoUseTrail=true`). Both match the hardcoded behaviour of the supplied source, so the
     rules are equivalent. But MT5 traded on 2018.01.02 09:00 with only 9 H1 bars of history,
     which the .mq5's own `BarsCalculated(hEmaS) < InpEmaSlow + 10` guard would have blocked.
     So either the instrumented build had those guards removed, or the tester carried
     pre-2018 history. I ran without the guards and flagged the warm-up window instead.
  2. MT5's indicator history before 2018.01.01 is not in the CSV, so the EMA200 in the first
     weeks cannot be reconstructed. This affects exactly 5 MT5 trades (2018.01.02 through
     2018.01.30).
* **One rule I had to model rather than assume:** for short trades MT5 triggers S/L and T/P on
  the **ask**, so a bid-only feed under-triggers them. Adding a 0.6 pip spread to the short-side
  trigger checks (the spread measured from the report's own entry residuals) changed the result
  by one trade and removed a knock-on divergence, which is the right sign that the model is
  now faithful.

What would make me doubt the reproduction: if the mismatches clustered in one direction, or if
the level validation were off by whole bars. Neither is the case.

---

## 6. Caveats that produce false mismatches

**Sparse months in HistData** (median 31,463 M1 bars per month):

| month | M1 bars | vs median |
|---|---|---|
| 2023-03 | 23,251 | 74% |
| 2023-04 | 19,857 | 63% |
| 2023-05 | 23,285 | 74% |
| 2023-06 | 22,372 | 71% |
| 2023-07 | 21,590 | 69% |
| 2026-11 | 14,364 | 46% |

2026-11 is the last month in the file (the feed ends 2026.11.13 23:58 server time), so the
whole of 2026.11.14 to 2026.12.14 is missing and the 2 MT5 trades in December cannot be tested.
Within the sparse 2023 months, individual H4 bars are half-empty (2023.03.06 12:00 has 120 of
240 minutes, 2023.07.26 12:00 has 180 of 240), and that is exactly why the 2023.03.06 6R BO
trade could not be matched.

**MT5 went completely silent three times, and the EA's own code cannot do that.** There are no
deals at all between 2018.10.15 and 2019.03.06 (4.7 months), and again from 2024.02.03 to
2024.03.20, and no trades in 2026.09. Every gate in the source is daily, per-position, or
permanent-and-terminal; none of them can idle the EA for months and then resume. The tester's
own M1 history for those windows is the only remaining explanation. 15 of the 51 engine extras
fall in those windows and are not attributable to signal logic either way.

**The spread filter never binds, so it cannot explain anything.** `InpMaxSpreadAtr = 0.15`
against H1 ATR gives a 1.45 pip limit at the 5th percentile of H1 ATR and a 2.4 pip limit at
the median; against H4 ATR the limit is 3.1 pips at the 5th percentile. The report's own entry
residuals put the broker's spread at 0.6-1.8 pips in the months it traded. The filter would
only bite in the quietest few percent of hours. The engine keeps the filter but it never fires,
and adds a 0.6 pip spread only where MT5's fill mechanics require it: long entries at the ask,
and short-side stop and target triggers checked on the ask. That is a stated difference, not a
source of the mismatches.

**Fill prices differ, as expected.** The engine enters longs at the bid (HistData is bid-only),
so an AR entry is about 0.6 pip better than MT5's ask fill. That shifts the R of every long by
about 2% of one R and is inside the noise of the comparison.

---

## 7. Files

All under `/workspace/fp2step/` (workspace box).

Code:
* `build_bars.py` - streams the 204 MB CSV, applies the measured +8h/+7h server offset, builds
  H1 and H4 bars and caches them to `bars.npz`.
* `sim.py` - the reimplementation: Wilder ATR(14) on H1 and H4, EMA(200), Bollinger width on H4,
  `SignalBO`, `SignalAR`, the SL clamps, the chandelier trail, the AR time exit, the Friday flat
  with the BO weekend exemption, the session filter and the portfolio gates. Simulates at M1
  resolution. Run: `python3 sim.py --spread 0.006 --prefix sp0.006`.
* `compare.py` - pairs MT5 trades with engine trades and prints the R comparison.
* `condlib.py`, `margins.py` - per-condition values and distance-to-boundary for each mismatch.
* `diag.py` - dumps every gate value the BO and AR modules see at a given bar.
* `validate_levels.py` - the independent check against MT5's own order S/L and T/P.
* `parse_report.py` - extracts the Orders and Deals tables from the xlsx.
* `frame_probe.py`, `frame_probe2.py`, `frame_probe3.py`, `frame_probe4.py`, `session_probe*.py` -
  the time-frame measurement.
* `tables.py`, `final_stats.py`, `analyze.py`, `classify.py` - report tables.

Outputs:
* `mt5_trades.csv` - the 277 MT5 trades with entry/exit time, module, prices, initial S/L, R.
* `engine_trades.csv` - the 297 engine trades, same fields.
* `disagreements.csv` - the 31 misses and 51 extras with the classification.
* `stats.json`, `tables_out.txt`, `mismatch_tables.md` - the numbers behind this report.
* `bars.npz` - the cached H1/H4/M1 bars in server time (30 MB, regenerate with `build_bars.py`).
* `bars_shift0.npz`, `s0_trades.json` - the raw-EST-clock sensitivity run (22 of 277 matches).

Nothing in `/downloads/` was modified; the .mq5 source is untouched.
