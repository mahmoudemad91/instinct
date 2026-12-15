# Risk-per-trade sweep on the canonical clock: replacement for `04c`

14 December 2026. Descriptive only. No alpha, no ledger entry, no hypothesis, nothing here is a
confirmed improvement.

**Canonical clock (adopted today):** the 60 days run from the date the account was opened, i.e. the
grid start date, to the completion day. It supersedes the "from the first trade day" wording in
`05-ACCOUNT-RULES` line 190 and `06-EXPERIMENT-PLAN` line 103.

Validation window: starts 2020-01-03 to 2024-11-01 every 21 days, 85 starts, every attempt truncated
at 2024-12-31 so no 2025 data is read. $5,000, 5% daily, gold A3 + Nasdaq A3, regime E rounding,
pass trigger lockin, zero slippage. **Parameters are unchanged from the frozen configuration: only
the day-count moved.**

Phase-1 days are measured from the account start to the phase-1 pass; phase-2 days from that pass to
completion.

## Table 1. Ten arms, account-start clock, frozen parameters (min_days = 0)

| Sizing | Risk | 60-day pass | 95% exact | Eventual | Breach | floor / daily | Inactivity | Days Q1 / med / Q3 | Phase 1 med | Phase 2 med | Taken / rejected | Max DD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| floor-aware | 0.40% | 20 = 23.5% | 15.0-34.0 | 66 = 77.6% | 0 = 0.0% | 0 / 0 | 19 | 52.5 / 97.0 / 160.8 | 56.0 | 22.0 | 9,957 / 1,374 | 8.88% |
| floor-aware | 0.50% | 25 = 29.4% | 20.0-40.3 | 63 = 74.1% | 0 = 0.0% | 0 / 0 | 22 | 40.0 / 83.0 / 139.5 | 36.0 | 21.0 | 8,513 / 1,086 | 9.15% |
| floor-aware | 0.65% | 35 = 41.2% | 30.6-52.4 | 58 = 68.2% | 2 = 2.4% | 0 / 2 | 25 | 22.3 / 53.5 / 95.8 | 26.5 | 13.0 | 6,313 / 1,122 | 9.48% |
| floor-aware | 0.80% | 39 = 45.9% | 35.0-57.0 | 53 = 62.4% | 4 = 4.7% | 0 / 4 | 28 | 18.0 / 33.0 / 63.0 | 17.0 | 6.0 | 5,434 / 1,446 | 9.59% |
| floor-aware | 1.00% | 40 = 47.1% | 36.1-58.2 | 51 = 60.0% | 11 = 12.9% | 0 / 11 | 23 | 12.5 / 21.0 / 51.0 | 12.0 | 7.0 | 4,352 / 1,203 | 9.72% |
| fixed | 0.40% | 23 = 27.1% | 18.0-37.8 | 59 = 69.4% | 17 = 20.0% | 17 / 0 | 9 | 45.5 / 79.0 / 118.0 | 39.0 | 26.0 | 7,968 / 216 | 10.37% |
| fixed | 0.50% | 33 = 38.8% | 28.4-50.0 | 54 = 63.5% | 24 = 28.2% | 23 / 1 | 7 | 37.0 / 54.0 / 92.8 | 30.0 | 21.0 | 5,958 / 63 | 10.95% |
| fixed | 0.65% | 46 = 54.1% | 43.0-65.0 | 57 = 67.1% | 21 = 24.7% | 21 / 0 | 7 | 21.0 / 35.0 / 55.0 | 20.0 | 12.0 | 4,231 / 21 | 10.69% |
| fixed | 0.80% | 43 = 50.6% | 39.5-61.6 | 49 = 57.6% | 31 = 36.5% | 26 / 5 | 5 | 14.0 / 21.0 / 34.0 | 13.0 | 6.0 | 2,747 / 7 | 10.87% |
| fixed | 1.00% | 42 = 49.4% | 38.4-60.5 | 43 = 50.6% | 38 = 44.7% | 25 / 13 | 4 | 12.0 / 19.0 / 25.5 | 10.0 | 6.0 | 1,866 / 2 | 11.44% |

Censoring: zero in every arm, as before. Every one of the 850 attempts resolved as a pass, a breach
or a 30-day inactivity closure inside the window, so no arm is distorted by data-end censoring.

The ranking caveat is unchanged and it is the thing to read first: this column is a speed measure.
Eventual pass falls as risk rises, 77.6% at 0.40% against 60.0% at 1.00%, so no level may be called
better than another on the 60-day rate alone. What the clock change did was move every 60-day count
down by 0 to 3 attempts and push the medians out by 2 to 6 days. The ordering across arms is the same
as it was.

## Table 2. What implementing min_days = 3 does to the same ten arms

`05-ACCOUNT-RULES` line 141 sets `min_days = 3` for the 5% daily variant: a phase whose target is
reached on fewer than three qualifying platform days cannot pass until the days exist. The frozen
engine does not implement it. It is implemented now, and **it is not inert**.

| Sizing | Risk | 60-day pass, min_days 0 | min_days 3 | Breach 0 | 3 | Inactivity 0 | 3 |
|---|---|---|---|---|---|---|---|
| floor-aware | 0.40% | 20 = 23.5% | 20 = 23.5% | 0.0% | 0.0% | 19 | 19 |
| floor-aware | 0.50% | 25 = 29.4% | 25 = 29.4% | 0.0% | 0.0% | 22 | 22 |
| floor-aware | 0.65% | 35 = 41.2% | **32 = 37.6%** | 2.4% | 2.4% | 25 | 25 |
| floor-aware | 0.80% | 39 = 45.9% | **38 = 44.7%** | 4.7% | **5.9%** | 28 | 28 |
| floor-aware | 1.00% | 40 = 47.1% | **36 = 42.4%** | 12.9% | **15.3%** | 23 | 23 |
| fixed | 0.50% | 33 = 38.8% | 31 = 36.5% | 28.2% | 28.2% | 7 | 7 |
| fixed | 0.65% | 46 = 54.1% | **42 = 49.4%** | 24.7% | 28.2% | 7 | 7 |
| fixed | 0.80% | 43 = 50.6% | **39 = 45.9%** | 36.5% | **41.2%** | 5 | 5 |
| fixed | 1.00% | 42 = 49.4% | **36 = 42.4%** | 44.7% | **50.6%** | 4 | 4 |

It bites only where the book passes fast, which is why 0.40% and 0.50% are untouched and everything
from 0.65% up loses two to six attempts. On the frozen baseline it is worth 8 of 120 passes:
53 to 45, breach 5 to 7, median 39.5 to 51.5.

The four attempts it changes on the baseline are the ones that pass in 7 to 13 days from the account
start, before three platform days with a completed trade exist. Under the rule they keep trading:
two then breach on the daily limit, two die of inactivity.

## The final sentence, restated on the canonical clock

**At what risk, if any, does the floor-aware rule give the best combination of 60-day completion with
breach below 10%:** 0.80%, at 45.9% inside 60 days and 4.7% breach on the frozen parameters, or 44.7%
and 5.9% with the rulebook's three-day minimum implemented. It is the same answer either way, and it
is still not expressible at today's gold price: one minimum gold lot at $3,694 with a 69bp stop is
0.51% of a $5,000 account, so a 0.80% instruction rounds to a 1.02% position, which is the 1.00% arm
and that arm breaches 12.9% to 15.3%.

### Files

`reclock.py` (this table; `MIN_DAYS` selects the variant), `risk_sweep_acctclock.csv`,
`risk_sweep_acctclock_md3.csv`, `trigger_arms_acctclock.csv`, `trigger_arms_acctclock_md3.csv`.
