# Fresh tapes: provenance and validation

Fetched 2026-12-11 from the Yahoo Finance chart endpoint
(query1.finance.yahoo.com/v8/finance/chart/<symbol>?period1=0&period2=2000000000&interval=1d),
daily bars, full available history, OHLCV where the source carries it.
Stooq was tried first and refused automated access with a JavaScript challenge; no attempt was made to
solve it. LBMA's published gold price JSON also refused (Cloudflare). Those two refusals are why gold
has no spot benchmark below.

## What was fetched

| file | symbol | type | rows | first | last | OHLC clean? |
|---|---|---|---|---|---|---|
| spx_daily.csv | ^GSPC | index (price, no dividends) | 14,358 | 1970-01-02 | 2026-12-10 | yes: 0 high<low, 0 close outside [low,high], 0 nulls |
| ndx_daily.csv | ^NDX | index (price, no dividends) | 10,379 | 1985-10-01 | 2026-12-10 | yes: 0 high<low, 0 close outside range, 0 nulls |
| gc_daily.csv | GC=F | COMEX gold, continuous front month | 6,597 | 2000-08-30 | 2026-12-11 | NO: 1 high<low, 430 closes outside [low,high] |
| eurusd_daily.csv | EURUSD=X | FX spot | 5,976 | 2003-12-01 | 2026-12-11 | 0 high<low, 133 closes outside range |

Yahoo reports ^GSPC's first trade as 1927-12-30 but the endpoint returns data from 1970-01-02.
GC=F is a continuous futures series; Yahoo does not publish its roll convention, so the roll dates are
unknown and the series is a chain of front-month contracts, not a spot price.

## Validation against series we already trust

| comparison | overlap | return corr | mean abs diff | median | p95 | worst day |
|---|---|---|---|---|---|---|
| ^NDX vs FRED NASDAQ100 | 10,312 sessions 1986-01-03 to 2026-12-09 | 0.993333 | 3.71bp | 0.00bp | 14.19bp | 1997-08-18: Yahoo +1.196% vs FRED -1.268%, 246.4bp |
| ^GSPC vs FRED SP500 | 2,511 sessions 2016-12-13 to 2026-12-09 | 0.999995 | 0.01bp | 0.00bp | 0.00bp | 2021-08-12: +0.415% vs +0.295%, 11.9bp |
| EURUSD=X vs FRED DEXUSEU | 5,736 sessions 2003-12-02 to 2026-12-04 | 0.395242 | 44.59bp | 31.08bp | 125.78bp | 2008-12-08: +17.308% vs +2.276%, 1,503.2bp |
| GC=F vs anything trusted | none available | - | - | - | - | - |

Levels agree in all three: median level ratio 1.000000 for NDX and SPX, 1.000155 for EURUSD. So the
differences are in the bars, not in the instrument.

## Verdicts

SPX: PASS. Correlation 0.999995 on 2,511 sessions, mean absolute difference of one hundredth of a basis
point, worst day 11.9bp, clean OHLC. Usable.

NDX: PASS on the aggregate, with a defect. Correlation 0.9933 and 3.71bp mean difference, but 119 days
disagree by more than 100bp (312 above 50bp, 453 above 25bp), and they cluster in adjacent-day pairs:
1986-11-17/18, 1995-07-19/20, 2001-09-26/27, and long runs through 2003, 2004 and early 2005. A pair of
adjacent days with opposite offsets is a one-day timestamp misalignment between the two sources, not
random noise. The aggregate statistic hides it and the day-level check finds it. Usable for replication,
not as a primary, and it is the same price history this programme has already read, so it is not a fresh
sample whatever the vendor.

GC=F: NOT USABLE. No trusted gold series exists to validate against, and the tape fails its own internal
check: 430 of 6,597 rows have a close outside that row's high-low range and one row has high below low.
That is 6.5% of rows internally inconsistent, which breaks any range-based family before it starts.

EURUSD=X: FAILS. Correlation of daily returns 0.395, mean absolute difference 44.6bp, and a single day
where Yahoo shows +17.3% against FRED's +2.3%. Levels agree to 0.02%, so this is a bar-timing and
bad-print problem, not a different instrument. It does not get used; FRED DEXUSEU remains the FX tape of
record.

## What this leaves

One fresh, validated, clean tape: S&P 500 from 1970, 14,358 sessions, with OHLC. That is the instrument
this programme has never touched, and it is the only one where a result would be a first read.
Nasdaq 100 is validated but not fresh. Gold has no usable source tonight. EURUSD from Yahoo is rejected
and FRED's is already read.

To fix gold: a spot benchmark with a published methodology (LBMA, blocked from here) or his MT5 XAUUSD
export. To fix the NDX freshness: nothing, the sample is the sample.
