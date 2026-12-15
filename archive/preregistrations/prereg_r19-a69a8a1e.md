# Pre-registration round 19: pre-FOMC-minutes drift
Written 2026-12-06 before the test was run.

Mechanism: the verified survivor is a pre-announcement drift ahead of the FOMC statement, which we
have decomposed as 38.3 bp of gross return in the 48 hours before the 14:00 ET print, with the
statement hour itself adding nothing reliable. The minutes of each meeting are the second scheduled
Fed information event, released at 14:00 ET exactly three weeks after the meeting. If the effect is
a premium for scheduled Fed information, minutes should show it too, at a smaller size because the
decision is already known. If it is a premium for policy uncertainty specifically, minutes should
show nothing, and that distinction is worth knowing either way.

Events: FOMC minutes release dates taken from the Federal Reserve's own calendar pages
(fomccalendars.htm for 2021-2026, fomchistorical{year}.htm for 2015-2020), about 98 releases.
Rule, identical to the statement trade: long the seven-instrument basket for the 48 hours ending at
the 14:00 ET print on the release day, equal-risk weights from trailing 252-day 48h vol, net of
measured spread plus 1 bp commission. Same discovery/holdout split.
Prediction: positive, t >= 2.0, smaller than the statement effect.
Falsifier: t < 2.0, or negative in either half. If it fails, the combined calendar stays at 8 events
a year and I will say so plainly rather than adding a second event type that does not work.
