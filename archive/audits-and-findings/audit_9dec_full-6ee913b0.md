# EURUSD book and setup search, audit file
Generated 9 December 2026, 09:48 EET by the setup-search agent. Every number here is recomputed from the files in section 9, not transcribed from a chat message. Companions: `audit_9dec_cells.csv`, `audit_9dec_books.csv`, `audit_9dec_ledger_T497_T720.csv`.

## 1. The question and the answer

The owner wants a book that reaches the FundingPips phase-1 target of +8% inside 60 days without touching a static 10% floor. As a scale-free ratio that requires return per 60 days divided by the book's worst drawdown to be about 0.8. The book achieves **0.074**. Section 5 shows the shortfall is in the per-trade edge, not in size, frequency or spread. The best any retail-cost FX construction tested here reaches is 0.05 to 0.25, which is +8% in 7 to 24 months rather than 60 days.

## 2. Definitions

- **R** is one trade's risk unit, the entry-to-stop distance in price. All P&L is in R, so it is size-independent.
- **Cost model.** Both fills are charged the FXCM 2023 measured hourly mean spread for the hour of the fill, the London wall-clock table read at UTC plus the daylight offset, plus 0.6 pip commission. `net` is gross minus that cost; cost per trade in this book is 0.01 to 0.05R.
- **The gate.** A cell passes only if its median R is positive against the driftless baseline for its own geometry, its mean R is positive, and it stays positive after deleting its best 1% of trades by R. For target exits the median is a step function of win rate, so the null is the mean against zero plus the driftless win rate (T708, T711). A cell is a candidate only if it passes in **both** halves on the **same instrument**.
- **Driftless baseline.** Same entry and exit geometry on zero-drift random-walk paths with the same volatility. A time exit has a driftless median near zero; a 1R-stop/2R-target geometry has a driftless median of -1.00R because two paths in three hit the stop first.
- **Held out** is 2016-01-04 to 2025-12-31. **Training** is the earlier decade available per instrument.

## 3. Every cell measured

**266 cells** in `audit_9dec_cells.csv`: instrument, family, cell parameters, half, n, median R, mean R, win %, total R, tail-cut R, cost per trade, trades per 60 days, day overlap where measured, a flag string, a mechanical verdict, and the source file each row came from. The 12 pre-run cost-screen rows are appended with `family=COST_SCREEN` and marked as a screen rather than a cell.

| family | what it is | cells | passing all three flags in a single half |
|---|---|---|---|
| A | level-break continuation, 6 pairs | 36 | 0 |
| A2 | displacement continuation, 6 pairs | 36 | 0 |
| B | cross-sectional reversion | 8 | 0 |
| C | round-number barrier reversion | 24 | 4 |
| CTRL | ORB control | 12 | 0 |
| D | displacement continuation, 6 pairs, exit sweep | 34 | 4 |
| FADE_TRANSFER | the fade transferred across 6 pairs, 3 lengths x 3 exits x 2 halves | 108 | 24 |
| G1 | overnight gap reversion (clock) | 4 | 4 |
| G2 | first-session overreaction (clock) | 4 | 0 |

**Exactly three (instrument, cell) combinations pass the flags in both halves on the same instrument**, and they are all EURUSD: G1 k=0.15, G1 k=0.25, and one cell of family D (k=2.0, exit=6). The family D cell is disclosed rather than banked: 1 cell in 34 passing at that threshold is what noise produces, its ORB control was negative in both halves, and the family's median of medians was -0.257R held out. Every other family reverses between halves. That reversal pattern is the single most important fact in this file.

Family verdicts, each with a ledger row in `audit_9dec_ledger_T497_T720.csv`:
- A, A2, B, C, D, the ORB control and G2: dead, negative in both halves or positive in one half only.
- Fade transferred to six pairs: positive held out on five of six, but the six-pair book floor-normalises to 0.83% a year against 2.95% for EURUSD alone and fails the tail test at the 5-day exit. Widening is closed.
- The fade's own cells pass the flags held out but **not** in training. The whole board therefore rests on 2016-2025 being the relevant decade. That is already recorded as T622 and is the project's largest single risk.
- G1 overnight gap reversion: passes in both halves, banked as a third leg. G2: dead in both halves.

## 4. The book

Two-leg is `eurusd_fade` plus `eurusd_reclaim`, both fade-type legs holding for days. Three-leg adds G1 gap reversion at k=0.15.

| | two-leg | three-leg |
|---|---|---|
| trades, held out | 802 | 916 |
| trades per 60 calendar days | 13.2 | 15.1 |
| total R | 49.61 | 64.27 |
| mean R per trade | 0.0619 | 0.0702 |
| median R per trade | 0.0832 | 0.0832 |
| win rate | 55.1% | 55.1% |
| max drawdown, peak to trough | -15.41R | -18.86R |
| worst excursion below any start balance | -15.41R | -18.86R |
| that start date | 2020-01-03 | 2019-09-12 |
| same excursion as % of equity at 0.50% risk | -7.71% | -9.43% |
| same excursion as % of equity at 0.65% risk | -10.02% | -12.26% |
| annual R | 4.79R | 6.21R |
| Sharpe on the daily R series | 0.77 | 0.85 |
| floor-normalised size, % risk per R | 0.649% | 0.53% |
| annual return at that size | 3.11% | 3.29% |

Per leg: fade 515 trades, 8.5 per 60 days, 27.36R, median 0.0781R, win 55.9%; reclaim 287 trades, 22.25R, median 0.119R, win 53.7%; G1 114 trades, 14.66R, median 0.0812R, win 55.3%.

Floor normalisation is the largest risk per R at which the book's own worst realised excursion below a starting balance equals the 10% floor. Adding G1 raises total return 30% but deepens the drawdown 22%, so it moves the floor-normalised return only from 3.11% to 3.29% and cuts the margin at any fixed size.

## 5. The ratio arithmetic

Let mu be mean daily R, sigma its daily standard deviation, DD the worst excursion below any start balance, N60 trades per 60 days.

1. **The measure.** r60 = 60 x mu / |DD|. Two-leg: mu = 4.79R/252 = 0.0190R, so r60 = 60 x 0.0190 / 15.41 = **0.074**.
2. **Calmar identity.** r60 = 0.8 is the same statement as annual return / max drawdown = 0.8 x 252/60 = **3.36**. The book is at 0.311.
3. **Sharpe form.** If the drawdown behaved like a drift-diffusion, DD = sigma^2/(2mu), so r60 = 0.476 x SR^2 / lambda, where lambda is how much worse the realised drawdown is than that diffusion value. Two-leg has lambda = 3.77 (15.41R against a diffusion-implied 4.09R), giving 0.476 x 0.77^2 / 3.77 = 0.074. To reach 0.8 the book needs a **net annual Sharpe of 2.70** at its own tail behaviour, or **1.30** if its tails were Gaussian. It is at 0.77.
4. **Per-trade form.** r60 = N60 x (mu/sigma)^2 / (2 lambda) on per-trade moments, so the required product N60(mu/sigma)^2 is 0.8 x 2 x lambda = **6.96** at lambda 4.35, **1.60** if tails were Gaussian. Measured products: fade 0.10, G1 0.03, book 0.14, and the best single cell of the 266 is **0.44**. The shortfall is 4x to 16x depending on the tail assumption; nothing ever measured gets within a factor of four.
5. **Why frequency cannot close it.** The product is linear in N60 and quadratic in the edge ratio, and the edge ratio falls as frequency rises. Closing a 50x gap with frequency alone needs about 700 trades per 60 days, roughly 12 a day on one instrument, at a horizon where the measured edge is zero before cost.
6. **What better costs buy.** At daily horizons cost is 0.048R against a 0.129R gross edge, so cost is not the binding constraint. Cutting the round turn from 0.9 pip to 0.2 pip lifts the book's product from 0.14 to about 0.26 and r60 from 0.074 to about 0.13: 1.8x against a 10x requirement. Better execution does not rescue the target.

## 6. Funding-target arithmetic

Per-start-date simulation on every business day 2016-2025 with 60 or more days remaining (2,548 starts). An attempt ends at +8% of the starting balance (target) or -10% (floor).

| | two-leg 0.50% | two-leg 0.65% | three-leg 0.50% | three-leg 0.65% |
|---|---|---|---|---|
| reaching +8% | 63.4% | 72.8% | 73.3% | 77.1% |
| hitting the floor | 0.0% | 0.2% | 0.0% | 3.8% |
| open at data end | 932.0 | 686.0 | 681.0 | 486.0 |
| median level of the open ones | +3.5% | +3.5% | +4.4% | +4.9% |
| open ones above +4% | 405.0 | 259.0 | 394.0 | 375.0 |
| open ones negative | 0.0 | 0.0 | 3.0 | 3.0 |

The censoring is benign for the two-leg book: no open start is underwater at either size and the median open start is +3.5%. The three-leg book has 3 open starts marginally negative at both sizes and loses 3.8% of starts to the floor at 0.65%, which is why 0.65% is not survivable for it.

The floor is never reached before the target on the two-leg book at 0.50%, but that is arithmetic rather than margin: the worst excursion below any start balance is -15.41R, which is 7.71% of equity at 0.50% and 10.02% at 0.65%. At 0.65% the book sits 0.02 points **through** the floor and only avoids failing because on that path the +8% target came first. The size with a real cushion is 0.50%.

## 7. Two figures that changed during the night

**Drawdown, -14.4R against -15.41R.** The right figure is **-15.41R**: the peak-to-trough of the daily equity curve, which reproduces identically whether trade P&L is booked on its entry day or its exit day (-15.41R and -15.40R). The -14.4R figure is superseded. It matches the worst rolling 252-day decline (-14.45R) rather than a peak-to-trough drawdown, and the run that produced it also reported 783 business days underwater where the reproducible series gives 2,218, so that run used a different series. Do not quote -14.4R.

**The floor wording.** The firm's 2 Step Standard page says, verbatim: "Max Loss Limit: 10% of the starting account size. This is a static floor; it never moves. Equity or balance cannot touch this level at any point across all phases, including floating losses from open trades." That does not settle whether phase 2 re-bases to its own opening balance (10% of room after the pass) or shares one fixed level 10% below the original nominal size (18% of room). The readings differ by eight percentage points of room. **Left open deliberately**: it is a money decision and needs confirming with the firm in writing. Nothing in this file depends on either reading.

## 8. Caveats

1. GBPUSD and USDJPY costs in the widening test are the FXCM 2023 measured spreads transferred additively, with the proportional transfer as the pessimistic bound.
2. The fade is marked from EURUSD M1 closes across holds of up to six days; intrabar extremes are ignored, bounded at 1.7 points on the floor.
3. The square-root frequency law assumes new legs match the existing mean and variance and are independent. G1's measured day overlap with the existing legs is 24.6%, so the law is optimistic for it.
4. 932.0 of 2,548 starts at 0.50% and 686.0 at 0.65% are censored by the sample ending in 2025.
5. The whole board rests on 2016-2025 being the relevant decade; the fade fails its flags in training.
6. Everything here is paper. No order was placed, no account exists, no money moved.

## 9. Files

| file | contents |
|---|---|
| `/downloads/audit_9dec_cells.csv` | 278 rows, one per measured cell plus the pre-run cost screen |
| `/downloads/audit_9dec_books.csv` | two-leg, three-leg and per-leg book metrics |
| `/downloads/audit_9dec_ledger_T497_T720.csv` | 224 ledger rows, same columns as the shared ledger, concatenable |
| `/downloads/audit_9dec_full.md` | this document |

Source artefacts live in `/downloads/systems/`: `trades_intraday_meas.csv` (trade-level fade and reclaim fills), `eurusd_clock_trades.csv` (G1/G2 trades), `fxcm_spread_ratios.csv` and `fxcm_spreads_all.csv` (measured spreads), `book_daily_R_eurusd_only.csv` (daily R series), `fam_*_results.csv` and `eurusd_clock_results.csv` (cell results), `trial_ledger.csv` (full ledger), `intraday_engine.py` (cost and server-day functions). The book series rebuild with `eurusd_book_clock.py`; the cells with the `fam_*.py` and `eurusd_clock.py` builders named in the ledger rows.
