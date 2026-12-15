# Pre-FOMC announcement drift, 1994-2025, on NASDAQ-100 daily closes: result

Register `REGISTER_prefomc_1994.md`, SHA-256 `683b34f08d1dae281daf9f7ac7602a4296b68d49a1cf25a251850e619a8c1a96`,
frozen 06:31 EET before any return in this cell was computed. One cell added to the trial count.
Nothing varied.

## Headline

**It does not extend.** 255 scheduled announcements, 1994-2025. On the primary alignment the event
window returns **+8.21bp gross, 19.05bp of cost, -10.84bp net, t -0.84**, against an unconditional
two-session drift of +13.01bp. On the subsample that decides, **1994-2018, 200 events: +3.72bp gross,
21.69bp cost, -17.97bp net, t -1.20, excess -29.73bp at Welch t -1.91.** The bar is 3.3. It fails,
and it fails in the wrong direction.

| 1994-2018, 200 events | value |
|---|---|
| Gross mean | +3.72bp |
| Spread cost | 13.76bp |
| Swap cost | 7.92bp |
| Net mean | **-17.97bp** |
| Net t | **-1.20** |
| Positive events | 100 of 200 |
| Median | +0.1bp |
| Control, unconditional two-session drift | +11.76bp, t 2.77 |
| Excess over control | -29.73bp |
| **Excess t (Welch), the bar** | **-1.91** |

At this dispersion the bar needed a mean of +49.4bp across 200 events. The tape delivered -18.0.

## The three alignments, all reported as registered

| Alignment | 1994-2018 gross | cost | net | t |
|---|---|---|---|---|
| Primary: two sessions ending at the last close before the announcement | +3.72 | 21.69 | -17.97 | -1.20 |
| B: the single session before the announcement | +12.09 | 17.56 | -5.47 | -0.42 |
| A: nearest close, entry two sessions before, exit at the announcement-day close | +47.99 | 19.58 | +28.41 | 1.77 |

Only A is positive, and A is the one alignment that contains the announcement itself. Even A is below
the bar, and it is not a pre-announcement measurement.

## Where the mass actually is

A minus B is the announcement-day session. Measured directly, close of the last session before the
announcement to the announcement-day close:

| 1994-2018, 200 events | mean | t |
|---|---|---|
| Announcement-day session | **+36.39bp** | 3.06 |
| The session before | +12.09bp | 0.94 |
| Any session (control, n 10,315) | +6.52bp | 4.02 |

The entire apparent effect sits on the announcement day, and the announcement-day session contains
the 2:00 p.m. statement and the two hours of trading after it. Daily closes cannot separate the
pre-announcement morning from the post-announcement reaction. The two days before the meeting carry
nothing above ordinary drift.

This is a decomposition of the registered lines, not a candidate cell, and I am not proposing it as
one.

## Full window and the spent subsample

| | 1994-2025 (255) | 1994-2018 (200) | 2019-2025 (55) |
|---|---|---|---|
| Gross | +8.21bp | +3.72bp | +24.54bp |
| Cost | 19.05bp | 21.69bp | 9.44bp |
| Net | -10.84bp | -17.97bp | +15.10bp |
| t | -0.84 | -1.20 | 0.61 |
| Control | +13.01bp (t 3.58) | +11.76bp (t 2.77) | +17.64bp (t 2.65) |
| Excess Welch t | -1.78 | -1.91 | -0.10 |

The spent subsample does not carry anything either: +15.10bp net at t 0.61, excess t -0.10. Note it
is not comparable to R18's +58.42bp, because the alignments differ: R18 held 48 hours ending at the
14:00 print on minute data, this holds two sessions ending the day before.

Era split, descriptive: pre-2013 (152 events) net -24.4bp, t -1.29, Welch excess -1.94; 2013 onward
(103 events) net +9.1bp, t 0.59, Welch excess -0.25. Neither era shows anything, and the 1990s are
the worst part of the sample, where the spread alone was 30 to 60bp a round trip on an index in the
300s and 400s.

## What this does and does not establish

**Does:** the pre-FOMC drift is not a multi-day pre-meeting drift. Two full sessions before the
announcement, on 200 events across 32 years and every policy regime in the sample, return nothing
above ordinary index drift, and less than nothing after his cost.

**Does not:** kill R18. R18's window ends at the 14:00 print; the daily windows here end at the close
of the previous session, roughly 22 hours earlier. The final 22 hours, which is where the minute-tape
result says the effect lives, are entirely outside every daily window. So this cell cannot see the
thing R18 measured. It narrows the claim to a single day and no further.

**The consequence for the parent's question.** This is not the test that proves or kills R18, and I
should have seen that when the assignment arrived: a daily-close study drops precisely the hours the
effect is supposed to occupy. The test that would settle it needs intraday prices before 2019. Whether
his broker's export reaches further back on any index instrument is a question for the pull script,
not for this cell.

## Data and cost notes

- Prices: FRED `NASDAQ100` daily close, 8,056 sessions in 1994-2025, holiday rows dropped.
- Feed check against his tape on 1,804 shared sessions: return correlation 0.9911, mean absolute daily
  return difference 11.4bp, level ratio 0.99994. The 11bp is the noise floor of this design.
- Cost: 1.00 index point a fill both fills, 7.33% annual on the long side per night held. The primary
  alignment holds 3.94 nights on average, not 2, because two sessions spanning a weekend is four
  nights. That is the resolution cost, and it is charged, not waived.

---
Files: `prefomc1994_events.csv` (per-event, all three alignments), `prefomc1994.py` (the run),
`fomc_events_all.json` (the 255-event list), `REGISTER_prefomc_1994.md` + `.sha256`.
