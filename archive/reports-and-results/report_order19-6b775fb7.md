# Order 19: the 364-day accrual and the real commission

8 Dec 2026. Two facts from the platform, incorporated.

**Swap.** FX accrues 1 day a day except Wednesday, which accrues 3, so holding
accrues 52 x 7 = 364 day-units a year over 252 business-day marks. Every round
since 07 charged `markup/252` per business day, which is exactly `markup` a year.
The true annual charge is `markup x 364/252 = markup x 1.4444`.

| nominal markup | effective annual charge |
|---|---|
| 0.85% | 1.228% |
| 1.30% | 1.878% |
| 1.50% | 2.167% |

Everything below is per unit of notional. Carry's P&L file is quoted per unit of
the 0.96 position the book holds, so it is divided by 0.96 before financing is
charged on one unit.

## 1. Carry, restated on the 364-day basis, with the Swing commission inside

| book | nominal | effective | net %/yr | vol | Sharpe | max DD (compounded) | k floor | k daily | k | net at k |
|---|---|---|---|---|---|---|---|---|---|---|
| carry full | 0.00 | 0.000 | 1.857 | 5.472 | 0.339 | −21.28 | 0.470 | 0.796 | 0.470 | 0.872 |
| carry full | 0.85 | 1.228 | 0.629 | 5.472 | 0.115 | −27.92 | 0.358 | 0.795 | 0.358 | 0.225 |
| carry full | 1.30 | 1.878 | −0.021 | 5.472 | −0.004 | −33.59 | 0.298 | 0.795 | 0.298 | −0.006 |
| carry full | 1.50 | 2.167 | −0.310 | 5.472 | −0.057 | −35.96 | 0.278 | 0.794 | 0.278 | −0.086 |
| carry 2018+ | 0.00 | 0.000 | 3.152 | 4.479 | 0.704 | −9.59 | 1.043 | 1.690 | 1.043 | 3.286 |
| carry 2018+ | 0.85 | 1.228 | 1.924 | 4.479 | 0.430 | −9.70 | 1.031 | 1.686 | 1.031 | 1.984 |
| carry 2018+ | 1.30 | 1.878 | 1.274 | 4.479 | 0.285 | −9.75 | 1.025 | 1.683 | 1.025 | 1.306 |
| carry 2018+ | 1.50 | 2.167 | 0.985 | 4.479 | 0.220 | −9.78 | 1.023 | 1.682 | 1.023 | 1.008 |

Against the old 252-day numbers at the same nominal 1.50%, on the same per-unit
basis: carry full goes from +0.38%/yr to −0.31%/yr and carry 2018+ from +1.68%/yr
to +0.99%/yr. At the central case of 0.85% nominal, carry full goes from +1.03%/yr
to +0.63%/yr and carry 2018+ from +2.33%/yr to +1.92%/yr.

**Break-even, restated.** Two different break-evens were in circulation and both
move by 1.4444.

| break-even | old basis | nominal now | effective now |
|---|---|---|---|
| carry dies on the challenge measure (joint pass falls to the 37.0% zero-edge baseline, 6% vol target) | 1.30% | **0.90%** | 1.30% |
| carry full earns nothing | 1.80% | **1.29%** | 1.86% |
| carry 2018+ earns nothing | 3.05% | **2.18%** | 3.15% |

The central case of 0.85% nominal is an effective 1.228%, which clears the
challenge-neutral break-even of 1.30% by 0.072 percentage points a year. That is
the whole headroom: seven basis points, not the 45 bp the 252-day basis implied.

## 2. Commission

$5 per lot standard, $10 per lot on Swing (mandatory on Master). One lot is
100,000 units, so $10 is about 1.0 bp of notional per round turn and $5 about
0.5 bp. Charged on traded notional, which is turnover.

| book | round turns a year | notional turned a year | drag at $5/lot | drag at $10/lot (Swing) |
|---|---|---|---|---|
| carry | 2.06 (0.172 a month) | 2.06 units | 0.010%/yr | 0.021%/yr |
| IBS | 150.8 trades, 0.698 each | 81.0 units | 0.405%/yr | 0.810%/yr |
| pair inverse-vol (0.722 / 0.278) | | | 0.122%/yr | 0.240%/yr |
| S3 ma5 | 42.3 trades | 42.3 units | 0.211%/yr | 0.423%/yr |

The 0.285%/yr figure was close for the pair (0.240%) and wrong in both directions
elsewhere: 12 times too high for carry alone, and less than half of what IBS alone
pays. Carry turns over almost nothing because it rebalances monthly and the
rankings persist. IBS is the expensive book, at 81 units of notional a year.

## 3. Order 17's edge-on-top, redone at 25% challenge / 25% funded

Zero edge, all rules, 25% vol in both phases, block bootstrap of the book's own
daily series, corrected charge and Swing commission inside the series.

| book | net %/yr at 1x | Sharpe | drift at 25% vol | P(joint) | Master value | per attempt | per $1 of fee | 24m loop |
|---|---|---|---|---|---|---|---|---|
| zero edge baseline | 0 | 0 | 0 | 0.346 | 805 | +178 | 1.78x | n/a |
| carry 2018+, old basis (252d, no commission) | 1.673 | 0.373 | 9.34% | 0.431 | 1,082 | +366 | 3.66x | +1,619 |
| carry 2018+, corrected | 0.985 | 0.220 | 5.50% | 0.396 | 957 | +279 | 2.79x | +1,234 |
| carry 2018+ at nominal 0.85% | 1.924 | 0.430 | 10.74% | 0.448 | 1,129 | +406 | 4.06x | +1,748 |
| carry full, corrected | −0.310 | −0.057 | −1.42% | 0.308 | 718 | +121 | 1.21x | +704 |
| pair inverse-vol, old basis | 3.205 | 0.615 | 15.38% | 0.469 | 1,209 | +467 | 4.67x | +2,284 |
| pair inverse-vol, corrected | 2.298 | 0.441 | 11.03% | 0.436 | 1,072 | +367 | 3.67x | +1,855 |

The correction costs carry 2018+ $87 per attempt (24% of it) and the pair $100
(21%). The old-basis rows reproduce the earlier work exactly (pair Sharpe 0.615 is
Order 13's number, carry 1.673 is Order 17's), so the difference is the charge and
not a changed series.

**The zero-edge row does not move.** The order-17 figure at 25% challenge / 16%
funded reproduces to the digit on a re-run: P(joint) 0.3455, Master value $820.60,
$183.49 per attempt, 1.835x. The 25/25 row above reads $178.29 and 1.783x because
it is a different point on the surface (25% funded, not 16%), not because anything
was corrected. A zero-edge path has no drift term, so there is no charge to correct.

## 4. Where the charge actually lands: Wednesday rolls

The Wednesday triple only accrues on a position held over the roll. A book that is
flat at the Wednesday close pays nothing for that week. Share of position-days that
cross a Wednesday-to-Thursday roll:

| book | share of position-days that are Wednesday rolls | in market | accrual multiplier |
|---|---|---|---|
| carry | 20.5% | 100% of days | 1.411 |
| IBS | 19.8% | 74.6% of days | 1.396 |
| S3 ma5 | 21.6% | 17.8% of days | 1.432 |

Every book in the ledger holds overnight, so all three pay, and all three land
within 3% of the 364/252 = 1.4444 used above. The 1.4444 is an upper bound: a
252-row year with 52 Wednesdays accrues 252 + 2 x 52 = 356 day-units, a multiplier
of 1.4127, and the per-book figures above are the exact version of that.

## 5. Deviations

- Drawdowns here are measured on compounded equity, which is what an account floor
  sees. Order 14 measured them on the additive cumulative, which gives a deeper
  figure for carry full (−42.05% additive against −35.96% compounded at nominal
  1.50%). The floor-intact k therefore reads 0.278x here against Order 14's 0.30x,
  and both are computed at the corrected charge.
- $10 per lot is taken as a round turn. If the firm charges per side the drags
  double, and IBS alone would cost 1.62%/yr.
- The commission on metals is negligible at $5 per 100 oz lot (about 0.01 bp of
  gold notional), so the books' gold legs are not separately charged.

## 6. Files

`order19.py` (turnover, Wednesday shares, financing, commission),
`order19b.py` (order-17 redo), `order19_financing.csv`, `order19_commission.csv`,
`order19_books.csv`.
