# Pre-FOMC announcement drift, R18's cell, on QQQ one-minute regular hours 2014-2024: result

Register `REGISTER_prefomc_qqq.md`, SHA-256 `1b5dab1eae46f557cd71bf469f4a94905e6e9c7dcd2476ede8e1f0eb00418134`,
frozen 06:34 EET before any return in this cell was computed. One cell added. Nothing varied.

## Headline

**The five new years are positive and not significant. They do not confirm R18 and they do not kill
it.** 2014-2018, 40 events, the only part not already spent: **gross +33.37bp, cost 4.09bp, net
+29.28bp, plain t 1.82**, against an unconditional 48-hour drift of +13.33bp. **Excess +15.95bp,
Welch t 0.92.** The bar is 3.3.

| | 2014-2018 (40, decides) | 2014-2024 (79) | 2019-2023 (39, spent) |
|---|---|---|---|
| Gross | +33.37bp | +58.66bp | +84.59bp |
| Cost | 4.09bp | 2.95bp | 1.79bp |
| Net | **+29.28bp** | **+55.70bp** | +82.80bp |
| Plain net t | 1.82 | **3.42** | 2.94 |
| Positive events | 25 of 40 | 51 of 79 | 26 of 39 |
| Median | +39.10bp | +63.50bp | +89.79bp |
| Control, unconditional 48h | +13.33bp (t 2.12) | +13.33bp | +13.33bp |
| Excess | +15.95bp | +42.37bp | +69.47bp |
| **Excess t (Welch), the bar** | **0.92** | **2.43** | 2.41 |

## Reading it honestly

The whole-window plain net t of 3.42 sits just above the bar, and it must not be quoted as a pass:
the bar is on the net excess, and on the excess the same window is 2.43. The gap between those two
numbers is the point. Most of the +58.66bp gross is what the index does anyway over two days in a
rising decade, and the event adds about 42bp of that on top.

And the whole window is carried by the years already spent. 2019-2023 alone is +82.80bp net at plain
t 2.94; 2014-2018 is +29.28bp at 1.82. Removing the spent years removes most of the effect. That is
the opposite of what an extension should do.

Per year, descriptive: 2018 +90.1bp (t 2.70), 2020 +212.2bp (2.32), 2022 +170.7bp (2.32), 2023
+66.5bp (1.79), 2014 +34.4bp, 2017 +19.7bp, 2019 +12.0bp, 2015 +21.1bp, and two negatives, 2016
-18.9bp and 2021 -31.3bp.

## The control, and the 515-versus-870 question

Same tape, same convention as the event: entry at 14:00, exit at 14:00 exactly two calendar days
later, gross, every second session.

| Convention | n | mean | t |
|---|---|---|---|
| Exact two calendar days (primary) | 736 | +13.33bp | 2.12 |
| Session two places later (what the auditor counted) | 1,261 | +14.87bp | 3.01 |

That closes the discrepancy rather than leaving it open. The two numbers are one tape counted two
ways: the exact version requires the exit session to be exactly two calendar days after the entry
session, while the session-step version takes the session two places later, which for a Friday entry
lands on Tuesday and spans four calendar days. On the index tape that same difference is the 515 and
the 868. Neither is wrong; they measure different windows, and the event's own convention is the
two-calendar-day one, which is why it is primary.

## The announcement-day session

Not tested, not proposed, not a variant, per instruction. One observation recorded because the
instruction allows it as a note and nothing more: on this tape the effect is not obviously
concentrated on the announcement day, because the window here ends at 13:59 and still carries +33bp
gross in the unspent years. That is a statement about where the mass is not, and it is not a cell.

## What this does and does not establish

**Does:** five years of QQQ minute data, on a different instrument and a different feed from R18,
with the same rule and his cost, give a positive but statistically unremarkable result in the part
that is genuinely new. Positive in 25 of 40 events, mean +29bp net, but the excess over ordinary
two-day drift is +16bp at t 0.92, which is nothing.

**Does not:** overturn R18. The direction agrees, the size in the new years is smaller than the spent
years, and 40 events cannot resolve a 30bp effect against 160bp of dispersion. Equally it does not
confirm it: if the effect were robust, five independent years should not shrink to t 0.92 on the
excess.

**Where that leaves the family:** R18 rests on 2019-2025 and nothing else, and the one genuinely out
-of-sample extension available tonight came back positive but uninformative. That is the honest state
of it, and it is weaker than the earlier report implied.

## Data and cost notes

- QQQ one-minute regular hours, 2,523 sessions, 981,936 bars, back-adjusted so returns include
  dividends (about 0.2bp per window, left in as the right total-return measure).
- Cost 1.00 index point a fill on both fills, which in ETF terms reduces exactly to
  `1.00 / index level x 10,000` bp per fill because the QQQ-to-index ratio and the QQQ price come off
  the same adjusted series. Mean 1.48bp a fill, 4.09bp round trip in 2014-2018 and 1.79bp in
  2019-2023. No swap.
- No entry or exit date fell on a half-day session; no bar substitution was needed.

---
Files: `prefomc_qqq_events.csv` (per-event entry, exit, gross, cost, net), `prefomc_qqq.py` (the run),
`REGISTER_prefomc_qqq.md` + `.sha256`.
