# Preregistration: the flush-magnitude reversal

Written and hashed before any P&L is computed. Nothing below is chosen after seeing a result.

## Why this runs at all, and the override that allows it

The sign-of-the-first-move reversal was tested and closed: 396 cells on 22 FX pairs, T986 and T987, closed for good;
and the same shape on six index and commodity instruments, T978 and T984, where four of five instruments fail net.
The standing rule is that a family which comes back negative is stopped rather than refined.

**The user overrode that rule for this one test, in his own words, Telegram 107984573 at 18:42 on 12 December 2026,
answering the direct question of whether to run the magnitude variant anyway. The override is his decision, recorded
as his, and it does not generalise: it applies to this family, once, on the instruments and cost basis below.**

It also counts as a further look in the programme count. The session-open reversal on these instruments has now been
read three times, so nothing in this result can be described as out of sample at programme level, whatever the split.

## The object

Session 08:00-15:59 Europe/London, DST-aware, the same window the frozen cell uses. Instruments: the six the
intraday momentum family already carries minute data for, NSXUSD, SPXUSD, UKXGBP, GRXEUR, JPXJPY and XAUUSD.
No instrument is added and none is dropped. Cost basis: the settled basis already used on those instruments, the
round turn that family charged, applied per trade; a cell whose cost exceeds its gross is marked cost-dominated and
is neither a pass nor a fail.

**The flush.** Over the first `w1` minutes of the session, `w1` in {30, 60, 120}, the return from the session open
to the close of that window is negative. Its magnitude must clear a threshold, defined two ways so that the result
must survive both:

- **T-ATR**: the drop is at least `k` times the prior day's 60-minute ATR, `k` in {0.5, 1.0, 1.5}.
- **T-PCT**: the drop is at or below the 10th percentile of the trailing 250-session distribution of that same
  `w1` return, computed only from sessions that closed before the current one.

**Entry.** Two arms, both declared:
- **A, magnitude only**: entry at the close of the `w1` window on a flush session. This is the pure test of whether
  the magnitude condition adds anything the sign condition did not.
- **B, with confirmation**: entry on the first bar after the flush window that closes back above
  `flush_low + 0.25 * (flush_open - flush_low)`, where `flush_low` is the lowest low inside the flush window. If no
  such bar prints before the session close, the session is a NOENTRY and is counted as an excluded candidate.

**Stop and exit.** Stop at `flush_low`, so `risk = entry - flush_low` and R is denominated by that distance. Exit at
the session close or at the stop, whichever comes first, with a gap through the stop filled at the worse of the stop
and that bar's open. If `risk <= 0` the session is NORISK and is excluded. No target, no trailing stop.

## Grid

3 windows x 3 thresholds x 2 threshold definitions x 2 arms = 36 cells per instrument, **216 cells** across the six
instruments. One cell per (instrument, w1, k, definition, arm).

## Declarations before computing

**Split.** Design 2009-2015, verdict 2016-2025, the split this family's own instruments allow. **2016-2025 is spent
at programme level** and this is a third read of the same idea on the same instruments; both facts are stated so
neither is inferred from the other.

**Bar, and it is deliberately harder than a cell count.** An instrument passes only if at least one `(w1, k)` cell
clears t > 3 out of window with net positive **in both threshold definitions**, that is T-ATR and T-PCT, at the same
window. The family passes at **two or more of the six instruments**, the same effective-count gate the universe test
used. The count of individual cells clearing is reported as a descriptive number and is not the bar.

**Expected false passes.** 216 cells at two-sided p 0.0027 gives 0.58 expected by chance before the
double-definition requirement, which cuts it substantially because the two definitions select overlapping sessions.
The cell count is therefore reported against 0.58 and not treated as a finding on its own.

**Recurrence.** Flush sessions per instrument per decade are reported with every cell. A cell below a hundred
independent repetitions a decade is marked underpowered regardless of its numbers.

**Exclusions.** NOENTRY, NORISK, half sessions and missing bars are counted per cell with a reason breakdown, and
a cell that excludes more than a fifth of its candidates is reported with that share beside its result.

**Second implementation.** The rule is built once from this specification and once again independently, and the two
are reconciled trade by trade before any figure is reported. An engine disagreement means the result is not ready.

**Stop rule.** If the family fails, it is closed on this definition and not refined further, and the user's override
is spent: it authorised one test, not a search.

## Status

Nothing computed at the time of this registration.
