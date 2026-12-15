# Concentration count: A3 + NDX, development and validation

Structural count from the trade lists. No simulator, no pass machinery, no holdout.
Cells: XAUUSD_A3 and NSXUSD_A3 only (the frozen configuration).
Windows: development 2010-12-01 to 2019-12-31 (2,370 weekdays); validation 2020-01-01 to
2024-12-31 (1,305 weekdays).

Intervals: Nasdaq uses the real entry timestamp and the real excursion-horizon exit from
`positions_nsx_a3_full.pkl`. Gold has no bars before 2020, so both windows use the trade list's own
date and holding period: entry 09:30 New York on the trade date, exit at entry plus `nights`
(`nights = 0` held 4 hours). Risk per position is the nominal 0.65% of $5,000 = $32.50; the sizer's
multiplier is at most 1, so actual risk is at or below every figure below.

### Table 1. Days holding two or more same-direction positions in the same instrument

| Window | Cell | Days | % of all weekdays | % of days with a position open | Positions open on those days |
|---|---|---|---|---|---|
| Development | Gold A3 | 505 | 21.3% | 25.9% | 2: 471, 3: 33, 4: 1 |
| Development | Nasdaq A3 | 389 | 16.4% | 23.8% | 2: 356, 3: 32, 4: 1 |
| Validation | Gold A3 | 261 | 20.0% | 26.0% | 2: 237, 3: 23, 4: 1 |
| Validation | Nasdaq A3 | 338 | 25.9% | 30.8% | 2: 293, 3: 42, 4: 3 |

### Table 2. Entries within ten minutes of closing a losing position, same direction

| Window | Cell | Gap 0-10 min | Gap exactly 0 | Reading |
|---|---|---|---|---|
| Development | Gold A3 | **0** | 153 | the 153 are the clock convention: exit and next entry both at 09:30 |
| Development | Nasdaq A3 | **17** | 7 | real timestamps |
| Validation | Gold A3 | **0** | 74 | same convention |
| Validation | Nasdaq A3 | **12** | 8 | real timestamps |

### Table 3. Combined idea risk on those days

| Window | Cell | >1% of B | >1.5% | >2% | Max |
|---|---|---|---|---|---|
| Development | Gold A3 | 505 | 34 | 1 | 2.60% |
| Development | Nasdaq A3 | 389 | 33 | 1 | 2.60% |
| Validation | Gold A3 | 261 | 24 | 1 | 2.60% |
| Validation | Nasdaq A3 | 338 | 45 | 3 | 2.60% |

Two same-direction positions at 0.65% is 1.30%, so every day in Table 1 is already over 1%. The
1.5% line is three concurrent, the 2% line four.

### Table 4. Same-direction against opposite-direction overlap

| Window | Cell | Days with both directions open | % of open days | Days with a same-direction pair |
|---|---|---|---|---|
| Development | Gold A3 | 409 | 21.0% | 505 |
| Development | Nasdaq A3 | 341 | 20.8% | 389 |
| Validation | Gold A3 | 249 | 24.8% | 261 |
| Validation | Nasdaq A3 | 288 | 26.2% | 338 |

The book runs both directions on the same instrument on a fifth to a quarter of its open days. Those
pairs net and do not aggregate; the same-direction pairs in Table 1 do.

**The book routinely trades above the ceiling, not occasionally and not never: on one weekday in
five to one in four it holds two or more same-direction positions in the same instrument, at 1.30%
of the account for a pair against a 1% standard, and on 1.4% to 3.4% of weekdays it holds three.**

### Method caveats

- Gold overlap is measured at a documented clock, not on bars, before 2026. That is exact for
  day-level concurrency and approximate at the minute. It is why the gold ten-minute column is 0 and
  the exactly-zero column is not: the exits are placed at the entry clock.
- Window membership is by entry date; exits are clipped at each window's end.
- A2 and B1 are excluded because the frozen configuration excludes them. Including them would raise
  every count, since they are the same instrument.
- No holdout file was read. Every interval here ends on or before 2024-12-31.

Script: `concentration.py`, which imports nothing from the engine except the Nasdaq position loader.
