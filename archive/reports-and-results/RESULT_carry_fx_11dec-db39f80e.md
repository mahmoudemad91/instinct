# Wave five: carry-aware FX — result

Run 2026-12-11. Register REGISTER_wave5_carryfx.md SHA-256 3e56a94648baca6fe0e70ae2452ab7ae6f230702c3aef8b98fd6615f3f77970f
The register was written after the run (defect six, recorded in it): the design was frozen in the
parent's approval message of 07:31:14, not in a hashed file.
Tables: fx5/A_carry_insample.csv, fx5/A_nocarry_insample.csv, fx5/A_carry_holdout.csv,
fx5/B_carry_search.csv, fx5/B_carry_holdout.csv, fx5/O_B_carry_search.csv, fx5/O_B_carry_holdout.csv,
fx5/walls_carry.csv, fx5/walls_carry_O.csv. Code wave5.py; wall.py extended with --carry-tape.

## Verdict

Zero qualifiers in both panels, on every statistic, in sample and on the holdout. Modern panel, carry
block: best excess t 1.19. Modern panel, restated price block with carry: best 2.90. Old panel carry
block: best 3.77. Holdout bests 1.27 and 1.34. Bar 4.52. Nothing came within a full point of it.

## Correction to the reasoning that framed Block A

I told the parent that carry cancels exactly in the excess for one-sided cells, because the control
pays the same carry on the same side for the same hold. That is wrong, and the tables show it: 28 of
307 cells change the sign of their excess when carry is added, and the excess moves by up to 113bp.

Why it is wrong: carry cancels only if the cell's entry dates carry the same average differential as
the unconditional control. They do not, because trend and breakout entries cluster in periods when the
differential is at one extreme. A long-USD/JPY trend cell enters when the dollar is strong, which is
when the carry is richest. So carry does not cancel; it is correlated with the signal, and the excess
moves with it.

Consequence for accounting: Block A is a genuine second evaluation with genuinely different numbers,
not a neutral re-expression. The parent's two conditions already cover that (second look recorded in
the holdout-read count, nothing may qualify out of Block A alone), and no cell qualifies out of Block A
in any case, so no verdict depends on the error. It is recorded here because the reasoning was quoted
and would otherwise stand.

## Walls with carry (middle spread, 1 pip), and what changed

Long side, shortest holding period with positive expected net after spread and carry:

| pair | panel | long wall | long net h1 / h5 / h21 | short wall | short net h1 / h5 / h21 |
|---|---|---|---|---|---|
| EURUSD | M | 21s (316) | -1.57 / -0.91 / +1.69 | none | -1.87 / -2.52 / -5.12 |
| USDJPY | M | 5s (1328) | -0.39 / +5.26 / +27.90 | none | -3.27 / -8.92 / -31.56 |
| GBPUSD | M | 21s (316) | -1.21 / -0.63 / +1.11 | none | -1.47 / -2.05 / -3.79 |
| USDCAD | M | 63s (105) | -1.55 / -1.32 / -0.31 | none | -1.69 / -1.92 / -2.93 |
| USDCHF | M | none | -2.02 / -2.58 / -4.71 | 21s (316) | -1.77 / -1.20 / +0.93 |
| USDJPY | O | 63s (113) | -1.21 / -1.21 / -1.04 | 252s (28) | -1.15 / -1.15 / -1.32 |
| GBPUSD | O | 5s (1429) | -0.60 / +1.67 / +10.36 | none | -1.68 / -3.94 / -12.67 |
| USDCAD | O | 63s (113) | -1.64 / -1.52 / -1.42 | none | -1.71 / -1.84 / -1.94 |

The parent's point is confirmed on the modern panel: long USD/JPY had no positive expected net at any
horizon with zero carry, and with carry it clears at 5 sessions at the middle spread and at 1 session
at the half-pip spread (+0.53bp). The fifty-year slide was paying the long side all along. USDCHF is
the opposite case and shows why carry is not a free lunch: its carry is positive on average (+1.75%/yr)
and its long side still has no wall at any horizon, because the price fell faster than the carry paid.

Correction, 2026-12-11 07:45. Every short number in the table above was wrong in the delivered file and is
corrected here rather than annotated. wall.py computed a short row as minus the whole net-of-carry-and-cost
long expression, so the short side was credited the carry and credited the cost instead of charged both.
The error is 2 x (carry + cost) per trade. Four short walls move: EURUSD M 5s becomes none, USDCAD O 5s
becomes none, USDCHF M none becomes 21s, USDJPY O none becomes 252s. The other four short rows keep their
wall and change their numbers. Every long number in the table is unchanged and reproduces exactly from the
raw tapes. The
file in force is fx5/walls_carry_v3_restated.csv; the two delivered wall files are superseded.

Window counts are printed beside every wall. The USDCHF long side, and the 63-session walls on USDCAD and
USDJPY, rest on 105 to 113 windows and are weak claims under the rule adopted this morning; the 252-session
USDJPY short wall rests on 28 and is weaker still. Everything at 21 sessions and below rests on 316 windows
or more.

## Modern panel, carry block (90 cells)

Top cells by excess t, with the share of gross return that is carry rather than price:

| pair | cell | n | gross | carry | cost | net | t_net | excess | t_excess | carry share |
|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | C1_level long h5 | 335 | 11.80 | 0.70 | 1.71 | 10.79 | 1.37 | 10.97 | 1.19 | 0.06 |
| GBPUSD | C1_level both h21 | 173 | 21.73 | 4.19 | 1.23 | 24.69 | 1.27 | 25.92 | 1.10 | 0.16 |
| GBPUSD | C1_level both h5 | 731 | 5.29 | 1.01 | 1.24 | 5.06 | 1.04 | 6.30 | 1.08 | 0.16 |
| GBPUSD | C1_level both h63 | 59 | 56.19 | 14.25 | 1.24 | 69.21 | 1.26 | 70.44 | 1.05 | 0.20 |
| GBPUSD | C1_level long h5 | 395 | 4.87 | 2.78 | 1.21 | 6.45 | 1.20 | 7.40 | 1.05 | 0.36 |

Carry share across the whole block is 6% to 36% on the cells that matter: these are mostly price bets
with a carry tailwind, not carry trades. That is the decomposition the parent asked for, and it points
the right way even though nothing qualified.

## Old panel, carry block (54 cells, 1971-1999, its own split and holdout)

| pair | cell | n | gross | carry | net | t_net | excess | t_excess | carry share |
|---|---|---|---|---|---|---|---|---|---|
| USDCAD | C1_level both h5 | 692 | 6.74 | 2.37 | 7.36 | 3.55 | 9.11 | 3.77 | 0.26 |
| USDCAD | C2_mom both h5 | 940 | 5.51 | 1.38 | 5.14 | 2.91 | 6.90 | 3.19 | 0.20 |
| GBPUSD | C1_level both h5 | 685 | 15.47 | 4.52 | 18.87 | 3.45 | 19.97 | 3.15 | 0.23 |
| USDCAD | C1_level both h63 | 54 | 64.70 | 36.39 | 99.33 | 3.53 | 101.09 | 3.02 | 0.36 |

The old era is the best-signed block in the whole programme: carry-level cells on USDCAD and GBPUSD
give t_excess 2.3 to 3.8 on 700 to 940 trades, with carry share of 20-36%, i.e. mostly price. It is
still short of 4.52, and it dies on its own holdout: the best old-panel holdout cell is USDCAD
C1_level both h63 at 1.34 on 31 rebalances.

## Replication across the two eras

For C1_level both h21, the one cell with the same construction on both panels: GBPUSD 2.46 old against
1.10 modern, USDCAD 2.29 old against 0.83 modern, USDJPY 0.06 old against -0.25 modern. Signs agree on
all three pairs, magnitudes fall by half or more in the modern era, and no cell is anywhere near the
bar in either era. Sign agreement without significance is not replication.

## What the sample cannot support

- Carry here is a 3-month interbank differential applied with a one-month publication lag. It is not
  the actual financing cost of a leveraged retail position, which is the broker's swap, and his swap
  is what would be charged in practice.
- Old panel: USD uses DFF, JPY and GBP use discount rates, CAD uses interbank, because those are the
  longest series FRED carries. The construction differs by leg, which is a weakness of that panel and
  the reason its results are treated as a second world rather than as a cleaner measurement.
- Switzerland has no FRED short rate before 1999-07, so the old panel is three pairs, not four.
- Both panels' holdouts are now read. The modern one was read today for the first time on EURUSD, but
  the four majors were read in wave three.
- Nothing here is intraday, and nothing uses his broker's swap.

## Trial accounting

90 new cells (carry block, modern) plus 54 replication cells (carry block, old panel): 7,950 + 144 =
8,094. Bar at 5% family-wise two-sided: 4.52. Block A's 315 cells are the
restatement of wave-three cells and are not counted as new.
