# Spec: the frozen ORB book pointed at NAS100

Written before the run, 9 Dec 2026. Source: the programme's own frozen cable book
(60-minute London-open opening range, entry on first break, stop at the opposite
extreme, time exit), not an external strategy.

## Data
HistData NSXUSD 1-minute bars, 2010-11-14 to 2025-12-31, 5,034,735 bars, 3,391 cash
sessions. Clock: naive archive stamp localised America/New_York, converted to UTC
(no constant). Verified: the last bar of the last Friday prints 21:59 London in both
January and July, so the archive carries DST and the correction is right.
**2005-2009 is not available at minute level from the free source.** The test window
is therefore 15 years and starts after the GFC.

## Mapping, and why
| cable | NAS100 |
|---|---|
| session 08:00-16:00 London | 09:30-16:00 ET = 14:30-21:00 London, all year |
| 60-minute range 08:00-09:00 | 14:30-15:30 London (first 60 minutes of the cash session) |
| entry at the range extreme, or the bar open when worse | identical |
| stop at the opposite extreme | identical |
| exit at 16:00 London, else the stop | exit at 21:00 London (cash close), else the stop |
| one trade per pair per session | one trade per session |

The range is the same 60 minutes of clock; what changes is that it starts at the cash
open instead of the London open, because the cash open is the instrument's own
opening discontinuity. A 30-minute range is run as a second cell because the first
30 minutes carry most of the index's opening volume.
A third cell, the London 08:00-09:00 range on NAS100, is a diagnostic only: it
separates "the hour is what matters" from "the instrument is what matters". It is not
the requested mapping and is not counted as evidence for or against the book.

## Costs
FundingPips NDX100: 1.00 point spread, no commission on indices, 1:20 leverage on the
Standard account during the evaluation phases. cost_R = 1.0 point / risk in points.
This is the current spread and is generous for 2011-2016, when index CFDs were wider,
so the dead verdict below is robust to cost.

## Filter
prior_R = prior session day's range / ATR20 of that range, session day = 18:00 ET to
17:00 ET, days with at least 1,000 bars. Cut 0.9074 unchanged from the programme. On
NAS100 52% of days sit above the cut (cable: 34%), so the filter is not doing the same
thing here, and that is reported rather than tuned.

## Bar
Single-cell |t| 4.3 at M 6,220.
