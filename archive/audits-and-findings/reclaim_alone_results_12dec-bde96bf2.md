# The reclaim leg alone, as a single-position strategy

Run 12 December 2026 under `prereg_reclaim_alone_12dec.md` (sha256 b1e1cb3d1a55549e0cb5f0d47f6eae760e3e19b73ed14046b3e4d6f0dce9994d),
which was written and hashed before any figure was computed. Ledger T1007 and T1008.

**The object**: Leg B `reclaimK10` of the EURUSD arm, taken from `SPEC_eurusd_arm.md` section 3, short only,
08:00-15:59 Europe/London, prior-session sweep and reclaim, entry at the reclaim close, stop at the sweep
extreme, target 1R, exit at the session close, depth filter above 10bp. Not the closed book, not the two-leg
pool.

## 1. Reproduction, before any figure

Two implementations written independently from the pre-registration, neither reusing the other's code and
neither copying `build_intraday_trades.py`: `reclaim_A.py` (single pass over the session array, explicit
indices, the measured hourly spread table plus 0.6 pip commission) and `reclaim_B.py` (per-day frames by
groupby, positions by boolean scan, the settled flat 1.358-pip round turn instead of the hourly table).

- A produces 678 legs, 2005-01-11 to 2025-12-23, and matches the existing 678-row list **exactly** on entry
  timestamp, direction, entry price, risk, gross R, exit timestamp and net R: maximum absolute difference
  0.000e+00 on every field.
- B produces the same 678 legs. Against A the fields agree to 2.2e-16 or better and the exits are identical;
  the net means differ by +0.000318R per trade, which is the cost construction and nothing else.

Negative controls, both of which break the result as they must: inverting the reclaim condition gives 712
legs at **-1.470R** mean net, and shifting the session one hour earlier gives 643 legs at **+0.011R**. The
edge is in the rule and in the session, not in the machinery.

## 2. A defect in my own implementation B, found by the reconciliation

B's first version used `searchsorted` to find the sweep bar on a high series that is not sorted, which is
undefined for that function. It returned 549 legs instead of 678 and a mean of -0.199R. The trade-by-trade
reconciliation caught it; the corrected version uses an explicit boolean scan. The wrong figure was never
reported.

## 3. The four numbers

On the programme's corrected basis, which is the recorded spread plus **0.3 pips of slippage on stop exits
only** (frozen specification section 7), applied to this leg for the first time here:

| number | value |
|---|---|
| **1. trade count** | **5.3 per 60 days** full span; 4.7 in 2016-2025; 5.9 in 2005-2015 |
| **2. net R per trade** | **+0.0863R, t 2.73**, n 678, 2005-2025 |
| **3. worst drawdown** | **-13.2R** peak to trough; worst rolling 12 months -11.3R; worst trade -1.14R |
| **4. size and months** | **0.608% per R** -> **56.6 months to +8%**, 91.9 to both phases |

Basis trail, because the number moves with it: +0.0896R on the list's own hourly-spread basis, +0.0893R at a
flat settled 1.358-pip round turn, +0.0863R once the 0.3-pip stop slippage the programme charges everywhere
else is charged here. Slippage costs 0.0033R per trade, and 25% of legs exit on the stop.

Total +58.5R over 20.9 years, +2.79R a year, total per unit of worst drawdown 4.44, which is the same shape
as the cell's 4.60. The daily rule binds at 2.63% per R, 4.3 times the drawdown-bound size, so it has the
same headroom the cell has and concurrency is zero: no leg enters before the previous one exits.

## 4. The pre-registered failure conditions, answered

- **F1, the parent's condition.** Own t below 1.96 once the fade leg is removed: **not met, t 2.73.** The
  fade leg's trades are a disjoint list, so removing them does not touch this t; it is the leg's own.
- **F2, multiplicity.** One of four legs of a searched book, so 1.96 is a floor and the four-leg bar is 2.50.
  **t 2.73 clears both, the second marginally.**
- **F3, the portfolio test.** Months to +8% above the cell's 26.1 means the leg alone does not shorten the
  route: **met, 56.6 against 26.1.** Alone, this leg is slower than the cell and adds no route value.
- **F4, the split-half test.** 2016-2025 alone: n 287, **+0.0741R, t 1.59, below 1.96. Fired.** 2005-2015:
  n 391, +0.0953R, t 2.22. The two halves agree in magnitude (0.074 against 0.095) and disagree in
  significance, so this is a power statement rather than a decay finding, but the pre-registration said the
  forward-relevant claim fails its bar if the recent half does not clear it, and it does not.
- **F5, the daily rule.** Worst single trade -1.14R, not materially worse than 1R. **Not fired.**

## 5. The two families together, 2016-2025, both on the corrected basis

| | cell alone | cell + reclaim |
|---|---|---|
| total | +194.4R | +215.6R |
| R per month | +1.6215 | +1.7988 |
| worst drawdown | -39.4R | **-34.5R** |
| drawdown-bound size | 0.203% per R | **0.232% per R** |
| months to +8% | 26.1 | **19.2** |
| months to +13% | 42.4 | **31.2** |
| worst single day | -1.98R | -2.31R, 18% of the 3% allowance |

Correlation between the two on the 265 days they both hold a position: **+0.117**, which at that sample size
is not distinguishable from zero (standard error 0.061). The earlier +0.011 was the fade-plus-reclaim
composite over the full span, a different object; this is the leg that is being added.

One caveat on the level, not the direction: my reconstruction of the cell's corrected basis gives +0.0799R
against the +0.0749R the frozen specification records, a 0.005R gap from the spread convention, so the
combined figure should be read as **19 to 20 months to +8% and 31 to 33 months to both phases**. The cell
alone row is the programme's recorded 26.1 and 42.4 and is not my reconstruction.

## 6. What this establishes and what it does not

It establishes that the leg is a real positive on 2005-2025 at t 2.73 with a drawdown of -13.2R, that it holds
one position at a time, that its daily rule has 4.3 times the headroom of its drawdown-bound size, and that
adding it to the cell cuts the worst drawdown from -39.4R to -34.5R and the route from 26.1 months to about
19 while raising the size from 0.203% to 0.232% per R.

It does not establish that the leg's edge persists: its recent half is underpowered at t 1.59, and the
combination inherits that. It does not establish fill quality at the measured spread, and it does not make
2016-2025 out-of-sample, which it is not.
