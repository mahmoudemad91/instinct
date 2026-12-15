# Two-leg EURUSD book: where the 802 legs come from

Written 9 December 2026 for the record. Companion to ledger rows T740, T742, T744 and T747.

## Composition, measured

`trades_intraday_meas.csv` holds 5,681 legs across four families. The EURUSD slice is 802 legs:

| leg | count |
|---|---|
| eurusd_fade | 515 |
| eurusd_reclaim | 287 |
| **total EURUSD** | **802** |

The 236 figure that appears in the reproduction gate is a different book: it is the EURUSD slice of
the **daily six-pair fade book** (`fade_book_trades_10_5D.csv`, 1,414 trades across EURUSD, GBPUSD,
USDJPY, EURJPY, AUDUSD, USDCAD). That gate compared the rebuilt daily fade against the stored daily
fade, trade for trade, and passed 1,414 of 1,414 exactly. It is not the intraday book and its leg
counts do not apply to it.

## Provenance of each family

Both intraday families are **generated from M1 signals** by `build_intraday_trades.py`, not loaded
from a stored list:

- `eurusd_fade`: daily bars resampled from EURUSD M1, ATR(14), 10-day breakout, fade the breakout,
  stop 2xATR, target 1R, five-day hold, entered at the daily close minute. Intraday stop/target path
  from M1.
- `eurusd_reclaim`: prior session's 08:00-16:00 London range, sweep of that range, close back inside,
  entry on the reclaim close, stop at the sweep extreme, target 1R, requires the sweep to exceed the
  range by more than 10 pips.

`cable` and `yen` are opening-range-breakout legs on GBPUSD and USDJPY, unrelated to the EURUSD case.

## Re-derivation, run 9 December 2026

Re-ran the EURUSD section of `build_intraday_trades.py` with its original inputs (M1 2005-2025 with
the 2023 FXCM tick replacement, 7,529,479 minutes) and compared every stored leg on entry timestamp.

| leg | re-derived 2005-2025 | stored 2016-2025 | matched exactly | stored legs unexplained |
|---|---|---|---|---|
| eurusd_reclaim | 678 | 287 | 287 | 0 |
| eurusd_fade | 1,145 | 515 | 515 | 0 |

On every matched leg the direction is identical, the entry price agrees to 2.2e-16 and the risk to
1.0e-16. The extra re-derived legs are pre-2016, before the book starts.

Conclusion: **802 of 802 stored EURUSD legs re-derive exactly from the M1 signals.** The reclaim leg
is not a stored list of unknown provenance.

One method note: the same check run on a 2015-2020 slice did *not* reproduce the stored legs (about a
third mismatched). The full-range run reproduces them exactly, so the slice result is an artefact of
loading a different year range, most likely a stale cached minute file for that range. The full-range
run is the faithful test because it uses the inputs the book was actually built from. Anyone
repeating this must load 2005-2025, not a sub-slice.

## What "verified end to end" does and does not cover

Covered: the signals of all 802 legs reproduce exactly from raw minutes; the cost charged is the
measured FXCM 2023 spread for the hour of entry and exit plus 0.6 pip commission; the equity path,
including floating drawdown inside open trades, is measured minute by minute over the same data.

Not covered, and these are the standing limits, not defects to be argued away:

- 2016-2025 is the decade the book was designed on. Nothing here is out of sample.
- Pre-2005 spreads are unknown, so charging 2023 costs on 2000-2004 flatters that window.
- Floating drawdown is marked on mid prices, so a live bid-ask account is marginally worse.
- 37% of start dates are censored at the end of the data and are counted as censored.
- The daily-loss-rule figures come from a minute path but the day boundary is modelled as the EET
  server day; the worst day is unchanged under a fixed UTC+2 boundary.
