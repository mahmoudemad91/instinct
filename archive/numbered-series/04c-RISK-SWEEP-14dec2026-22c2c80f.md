> **SUPERSEDED 14 December 2026.** This table counts the 60 days from the first trade's entry.
> The canonical clock is now the account's start date, and the replacement table is
> `04e-RISK-SWEEP-ACCTCLOCK-14dec2026.md`. The two agree on eventual, breach and inactivity and
> differ only in the 60-day counts and the medians. Kept for the record, not for quoting.

# Risk-per-trade sweep, validation window: descriptive only

14 December 2026. **This is not an experiment slot.** No alpha, no ledger entry, no hypothesis, and
nothing in it is a confirmed improvement. If a level looks good, that is a reason to write a slot,
not a result.

Validation window: starts 2020-01-03 to 2024-11-01 every 21 days, 85 starts. Every attempt is
truncated at 2024-12-31, so no 2025 data is read. $5,000, 5% daily, gold A3 + Nasdaq A3, regime E
rounding (nearest 0.01 lot, refuse a target below 0.005 lots), pass trigger lockin, zero slippage.

Two sizing rules:

- **floor-aware**: the engine's own multiplier `m = clip((equity - 0.90B)/0.10B, 0, 1)`, so dollar
  risk shrinks as equity approaches the floor.
- **fixed**: `m = 1`, i.e. the stated percentage of the **initial** balance regardless of equity.

**Engine integrity.** Phase-1 completion time is not in the engine's result object, so it was
captured by running a copy of `src/sim.py` with one added line recording the phase-1 pass timestamp.
Nothing else differs. The copy reproduces the unmodified engine on the same 85 starts at 0.65%
floor-aware to the count: 37 inside 60 days, 58 eventual, 2 breaches, 25 inactivity, median 48 days.

## Table 1. The ten arms

| Sizing | Risk | 60-day pass | 95% exact | Eventual | 95% exact | Breach | floor / daily | Inactivity | Censored | Days: Q1 / med / Q3 | Phase 1 med | Phase 2 med | Entries taken / rejected | Max DD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| floor-aware | 0.40% | 21 = 24.7% | 16.0-35.3 | 66 = 77.6% | 67.3-86.0 | 0 = 0.0% | 0 / 0 | 19 | 0 | 52.5 / 96.5 / 160.8 | 49.0 | 22.0 | 9,957 / 1,374 (12.1%) | 8.88% |
| floor-aware | 0.50% | 26 = 30.6% | 21.0-41.5 | 63 = 74.1% | 63.5-83.0 | 0 = 0.0% | 0 / 0 | 22 | 0 | 40.0 / 79.0 / 139.5 | 34.5 | 22.0 | 8,513 / 1,086 (11.3%) | 9.15% |
| floor-aware | 0.65% | 37 = 43.5% | 32.8-54.7 | 58 = 68.2% | 57.2-77.9 | 2 = 2.4% | 0 / 2 | 25 | 0 | 22.3 / 48.0 / 93.5 | 24.5 | 13.0 | 6,313 / 1,122 (15.1%) | 9.48% |
| floor-aware | 0.80% | 41 = 48.2% | 37.3-59.3 | 53 = 62.4% | 51.2-72.6 | 4 = 4.7% | 0 / 4 | 28 | 0 | 18.0 / 33.0 / 55.0 | 17.0 | 7.0 | 5,434 / 1,446 (21.0%) | 9.59% |
| floor-aware | 1.00% | 41 = 48.2% | 37.3-59.3 | 51 = 60.0% | 48.8-70.5 | 11 = 12.9% | 0 / 11 | 23 | 0 | 12.5 / 21.0 / 39.0 | 13.0 | 7.0 | 4,352 / 1,203 (21.7%) | 9.72% |
| fixed | 0.40% | 24 = 28.2% | 19.0-39.0 | 59 = 69.4% | 58.5-79.0 | 17 = 20.0% | 17 / 0 | 9 | 0 | 45.5 / 78.0 / 117.5 | 37.0 | 26.0 | 7,968 / 216 (2.6%) | 10.37% |
| fixed | 0.50% | 34 = 40.0% | 29.5-51.2 | 54 = 63.5% | 52.4-73.7 | 24 = 28.2% | 23 / 1 | 7 | 0 | 37.0 / 54.0 / 78.0 | 28.0 | 21.0 | 5,958 / 63 (1.0%) | 10.95% |
| fixed | 0.65% | 48 = 56.5% | 45.3-67.2 | 57 = 67.1% | 56.0-76.9 | 21 = 24.7% | 21 / 0 | 7 | 0 | 21.0 / 35.0 / 54.0 | 20.0 | 12.0 | 4,231 / 21 (0.5%) | 10.69% |
| fixed | 0.80% | 45 = 52.9% | 41.8-63.9 | 49 = 57.6% | 46.4-68.3 | 31 = 36.5% | 26 / 5 | 5 | 0 | 14.0 / 21.0 / 34.0 | 13.0 | 7.0 | 2,747 / 7 (0.3%) | 10.87% |
| fixed | 1.00% | 43 = 50.6% | 39.5-61.6 | 43 = 50.6% | 39.5-61.6 | 38 = 44.7% | 25 / 13 | 4 | 0 | 12.0 / 19.0 / 24.0 | 11.0 | 7.0 | 1,866 / 2 (0.1%) | 11.44% |

## 2. Censoring: there is none here, and the ranking is contaminated anyway

Every arm has **zero** censored attempts and no start has fewer than 60 days of observation before
2024-12-31. Each of the 85 attempts in each arm resolved as a pass, a breach or a 30-day inactivity
closure. So no risk level's numbers are distorted by attempts running off the end of the window.

The contamination is of a different kind, and it is worse for the way this table will be read. The
60-day column is a **speed** measure, and speed falls steeply as risk falls: median days to a
both-phase pass runs 96.5 at 0.40% and 21.0 at 1.00%. Read the two columns together and they
disagree outright:

| Risk | 60-day pass | Eventual pass |
|---|---|---|
| 0.40% | 24.7% | **77.6%** |
| 1.00% | 48.2% | 60.0% |

At 0.40% the book passes more often than at any other level and passes slowly; at 1.00% it passes
half as often and quickly. **So no risk level may be called better than another on the 60-day rate
without saying that the same column reverses on eventual completion.** The honest statement is that
risk trades speed against survival, and the 60-day column alone always favours the higher level.

The same caution applies inside the intervals: at 85 attempts the 60-day interval is roughly ±11
points, and 0.65% to 0.80% (43.5% to 48.2%) is well inside one interval width.

## 3. The breach column, stated plainly

Fixed sizing breaches heavily and gets worse as risk rises: 20.0% at 0.40%, 24.7% at the current
0.65%, 36.5% at 0.80% and 44.7% at 1.00%, and almost all of it is the floor (17, 21, 26 and 25 of
them). Fixed sizing at every level in this table is outside a 10% breach bar, including the lowest.

Floor-aware sizing keeps breach under 5% up to 0.80% and only crosses 10% at 1.00% (12.9%). Its max
drawdown also stays inside the floor (8.88% to 9.72%) because the multiplier shrinks the position as
equity falls; fixed sizing runs 10.37% to 11.44%, i.e. it goes through the floor, which is what its
breach counts are.

The mechanism is the one already established: at low equity the 0.01 lot minimum is a fixed dollar
risk the fixed sizer cannot scale down, so the buffer decays linearly. Floor-aware is the rule that
prevents it.

## 4. Is the best level expressible at $5,000? Not at today's gold price

The best combination in the table is **floor-aware at 0.80%**: 48.2% inside 60 days with 4.7%
breach. The question is whether 0.80% is a position you can actually put on.

One minimum gold lot is 1 ounce, so the dollar risk of the smallest possible position is
`price x stop_bp/1e4`, and the risk dial only moves in those steps:

| Gold price and stop | Risk of one 0.01 lot | Step as % of B | 0.40% | 0.50% | 0.65% | 0.80% | 1.00% |
|---|---|---|---|---|---|---|---|
| 2020 median, 54.2bp | $9.59 | 0.19% | 0.38% (0.02) | 0.58% (0.03) | 0.58% (0.03) | 0.77% (0.04) | 0.96% (0.05) |
| 2024 median, 48.8bp | $11.61 | 0.23% | 0.46% (0.02) | 0.46% (0.02) | 0.70% (0.03) | 0.70% (0.03) | 0.93% (0.04) |
| 2026 in data, 68.8bp | $30.59 | 0.61% | 0.61% (0.01) | 0.61% (0.01) | 0.61% (0.01) | 0.61% (0.01) | 1.22% (0.02) |
| **today, $3,694, 68.8bp** | **$25.41** | **0.51%** | 0.51% (0.01) | 0.51% (0.01) | 0.51% (0.01) | **1.02% (0.02)** | 1.02% (0.02) |

(Lots in brackets. Price 3,694 is the midpoint of KITCO's spot bid 3,693.00 and ask 3,695.00, read
14 December 2026; the 68.8bp stop width is the 2026 in-sample median, which is an assumption, not a
measurement of today.)

In 2020 a five-level risk dial was real. At today's price the gold leg has **two settings, 0.51% and
1.02%**, and every target from 0.40% to 0.65% collapses onto the first while 0.80% and 1.00% both
collapse onto the second. Nasdaq is not the constraint: at 2026 prices a 0.65% target is 1.34 lots,
so its 0.01 step is 0.7% of the position and the dial works there.

That is why this finding is price-dependent, exactly as the quantisation work said. The 0.80% arm
that looks best was measured on 2020-2024 gold at $1,769 to $2,382, where 0.80% rounds to 0.77% and
0.70%. Re-run at today's gold, the same instruction produces a 1.02% position, which is the 1.00%
arm, and that arm breaches 12.9% of the time.

---

**At what risk, if any, does the floor-aware rule give the best combination of 60-day completion
with breach below 10%: 0.80%, at 48.2% inside 60 days and 4.7% breach, but that level is expressible
only at the gold prices of 2020-2024, because at today's $3,694 the 0.80% budget rounds to a 1.02%
position on the minimum gold lot, which is the arm that breaches 12.9% and sits outside the bar.**

### Files

`risk_sweep.py` (the sweep; execs a one-line-instrumented copy of the engine, verifies against the
unmodified engine), `risk_sweep.csv` (all ten arms, every metric above).
