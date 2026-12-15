# The price data

The programme used one-minute bar quotes from HistData.com, a public vendor, downloaded as annual
archives and converted to the timeframes the rules trade.

## What the panel contains

Thirteen instruments, 2010 to 2025, one annual zip per instrument-year, 208 files, about 683 MB.

Discovery instruments (used for every search): EURUSD, GBPUSD, USDJPY, XAUUSD, NSXUSD.

Unseen instruments (used once, rules frozen): SPXUSD, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY,
and GRXEUR, which is excluded from every pooled figure because its file contains a scale break on 15
June 2020.

Effective starts: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010,
so 2010 holds 208 H4 bars rather than a full year. Gold before March 2009 is not available at this
vendor at all.

## Why it is not committed here

It is public vendor data that anyone can download, it is 683 MB, and git is the wrong place for it.
What is committed instead is everything needed to fetch it and to check that your copy is the one the
programme used.

## How to rebuild it

1. Download the annual one-minute archives for the thirteen instruments above, 2010 to 2025, from
   HistData.com.
2. Verify each file against `MANIFEST.sha256` in this directory, which lists the 208 archives with
   their sha256 and byte size.
3. Run `fetch_hist.py`, which converts each archive to the working layout: HistData stamps are New
   York local time and are converted to Europe/London, rows are sorted, and duplicate timestamps are
   dropped.
4. Resample to H4 and M30 with the open taken from the first minute of the period and the close from
   the last.

The manifest and the fetch script are added to this directory with the panel's own commit. Until they
land, the instrument list above is the specification and a download cannot be checked against a hash.
