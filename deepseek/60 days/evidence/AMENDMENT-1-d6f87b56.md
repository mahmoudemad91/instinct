# Amendment 1 to FX-H4-EMAPB-2026-12-17

Written before any strategy result was computed. Nothing in PREREGISTRATION.md is
changed; this adds implementation decisions the data forced, and one diagnostic
cell. No cell that decides the verdict is added or altered.

## A1.1 Data coverage finding (why cell M exists)

Per-year M1 coverage, distinct trading dates by weekday (EURUSD; GBPUSD checked
the same way):

- 2001: 275 dates, Fridays 37 of ~52 weeks. From October 2001 the file carries
  Monday to Wednesday only.
- 2002: 251 dates, Thursdays 24, Fridays 24.
- 2003 onward: 50-53 dates in every weekday column, i.e. full coverage.

So 2001 and 2002 are roughly two-thirds covered with Thursday and Friday largely
absent. They stay in the pre-registered sample (the brief says 2001 to 2025, and
dropping years silently is exactly the kind of thing that makes a backtest
unreadable). Added as a diagnostic, not a substitute:

Cell M: primary configuration run over 2003-2025 instead of 2001-2025, full
sample and the same 2017-2025 out-of-sample window. Reported to show whether the
thin early years change anything. It does not decide the verdict.

## A1.2 Timestamp resolution: the boundary method is biased, the NFP test decides

The pre-registered boundary method (week open = Sunday 17:00 New York) identified
the DST structure correctly but gave a biased absolute offset for 2001 and 2002,
because in those years the first bar of the week is systematically about two hours
after the open (the vendor's early data starts late, it does not start at 17:00).
Reading a two-hour-late first bar as a shifted clock would have moved all of 2001
by two hours and silently corrupted every H4 bar that year.

Resolution, in this order:
1. For every year and every DST regime, the offset was scored on the NFP test the
   brief names: the largest one-minute high-low range of an employment-report day
   must land on the 08:30 New York minute. Candidate offsets -6, -5, -4, -3 hours
   were scored by the count of report days landing within 20 minutes of 08:30 NY.
2. The winning offset for each year and regime is applied to every bar in that
   year and regime. Where a year had fewer than three usable report days in a
   regime, the global convention that all other years agree on is used and the
   fallback is recorded in the results table.
3. The per-year scores are reported in full, so the identification can be checked:
   in every year the winning offset scores most report days at exactly 0 minutes
   while every other candidate scores zero.

Result: winter -5, summer -4 in every year from 2001 to 2025. The stamps are New
York local time including daylight saving, not the fixed EST the vendor documents.
The per-week DST switch is applied at the America/New_York transition, which falls
on a Sunday while the market is shut.

## A1.3 H4 bar validity

A 4-hour bucket becomes a bar only if it contains at least 60 one-minute bars (one
hour of quotes). Buckets below that are treated as missing, not as bars. This
prevents a holiday bucket holding a handful of quotes from producing a flat bar
that then generates an EMA crossover. Counts of dropped buckets are reported.

## A1.4 Data-gap policy for open positions

If a position is open and the next available one-minute bar is more than 4 hours
after the last one, the position is closed at the last available one-minute close
and flagged. A position cannot be managed through a hole in the data, and 2001-2002
have 91-hour holes. The number of such forced closes is reported per cell.

## A1.5 FOMC timestamps

FOMC rows in the archive are all-day meeting records. The event timestamp is 14:00
America/New_York on the last day of the meeting, converted to UTC with DST rules.

## A1.6 Reporting detail

"Average trades per day" is reported two ways: per calendar day over the sample,
and per trading day (a day with at least one valid H4 bar).

## A1.7 Derived quantity, not a cell

Cost drag is reported in R per trade for the primary cost assumption, and with it
the gross expectancy. Break-even spread (the spread at which net expectancy would
be zero, holding slippage and commission fixed) is derived from those two numbers
for the reader; it is arithmetic on existing cells, not a new simulation.
