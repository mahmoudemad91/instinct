# Challenge simulator: specification

Implementation: `/downloads/intraday/challenge_sim.py` (engine), `/downloads/intraday/test_sim.py` (checks).
Prices: `/downloads/eurusd_m1.npz`, HistData ASCII M1 bid OHLC, 2016-01-03 to 2025-12-31, UTC.

## Inputs

| input | meaning |
|---|---|
| legs | entry_ts, exit_ts, dir, entry_px, risk_px, optional leg_type. Epoch seconds or ISO. |
| risk_pct | percent of the account's starting size risked per 1R |
| p1, p2 | phase targets in percent (8.0 and 5.0) |
| floor_pct | static maximum loss (10.0), measured from the account's starting size |
| daily_pct | daily loss rule (3.0 or 5.0) against the higher of that day's opening balance or opening equity |
| horizon_days | 60 calendar days (business-day variant is a parameter) |
| phase2_reset | False: phase 2 target is 5% on the grown balance (113.4 total). True: fresh account at 100, target 105. |
| cost_bp | round-turn cost per leg in basis points of notional, charged in R as cost_bp / risk_bp |

## Marking

Minute-level. Two equity paths are built from the same legs:

- **close mark**: floating P&L of every open leg at that minute's close, plus realised P&L of closed legs net of cost.
- **adverse mark**: for each open leg, the running extreme of price since entry (low for a long, high for a short), plus the same realised P&L. This is the path the static floor and the daily rule are tested on.

Each start date opens a **fresh account at 100**. Equity at minute *t* for a start at *t0* is
`100 + risk_pct * (Q(t) - Q(t0))` where Q is the book's cumulative P&L in R. Balance is the same with realised P&L only. Nothing before *t0* is allowed to influence the account, and a leg open at *t0* contributes only its post-*t0* movement.

## Event order

Within each start, the engine finds the first minute of each of: phase-1 target on the close mark, static floor on the adverse mark, daily-rule violation on the adverse mark against that day's opening baseline. The earliest wins. If phase 1 comes first, phase 2 is then sought inside the same horizon and before any breach.

## Outcomes (mutually exclusive)

1. `pass_both_60`: both phases inside the horizon
2. `pass_both_later`: both phases reached, phase 2 after the horizon
3. `breach_maxloss`: static floor touched
4. `breach_daily`: daily loss rule violated
5. `active_60`: no event inside the horizon
6. `other`: reserved for inactivity, minimum trading days and rule violations not yet implemented

Censored starts (window running past the end of the data) are counted and excluded from the denominator.

## Reported per configuration

`p_both_60`, `p_breach` (split into max-loss and daily), `p_active_60`, `p_pass_given_no_breach`,
`breach_upper95` (Wilson upper bound at 95%), trades delivered inside the 60 days, median days to pass,
counts for every outcome, and the censored count.

`p_pass_given_no_breach` and `breach_upper95` are the two columns the decision rule turns on: a configuration that passes often and breaches often is worthless, and the upper bound is what has to sit below 10 percent.

## Known gaps

- Business-day horizons are a parameter but the day walk is calendar; switching to business days only changes which start dates are used, not the marking.
- Inactivity and minimum-trading-day rules are not implemented (`other` is always zero).
- Swap and commission on open legs are not charged; costs are charged at exit.
- The engine has been checked on synthetic books but has NOT yet reproduced ledger T696, because the three-arm leg file does not exist in either workspace.
