# Pre-registration round 22: EIA weekly petroleum report (WTI), the same mechanism with 52 events a year
Written 2026-12-06 before the test was run.

Mechanism under test: the verified edge is a premium for scheduled, dated uncertainty resolution
ahead of the FOMC statement. The EIA weekly petroleum status report is the same shape of event, dated
(every Wednesday 10:30 ET), and it occurs 52 times a year instead of 8. If the premium is for
scheduled uncertainty in general, oil should drift before the EIA release. If it is specific to
monetary policy, it should not.

Events: every Wednesday 2015-2026 with a WTI bar, about 610 of them.
Windows, all measured to the bar stamped 09:00 NY (its close is the 10:00 ET price, 30 minutes before
the release): 48h and 24h before, and 24h and 48h after.
Direction: the inventory surprise is not knowable in advance, so both signs are tested and the null is
computed over the whole grid. Eight specs, WTI only.
Cost: measured WTI spread (9.07 bp median) plus 1 bp commission, one round trip per event.
Prediction: if the premium generalises, one of the pre-release specs clears the max-Sharpe null.
Falsifier: nothing clears the null, or the pre-release windows are indistinguishable from zero while
the post-release windows carry all the action (which would mean it is a reaction, not a premium).
