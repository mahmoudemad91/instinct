# Pre-registration: XAUUSD session structure (written before any return/edge computation)

Written at the start of the analysis, after data profiling only (row counts, timestamps, spread
distributions, bar counts per day). No rule returns, hit rates or R multiples had been computed at
the time of writing.

## Data

- `xau_m15.parquet`: 141,646 M15 bars, 2020-01-01 to 2025-12-31, UTC. OHLC integers at 1/100 USD
  (divide by 100). `spread_tk` at 1/1000 USD (divide by 1000). Confirmed: median close 1919.93,
  median spread 0.208, median 92 bars/day, median M15 ATR20 2.45 USD.
- `xau_m1.parquet`: 248,488 M1 rows, 173,090 unique minutes, 2025-01-03 to 2026-11-27, only Mondays
  and Fridays (197 dates), 75,398 exact duplicate rows (deduped), `spread_px` in USD with 36,986
  exact zeros (treated as missing, never as a real 0.00 spread).

## R unit and cost convention

- R = 1 x ATR20(M15) in USD, ATR20 measured over the 20 bars ending at the bar **before** entry
  (no lookahead). A time-exit rule with no stop still has a well-defined risk unit this way.
- Cost per R = spread charged / ATR20 at entry.
- Bid/ask convention as instructed: **full spread charged once, not averaged.** A long pays the
  spread on the entry bar (buys the ask, sells the bid at exit); a short pays the spread on the
  **exit** bar (sells the bid at entry, buys the ask to cover). No half-spread anywhere.
- OHLC are treated as mid prices; the spread is charged on top. No slippage or commission added
  beyond the spread.

## Session windows (DST-correct, anchored to local session time)

- ASIA: 00:00-06:00 UTC (Tokyo cash 09:00-15:00 JST, no DST).
- LDN_OPEN: 08:00-10:00 Europe/London.
- LDN_AM: 08:00-12:00 Europe/London.
- OVERLAP: 13:00-16:00 Europe/London.
- NY_OPEN: 09:30-11:30 America/New_York.
- COMEX: 13:00-15:00 America/New_York.
- ROLL: first bar after the daily break, held 2 hours.

Days with fewer than 80 M15 bars (holidays, half sessions) are excluded from every rule.

## Hypotheses and rules (8, fixed; no tuning after results)

| ID | Hypothesis | Entry | Exit |
|---|---|---|---|
| R1 | The hour into the London open sets the direction of the London open burst (drift continuation). dir = sign(close 07:00 London - open 06:00 London) | LDN_OPEN open | LDN_OPEN close (10:00 London) |
| R2 | London breaks the Asian range and keeps going (breakout continuation). If entry-bar open > Asian session high -> long; if < Asian low -> short; else no trade | LDN_OPEN open | LDN_AM close (12:00 London) |
| R3 | The London morning trend continues through the New York open. dir = sign(close 12:00 London - open 08:00 London) | NY_OPEN open | NY_OPEN close (11:30 ET) |
| R4 | The London morning trend reverses at the New York open. dir = -sign(same as R3) | NY_OPEN open | NY_OPEN close |
| R5 | The overlap continues a London-morning range break. If entry open > LDN_AM high -> long; if < LDN_AM low -> short; else no trade | OVERLAP open (13:00 London) | OVERLAP close (16:00 London) |
| R6 | The COMEX settlement window reverses the New York morning. dir = -sign(close 12:45 ET - open 09:30 ET) | COMEX open (13:00 ET) | COMEX close (15:00 ET) |
| R7 | The Asian session continues the prior New York day. dir = sign(prev day close 15:00 ET - prev day open 09:30 ET) | ASIA open (00:00 UTC) | ASIA close (06:00 UTC) |
| R8 | Price continues through the daily roll. dir = sign(last pre-break close - open 2h before that) | first bar after break | +2 hours |

Descriptive control (not a hypothesis): unconditional long in each session window, to show the
session drift baseline that any rule must beat after spread.

## Statistics reported per rule

Trade count, gross R/trade, net R/trade, hit rate, worst day (sum of net R by calendar day), worst
single trade, t-stat of net R, median and mean cost per R, and the era split 2020-21 / 2022-23 /
2024-25.

## Null models

1. Sign randomization: for each rule keep its exact entry and exit bars, flip the direction with a
   fair coin, 20,000 draws. p = share of draws with |mean net R| >= observed |mean net R|. This
   tests whether the rule's timing carries directional information beyond a coin.
2. Day-block bootstrap: resample the rule's per-trade net R by calendar day with replacement,
   10,000 draws, report the 2.5/97.5 percentiles of mean net R.

Multiple testing: 8 rules, Bonferroni threshold p < 0.00625 for "survives at family-wise 5%".

## Decision rule stated in advance

A rule is only interesting if its **net** R/trade is positive and its p-value clears the
Bonferroni threshold. A gross edge that does not survive the full spread is reported as no edge.
