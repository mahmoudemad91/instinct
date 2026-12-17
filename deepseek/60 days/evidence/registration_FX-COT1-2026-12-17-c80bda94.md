# Registration: FX-COT1-2026-12-17 — crowded positioning reversing (CFTC legacy COT)

Status: PRE-REGISTERED. Frozen before any return, P&L, t-statistic or expectancy was computed.
Author: task agent, programme "instinct FX research".
Written spec under test: `archive/research/cot1_specification_11dec-3146152a.md` (11 Dec 2026, unregistered, unrun).
Freeze time: 2026-12-17T08:52:03Z (10:52:03 Africa/Cairo).
Registration id: FX-COT1-2026-12-17.

The only computations performed before this freeze were (a) downloading and hashing the data files,
(b) parsing the COT files into a positioning panel and counting rows per currency, (c) a completeness
check on the price series. No price was joined to any positioning value, and no return of any kind was
computed before the freeze. That ordering is stated here so it can be checked against the freeze hash.

## 1. Data

### 1.1 Positioning
Source: CFTC Commitments of Traders, legacy futures-only, annual files
`https://www.cftc.gov/files/dea/history/deacotYYYY.zip`, years 1986-2026 inclusive, 41 files.
Every file was downloaded in this run; URL, byte size and sha256 are in `out/data_manifest.csv`.
The legacy series is used throughout (not TFF, which starts 2006 and would break the measure).

Contract rows used, matched on the exact legacy market name (the CME/IMM currency contract only;
no cross-rate contracts, no other exchange's contract for the same currency):

| ccy | names matched |
|---|---|
| JPY | JAPANESE YEN - INTERNATIONAL MONETARY MARKET; JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE |
| CHF | SWISS FRANC - INTERNATIONAL MONETARY MARKET; SWISS FRANC - CHICAGO MERCANTILE EXCHANGE |
| CAD | CANADIAN DOLLAR - INTERNATIONAL MONETARY MARKET; CANADIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE |
| GBP | POUND STERLING - INTERNATIONAL MONETARY MARKET; POUND STERLING - CHICAGO MERCANTILE EXCHANGE; BRITISH POUND STERLING - INTERNATIONAL MONETARY MARKET; BRITISH POUND STERLING- NEW - INTERNATIONAL MONETARY MARKET; BRITISH POUND STERLING - CHICAGO MERCANTILE EXCHANGE; BRITISH POUND - CHICAGO MERCANTILE EXCHANGE |
| AUD | AUSTRALIAN DOLLARS - INTERNATIONAL MONETARY MARKET; AUSTRALIAN DOLLARS - CHICAGO MERCANTILE EXCHANGE; AUSTRALIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE |
| MXN | MEXICAN PESO - INTERNATIONAL MONETARY MARKET; MEXICAN PESO - CHICAGO MERCANTILE EXCHANGE |
| EUR | EURO FX - INTERNATIONAL MONETARY MARKET; EURO FX - CHICAGO MERCANTILE EXCHANGE |
| NZD | NZ DOLLAR - CHICAGO MERCANTILE EXCHANGE |

Fields: `Open Interest (All)` = OI, `Noncommercial Positions-Long (All)` = L, `Noncommercial Positions-Short (All)` = S,
as-of date from `As of Date in Form YYYY-MM-DD`. Rows with OI = 0 or a missing field are dropped.
Duplicate (currency, date) rows keep the larger open interest (contract continuity rolls).

Panel built and counted before the freeze:

| ccy | weeks | first | last |
|---|---|---|---|
| JPY | 1,948 | 1986-01-15 | 2026-12-14 |
| CHF | 1,946 | 1986-01-15 | 2026-12-14 |
| CAD | 1,948 | 1986-01-15 | 2026-12-14 |
| GBP | 1,948 | 1986-01-15 | 2026-12-14 |
| AUD | 1,811 | 1987-01-30 | 2026-12-14 |
| MXN | 1,649 | 1995-05-23 | 2026-12-14 |
| EUR | 1,459 | 1999-01-05 | 2026-12-14 |
| NZD | 254 | 2022-02-08 | 2026-12-14 |

Frequency is as the spec describes: twice monthly to 1991, 31 reports in 1992, weekly from 1993.

### 1.2 Prices
Source: Federal Reserve H.10, daily noon buying rates in New York, as published on FRED:
DEXUSEU, DEXJPUS, DEXUSUK, DEXSZUS, DEXCAUS, DEXUSAL, DEXMXUS. Files hashed in `out/data_manifest.csv`.
Daily, one observation per business day, no intraday data. Coverage: 1971-01-04 (1993-11-08 for MXN,
1999-01-04 for EUR) to 2026-12-11. No gap longer than ten calendar days anywhere in the sample.

The pair is always expressed as "long the foreign currency against the dollar": P = USD per unit of
foreign currency, so DEXUSEU, DEXUSUK, DEXUSAL are used as published and DEXJPUS, DEXSZUS, DEXCAUS,
DEXMXUS are inverted. A long position earns log(P_t/P_{t-1}).

## 2. Measure

net_share(t) = (L - S) / OI, both from the same Tuesday report.

rank(t) = the share of the 156 immediately preceding weekly observations of net_share with a value
strictly less than net_share(t). At least 156 prior observations are required, so the first eligible
report is week 157 of each currency's panel. Ties are counted as not-less-than (strict).

## 3. Thresholds

Two, both tested, both counted as cells:
- Primary: rank >= 0.90 (crowded long the foreign currency) or rank <= 0.10 (crowded short).
- Stricter: rank >= 0.95 or rank <= 0.05.
No other threshold is tested.

## 4. The trade, and the lag

Prediction, stated before the data: crowding reverses. rank >= 0.90 means non-commercials are crowded
long the foreign currency, so the prediction is that the foreign currency falls: go SHORT. rank <= 0.10:
go LONG. The test is one-sided in that direction; the opposite sign is a refutation, not a finding.

Release instant: the Tuesday report is published the Friday of that week at 15:30 America/New_York,
resolved with the real US daylight-saving rule via the IANA tz database.

Entry: the first daily price observation with a date strictly after the release instant's local date.
With H.10 noon rates this is the next business day after the Friday release (normally Monday noon),
because Friday's noon rate precedes the 15:30 release. Effective lag from the Tuesday as-of date is
therefore 4 calendar days (Tuesday to Monday) rather than the 3 days 8 hours the spec's M1 rule assumes.
This is a deviation in the conservative direction: no price used can have been observed before publication.

Exit: the close of the bar 20 trading days after the entry bar, in the same price series. No stop, no
target, no early exit. One position per pair at a time: a signal arriving while a position is open is
skipped, not added, and skipped signals are counted and reported.

Risk unit: R = stdev of the last 20 daily log returns at entry x sqrt(20), a one-standard-deviation
four-week move. Fixed at entry. The same R is used for the 60-day robustness variant so R keeps one
meaning throughout.

Cost: a round turn charged once per trade, in basis points of notional, subtracted from the gross
return expressed in R:
EURUSD 0.60bp, GBPUSD 0.78bp, USDCHF 0.60bp, USDJPY 0.56bp, USDCAD 1.00bp, AUDUSD 1.00bp, USDMXN 1.00bp.
At the sample's mean prices 0.60bp on EURUSD is 0.70 pips and 0.78bp on GBPUSD is 1.00 pip, which are
the programme's measured round-turn costs from his broker's tick data. The other five are assumptions
carried over from the written spec, not measurements; a 2x arm (double every figure) is run and reported.
Break-even cost per cell is reported as the gross expectancy in pips, so the cost at which the cell
turns negative is explicit.

## 5. Sample split

In-sample: report dates 1986-01-01 to 2016-12-31.
Out-of-sample: 2017-01-01 to 2025-12-31 (the programme's standing out-of-sample window).
2026 is reported separately as a partial year and is in neither. Everything is reported on all three.

## 6. Cells, bar, failure condition

Cells: 7 pairs x 2 thresholds = 14 primary cells. Robustness variant: 7 more (60-day hold, primary
threshold) = 21 registered cells. Every cell is reported whether positive or negative.

Deflation: the bar in force for a pooled t is 4.53, the programme's count-implied threshold
(one-sided 0.05 divided by about 17,000 trials). Restated for the cells added here it is unchanged at
4.53 to two decimals. As a second, weaker reference the Bonferroni bar for 21 one-sided tests is
z = 2.82; both are reported, and 4.53 is the one that decides.

Failure condition, stated before the run. The family fails if ANY of these holds:
1. the pooled t over all trades (net, primary threshold, both samples) is below 4.53;
2. the median cell mean is not positive;
3. the pooled mean after deleting the top 1 percent of trades is not positive;
4. the pooled mean in the 2x cost arm is not positive;
5. a pass at one threshold with a fail at the other.
A fail closes the positioning data type for this programme, as the written spec says.

## 7. Statistics to be reported, and nothing else

Per cell: trade count, mean net R, mean gross R, one-sided t, win rate, break-even cost in pips,
and the same three figures on in-sample, out-of-sample and 2026 separately.
Pooled: mean net R, naive one-sided t, a calendar-month cluster bootstrap p-value (10,000 resamples of
months with replacement, pre-stated because trades cluster in time across currencies), mean excluding
the top 1 percent of trades, the 2x cost arm, and the sign of the mean in each of the seven currencies.
Frequency and hold arithmetic: trades per 60 days, and the mean net R per trade needed for the family
to matter in a 60-day evaluation.

No other cut is made. No cell is dropped for being unrepresentative. No additional threshold, holding
period, filter, currency or weighting is tested after seeing the result.

## 8. Deviations from the written specification, registered now

D1. Daily H.10 bars replace the spec's M1 entry. Entry is the first observation strictly after the
release instant, which is one business day later than the spec's M1 rule. Consequence: no lookahead,
slightly more lag than designed.
D2. GBP coverage is 1,948 weeks from 1986, not the spec's 1,826. The spec's own note says its first
pass missed POUND STERLING; this run matches every name in the table above and the pound has no hole.
D3. AUD coverage is 1,811 weeks with no hole. The spec's "ten-year hole 1993-2003" is a matching
artefact of the same kind: AUSTRALIAN DOLLARS - INTERNATIONAL MONETARY MARKET runs to 2000 and
AUSTRALIAN DOLLARS - CHICAGO MERCANTILE EXCHANGE from 2000. The hole is closed, so the spec's stated
reason for caution on AUD does not apply.
D4. NZDUSD stays excluded, as the spec says, and for the reason it gives.
D5. The sample split is the parent's instruction (out-of-sample 2017-2025) and replaces the spec's
development/validation split of 1986-2005 / 2006-2015. 2026 is reported separately.
D6. One robustness variant only, pre-stated: exit after 60 trading days instead of 20, primary
threshold, everything else identical.
D7. Cost is carried in basis points of notional, with the two measured pips figures pinned to it,
because pips are not comparable across pairs and R is the reporting unit.

## 9. What this design cannot do

- Seven pairs x 40 years at roughly 18 trades a pair-year at the primary threshold is a slow book;
  the arithmetic against a 60-day evaluation window is reported explicitly, not argued.
- USDCHF is pinned inside the SNB's 1.20 floor from September 2011 to January 2015. No exclusion is
  made (the spec excludes nothing), and the cell's in-sample/out-of-sample split is reported so the
  effect of that regime is visible rather than hidden.
- Signals cluster across currencies in the same week, so the naive pooled t overstates precision; that
  is why the month-cluster bootstrap is pre-stated and reported beside it.
