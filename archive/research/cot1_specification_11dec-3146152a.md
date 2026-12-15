# Specification for review: COT-1, crowded positioning reversing

11 December 2026. Written for the parent's review. NOT REGISTERED, NOT RUN, no P&L computed. The only computations behind this file are the data inventory and the sample-size count, both of which the parent asked for before a run.

## 1. The data, and what is actually downloadable

Source: CFTC Commitments of Traders, legacy futures-only annual files, `https://www.cftc.gov/files/dea/history/deacotYYYY.zip`, years 1986 to 2026 inclusive, 41 files, every one downloaded, hashed and recorded in `/downloads/systems/cot_files.csv` with its URL, byte size and sha256. Nothing in this specification uses a file that is not in that record.

**Frequency.** The report was published twice a month until 1991: 24 reports a year in 1986-1991, 31 in 1992, and weekly (52 or 53) from 1993 onward. That is a real change in the data, not a download artefact.

**Release lag.** The CFTC's own words, from its COT page fetched today: "The COT Report is generally published each Friday at 3:30 pm Eastern Time (US), using the data from the immediately preceding Tuesday of that week." A Tuesday as-of date, a Friday 15:30 ET publication, a three-day lag.

**Format continuity.** The legacy file is 129 columns in every year from 1986 to 2026, so the report format itself does not break. What breaks is the contract name, and it breaks in a way that silently drops data if you match on the modern name:

| currency | names used across the 41 files | first date | usable weeks |
|---|---|---|---|
| JPY | JAPANESE YEN | 1986-01-15 | 1,946 |
| CHF | SWISS FRANC | 1986-01-15 | 1,944 |
| CAD | CANADIAN DOLLAR | 1986-01-15 | 1,946 |
| GBP | POUND STERLING (1986-2000s), BRITISH POUND STERLING (2010-2021), both from 2022 | 1986-01-15 | 1,826 |
| AUD | AUSTRALIAN DOLLARS, AUSTRALIAN DOLLAR; absent 1993-2003 | 1987-01-30 | 1,809 with a ten-year hole |
| MXN | MEXICAN PESO | 1995-05-23 | 1,647 |
| EUR | EURO FX; DEUTSCHEMARK before 1999 if wanted | 1999-01-05 | 1,457 |
| NZD | NZ DOLLAR | 2022-02-08 | 252 |

A first pass that matched the modern names exactly reported GBP as having data only from 2022. That was wrong, and it is exactly the kind of silent gap this section exists to prevent: the British pound is present throughout as POUND STERLING and later BRITISH POUND STERLING. The NZD finding is real, though: the NZ dollar contract has only 252 weeks of history.

**The TFF report is a separate series and is not used.** Traders in Financial Futures starts in 2006, its annual files run from 2010, and its categories (leveraged funds, asset managers) are not the legacy non-commercial split. Using it would create a break at 2006. The legacy series is used throughout so that the measure is identical in 1986 and in 2026.

## 2. The measure

`net_share(t) = (non-commercial long - non-commercial short) / total open interest`, both from the same Tuesday report.

Why open interest as the denominator rather than a contract count: open interest in these contracts changed by an order of magnitude over forty years, so a raw contract count is not comparable across decades, and dividing by open interest makes the measure a share of the market that is long or short rather than a number of contracts.

`rank(t)` = the percentile of `net_share(t)` within its own trailing 156 weeks, excluding the current week. 156 weeks is three years: long enough to contain a full positioning cycle, short enough to adapt, and it is the horizon used in the published work on positioning extremes. The first eligible week is week 157 of each currency's history.

## 3. The threshold, and why

Two pre-stated thresholds, both tested, both counted:

- **Primary, 10 percent:** `rank >= 0.90` (crowded long) or `rank <= 0.10` (crowded short).
- **Stricter, 5 percent:** `rank >= 0.95` or `rank <= 0.05`.

Why these and not another: "extreme" has to be defined before the data is seen or it is a fit. Ten percent is the conventional definition in the positioning literature and produces enough trades to be testable; five percent is included because a stricter definition is the obvious alternative and pre-stating both stops the choice being made after the fact. No other threshold is tested, and a pass at one and a fail at the other is reported as exactly that rather than as a pass.

## 4. The trade

- **Direction: against the crowd.** `rank >= 0.90`, meaning speculative positioning is crowded long the foreign currency, means sell that currency against the dollar. `rank <= 0.10` means buy it. This is the mechanism: crowded positioning unwinds.
- **Entry:** at the first M1 bar at or after the publication instant, which is the Friday 15:30 America/New_York after the Tuesday as-of date, converted to UTC with the US daylight-saving rule. Nothing in the entry may use the report before that instant.
- **Exit:** the close of the bar 20 trading days later at the same time of day, fixed. No stop, no target, no early exit. One position per pair at a time, so a signal arriving while a position is open is skipped rather than added.
- **Risk unit:** R is the pair's own 20-day realised daily volatility at entry multiplied by the square root of 20, so one R is a one-standard-deviation four-week move. That makes a 2013 yen trade and a 2024 peso trade comparable, and it is stated here so that no later choice of risk unit can flatter the result.
- **Cost:** round turn at the measured table, 0.60bp for EURUSD, GBPUSD and USDCHF, 0.56 for USDJPY, 1.00 for USDCAD, AUDUSD and USDMXN, and a 2x stress arm. A four-week hold makes cost small, which is itself a reason to check the 2x arm rather than assume it.

## 5. The worked example that proves the lag handling

Report as of Tuesday 2024-01-16, JPY: non-commercial long 44,180, short 100,740, open interest 213,309, so `net_share = -0.2652`.
Publication: Friday 2024-01-19 at 15:30 America/New_York = 2024-01-19 20:30 UTC.
The first USDJPY M1 bar at or after that instant is stamped 2024-01-19 20:30 UTC, close 148.176. The bar immediately before it is 20:29, close 148.169.
So the earliest price this trade could have been executed at is 148.176, three days and eight hours after the Tuesday the data describes. Any construction that enters on the Tuesday close, or anywhere before Friday 20:30 UTC, is reading the future and is void.

## 6. The universe, and why these and not others

Seven pairs, one per currency: EURUSD, USDJPY, GBPUSD, USDCHF, USDCAD, AUDUSD, USDMXN.

NZDUSD is **excluded before the run**: the NZ dollar contract has 252 weeks of history from February 2022, which yields nine extreme weeks at the 5 percent threshold and five non-overlapping four-week trades. That cannot produce a testable cell and including it would only add a cell that cannot clear the bar.

No crosses (EURJPY, GBPJPY and the rest) because the COT data is against the dollar, and a cross would be a second-order construction on two positioning series. No metals or indices because they are not in this report as currencies.

## 7. The sample size, counted before the run

From the panel built above, using only the positioning data and no prices:

| currency | extreme weeks, 5% | extreme weeks, 10% | non-overlapping 4-week trades, 5% | at 10% |
|---|---|---|---|---|
| JPY | 346 | 566 | 130 | 192 |
| CHF | 283 | 499 | 112 | 178 |
| CAD | 249 | 454 | 91 | 155 |
| GBP | 275 | 450 | 101 | 154 |
| AUD | 262 | 431 | 96 | 143 |
| MXN | 298 | 476 | 109 | 158 |
| EUR | 204 | 329 | 71 | 106 |
| **total** | | | **715** | **1,095** |

So the count is adequate: roughly 700 trades at the stricter threshold and 1,100 at the primary one. What it is not is independent: overlapping windows were removed by construction, but signals still cluster in time across currencies, and the effective number of independent observations is nearer the number of distinct positioning episodes than the number of trades. That is a limitation of the design and it is stated here rather than discovered in the write-up.

## 8. Cells, the bar, and the failure condition

Cells: 7 pairs x 2 thresholds = **14 cells**, every one logged whether positive or negative.

The bar in force is 4.53. Fourteen cells raise the programme count by 14; at the count that 4.53 implies under the 0.05/M one-sided rule (about 17,000 trials) the bar moves to 4.531, which is unchanged at the second decimal. The register owns the count and should restate it; this specification does not claim a new bar.

**Failure condition, stated before the run.** The family fails if any of these holds: the pooled t over all trades is below 4.53; the median cell mean is not positive; the pooled mean after deleting the top 1 percent of trades is not positive; the pooled mean in the 2x cost arm is not positive. A pass needs all four, and a pass at one threshold with a fail at the other is a fail.

**What a fail closes.** A fail closes the positioning data type for this programme, not merely this construction. The reason: any second attempt on the same weekly series would be a refinement of this one, and the parent's rule is that a negative family is stopped rather than refined. If the data type is to be reopened it needs a different report (TFF rather than legacy) as a separate registration with its own bar, which is a decision for the parent and not something this specification grants.

## 9. What this design cannot do, said before the run

- It cannot reach the prop objective on its own: 700 trades over forty years is about 18 a year, or three per 60 days, and the frequency the arithmetic needs is fifty. Even a strong result here is a slow book.
- It cannot be confirmed on 2016-2025, which stays reserved. The development split would be 1986-2005 and the validation 2006-2015, fixed before the run.
- It says nothing about spot FX microstructure, only about a weekly flow effect, so it cannot be combined with the ORB or the compression families without a separate correlation study.
