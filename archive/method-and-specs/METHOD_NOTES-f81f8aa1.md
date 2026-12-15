# Standing checks. Run these before any number leaves the harness.

Cross-reference: the programme's own notes live at systems/METHOD_NOTES.md (search agent). The two
files stay separate, the programme file owns the book's conventions and this one owns the recorder's.
Checks 1a and 1b below are the search agent's and belong in both.

## 1a. Frame test (search agent's form of check 1)
The last Friday bar prints 16:59 New York in both January and July. 17:59 or 15:59 means the archive
is not New York local with DST. Same discriminator as the constant-21:59 test below, stated in the
source clock rather than the target one.

## 1b. Session-window test
A London 08:00-16:00 session is 08:00-16:00Z in January and 07:00-15:00Z in July, 480 bars in both.
Any other pair of windows means the panel is being read in the wrong frame.

## 1. Panel frame: the constant-21:59 test
A one-minute FX panel labelled UTC is not necessarily UTC. Print the last bar of a Friday in
January and in July.
- True UTC: 22:00 in winter, 21:00 in summer (London closes 22:00 wall clock; the last bar starts
  one minute earlier).
- London wall clock mislabelled as UTC: 21:59 in BOTH seasons.
This is one line of code and it would have caught the wall-clock defect on day one. Run it on every
new panel, every time, before the panel is used for anything. It applies to m1_*, m1l_* (wall clock,
defective) and m1u_* (true UTC, correct).
Consequence to remember: on a wall-clock panel, asking a DST-aware London zone for 08:00 gives
07:00 London for the seven months of BST and 08:00 London in winter. The session shifts by an hour
for half the year and not at all for the other half, which no constant offset on the other side can
fit.

## 2. Lookahead
Confirm the entry timestamp is strictly after the bar whose close generates the signal.

## 3. Baseline before rule
When two engines disagree on a sign, check what the baseline is before checking the rule.

## 4. Derived-field provenance
Never report a derived field whose name you have not traced to its formula. bar_extreme_bp read
like slippage and was the break-bar extension.

## 5. Test that can fail
A test that passes on both the broken and the correct object is not a test. verify() replays the
same panel the book was built on, so it proves equivalence to the book and cannot detect a defect
in the book's frame.

## 6. Feed quality: distinct closes per session
Count distinct closes in the London session, not just the flat-bar share. A stepped indicative
quote can show 0% flat bars and still carry only a fraction of the real price path. Reference,
8 December 08:00-09:00: Yahoo GBPUSD 1m 100% flat, 148-241 distinct closes per 8-hour session;
Yahoo GBPUSD 5m 0.5% flat; Dukascopy GBPUSD ticks 8,230 ticks, 60/60 bars, 48 distinct closes in
one hour.

## 7. Feed clock: the session-shape test
Before trusting any feed's clock, fetch a busy hour and a quiet hour from the same day and compare
tick counts and ranges. Dukascopy GBPUSD 8 December 2026: 08h UTC 8,230 ticks over 17.3 pips, 03h
UTC 3,609 ticks over 5.8 pips. That is the London open shape. If the file were labelled in a server
clock two hours off, the busy file would be 06h and the quiet one 05h. Use this together with the
constant-21:59 test: one catches a bar panel stamped in the wrong frame, the other catches a feed
named in the wrong frame.

## 8. Feed provenance in the record
Dukascopy is a different broker's book from the one the user trades. A spread observed there is a
real ECN spread on a real feed, not his venue's spread. Say that wherever the observed spread is
reported. It is still far better than a guessed constant, and the model constant stays beside it as
its own column so the gap between the two is visible over time.

## 9. Partial tape
If a session's hourly files are incomplete, log the session as unmeasured, never partial. A range
computed across a gap in the tape looks like a trade and is not one.

## 10. Busy/quiet test (search agent's numbers, on its panel)
Median hourly range by London hour should peak in the London-New York overlap and be thinnest in the
small hours. Its panel: GBPUSD 08:00 19.5bp against 03:00 7.7bp, 2.53x; USDJPY 16.6 against 10.8,
1.53x. A panel that fails this is misaligned even if it passes checks 1 and 1a. Check 7 does the same
job on the live feed by tick count and range rather than by median bar range.

## 11. Units before arithmetic
Before comparing two cost figures, write the line items of each: spread per leg or round turn,
commission per leg or round turn, slippage, and how many legs. Then check the unit of every
conversion constant. A point used where a pip belongs is a silent factor of ten, and it reads as a
finding rather than a mistake: 0.00001 against 0.0001 turned "the model over-charges sixfold" into
"the observed cost is above the model". One pip is 0.0001 on cable and 0.01 on the yen pairs; a
point is a tenth of that.

## 12. Minimum acceptable tape (written 11 Dec 2026, on Main's instruction)

Ticks are not the requirement. The requirement is a tape good enough to place an entry at a level and
to know which of the stop or the exit came first.

A forward row is MEASURED only if its tape answers both questions:
1. WHERE THE ENTRY FILLED. The tape must contain a print at or beyond the trigger level, with a
   timestamp, so the fill price and the fill time are facts and not the model's assumption. A tape
   that only supplies a bar open cannot say whether the level was touched before or after the bar
   opened.
2. WHICH CAME FIRST. The tape must contain the print at or beyond the stop, or the bar open at the
   clock-exit instant. A session where both the stop and the exit sit inside one bar and the tape has
   no intrabar detail is still measured, but the row carries ambiguity=1 and the resolution is stated
   as a CONVENTION (stop first, the conservative reading), never as a fact.

A substitute feed becomes a MEASURED feed only after it is validated against the tick tape on the
sessions we hold. The validation is a published number, not an opinion: the share of trigger minutes
where the substitute reproduces the break, and the deviation of the trigger bar's high, low and close
from the tick-derived bar. A feed that fails stays a substitute and says so on every row.

Never: fill a measured row from an unvalidated feed; backfill a substitute day into the measured line
later; mark a row measured when its tape was incomplete. A day that fails these tests is UNMEASURED,
which is a different thing from quiet.

## 13. Yahoo one-minute validated against the tick tape, 8 December 2026 (11 Dec 2026)

Test as Main required: the same day, same rule, two tapes. Tick hours held on 8 Dec: GBPUSD 08-17
(complete session), GBPJPY 08-15 (missing 16), USDJPY 09,10,16.

TRIGGER BAR AND BREAK
  GBPUSD  08-09 range ticks 1.29988/1.29815 vs yahoo 1.29993/1.29826 -> high -0.54p, low -1.13p
  GBPJPY  08-09 range ticks 208.673/208.395 vs yahoo 208.670/208.394 -> high +0.30p, low +0.10p
  Yahoo GBPUSD=X one-minute is 100% FLAT (open=high=low=close) for all 8,889 bars of the 3-11 Dec
  window. GBPJPY flat 0.3%, USDJPY flat 0.1%.

SAME TRADE, TWO TAPES
  GBPUSD  ticks: entry 1.29988 at 10:16 (no gap), stop 1.29815 hit 12:18, gross -1.0000R
          yahoo: entry 1.29997 at 10:16 (PHANTOM gap entry, 0.31bp above the level),
                 stop 1.29826 hit 12:19, gross -1.08896R
  GBPJPY  ticks: entry 208.673 at 10:07, stop 208.395, exit 208.983, gross +1.1151R
          yahoo: entry 208.670 at 10:07, stop 208.394, exit 208.983, gross +1.1341R

VERDICT
  GBPJPY: PASSES as a substitute. Same break minute, level within 0.3 pips, same exit price, gross
  within 0.02R.
  GBPUSD: FAILS. A flat series cannot supply an intrabar extreme, so (a) the range is 0.46bp too
  narrow, (b) the stop sits 1.1 pips closer, (c) the entry test uses the bar high while the fill uses
  the bar open, so it invents a gap entry that the tick tape does not have. The three errors all push
  the same way: tighter stop, earlier stop-out, worse R. Cost on this one trade: 0.089R, and it is
  biased, not noise.
  USDJPY: UNTESTED. The range hour 08 is not cached, so no comparison exists. Stays a substitute.

CONSEQUENCE FOR THE RECORD: the two 8 Dec rows are yahoo-1m and already carry
"unmeasured: no reachable bid/ask source". The cable row's entry is now known to be fabricated
(gap_entry=1 where the tick tape shows none). Neither row is measured and neither may be counted as
such; the cable row should be read as a substitute artifact, not a loss.

## 14. Preregistration, hash record (11 Dec 2026)

File: /downloads/harness/PREREGISTRATION.md, 4,904 bytes.
SHA-256: 16b748d885691e56f8d735b43022b3d1dd4088ba28324cb3b89f7429e9ec9221
Written and hashed 11 Dec 2026 at 07:56 EET, when forwardA_arms_log.csv did not exist and no arm
had a single row. That is the whole point of the hash: it shows the document predates the first row.

A change to this file is a NEW file with its own hash. The old one stays in place, labelled
superseded with its date. It is never edited. Every report that touches an arm carries the hash of
the version in force.

## 15. Close-only tape and the reversion books A, B, C (11 Dec 2026)

Main's instruction was that the ambiguity rule applies to the reversion books too, because their
cache is close-only. I checked before writing the rule, and it does not bite: reversion.py trades the
daily close at 22:00 UTC, built from the 21:00 hourly bar, and exits at a later close. There is no
stop and no target, so nothing is ever resolved inside a bar and there is no stop-first convention to
state. The code already refuses to evaluate a session whose 21:00 bar is missing or still forming,
which is the failure mode a close-only tape actually has.

So the label that applies is not ambiguity=1. It is: tape is close-only, the price is the settled
21:00 UTC bar close, and a wick is invisible by construction. That label belongs in the weekly
reversion report, not in the book: A, B and C are frozen and are not being edited to carry a column.

The general rule that does follow, and now applies to every book: a limitation of the tape that could
change a row's outcome is stated on the row or in the report that carries the row. An invisible blind
spot invites a conclusion the data cannot support.

## 16. No new feed without a flat-bar share (11 Dec 2026)

No feed enters the record without (a) its zero-range share and its flat-bar share on the same
instrument and hours as the tick tape, (b) a same-instrument comparison against that tape, and (c) a
line in SWEEP_FEEDS.md beside the feed's first row. The sweep is re-run whenever a feed is added or a
feed's numbers change, and the result is written before the first row from that feed is accepted.

Rejection threshold: zero-range share above 15% of bars, or above 5x the tick tape's share for the
same instrument and hours, whichever is lower. Rejected means refused, not marked as a substitute.

Enforced in code: forwardA.py now carries FLAT_MAX_PCT = 15.0 and writes feed_zero_range_pct on every
row beside feed_flat_pct, and data_ok is 0 when either exceeds the cap. The previous cap was 50%,
which is how a 100%-flat cable series stayed merely "unmeasured" instead of being refused.

The EURUSD 5m series sits at 9.6% zero-range, the highest live feed in the programme and inside the
cap by five points. It gets compared against a tick tape the first time one covers those hours, and
the threshold moves to whatever that comparison says.

## 17. A guard that cannot fire is worse than no guard (11 Dec 2026, Main's point)

Before trusting a rejection rule, state what input it is meant to refuse, and check that it actually
refuses it. A threshold that no realistic input can cross is not a loose threshold, it is no
threshold, and its presence is read as protection.

The 50% flat-bar cap was that: a series can be entirely flat (100%) and still pass, so the cap could
never refuse the thing it existed to refuse. The same shape as a condition applied identically to a
cell and its control: present, plausible, and unable to fire.

Enforced now by check_flatguard.py in dryrun/: a 100%-flat session must produce data_ok 0, a clean
session must produce data_ok 1, and the two must disagree. A future change to FLAT_MAX_PCT that
breaks the refusal fails that check rather than passing quietly.

Writing that check found the defect a second time, one layer down. The 15% cap was applied after the
range and the session were formed, so a feed that is flat from the first bar never reached it: it
returned "zero-width range" with NO flat measure on the row, and the refusal reason named the range
instead of the feed. A feed that is 100% flat is exactly the input the guard exists to refuse, and it
was the one input that skipped the guard. Fixed: the flat and zero-range shares are now computed over
the whole construction window before any early return, they land on every row including a refused
one, and the note says "feed refused: 100.0% of bars have no range (limit 15.0%)".

Lesson, stated generally: test the guard against the worst input it is meant to refuse, not against a
merely bad one. A merely bad input reaches the guard; the worst input is the one that takes a path
around it.

## 18. The five-minute line, declared before its first row (11 Dec 2026)

Reason, in one line: HistData's 2026 M1 file is not issued until early January, the tick feed has not
completed a session in four days, and a record that does not exist cannot be read.

What it is. The same thirteen rules on a Yahoo five-minute tape, written by line5m.py to its own file,
forwardA_5m_log.csv. 767 rows, 13 labels over 10 distinct trade sets x 59 weekday sessions,
2026-09-21 to 2026-12-10: every weekday in that window, none missing.
What it is not. It is not the tick line and never becomes it. Ticks measure what a fill would have
got; this measures where the price went and assumes the cost. Every row carries feed=yahoo-5m and
bar_sec=300. The two lines are reported side by side and are never pooled, summed or reconciled into
one figure. Where a session exists on both, both are shown.

### The construction change, and why it is a unit change

The frozen book requires 45 of 60 range bars: 75% coverage, written in one-minute bars because the
tape was one-minute. On a five-minute tape the same window is 12 bars and the same 75% is 9.
forwardA.construct now scales the requirement by the tape's own bar size:

    required = round(0.75 * range_minutes * 60 / bar_sec)

with Python's round-half-to-even. On a one-minute tape this is 45 of 60, unchanged, and verify still
returns EXACT: 5,159 reference trades, 0 mismatches.

### Per arm, on the five-minute tape

| arm | range bars | required | realised coverage |
|---|---|---|---|
| bench, gbpjpy_gate, usdjpy_gate, gbpusd_nogate, gbpjpy_nogate, usdjpy_nogate, gbpusd_x15, gbpusd_x17 | 12 | 9 | 75.0% |
| gbpusd_r30, gbpjpy_r30, usdjpy_r30 | 6 | 4 | 66.7% |
| gbpusd_r15 | 3 | 2 | 66.7% |
| usdjpy_r90 | 18 | 14 | 77.8% |

THREE ARMS DO NOT COME OUT AT 75%, and they are named here rather than rounded away:
  r15 and r30 require 2 of 3 and 4 of 6, which is 66.7%: on a coarse tape these arms are LOOSER
  than the frozen book, so they admit sessions the 60-minute arm would refuse.
  r90 requires 14 of 18, which is 77.8%: it is TIGHTER than the frozen book.
This is integer rounding at small counts, not a choice. It is visible on every row as
range_bars_expected and range_cov_pct, so a reader of a single row sees the rule that produced it.

### What else each row carries

bar_sec (the basis), feed (the source), ambiguity=1 where a single five-minute bar contains both the
stop and the price the clock exit would have used, or contains the exit instant. The stop-first
resolution on those rows is a convention and the column says so. Ambiguous trades by arm in this
window: bench 1, gbpjpy_gate 5, usdjpy_gate 9, gbpusd_r30 1, gbpjpy_r30 4, usdjpy_r30 6,
gbpusd_r15 1, gbpusd_x17 3, gbpusd_x15 5, gbpjpy_nogate 5, usdjpy_nogate 9, usdjpy_r90 10.

A construction change declared before the first row is a design decision. The same change made after
seeing which rows it admits is a defect.

### Which of these arms is comparable to the frozen book, stated before the rows accumulate

COMPARABLE, exactly: bench, gbpjpy_gate, usdjpy_gate, gbpusd_nogate, gbpjpy_nogate, usdjpy_nogate,
gbpusd_x15, gbpusd_x17. All sit at 9 of 12, which is the frozen 75%. Their rows may be read against
the one-minute book as the same admission rule on a coarser tape.

COMPARABLE IN DIRECTION ONLY, and it must be labelled when quoted: usdjpy_r90 at 14 of 18 (77.8%).
It is stricter than the book, so it refuses sessions the book would have taken. A mean from it is a
mean over a slightly better-populated set, and its n will be lower than the same rule would give at
exactly 75%.

NOT COMPARABLE AS ADMISSION, and it must not be read against the book at all: gbpusd_r15 (2 of 3)
and the three r30 arms (4 of 6). At 66.7% they can form a range from two of three bars or four of
six, which is 10 of 15 and 20 of 30 minutes. That is a different filter, not a coarser one: it
admits sessions where a third of the window is missing. They are comparable ONLY to each other, since
all three r30 arms carry the same rule.

The practical consequence, written here so it cannot be missed later: the highest cell in this
window, gbpusd_r15 at +1.0692R gross on 19 gated trades (t +1.52), is the LOOSEST admission rule in
the book. Reading it against bench is reading a looser rule against a stricter one, and any part of
that difference that comes from admission rather than from range length is invisible in the number.
It is not a candidate for promotion and it is not evidence that a 15-minute range is better.

### Basis comparison protocol, for the day both lines cover the same session

When a session exists on both tapes, report, side by side and never combined: the gross R per trade
on each basis, the difference per trade, and the COUNT OF TRADES THAT DIFFER between the two (a day
where one tape breaks and the other does not is a different trade, not a different fill). That
difference is the only thing that lets either basis speak for the other, and it is a number rather
than an assurance.

### The coverage requirement is INERT on this line, and the row says so

Counted from the tape, not derived from the window length, for all 59 sessions and all three pairs:

| range window | bars expected | bars counted, min and max | required | sessions that fail |
|---|---|---|---|---|
| 15 min (r15) | 3 | 3 / 3 | 2 | 0 of 59 |
| 30 min (r30) | 6 | 6 / 6 | 4 | 0 of 59 |
| 60 min (r60) | 12 | 12 / 12 | 9 | 0 of 59 |
| 90 min (r90) | 18 | 18 / 18 | 14 | 0 of 59 |

The Yahoo five-minute FX series is served as a COMPLETE GRID: 708 bars per clock hour, 283.4 bars per
session for GBPUSD and GBPJPY, 282.3 for USDJPY, against a maximum of 288. There is no missing slot
for the coverage rule to catch, so no session on this line can ever be refused for coverage, and
range_cov_pct is the rule printed back rather than a realised measurement.

The row carries the answer: coverage_inert = 1 when the tape supplied every slot the range window
asks for, which on this line is every row (767 of 767). A reader of one row can therefore see that
the requirement could not bind on it without opening this file.
Consequence, stated plainly: ON THIS LINE THE COVERAGE FILTER IS UNENFORCED. These rows measure the
gate, the range length and the exit hour. They do not test the book's coverage filter, and their pass
rates are not comparable to the frozen book's.

The flat-bar columns are NOT defaulting, and the earlier 0.2% figure is not contradicted by the 0.0
in the file. Both are real measurements of different windows: across the full 24 hours GBPUSD 5m has
0.2% zero-range bars, all of them in the thin 21:00-23:00 hours, and across the 08:00-16:00
construction window there are 0 of 5,664 bars for each of the three pairs. A zero-range bar simply
does not occur inside the London-to-New-York session on this feed.
One more fact about the grid, for the next reader: open equals the previous bar's close on only 8.6%
of GBPUSD bars, 28.8% of GBPJPY and 21.5% of USDJPY. A padded or interpolated series would carry the
previous price forward almost always. This one does not, so the grid is dense but the prices inside
it are not carried over.

### Ten distinct trade sets, not thirteen arms

bench and gbpusd_nogate are byte-identical trades; so are gbpjpy_gate and gbpjpy_nogate, and
usdjpy_gate and usdjpy_nogate. The gate flag is the only difference and the ungated arm is the
control, so this is by construction and not a defect. But no report may count thirteen independent
arms: there are ten distinct trade sets. A gated-subset figure belongs to the arm that carries the
gate; on an ungated arm every trade is in_book and that column is its own result, not the gated arm's.

### USD/JPY conversion: the spot on the trade's own date, not a snapshot (11 Dec 2026)

Defect, found by Main comparing v1 and v2 byte by byte. GBPJPY sizing needs a USD/JPY rate. The code
called yahoo_bars("JPY=X", rng="1d", interval="1m") and took the LAST one-minute close, i.e. the rate
at the moment of the build, and applied it to all 59 sessions. v1 was built at 08:21 and carried
161.473; v2 was built at 08:27 and carried 161.462. The same code produced a different constant six
minutes apart, and that constant was then applied backwards across the whole window.

Why it mattered where it did: R is in risk units and cost enters as basis points of notional, so no R
figure moved and the defect was invisible in the table. LOTS moved. The file's own USD/JPY path runs
156.668 to 161.199 across the window, so a single end-of-window rate overstated GBPJPY position size
by up to about 3% in September and October. On a record meant to be run at 0.75% per standard
deviation, a lot size computed off a rate that is wrong on the day is a real-money error that no R
column would ever reveal.

Rule, now enforced in code: the conversion rate is the USD/JPY five-minute close at or before the
trade's own entry instant, taken from the same tape family as the rest of the line. Every row carries
usdjpy and a new column usdjpy_source, which reads "5m-at-entry" when the rate came from the tape on
the day and "unavailable" if it could not be found. A fixed rate is never re-snapshotted between
issues; if a fixed rate is ever used it is printed on the row and named as a modelling choice.

v3 delta against v2, named because a silent change is worse than a wrong one: 177 rows move, all
GBPJPY, CSV lines 3 to 759, every one of the 59 sessions. usdjpy moves on all 177; cost_bp_worst on
174; cost_R_worst and net_R_worst on 177; lots on 164; lots_ownsd on 153. Largest single move: lots
0.0070, net_R_worst 0.001677R. Mean move: lots 0.0023, net_R_worst 0.000527R. Gross R, entry, stop,
exit, direction and status are identical on all 767 rows.

### Proof the conversion defect was real: mean GBPJPY lots by month, v2 against v3

| month | v2 lots (one snapshot rate) | v3 lots (rate on the trade's date) | change |
|---|---|---|---|
| September 2026 | 0.1190 | 0.1162 | -2.4% |
| October 2026 | 0.1353 | 0.1323 | -2.2% |
| November 2026 | 0.1281 | 0.1260 | -1.6% |
| December 2026 | 0.1310 | 0.1305 | -0.4% |

The error was largest where the snapshot was furthest from the true rate and smallest where it was
closest, which is the signature of a rate taken at the end of the window and applied backwards. Every
one of the 164 lots that moved moved DOWN, by 0.001 to 0.007, mean 0.0025. A defect that pushes
position size one way is not a rounding nuisance; it is an overstatement of risk in the months furthest
from the snapshot.

### Correcting a row without re-reading its tape: resize()

The tick line's one GBPJPY row carried the same snapshot rate. Re-reading the tape to fix a conversion
would have meant refetching a day that Dukascopy has refused for three days, so the conversion is
recomputed from the row itself by forwardA.resize(), which holds the same arithmetic as record() in
one place. The test that it is the same arithmetic and not a second version: applied to all 177 GBPJPY
rows of the five-minute log it reproduces every one of them exactly, 0 cell mismatches across usdjpy,
lots, lots_ownsd, cost_bp_worst, cost_R_worst, net_R_worst and usdjpy_source.
The tick row 2026-12-08 GBPJPY, corrected: usdjpy 160.71 -> 160.548 (5m-at-entry), cost_R_worst
0.068969 -> 0.068940, net_R_worst 1.065098 -> 1.065127. Lots unchanged at 0.126. gross_R, entry, stop,
exit, direction and status untouched: the trade was not re-run, only the conversion.

### A blank is not a zero: usdjpy_source

Every row now states which kind of rate it used. "5m-at-entry" where a conversion applies, "n/a" on a
dollar-quoted or dollar-yen row where nothing needs converting. A blank would read as "unavailable",
and unavailable is a different thing from not applicable. 177 rows carry 5m-at-entry, 590 carry n/a,
and none is blank.

## 19. A file named for a basis must hold only that basis (11 Dec 2026)

Found by reading the tick file properly rather than by any test. forwardA_log.csv held two rows and
neither of them was a tick row: both carried feed=yahoo-1m and an empty bar_sec, one of them with
data_ok 0 and a note saying its feed was 100% flat. The file's NAME asserted the tick basis while
nothing in the rows contradicted it, which is the wrong-panel-label class and the one that survives
longest, because a reader three weeks from now sees a December row in the tick file and counts the day
as measured.

Fixed three ways:
1. ROWS ARE ROUTED BY FEED. append() sends a row whose feed starts with "dukascopy" to
   forwardA_log.csv and every other row to forwardA_substitute_log.csv. The recorder can no longer put
   a substitute row in the tick file, whatever the fetch does. forwardA_log.csv is now header only:
   zero measured days, which is the truth.
2. EVERY ROW NAMES ITS ARM. arm, gate and in_ungated were blank on both rows, so a join on the arm
   label matched nothing and an absent match read as an absent day. They now read r60x16, the pair's
   own gate, and 1.
3. data_ok IS SPLIT INTO price_ok AND cost_ok, because one field was saying two things. price_ok: the
   price path is complete enough to place an entry and a stop (session bars at 95% and the feed inside
   the flat-bar cap). cost_ok: a real bid/ask source was reachable, so the cost is observed rather than
   modelled. data_ok is their AND. On the two substitute rows: GBPJPY price_ok 1, cost_ok 0, data_ok 0;
   GBPUSD price_ok 0, cost_ok 0, data_ok 0. The old file had GBPJPY at data_ok 1, which said the data
   was fine on a day the cost could not be measured.

THE in_book ZERO, ANSWERED. On the GBPUSD row in_book 0 is a REAL gate failure, not an unwritten
field: prior_R 0.5174 against CUT_PRIOR_R 0.9074, and filter_value carries the same 0.5174, so the
field is populated and the gate refused the trade. On the GBPJPY row in_book 0 was wrong: GBPJPY is
ungated (GATE is on for cable, off for both yen pairs), and on an ungated pair in_book is the
scored-set flag, so it reads 1 on a trade. That is corrected on the row.
