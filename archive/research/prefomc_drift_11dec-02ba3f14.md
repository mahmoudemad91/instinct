# Pre-FOMC announcement drift, NAS100 leg, on the owner's tape: result

Register `REGISTER_prefomc_11dec.md`, SHA-256 `f81b8de35e6e8702fa88d3e2affbed70ab7ccbf2324f9aa34db579b1791d5d97`,
frozen at 06:28 EET before any return was computed. One cell added to the trial count. Nothing varied.

## Headline

**55 events, 2019-2025. Gross +63.98bp an event (t 2.75). Cost 5.57bp. Net +58.42bp (t 2.51).
The effect survives his cost easily. It does not clear the |t| 3.3 bar.**

| | value |
|---|---|
| Events (scheduled announcements, 2019-2025) | 55 |
| Usable | 55 |
| Gross mean per event | **+63.98bp** |
| Gross t | 2.75 |
| Spread cost (2 x 1.00 index point) | 1.55bp |
| Swap (7.33% p.a., 2 nights) | 4.02bp |
| Total cost | **5.57bp** |
| Net mean per event | **+58.42bp** |
| Net t | **2.51** |
| Bar | 3.3 |
| Positive events | 33 of 55 |
| Median | +30.16bp |
| Years positive | 5 of 7 |
| Worst / best | -252bp / +733bp |

Cost is 8.7% of the gross move, so the answer to his question is yes: the effect survives his cost
comfortably, with room to spare even at several index points of slippage. What it does not do is
clear the bar. On this dispersion and 55 events, a t of 3.3 needs a mean of +76.8bp; the tape gives
+58.4.

## Beta, and the control

A long-only 48-hour hold in an index that rose over the sample picks up drift, so the unconditional
48-hour return over the same window on non-overlapping exact two-calendar-day pairs is the reference:
**+15.47bp, t 1.83, n 515.** The event excess over that is **+42.95bp, Welch t 1.74.**

So roughly a quarter of the +64bp is ordinary index drift and the remaining +43bp is the event. That
excess is positive but nowhere near the bar either.

## Year by year, descriptive only

| Year | n | Gross bp | Cost bp | Net bp | t | Positive |
|---|---|---|---|---|---|---|
| 2019 | 8 | +12.0 | 6.6 | +5.4 | 0.24 | 3/8 |
| 2020 | 7 | +212.7 | 6.0 | +206.8 | 2.27 | 7/7 |
| 2021 | 8 | -36.8 | 5.4 | -42.2 | -1.10 | 3/8 |
| 2022 | 8 | +171.3 | 5.6 | +165.6 | 2.26 | 7/8 |
| 2023 | 8 | +67.0 | 5.4 | +61.6 | 1.66 | 5/8 |
| 2024 | 8 | +43.8 | 5.1 | +38.7 | 0.53 | 4/8 |
| 2025 | 8 | -3.5 | 4.9 | -8.4 | -0.22 | 4/8 |

The move is not evenly spread. Two years carry most of it (2020 and 2022), two are negative (2021,
2025), and 2019 is flat. The two crisis years are exactly the ones where the announcement carried
the most information, which is consistent with the effect being about information rather than about
the calendar.

## Robustness, descriptive

Dropping the single largest event (2020-11-05, +733bp) leaves **+45.93bp, t 2.30**. Dropping the
three largest leaves +29.69bp, t 1.74. A 10% trimmed mean is +44.06bp. None of these rescues the bar
and none was registered as a variant; they are here to show the mean is not one observation.

## Two flagged details

- **Exit bar substitution, two events.** On 2019-01-30 and 2019-03-20 the 13:00-14:00 ET hour bar is
  missing from the feed, so the exit fell back to the close of the 13:00 ET bar, up to an hour early.
  Both events are small (+77bp, +28bp net) and dropping them entirely changes nothing: +58.65bp,
  t 2.43.
- **Event list.** From the Fed's own calendar pages, scheduled meetings only. 2020 carries seven
  because the March 2020 scheduled meeting was superseded by the Sunday 15 March emergency action,
  which the rule excludes. No emergency or unscheduled date was substituted in.

## What this supports, and what it does not

It reproduces the NASDAQ leg on his tape at his cost, and it reproduces it above his stated figures
(+64bp gross against +41.6bp discovery and +37.1bp holdout). It is not independent confirmation that
the effect exists: if NAS100 was one of the seven instruments in his panel, this is the same
instrument on a different feed, which is a feed check and not a new draw.

It is 55 events, so it cannot clear a 3.3 bar at this dispersion. It should not be deployed on the
strength of this number alone, and nothing here has been deployed.

---
Files: `prefomc_events.csv` (per-event entry, exit, gross, cost, net), `prefomc.py` (the run),
`REGISTER_prefomc_11dec.md` + `.sha256`.
