# REGISTER — wave five: carry-aware FX

Written 2026-12-11 07:33, AFTER the run, and that is a defect, recorded in section 10. The design was
frozen in the parent's approval message of 07:31:14, which answers the two open questions and adds the
old-panel requirement; no register file existed before the run. What follows is the design as approved,
written up unchanged, not a pre-freeze artefact.

## 1. Universe

FX only. Of the four instruments the owner named, FX is the only one with a fresh mechanism (carry) and
a tape this programme has not exhausted. NAS100 on FRED is the tape whose holdout has been read 43
times; SP500 daily and gold daily are not in FRED at usable length. Those wait on his MT5 pull.

## 2. Two independent panels

Panel M, modern: 1999-07-01 to 2025-12-31, 6,645 sessions per pair, identical for all five. Pairs
EURUSD, USDJPY, GBPUSD, USDCAD, USDCHF. Split: search 1999-07-01 to 2017-02-16 (4,430 sessions),
holdout 2017-02-17 to 2025-12-31 (2,215).
Panel O, old: 1971-01-04 to 1999-06-30. Pairs USDJPY (7,140 sessions), GBPUSD (7,146), USDCAD (7,152);
Switzerland has no FRED short rate before 1999-07, so CHF is absent from this panel. Split per pair:
USDJPY search to 1990-01-12 (4,760) holdout from 1990-01-16 (2,380); GBPUSD search to 1990-01-10 (4,764)
holdout from 1990-01-11 (2,382); USDCAD search to 1990-01-08 (4,768) holdout from 1990-01-09 (2,384).
Each panel has its own wall, its own split and its own holdout. Never pooled.

## 3. Carry construction

Panel M: three-month interbank rates, monthly. US IR3TIB01USM156N, GB IR3TIB01GBM156N, CA
IR3TIB01CAM156N, CH IR3TIB01CHM156N, EZ IR3TIB01EZM156N, JP IRSTCI01JPM156N (immediate rates; the
Japanese interbank series starts 2002, so the immediate rate is substituted and that is a stated
difference in kind).
Panel O: US DFF (daily), JP INTDSRJPM193N, GB INTDSRGBM193N, CA IR3TIB01CAM156N (its discount rate
starts 1992, so interbank is used for that leg). Different rates, different vintage, different era: that
is the point of the second panel, not a defect.
Monthly rates are applied with a one-month publication lag: the month-M value is used from the first
session of M+1. Nothing is used before it exists.

Sign convention, long the pair as quoted:
  EURUSD long EUR, carry = r_EZ - r_US
  USDJPY long USD, carry = r_US - r_JP
  GBPUSD long GBP, carry = r_GB - r_US
  USDCAD long USD, carry = r_US - r_CA
  USDCHF long USD, carry = r_US - r_CH
Carry per trade = side x differential/100/365 x calendar nights held, added to the price return.

## 4. Blocks

Block A, restatement not new trials: the 63 wave-three cells per pair, five pairs, run with carry and
printed side by side with the zero-carry numbers. No cell may qualify out of Block A alone: anything that
becomes qualifying only once carry is in the model is a new hypothesis needing its own confirmation.
Block B, new, 90 cells: two carry definitions, C1_level (long when the pair's differential is above its
own trailing 252-session two-thirds quantile, short when below the one-third) and C2_mom (long when the
differential has risen over 63 sessions, short when it has fallen), x holds 5/21/63 x sides
long/short/both = 18 per pair, five pairs.
Panel O runs Block B's cells on its three pairs: 54 cells, treated as replication.

## 5. Cost

Three spreads per pair at 0.5, 1 and 2 pips, the middle used for the grid, charged on the price of the
day on both fills, plus carry per night as above. No commission.

## 6. Bar

7,950 trials before this wave, 144 added (90 new plus 54 replication), 8,094 total. z at 5% family-wise
two-sided = 4.52. That is the bar.

## 7. Qualification

Net excess Welch t >= 4.52 in sample; own holdout same sign, >= 4.52, at least half the excess carried;
and replication: same sign with positive excess on at least 2 of the other 4 pairs in the modern panel,
and on the old panel where the pair exists. For every cell that clears the in-sample bar, the full
five-pair table and the share of its return that is carry rather than price.

## 8. Walls

wall.py extended with --carry-tape and --carry-side, per pair per side at all three spreads, printed
with window counts and the weak-claim flag for any wall resting on fewer than 200 windows.

Amendment, 2026-12-11 07:45, after an independent re-derivation. The short side was computed as minus the
whole net-of-carry-and-cost long expression, so a short row was credited its carry and its cost instead of
charged both. All long rows reproduce exactly; the short rows did not. The file in force is
fx5/walls_carry_v3_restated.csv, sha256 97397eaffe73fbb3a424464224221add657fda56a6ddb2e73a1d26a1f137aba0,
48 rows, one per panel, pair, side and level, each row naming its tape and its arithmetic. Superseded and
not to be used: fx5/walls_carry.csv sha256 73364a26683d3cff16e4bb0796126312bdcea89556d5963073139a153cc4e588
and fx5/walls_carry_O.csv sha256 3475f9c35e55c74bd86a801988f0c5c8030a5cfe61f5ac7979c01e454a330aa0.
The modern file also carried 18 rows labelled panel M for USDJPY, GBPUSD and USDCAD whose values reproduce
the old panel and whose session count matches no tape on disk; they are deleted in the restated file rather
than relabelled. No verdict in this wave depended on a short wall, and no long wall moved.

## 9. Statistics

net = price return + carry - cost, in bp per trade. Trades are non-overlapping windows of h sessions.
Control: unconditional same-hold, same-side, every window in the same segment, paying the same carry and
the same cost. excess = cell net - control net. Welch t. Plain net t printed beside it and never decides.

## 10. Defects

Seven. The seventh, found after the wave closed: the short side of the walls was computed with the carry
and the cost credited instead of charged, and 18 rows of the modern wall file came from a tape that is not
the modern panel. See section 8. No verdict moves, because nothing here qualified and no long wall changed.

Six, this wave: no register file was frozen before the run; the design was frozen only in the approval
message. The tables are deterministic and the code is unchanged from the approved design, but the
artefact that should have come first does not exist and this file does not pretend to be it.
Also recorded: the split dates in the first draft of this file were written from expectation
(2016-08-02 and 1989-12-19) and were wrong; they are corrected above from the tapes. Second occurrence
of the same error tonight. Also recorded: the claim that carry cancels in the excess for one-sided cells is false (28 of 307 cells
change the sign of their excess; entries cluster when the differential is at an extreme). The trial
accounting was approved on that reasoning; it stands because no cell qualifies from Block A either way.

## 11. Forbidden

No re-fitting, no window choice, no cell selection after the fact, no second look at any holdout,
nothing deployed, no orders, no money.
