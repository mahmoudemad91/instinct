# Register: pre-FOMC announcement drift, NAS100 leg, on the owner's own tape

Frozen 2026-12-11 06:28 EET, BEFORE any return was computed. This verifies an existing register row
(R18) on a new tape at his cost. It adds exactly one cell to the trial count. Nothing here changes
after the first number is seen.

## 1. The rule, unaltered

Long the instrument from 48 hours before the 14:00 New York FOMC announcement, exit at the
announcement. No filter, no stop, no target, one position per event, no overlapping events. The
discovery figure this is being checked against is +41.6bp an event at t 2.85, holdout +37.1bp at
t 1.99, +39.8bp after cost on the wider panel. None of that is being re-estimated here; this is the
NASDAQ leg only, on this tape, at this cost.

## 2. The event list, and where it comes from

Source: the Federal Reserve's own pages, fetched 2026-12-11 06:26 EET.
- https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm (2021-2026 sections)
- https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
- https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm

Selection rule, fixed before the dates were read: **every regularly scheduled FOMC meeting whose
announcement falls between 2019-01-01 and 2025-12-31.** Unscheduled and emergency meetings,
notation votes, and the strategy meetings are excluded, because the registered rule is about the
scheduled announcement cycle and an unscheduled action is a different event with a different
information content. The announcement date is the second day of each two-day meeting, at 14:00 ET,
which is the standard release time throughout this window.

| Year | Announcement dates (14:00 ET) | Count |
|---|---|---|
| 2019 | Jan 30, Mar 20, May 1, Jun 19, Jul 31, Sep 18, Oct 30, Dec 11 | 8 |
| 2020 | Jan 29, Apr 29, Jun 10, Jul 29, Sep 16, Nov 5, Dec 16 | 7 |
| 2021 | Jan 27, Mar 17, Apr 28, Jun 16, Jul 28, Sep 22, Nov 3, Dec 15 | 8 |
| 2022 | Jan 26, Mar 16, May 4, Jun 15, Jul 27, Sep 21, Nov 2, Dec 14 | 8 |
| 2023 | Feb 1, Mar 22, May 3, Jun 14, Jul 26, Sep 20, Nov 1, Dec 13 | 8 |
| 2024 | Jan 31, Mar 20, May 1, Jun 12, Jul 31, Sep 18, Nov 7, Dec 18 | 8 |
| 2025 | Jan 29, Mar 19, May 7, Jun 18, Jul 30, Sep 17, Oct 29, Dec 10 | 8 |
| **Total** | | **55** |

2020 carries seven rather than eight because the March 2020 scheduled meeting was superseded: the
Committee acted on Sunday 15 March and the scheduled 17-18 March announcement never happened. That is
recorded rather than filled in with the emergency date, which the selection rule excludes.

Two announcements fall on a Thursday rather than a Wednesday, 5 November 2020 and 7 November 2024,
so their entry lands on a Tuesday. Both are in the list.

## 3. The exact timestamps, in New York time

The feed's server clock is New York + 7 hours year-round, so 14:00 ET is the 21:00 server bar.

- **Entry**: the open of the 21:00 server bar on the entry date, which is the first bar at or after
  14:00:00 ET exactly 48 hours before the announcement. If that bar is missing, the open of the first
  available bar after it, and the substitution is logged.
- **Exit**: the close of the 20:59 server bar on the announcement date, which is the last price
  before 14:00:00 ET. The announcement bar itself (21:00) is not used, because the rule exits at the
  announcement and not into its reaction.
- Nights held: the calendar-day difference between the two dates, which is 2 for every event in this
  list. Charged as 2 days of swap.

Both timestamps sit inside the regular session, so neither depends on the overnight book's
transposition. A weekday check was run on the list before freezing: no entry date falls on a US
market holiday.

## 4. Cost, his, on both fills

- **Spread: a constant 1.00 index point per fill, both fills.** This is the parent's instruction and
  it is also the measured regular-hours median on this feed wherever the spread column is live
  (2023-07-17 onward), so the cost line is not an assumption in substance. In basis points of the
  entry price: `2 x 1.00 / entry price x 10,000`.
- **Swap: 7.33% annual on the long side**, from the meta json `swap_long`, charged per calendar day
  held: `7.33 / 365 x nights x 100` basis points of notional, which is 4.016bp for a two-night hold.
- No commission, no slippage, no financing other than swap. A slippage line is reported beside the
  result for continuity with the other books, but it is not part of the bar.

## 5. The bar, and the one control

**Bar: |t| >= 3.3 on the net per-event return**, the programme's pre-stated bar for a single
candidate cell, one-sided in the predicted direction because the claim is specifically positive.

One control is registered alongside it, because a long-only 48-hour hold in an index that rose over
the sample will pick up beta: the **unconditional** mean 48-hour return over the same window, entry
at 14:00 ET and exit 48 hours later, taken on non-overlapping pairs of sessions across the whole
panel. The effect is only interesting if the event mean exceeds that. This is a control, not a
variant, and it cannot rescue a fail.

## 6. What is forbidden

No varying the hold (48h is the rule), no varying the entry hour, no excluding 2020, no excluding
2022, no switching to the ETF if the index leg looks weak, no conditioning on the prior move, and no
secondary event set. The per-year and per-regime tables are reported descriptively and no subset of
them can become a candidate. If the sample is too small to say anything, the report says that rather
than quoting a number.

## 7. What this can and cannot support

55 events is a small sample, and the standard error will be wide. A pass here is one cell on one
instrument on one tape, out of sample against the wider panel but in sample against nothing else. A
fail here does not overturn the wider panel's result; it says the NASDAQ leg on this tape at this
cost does not carry it.

---
Frozen 2026-12-11 06:28 EET. SHA-256 in `REGISTER_prefomc_11dec.sha256`.
