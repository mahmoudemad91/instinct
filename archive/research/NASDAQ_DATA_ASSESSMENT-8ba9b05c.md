# Nasdaq minute data: what was obtainable free, and what it can carry

Compiled 11 December 2026, 04:50 EET. No paid subscriptions, no accounts, no API keys.
Everything below was downloaded and inspected; nothing is quoted from a third-party table.

## 1. What we got, at a glance

| # | Instrument | Source | Span | 1-min bars | Sessions | Session covered | TZ |
|---|---|---|---|---|---|---|---|
| A | **QQQ ETF** (Invesco Nasdaq-100 ETF, cash) | Hugging Face dataset `Maxim37/timeseries-1m-QQQ-10y` | 2014-01-02 04:00 → 2024-01-10 19:59 | **1,802,050** | **2,523** | 04:00–20:00 ET (pre + regular + post) | US/Eastern, local, naive |
| B | QQQ ETF, recent slice | Yahoo Finance chart API | 2026-11-13 → 2026-12-10 | 7,231 | 19 | 09:30–16:00 ET only (RTH) | US/Eastern, converted from epoch |
| C | **NQ futures, Dec-2026 contract (NQZ26)** | FirstRate Data free sample | 2026-02-04 → 2026-12-08, plus 2 stray bars from 2023 and 2025 | 111,744 | 208 dates in 2026 | 24h, ET calendar-day bucketing | US/Eastern, local, naive |
| D | NQ futures, front-month continuous (unadjusted) | FirstRate Data free sample | 2026-11-24 → 2026-12-08 | 14,666 | 13 | 24h, ET calendar-day bucketing | US/Eastern, local, naive |
| E | MNQ futures, Dec-2026 contract (MNQZ26) | FirstRate Data free sample | 2025-10-01 → 2026-12-08 | 145,025 | 263 dates | 24h | US/Eastern, local, naive |
| F | NDX index (cash index level, no volume) | FirstRate Data free sample | 2026-11-24 → 2026-12-08 | 3,805 | 10 | 09:30–16:00 ET only | US/Eastern, local, naive |

The long one is **A: ten years of QQQ one-minute bars, 2,523 sessions.** That is the only free
Nasdaq minute series found that spans more than a few weeks.

## 2. Dataset A in detail (the one that matters)

**What it is.** QQQ, the Invesco ETF that tracks the Nasdaq-100. Not NQ futures, not a CFD, not the
NDX cash index. Same 09:30 ET cash open as the index, and it is the instrument the reviewer brief's
own "costed QQQ replication" refers to.

**Source and licence.** Hugging Face dataset `Maxim37/timeseries-1m-QQQ-10y`
(https://huggingface.co/datasets/Maxim37/timeseries-1m-QQQ-10y), single Parquet file,
`data/train-00000-of-00001.parquet`, 45.7 MB, 1,802,050 rows, uploaded January 2024.
**The dataset card declares no licence.** There is no stated provenance, no upstream provider named,
and no redistribution terms. Treat it as research-only until the lineage is established; it is not
something to redistribute or to base a product on.

A sibling dataset by the same uploader, `Maxim37/timeseries-1m-QQQ-5y` (CSV, 2019-01-02 →
2024-01-09, 1,049,777 rows), overlaps A on 392,747 bars and agrees to the last decimal on every one
of them. That confirms the two files share one lineage; it does not independently confirm the lineage
is a clean exchange feed.

**Span and gaps.** 2014-01-02 to 2024-01-10, with no internal gap: 2,523 sessions, which is exactly
the set of QQQ trading days Yahoo's daily series lists for the same window (zero missing, zero extra).
Seven of those sessions are January 2024.

- Regular-hours minutes: 981,936 of a possible 983,970 (0.2% short).
- The 2,034 missing minutes all sit on 27 early-close days (Christmas Eve, day after Thanksgiving,
  the usual 1pm closes). No full session is short.
- One session, 2021-04-12, has no 09:30 bar at all. Everything else has one.
- Extended hours are present but thinner in the early years: median 560 bars a day in 2014–2016
  against 940 in 2023, because zero-volume minutes were dropped and pre-market was quieter then.
  Regular hours are complete every year: median 390 bars a day, 2014 through 2023.

**Timezone and the cash open.** Timestamps are US/Eastern local wall clock, naive (no offset in the
file), and they stay on Eastern through both DST regimes, so the 09:30 bar is the cash open all year.
Bars are stamped at the start of the minute, so the bar stamped 09:30 covers 09:30:00–09:30:59.

**Prices are dividend back-adjusted, anchored at 2024-01-10.** This is the single most important
technical caveat and it is not documented in the dataset. Checked against the raw tape:

| month | median (file 09:30 open ÷ official open) |
|---|---|
| 2014-01 | 0.9155 |
| 2016-01 | 0.9389 |
| 2018-01 | 0.9579 |
| 2020-01 | 0.9740 |
| 2022-01 | 0.9859 |
| 2024-01 | 1.0000 |

The factor drifts smoothly from 0.9155 to 1.0000, which is QQQ's dividend stream compounded back
from the file's end date. Within any month the day-to-day scatter around that factor is about 2 basis
points, and only 1 session in 2,522 deviates by more than 0.5%. So the adjustment is uniform and the
underlying bars are faithful: **the 09:30 open in the file reproduces the official opening print on
2,522 of 2,523 sessions** once the factor is removed. That is the field an opening-range test lives on.

Consequence for costing: a fixed cost in index points applied to an adjusted price overstates the
cost as a percentage of price, by up to 9% in 2014–2015 (0.01 on 91.5 versus 0.01 on 100). Either
scale the cost by the same factor or express it as a fraction of price.

**Bad prints.** 324 bars in 1.8 million have a high-low range above 2%, and every one of them is in
extended hours, typically the 16:00–17:00 window. The worst is a single print on 2023-12-29 at
17:02 with a high of 429.41 against a neighbouring price of 409.2, outside regular hours. Inside
regular hours only 33 bars exceed a 1.5% range and they are genuine: 2015-08-24, the gap day.
Volume is whole shares and present on every bar.

**Load proof.** Grouping the file by session and taking the 09:30–09:34 range produces a usable
opening range on 2,521 of 2,523 sessions, and the median 5-minute opening range comes out between
0.23% and 0.52% of the open in every year, which is the right order of magnitude for QQQ:

| year | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|---|---|---|---|---|---|
| median 5-min OR, % of open | 0.302 | 0.346 | 0.279 | 0.228 | 0.344 | 0.285 | 0.422 | 0.323 | 0.524 | 0.294 |

That is the extent of what was run: no entries, no exits, no parameters, no edge estimate.

## 3. The other datasets, and their limits

**B. Yahoo recent slice.** Yahoo's chart endpoint is public and needs no key, but it caps 1-minute
history at roughly 30 days: requests for anything older return HTTP 422. What came back is 19 sessions
of regular-hours bars, 390 a day, 2026-11-13 to 2026-12-10. Useful only as a sanity check on today's
QQQ level; it cannot extend A.

**C. NQ Dec-2026 futures.** This is a *single contract*, not a continuous series, so there is no roll
and no splice inside it. It is also not usable as a 2026 history: 111,744 bars over 208 dates looks
like a year, but only 49 sessions carry a full 24-hour day of 1,380 bars, and the first of those is
2026-09-14, when Z26 became the front month. Before that it was a far contract trading a handful of
minutes a day (57 bars on 2026-06-15). Bars with zero volume are dropped, so early "days" are
fragments, not sessions.

**D. NQ front-month continuous.** Genuinely continuous and unadjusted, but only two weeks: 13 dates,
2026-11-24 to 2026-12-08, about 1,128 bars a day. Days are bucketed by ET calendar date (00:00–23:59),
not by the 18:00–17:00 CME session, so a "day" spans two sessions. The 09:30 open is still
identifiable inside it.

**E, F.** MNQ Dec-2026 (same single-contract caveat as C) and the NDX cash index level for the same
two weeks, the latter with no volume at all.

**Sources rejected, with reasons.** Dukascopy publishes free index-CFD tick history back to about 2010
and would have been the best long-span answer, but its datafeed returned HTTP 503 for every index
instrument tried (`USA100IDXUSD`, `USA100.IDXUSD`, `USATECHIDXUSD`, `USA100IDX`) and for older FX
dates as well, while the current FX hour served normally, so the endpoint is alive and simply not
serving those series. Stooq's intraday downloads are now behind a JavaScript challenge. Alpha Vantage,
Tiingo, Polygon, Databento and Kaggle all require a key or an account and were excluded by
instruction.

## 4. Can this carry a costed open-range-breakout test on the 09:30 ET cash open?

**Yes, on QQQ, for 2014 through January 2024.** 2,521 usable sessions, every one with a verified
09:30 opening print, complete regular-hours minutes, volume, and an exact session calendar. Spread
and commission have to be modelled as a fraction of price or scaled to the adjusted series, and the
data is one uploader's file with no stated licence, so it is a research input and not a production
feed.

**No, for NQ futures over a useful span.** Free NQ minute data exists only as a two-week continuous
sample plus a single far-month contract. There is no free multi-year NQ minute history that was
reachable tonight, and without it a futures-based ORB test has nothing to run on.

**What is missing for the ideal test:** a continuous Nasdaq minute series covering 2024-2026. The
free sources stop at 30 days (Yahoo) and two weeks (FirstRate), so A ends 34 months before today and
nothing closed that gap. If the last three years matter, that is the one thing that has to be bought
or licensed.

## 5. Files

| file | what it is |
|---|---|
| `qqq_1min_rth_2014-01-02_2024-01-10.csv.gz` | Dataset A, regular hours only, 981,936 bars, 09:30–15:59 ET |
| `qqq_1min_2014-01-02_2024-01-10.csv.gz` | Dataset A, all hours 04:00–19:59 ET, 1,802,050 bars (23 MB, held locally) |
| `qqq_1min_2026-11-13_2026-12-10_yahoo.csv` | Dataset B |
| `NQ_futures_NQZ26_1min_2026.csv.gz` | Dataset C |
| `NQ_futures_frontmonth_1min_2026-11-24_2026-12-08.csv.gz` | Dataset D |
| `MNQ_futures_MNQZ26_1min_2026.csv.gz` | Dataset E |
| `NDX_index_1min_2026-11-24_2026-12-08.csv` | Dataset F |
| `QQQ_1min_2026-11-24_2026-12-08_firstrate.csv` | QQQ two-week FirstRate sample, cross-check for B |
| `firstrate/readme_*.txt` | FirstRate's own dataset documentation, as shipped |
| `raw/qqq_1m_10y.parquet` | Dataset A exactly as downloaded, untouched |

All CSV files carry the header `timestamp_et,open,high,low,close,volume` (the index file has no
volume column) and are sorted, de-duplicated and gap-free as described above.
