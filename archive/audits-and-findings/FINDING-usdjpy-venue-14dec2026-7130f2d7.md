# USDJPY venue check: his broker ticks against the vendor archive

14 December 2026. Internal.

## What was used

Two MT5 tick exports, tab separated, columns DATE TIME BID ASK LAST VOLUME FLAGS. LAST and VOLUME are empty in every row of both.

| file | rows | size | called below |
|---|---|---|---|
| USDJPY_202612070005_202612111245-305fc175.csv | 251,171 | 11.2 MB | sparse |
| USDJPY_202612070005_202612111245-b96386b0.csv | 478,309 | 20.7 MB | dense |

Window 2026.12.07 00:05:01 to 2026.12.11 12:45:41 server time, which is Sunday 22:05 to Friday 10:45 London. One pip is 0.01 JPY, and the quote grid is 0.001, a tenth of a pip.

The server clock is GMT+2, so London time is server time minus two hours. Three separate checks agree. The 9 December FOMC burst falls at 19:37 to 19:56 London in both files. The 10 December US data release falls at 13:30 London in both. The daily rollover shows as an 8 to 13 pip spread with a tick gap of up to 14 minutes at 22:00 London in both. If the server were GMT+3 every one of those would land an hour late, so the offset is settled.

## 1. The duplicate: two different price feeds, not two pulls of one

- Timestamp overlap is essentially nil. 419 timestamps are shared, 0.17 percent of the sparse file's 250,996 and 0.09 percent of the dense file's 478,303.
- Where timestamps do coincide the quotes are not the same. Of 272 comparable records, none has an identical bid and ask. The dense file's bid sits a median 0.4 pip below the sparse file's and its ask 0.2 pip below, so it is not the same series with more samples.
- The row gap is in the record structure. The sparse file is 168,651 two-sided quotes (67 percent of rows), 41,094 bid-only, 40,247 ask-only and 1,179 records carrying only the buy and sell flags with no price. The dense file is 367,526 two-sided (77 percent), 56,418 bid-only and 54,365 ask-only, and no trade records at all.
- The spread regimes differ by construction. Sparse: median 0.1 pip, 12.2 percent of quotes at exactly zero, 0.26 bp of price on average. Dense: median 0.3 pip, never zero, 0.37 bp.
- They are the same market on the same clock. One-minute mid returns correlate 0.991, the mid sits a near-constant 0.3 pip apart (interquartile range 0.25 to 0.35), and both show the same event bursts, the same rollover and the same daily shape.

So this is not a filter, not a tick-aggregation setting, and not a second pull of one series. It is two price feeds for one symbol on one broker clock, which means two accounts or two server configurations, exported one after the other (the dense file was written at 10:29 on 13 December and the sparse at 12:33).

Which is authoritative: for the levels either one, because they agree. For the spread, the one attached to the account he actually trades, and that is not in the files. Until he says which account each export came from, use the dense file's spread as the execution cost. It is the wider of the two, and a transfer question should be tested against the worse of two plausible costs.

## 2. His spread, measured

Basis: every tick where both bid and ask are present, so the spread is observed rather than reconstructed. ask minus bid in pips, bucketed by London hour of the day across all five sessions. Hours are London clock.

| London hour | sparse p10 | p50 | p90 | mean | ticks | dense p10 | p50 | p90 | mean | ticks |
|---|---|---|---|---|---|---|---|---|---|---|
| 00 | 0.1 | 0.2 | 0.8 | 0.33 | 9210 | 0.3 | 0.5 | 1.1 | 0.61 | 19972 |
| 01 | 0.0 | 0.1 | 0.6 | 0.22 | 11441 | 0.3 | 0.3 | 0.9 | 0.45 | 28207 |
| 02 | 0.0 | 0.1 | 0.7 | 0.24 | 7787 | 0.3 | 0.3 | 0.8 | 0.41 | 17322 |
| 03 | 0.0 | 0.1 | 0.7 | 0.26 | 6229 | 0.3 | 0.3 | 0.8 | 0.41 | 13461 |
| 04 | 0.0 | 0.1 | 0.8 | 0.28 | 5180 | 0.3 | 0.3 | 1.0 | 0.50 | 10588 |
| 05 | 0.0 | 0.3 | 0.8 | 0.37 | 5764 | 0.3 | 0.5 | 1.1 | 0.57 | 11574 |
| 06 | 0.1 | 0.3 | 0.8 | 0.36 | 6832 | 0.3 | 0.6 | 1.1 | 0.61 | 14569 |
| 07 | 0.0 | 0.1 | 0.5 | 0.21 | 9469 | 0.3 | 0.3 | 0.7 | 0.41 | 20894 |
| 08 | 0.0 | 0.1 | 0.6 | 0.22 | 11140 | 0.3 | 0.3 | 0.9 | 0.44 | 25653 |
| 09 | 0.0 | 0.1 | 0.6 | 0.20 | 9190 | 0.3 | 0.3 | 0.8 | 0.42 | 20598 |
| 10 | 0.0 | 0.1 | 0.5 | 0.20 | 7925 | 0.3 | 0.3 | 0.8 | 0.42 | 17879 |
| 11 | 0.0 | 0.1 | 0.6 | 0.23 | 5292 | 0.3 | 0.3 | 0.9 | 0.45 | 11406 |
| 12 | 0.0 | 0.1 | 0.6 | 0.24 | 5616 | 0.2 | 0.5 | 0.9 | 0.52 | 11414 |
| 13 | 0.0 | 0.1 | 0.6 | 0.27 | 7735 | 0.2 | 0.4 | 0.9 | 0.54 | 16800 |
| 14 | 0.0 | 0.1 | 0.6 | 0.23 | 9339 | 0.2 | 0.5 | 0.9 | 0.52 | 21027 |
| 15 | 0.0 | 0.1 | 0.6 | 0.23 | 9424 | 0.2 | 0.5 | 0.9 | 0.53 | 20975 |
| 16 | 0.0 | 0.1 | 0.6 | 0.23 | 7740 | 0.2 | 0.5 | 0.9 | 0.51 | 16543 |
| 17 | 0.0 | 0.1 | 0.7 | 0.25 | 5537 | 0.2 | 0.5 | 1.0 | 0.56 | 11321 |
| 18 | 0.0 | 0.1 | 0.7 | 0.32 | 5152 | 0.2 | 0.5 | 1.0 | 0.58 | 10688 |
| 19 | 0.1 | 1.2 | 3.3 | 1.50 | 8354 | 0.3 | 0.5 | 1.0 | 0.59 | 18720 |
| 20 | 0.0 | 0.1 | 0.7 | 0.34 | 6235 | 0.3 | 0.5 | 1.0 | 0.57 | 12543 |
| 21 | 0.1 | 0.4 | 1.2 | 0.61 | 3042 | 0.4 | 0.8 | 1.4 | 0.87 | 5417 |
| 22 | 7.5 | 12.3 | 12.7 | 11.11 | 1296 | 7.5 | 11.7 | 13.0 | 10.98 | 3101 |
| 23 | 0.1 | 0.1 | 0.8 | 0.52 | 3722 | 0.4 | 0.4 | 1.1 | 0.87 | 6854 |

Overall, all hours:

| basis | ticks | p10 | median | p90 | p99 | mean | mean in bp of price |
|---|---|---|---|---|---|---|---|
| sparse | 168,651 | 0.0 | 0.1 | 0.7 | 3.7 | 0.41 | 0.26 |
| dense | 367,526 | 0.3 | 0.3 | 0.9 | 2.0 | 0.60 | 0.37 |

Restricted to 09:30 to 15:59 London, the window in which the cell can enter: sparse median 0.1 pip, mean 0.23, p90 0.6. Dense median 0.4, mean 0.50, p90 0.9.

Weighted by time on a one-second grid, which is what a cost model needs if entries are not concentrated in busy moments: sparse 0.71 pip mean, dense 0.87. The gap between the tick-weighted and time-weighted means is the thin evening hours, where the spread is wide and few ticks are printed.

Share of ticks at each spread:

| spread (pips) | sparse file | dense file |
|---|---|---|
| 0.0 | 12.21% | 0.00% |
| 0.1 | 41.91% | 0.00% |
| 0.2 | 6.55% | 3.92% |
| 0.3 | 6.88% | 46.64% |
| 0.4 | 6.72% | 7.20% |
| 0.5 | 5.76% | 6.35% |
| 0.6 | 8.50% | 6.46% |
| 0.7 | 3.36% | 6.17% |
| 0.8 | 3.75% | 5.85% |
| 0.9 | 0.00% | 8.70% |
| 1.0 | 0.19% | 4.00% |
| 1.1-1.5 | 1.26% | 3.61% |
| 1.6-2.0 | 0.04% | 0.10% |
| 2.1-3.0 | 0.29% | 0.05% |
| over 3.0 | 2.59% | 0.96% |

Two rows of the hourly table to read with care. The 22:00 hour is the daily rollover: the spread goes to 8 to 13 pips, and between 21:50 and 23:00 London the feeds print 12 to 29 minutes of nothing in the sparse file and 19 to 35 minutes in the dense one, in 3 to 15 separate gaps, the longest single gap 14 minutes and 20 minutes respectively. That hour is not tradeable and should not sit in any cost average. The 19:00 hour in the sparse file is one event, the 9 December FOMC press conference, and the median 1.2 pips there is that hour and not a daily pattern.

What this replaces in the cost model: the modelled spread component for USDJPY should be 0.26 bp of price (sparse) or 0.37 bp (dense) on average, 0.1 or 0.4 pip at the median. For scale, 5.00 dollars a lot on USDJPY is 0.5 bp of notional, so the commission is the larger of his two costs, not the spread.

## 3. Bars against the vendor archive

This cannot be done for these days, and I am not approximating it. The vendor archive holds no USDJPY minute data for December 2026, so there is no overlap with the 7 to 11 December tick window, not even a partial one, and therefore no shape check on those days either. A like-for-like bar comparison would need a vendor series covering the same five days.

What the ticks do support: one-minute bars build cleanly from both files, 1,440 bars a day on the four full days and 646 on Friday, and every one of the 90 minutes in the 08:00 to 09:30 London range window has ticks on all five days in both files. Empty minutes appear only between 21:00 and 23:00 London (65 minutes in the sparse file, 95 in the dense one), which is the thin post-New-York window and the rollover.

## 4. The opening range and the 16:00 London close on his ticks

Built on the cell's own definition: a 90-minute range from 08:00 to 09:30 London, break window 09:30 to 15:59, exit at the 16:00 London close. Levels are bid prices, which is what an MT5 chart shows. At the median spread mid is 0.05 pip from bid on the sparse feed and 0.15 pip on the dense one.

| day | sparse range (bid) | width | first break | 16:00 close | spread at 16:00 | dense range (bid) | width | first break | 16:00 close | spread at 16:00 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | 160.418 - 160.690 | 27.2 | down 10:07:30 | 160.353 | 0.30 | 160.413 - 160.685 | 27.2 | down 10:07:30 | 160.349 | 0.60 |
| 2026-12-08 | 160.466 - 160.613 | 14.7 | up 11:48:28 | 160.636 | 0.10 | 160.462 - 160.609 | 14.7 | up 11:48:28 | 160.632 | 0.50 |
| 2026-12-09 | 161.095 - 161.250 | 15.5 | up 10:12:47 | 161.169 | 0.10 | 161.091 - 161.245 | 15.4 | up 10:09:45 | 161.164 | 0.30 |
| 2026-12-10 | 161.000 - 161.227 | 22.7 | up 13:00:30 | 161.715 | 0.10 | 160.995 - 161.223 | 22.8 | up 13:00:30 | 161.711 | 0.30 |
| 2026-12-11 | 160.965 - 161.241 | 27.6 | up 10:02:26 | no data | - | 160.959 - 161.237 | 27.8 | up 10:02:24 | no data | - |

Reading it:

- The two feeds put the range edges within 0.4 to 0.6 pip of each other every day, and the 16:00 close within 0.4 pip. They agree on break direction and on the minute of the first break on four of the five days. On 9 December they disagree by three minutes, 10:12:47 on the sparse feed against 10:09:45 on the dense one, both to the upside.
- Range widths: 27.2, 14.7, 15.5, 22.7 and 27.6 pips. A 0.5 pip feed difference is 2 to 3 percent of the range, so it moves a marginal break by minutes at most, not by a session.
- Friday 11 December has a complete range and a break at 10:02, but no 16:00 close: the export stops at 10:45 London, so the exit price for that session does not exist in the data. Do not quote a Friday close.

## 5. Tick quality

| | sparse | dense |
|---|---|---|
| ticks per minute, median | 38 | 64 |
| ticks per minute, mean | 38.5 | 73.3 |
| minutes with no tick | 65 | 95 |
| gaps over 60 s outside 21:50 to 23:00 London | 4 | 6 |
| largest gap outside that window | 89 s | 90 s |
| gaps over 300 s outside that window | 0 | 0 |
| longest gap in 15:45 to 16:15 London | 11.0 s | 11.1 s |
| dead time between 21:50 and 23:00 London, per day | 12 to 29 min | 19 to 35 min |

Every minute with no tick, and every long gap, sits in the evening window from 21:00 to 23:30 London, the New York close running into the rollover. The stream is continuous through the 16:00 London close on all four days, with no gap longer than 11 seconds in the half hour either side, so the exit price is a real print on both feeds and not a stale quote. By the usual standard this feed is good enough to trade a breakout on: 38 to 73 ticks a minute through the session, sub-second resolution, both sides quoted.

## 6. Does a backtest result transfer to his execution

On the part this data can see, yes, with one caveat that is not small. The two levels the USDJPY opening-range cell actually trades, the range edges and the 16:00 London close, reproduce on his own feeds to within half a pip across all five sessions, his spread is a median 0.1 to 0.3 pip and 0.26 to 0.37 bp of price, and his tick stream is continuous through the entry and exit windows, so a rule tested on a vendor series priced at these levels should fill and exit where the test says it does. The caveat is that the vendor side of that comparison is untested: the archive holds no December 2026 data, so what is measured here is his venue against itself and not the vendor's agreement with it. If the vendor series sits more than a pip or two away from his feed at the range edge, a marginal breakout can fire on one and not the other, and nothing in these two files can tell us whether it does.
