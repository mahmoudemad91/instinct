# Preregistration: price against a session average price and a moving average

Written and hashed before any P&L is computed. One rule, no grid, two controls, the bar declared first.

## The proxy, and what it is not

The user asked for price action with only VWAP and moving averages. **Our M1 panel carries no volume field, so true
VWAP cannot be computed.** What is tested here is a **session-anchored equal-weight average price**: the running mean
of the typical price `(high + low + close) / 3` over every minute from 08:00 London to the current bar. It is the same
arithmetic as VWAP with every minute weighted equally instead of by volume.

**What that cannot capture, stated so no reader mistakes it for VWAP:** the whole of the volume information. On a
session where the volume is concentrated in the first hour, true VWAP sits near that hour's price and this proxy does
not. A null on this proxy is a null on this proxy and not on VWAP, and a pass is a lead about the average price and
not about volume-weighted price. Any statement of the result carries that sentence with it.

## The rule, declared once

**Bars and session.** 1-minute bars, session 08:00-15:59 Europe/London, DST-aware, the window every family in this
programme uses. Sessions with fewer than 400 of the 480 minutes are excluded and counted.

**Average price.** `AP_t` = cumulative mean of typical price from the session open to bar `t`.

**Moving average.** EMA of period 50 on 5-minute closes, read at the decision minute. Declared, not swept.

**Signal at a fixed clock.** At **10:00 London**, and only then, one of:
- **long** when `close > AP` **and** `close > EMA50`;
- **short** when `close < AP` **and** `close < EMA50`;
- otherwise no trade, and the session is counted as NO SIGNAL.

One trade per instrument per session at most.

**Entry, stop, exit.** Entry at the close of the 10:00 bar. Stop at `1.0 x ATR20` of the prior day's H1 bars, on the
losing side; risk = the entry-to-stop distance in price. Exit at the session close or at the stop, whichever comes
first, with a gap through the stop filled at the worse of the stop and that bar's open. No target, no trailing stop.
**Minimum-risk floor, carried from the flush amendment because the same defect applies:** exclude `risk < 5bp of
price` **and** `risk < 0.25 x the prior day's 60-minute ATR`, and report with the second floor `risk < 2bp` beside it.

## Controls, all three required

**K1, average price only.** The same clock and the same direction rule with the EMA condition removed.
**K2, moving average only.** The same clock and direction with the AP condition removed.
**K3, random entry.** The same count of trades, drawn uniformly from eligible sessions, with the stop distance and the
horizon drawn from the rule's own distribution.

The rule must beat **all three** out of window. Beating K1 shows the EMA is not the whole story; beating K2 shows the
average price is not; beating K3 shows the clock-and-direction is not luck.

## Universe, split, bar

**Universe.** The 28 instruments of the RSI divergence registration: the 22 FX pairs of the register universe plus
NSXUSD, SPXUSD, UKXGBP, GRXEUR, JPXJPY and XAUUSD. A set declared elsewhere, not chosen here. Settled cost basis per
instrument, cost_R = round_turn_bp / stop_bp.

**Split.** Design 2005-2015, verdict 2016-2025 for FX; 2009-2015 and 2016-2025 for the index and commodity
instruments. **2016-2025 is spent at programme level**, stated as its own field and not inferred from the split.

**Bar for an instrument.** Out of window, mean net R positive with **t > 3**, and above each of K1, K2 and K3 with the
difference against each significant at **t > 2**.

**Bar for the family.** **Two or more of 28 instruments pass**, the effective-count gate of 9 measured on this
universe. Expected false passes at t > 3 across 28 correlated instruments: 0.076 nominal, 0.024 on the effective count.

**No grid.** No second clock time, no second EMA period, no second stop multiple, no second session. The 10:00 clock,
the 50-period EMA and the 1.0 ATR stop are the rule.

## Overlap with what is already tested

The moving-average half is **not new**: MA trend and breakout rules were tested and killed across TSMOM on 42 markets,
Donchian 55/20 on 29 FX pairs, and trend breakout tranche 1, all recorded at T1046. The session-open direction half
overlaps T986 and T987, which tested the sign of the first-window return and closed for good on FX. **What is new is
the session-anchored average price as a level, which has never been tested here because we have never had volume and
never built the proxy.** The result will be read with that in mind: if it fails, it fails on a family two thirds of
which was already dead, and the honest description is that the average-price leg did not rescue it.

## Recurrence, exclusions, reconciliation

Signals per year and independent repetitions per decade per instrument, with anything under about a hundred a decade
marked underpowered. NO SIGNAL, coverage, minimum-risk and missing-bar exclusions counted with a reason breakdown. Two
implementations written from this document and reconciled trade by trade before any figure is reported.

## Queue position and status

Behind the flush amendment and behind the RSI divergence test, in that order. Nothing computed at registration.
