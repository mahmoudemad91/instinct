# Register: pre-FOMC announcement drift, R18's cell, on QQQ one-minute regular hours 2014-2024

Frozen 2026-12-11 06:34 EET, BEFORE any return in this cell was computed. Third cell of the
pre-FOMC family. It adds exactly one cell to the trial count.

## 1. The cell, unchanged from R18

Long the instrument from 48 hours before the 14:00 New York FOMC announcement to the last price
before 14:00 on the announcement date. No filter, no stop, no target. One position per event.

Instrument: **QQQ, one-minute regular-hours bars.** This is the only change. The tape is the one
already validated tonight on the second-feed work, and it carries the five years before the index
tape begins.

## 2. Data

`qqq_1min_rth_2014-01-02_2024-01-10.csv`, 981,936 bars, **2,523 sessions**, timestamps already in
New York time, regular hours only 09:30 to 15:59, no overnight bars, **no spread column**, and
prices are back-adjusted.

Three consequences, all handled rather than ignored:

- **Back-adjustment.** Returns from the adjusted series include dividends, which a price index does
  not. At roughly 1.8% a year that is about 0.2bp per 48-hour window. Not material, and not adjusted
  away, because it is the right total-return measure for a holding.
- **No spread column**, so the cost cannot be read off the tape. Section 4 constructs it from the
  index-point charge instead.
- **Eleven sessions have no 13:59 bar and ten have no 14:00 bar**, all of them half-days around
  Thanksgiving, Christmas and July 4. **No event in this window has an entry or exit date on a
  half-day**: checked before freezing, zero collisions. The fallback rule, stated anyway: entry takes
  the first bar at or after 14:00, exit takes the last bar at or before 13:59, and any substitution is
  logged.

## 3. Event list

The 79 scheduled announcements whose date falls between 2014-01-01 and 2024-01-10, taken from the
event list frozen in the previous register (`fomc_events_all.json`), which came from the Federal
Reserve's own historical pages and calendar page, scheduled meetings only, conference calls and the
2003-09-15 entry excluded.

| Year | Events |
|---|---|
| 2014 | 8 |
| 2015 | 8 |
| 2016 | 8 |
| 2017 | 8 |
| 2018 | 8 |
| 2019 | 8 |
| 2020 | 7 |
| 2021 | 8 |
| 2022 | 8 |
| 2023 | 8 |

**79 events: 40 in 2014-2018 and 39 in 2019-2023.** The window ends on 2024-01-10 with the tape,
so the January 2024 announcement is outside it.

## 4. Timestamps and cost

- **Entry**: the open of the 14:00 bar on the date two calendar days before the announcement, which is
  the first price at or after 14:00:00 New York exactly 48 hours ahead.
- **Exit**: the close of the 13:59 bar on the announcement date, the last price before 14:00. The
  14:00 bar is not used; the announcement's own reaction stays outside the window.
- **Cost, two fills**: his broker's constant **1.00 index point per fill**, expressed in ETF terms and
  charged on both fills. One index point in basis points of the ETF is `1.00 / QQQ price x 10,000`
  times the QQQ-to-index price ratio, and because both the ratio and the price are read off the same
  adjusted series the adjustment cancels exactly, leaving **`1.00 / index level x 10,000` basis points
  per fill**. Computed at each event's entry date: **mean 1.48bp a fill, 2.04bp in 2014-2018 and
  0.89bp in 2019-2023, round trip 2.95bp on average**, range 0.62 to 2.85bp a fill as the index rose
  from 3,500 to 17,000.
- **No swap.** It is an ETF, there is no financing on the long side, and no overnight charge is
  invented to make the two tapes symmetric.

## 5. Control, and the 515-versus-870 discrepancy

The control is the unconditional 48-hour drift on the same tape with the **same pair convention as the
event**: entry at 14:00 on a session, exit at 14:00 on the session exactly two calendar days later,
gross of cost, taken on every second session so the windows do not overlap.

The discrepancy the auditor found is a definition difference and can be closed here rather than left
open. On the index tape the two counts are 515 and 868, and they are the same tape counted two ways:
**515 requires the exit session to be exactly two calendar days after the entry session**, while
**868 takes the session two places later in the session sequence**, which for a Friday entry lands on
the following Tuesday and spans four calendar days instead of two. Both are reported below, the exact
two-calendar-day version is the primary because it is the event's convention, and the session-step
version is reported beside it so the number the auditor holds is accounted for rather than denied.

## 6. What is reported, and what is not

1. **2014-2018 alone, 40 events.** This is the part not already spent, and it is the number that
   decides.
2. **2014-2024 whole, 79 events**, beside it.
3. The 2019-2023 events are inside the already-run window and **are not reported as a new result**;
   they appear only as a component of the whole-window figure, and the overlap is named.
4. Per-year table, descriptive only.

Bar: **|t| >= 3.3 on the net excess**, one-sided in the predicted direction. The excess is measured
against the control above. Headline t is Welch's unequal-variance t between per-event net returns and
the control's returns; the plain net t is reported beside it so both readings are answered.

## 7. Forbidden

No varying the hold, the entry hour or the instrument. No dropping 2020. No re-fitting after seeing a
number. **No test, proposal or variant involving the announcement-day session**: that was found by
decomposition on the daily tape, it is not a candidate, and it does not become one here. If the minute
tape independently puts mass on the announcement day, that is recorded as a note and nothing more.

---
Frozen 2026-12-11 06:34 EET. SHA-256 in `REGISTER_prefomc_qqq.sha256`.
