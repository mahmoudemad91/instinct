# The yen leg of the cable + 0.5 x yen book: specification for an MT5 EA

Written 9 December 2026 for handover. Everything below is read off the builder that produced the numbers
in the ladder and chain files, not reconstructed from memory. The builder is `orb_grid.py`, the exit
engine it calls is `exit_engine.py`; both are attached.

## The exact cell

The yen leg is **USDJPY alone**, one cell of a grid of 14 instruments x 3 range widths x 3 exit hours.
The cell is `cell('USDJPY', orb=90, eh=16)`, meaning a 90-minute opening range and a 16:00 London exit.
It is **not GBPJPY**, and it is not an average or a basket across cells. The 0.50 weight in
`cable + 0.50 * yen` is this single cell's daily net R series.

## Rules, as built

- **Pair**: USDJPY.
- **Bar timeframe**: one-minute bars throughout, both for the range and for the path.
- **Session window**: 08:00 to 16:00 Europe/London. Bars outside it are ignored. Days with fewer than
  470 one-minute bars in the window are skipped (that is 98% of the 480 minutes, a data-quality filter).
- **Range**: the high and the low of the first 90 one-minute bars of the session, so **08:00 to 09:30
  London inclusive**. Nothing after 09:30 enters the range.
- **Entry trigger and order type**: two resting **stop orders** placed at 09:30 London, one buy stop at
  the range high, one sell stop at the range low, OCO, one trade a day, no filter of any kind. The first
  one touched fills. The fill price is the range extreme itself, **or the bar's open when the open is
  already beyond the extreme** (a gap through the level fills at the open, not at the level).
  If a single one-minute bar touches both extremes, the side is decided by the bar's open: long if the
  open is at or above the range midpoint, short otherwise. An EA must implement that tie-break exactly,
  because it changes which side is taken on the ambiguous days.
- **Stop**: the opposite extreme of the range. A long is stopped at the range low, a short at the range
  high. So the risk in price is always **the full width of the 90-minute range**, and a stop-out loses
  exactly 1R. The stop is filled at the stop price, or at the bar's open when the open is already through
  it.
- **Target**: none. There is no profit target in this leg.
- **Time exit**: the close of the last one-minute bar before 16:00 London, market order. The position is
  never held past 16:00 London.
- **Cost model used in the study**: 0.60 basis points of price per round turn, charged in R as
  0.60 / (range width in basis points).

## How its risk relates to the cable leg

The book is a daily R series: `cable_daily_R + 0.50 * yen_daily_R`. The 0.50 is applied to the yen leg's
R, so at a stated book risk of f percent per trade the **cable leg risks f and the yen leg risks 0.5f**.
At the 0.80% the user has asked for, that is **0.80% of equity on the cable trade and 0.40% on the USDJPY
trade**. Position size on each leg is that risk divided by the price distance to the stop, which for both
legs is the full width of that leg's own range.

The two legs are the same construction with two differences: cable uses a 60-minute range (08:00-09:00)
and the yen leg uses 90 minutes (08:00-09:30); both enter at the first break, both stop at the opposite
extreme, both exit at the close before 16:00 London.

## Two questions answered directly

**1. GBPJPY alone or a grid?** USDJPY alone, the (90-minute, 16:00) cell. GBPJPY exists in the wider grid
as a separate instrument with its own cells, and it is not part of this book.

**2. Do the pre-2015 source change and the missing 2023 patch touch the rules or only the data?**
Only the data. The rules above are unchanged by either. What they do change, and an EA author should know
it, is the evidence behind the numbers:
- The yen leg loads USDJPY from the HistData minute zips through `m1_lib_fixed.load`, and it does **not**
  receive the FXCM 2023 patch that the cable leg received. Its 2023 row count is 139 sessions against
  about 255 in every neighbouring year, so 2023 is roughly half-present for this leg.
- Coverage before 2012 is thin and effectively absent before 2008: 2008 has 190 sessions, 2009 has 141,
  2010 has 58, 2011 has 24, and 2005 to 2007 produce no sessions at all after the 470-bar filter. From
  2012 onward it is 246 to 257 a year.
- The delivered ladder and chain files start in 2016, so the pre-2015 gap does not touch them, but the
  2023 gap does: in 2023 the blend is mostly the cable leg.

## What an EA does not need from the study

The trailing, partial and 60-minute variants in `exit_engine.py` (V1, V2, V3) are not part of this leg.
Only `g0` is used: stop first, else the clock exit at 16:00.
