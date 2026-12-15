# Preregistration: regular RSI divergence, own construction, with two controls

Written and hashed before any P&L is computed. No parameter in this document is swept, and none is chosen after a
result.

## Why it runs

The user asked for it in his own words: Telegram 108032079 at 18:48 on 12 December 2026, "lets make our own research
and find our edge", answering a direct yes/no on a preregistered regular RSI divergence test with a plain
dip-buying control and an RSI-matched control. That is his decision and it is logged as his.

The programme has no test of divergence of its own. The only RSI-family test in the ledger is RSI(2) on the Nasdaq
daily, rejected at T754. The outside result the literature sweep reports, 0 of 4 on ES hourly and 0 of 16 on four FX
pairs, tested **confirmed regular RSI(14) divergence** and passed nothing, and its author later found its own frozen
control did not match the signal. So the outside evidence is not a refutation and not a confirmation, and it is the
reason this test carries two controls rather than one.

## The object, declared once

**Bars.** H1 built from the M1 panel, no session filter, so the rule is not clock-bound. Bar timestamps in
Europe/London, DST-aware.

**Instruments.** The 22 FX pairs of the register universe, which is a set declared elsewhere and not chosen here,
plus the six index and commodity instruments the intraday family carries: NSXUSD, SPXUSD, UKXGBP, GRXEUR, JPXJPY,
XAUUSD. 28 instruments.

**RSI.** Wilder RSI, period 14, on H1 closes. Declared, not swept.

**Pivot low.** Bar `i` is a pivot low when its low is the lowest of the eleven bars `i-5` to `i+5`. It is **confirmed
at the close of bar `i+5`**, so nothing in the rule uses a bar before it has closed.

**The signal.** A bullish divergence exists when a newly confirmed pivot low has a low **below** the previous
confirmed pivot low, while RSI at the new pivot low is **above** RSI at the previous pivot low. The previous pivot
low is the most recent confirmed pivot low before the current one.

**Entry.** At the close of the confirmation bar, `i+5`.

**Stop and risk.** Stop at the new pivot low. `risk = entry - pivot_low`. Sessions with `risk <= 0` are NORISK and
excluded. Sessions with `risk > 3 x ATR20(H1)` are excluded as degenerate and counted.

**Exit.** The close 24 bars after entry, or the stop, whichever comes first, with a gap through the stop filled at
the worse of the stop and that bar's open. No target, no trailing stop. The horizon is declared at 24 bars and is
not swept, because a divergence is a reversal hypothesis and the honest test is whether the next day reverses, not
which horizon flatters it.

## The two controls, both required

**C1, RSI-matched.** At every bar whose RSI is within 1.0 point of the RSI recorded at that divergence entry, enter
long at the close, with the same stop distance **in ATR units** as the divergence trade it is matched to, and the
same 24-bar horizon. This is the control the outside site's own correction shows is necessary: their frozen control
traded only below RSI 50 while 48 percent of their real signals fired at or above it, which flattered the signal.

**C2, random-entry.** The same number of entries as the divergence arm, drawn uniformly from eligible bars on the
same instrument, with stop distance drawn from the divergence arm's own distribution and the same horizon.

**The divergence arm must beat both controls out of window, not one of them.** Beating C1 alone shows only that RSI
is low; beating C2 alone shows only that the timing is not random. The claim being tested needs both.

## Split and count

**Design 2005-2015, verdict 2016-2025** for the FX pairs; **2009-2015 and 2016-2025** for the six index and commodity
instruments, whose panels do not reach back further. 2016-2025 is spent at programme level, stated here so neither
that fact nor the split is inferred from the other.

**One cell per instrument. No grid.** There is no RSI-period sweep, no pivot-width sweep, no horizon sweep, no
stop-multiple sweep, and no second bar size. That is deliberate: the outside test's failure mode was sixteen
variants, and a family that needs a grid to find a passing cell has not found an edge.

**Bar for an instrument to pass:** out of window, the divergence arm's mean net R is positive with **t > 3**, and it
exceeds the RSI-matched control's mean and the random-entry control's mean **on the same trades and the same
horizon**, with the difference against each control significant at t > 2.

**Bar for the family:** **two or more of the 28 instruments pass**, the effective-count gate used on the universe
test. Expected false passes at t > 3 across 28 correlated instruments: 0.076 nominal, and the effective count for
this universe was measured at 9, so the gate of 2 stands.

**Recurrence, exclusions, second implementation.** Signals per year and independent repetitions per decade are
reported per instrument, and anything under about a hundred per decade is marked underpowered regardless of its
numbers. NORISK, degenerate-risk and missing-bar exclusions are counted per instrument with a reason breakdown. The
rule is built twice from this specification, independently, and reconciled trade by trade before any figure is
reported; a disagreement means the result is not ready.

**Stop rule.** If the family fails it is closed on this definition. No refinement, no second pivot width, no
horizon change, no added instruments.

## Queue position

Behind C11 and behind the flush-magnitude reversal, in that order, both already preregistered.

## Status

Nothing computed at the time of this registration.
