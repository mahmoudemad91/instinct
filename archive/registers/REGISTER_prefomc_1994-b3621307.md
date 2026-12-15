# Register: pre-FOMC announcement drift extended to 1994, on NASDAQ-100 daily closes

Frozen 2026-12-11 06:31 EET, BEFORE any return in this cell was computed. Second cell of the
pre-FOMC family, asked for by the parent as the test that can prove or kill R18. It adds exactly one
cell to the trial count. Nothing in it changes after the first number is seen.

## 1. The cell, unchanged

Long the index from 48 hours before the scheduled FOMC announcement to the announcement. No filter,
no stop, no target. One position per event. Instrument is NASDAQ-100, the same index as R18, and the
only change from R18 is the sample length and the price resolution.

## 2. Data, and what was checked before freezing

**Price source: FRED series `NASDAQ100`, the NASDAQ-100 index daily close.**
https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQ100, pulled 2026-12-11 06:30 EET.
Coverage 1986-01-02 to 2026-12-09. In 1994-2025 it carries **8,056 sessions**; the 292 rows inside
that span with a blank value are exchange holidays (July 4, December 25, January 1, and the moving
holidays), which are dropped rather than forward-filled.

One feed check, because this is not the tape R18 ran on. Against his MT5 NDX100 tape, on the 1,804
sessions the two share (2019-2025): correlation of daily returns 0.9911, mean absolute daily return
difference 11.4 basis points, mean level ratio 0.99994. The two feeds agree on the index. The 11bp is
the noise floor a daily-close study carries per session, and it is stated because it is the same
order as a fifth of the effect being tested.

## 3. The clock: three eras, sourced, and why none of them can move this number

The announcement time is a fact of each era, not a parameter:

| Era | Release time | Source |
|---|---|---|
| 1994-02-04 to 2012 | 2:15 p.m. ET for meetings without a press briefing | Lucca and Moench (2015), whose 1994-2011 sample is described at 2:15 p.m.; the Fed's own 2011 release states the other meetings' statements come at 2:15 p.m. by describing the exception as "one hour and forty-five minutes earlier" |
| 2011-04-27 to 2012 | **12:30 p.m. ET** for the four-per-year meetings followed by a Chairman's press briefing | Federal Reserve press release, 24 March 2011: "the FOMC statement is expected to be released at around 12:30 p.m., one hour and forty-five minutes earlier than for other FOMC meetings", naming 27 April, 22 June and 2 November 2011 |
| 2013-03-20 onward | 2:00 p.m. ET for every regularly scheduled meeting | Federal Reserve press release, 13 March 2013: "Committee policy statements for all regularly scheduled meetings will now be released at 2 p.m. Eastern Time", effective at the 19-20 March 2013 meeting |

The second break is not in the parent's instruction and is named here because he asked for any other
break to be named. It covers the 2011 and 2012 press-briefing meetings only.

**None of the three can move a number in this cell.** The study is on daily closes, and 12:30 p.m.,
2:00 p.m. and 2:15 p.m. all fall between the previous session's close and the announcement day's
close. Every close the rule can use sits on the same side of every era's clock, so the era clock is
below the resolution of this data. It is recorded because it is real and because it would matter on
an intraday tape; it does not enter the arithmetic.

## 4. The event list: 255 events, 1994-2025

Source by era, all the Federal Reserve's own pages, fetched 2026-12-11:

- **1994-2020: `fomchistorical<year>.htm`**, one page per year, the Committee's historical materials
  index. The announcement date is the last day of each meeting as listed.
- **2021-2025: `fomccalendars.htm`**, the current calendar page (Last Update 09 December 2026), which
  carries the 2021-2026 sections.

Selection rule, fixed before the dates were read: **every regularly scheduled FOMC meeting in the
window.** Excluded, and named rather than silently dropped:

- **35 conference calls**, listed on the same pages, in 1994, 1995, 1998, 2001, 2003, 2007, 2008,
  2009, 2010 and 2011. These are unscheduled by construction. The 2001-09-17 call and the 2008-10-07
  call are the well-known ones; both are out.
- **One entry the Fed labels a Meeting but which carries no statement and no Beige Book:
  2003-09-15.** Every other meeting entry in the window has both. The September 2003 policy meeting
  was 2003-09-16, which does carry a statement. This is the only entry that fails the
  statement-or-Beige-Book test in 32 years, and it is excluded on that structural test, not on how it
  would have traded.
- **No emergency action is substituted for a scheduled meeting.** March 2020 keeps seven meetings
  because the scheduled 17-18 March meeting was superseded by the Sunday 15 March action.

Per-year counts:

| Year | Events | Year | Events |
|---|---|---|---|
| 1994 | 8 | 2010 | 8 |
| 1995 | 8 | 2011 | 8 |
| 1996 | 8 | 2012 | 8 |
| 1997 | 8 | 2013 | 8 |
| 1998 | 8 | 2014 | 8 |
| 1999 | 8 | 2015 | 8 |
| 2000 | 8 | 2016 | 8 |
| 2001 | 8 | 2017 | 8 |
| 2002 | 8 | 2018 | 8 |
| 2003 | 8 | 2019 | 8 |
| 2004 | 8 | 2020 | 7 |
| 2005 | 8 | 2021 | 8 |
| 2006 | 8 | 2022 | 8 |
| 2007 | 8 | 2023 | 8 |
| 2008 | 8 | 2024 | 8 |
| 2009 | 8 | 2025 | 8 |

**255 events in total. 200 of them are 1994-2018 and 55 are 2019-2025, the latter
being the sample R18 already spent.** The event list is written to `fomc_events_all.json` and is the
exact list the run uses.

## 5. Alignment on daily closes, and the resolution this gives up

On daily closes there is no 14:15 print. The window has to be rebuilt from closes, and the honest
choice is the one that never touches the announcement. Define sessions relative to announcement date
A: **S1** the last session strictly before A, **S2** the session before S1, **S3** the session before
S2.

**Primary, the cell: entry at the close of S3, exit at the close of S1.** That is the two full
sessions ending at the last close before the announcement, so the announcement and its reaction are
outside the window entirely. Nights charged are the calendar nights actually held between S3 and S1.

Two secondary alignments are declared now, computed and reported beside it, and **neither can pass or
fail the bar**:

- **A, the literal nearest close**: entry close(S2), exit close(A). This is what "the daily close
  nearest each timestamp" produces, and it is contaminated, because the announcement-day session
  contains the 2:00-2:15 p.m. reaction. It is reported so the size of that contamination is visible.
- **B, the single session before**: entry close(S2), exit close(S1). One session rather than two.

**What is given up, stated plainly.** The minute-tape version holds from 14:15 two days before to
14:15 on the day: 48 hours, two nights. The primary here holds two sessions, which for a Wednesday
announcement is Friday's close to Tuesday's close, **96 hours and four nights** for a 48-hour window.
It therefore picks up a weekend the original window does not contain, it is charged four nights of
swap instead of two, and it ends about 22 hours before the announcement instead of at it. It is not
the same measurement as R18, it is the closest daily-close approximation of it that has no look-ahead,
and no sentence in the write-up may imply the two are the same.

## 6. Cost, his, per event

- **Spread: a constant 1.00 index point per fill, both fills**, the same line as R18 and his broker's
  actual charge. In basis points of the entry price: `2 x 1.00 / entry price x 10,000`. This is a
  large number in the 1990s: 1 point on an index at 400 is 25bp a fill, 50bp a round trip, before
  swap.
- **Swap: 7.33% annual on the long side**, from the meta json `swap_long = -7.33`, charged per
  calendar night actually held: `7.33 / 365 x nights x 100` basis points, so 2.008bp a night.
- No commission, no slippage. A slippage line is reported beside the result for continuity, not part
  of the bar.

## 7. Bar, control, and what decides

**Bar: |t| >= 3.3 on the net excess**, one-sided in the predicted direction.

The excess is measured against the **unconditional drift control**: the same two-session
close-to-close return, taken on every second session across the whole panel so the windows do not
overlap, gross of cost. The control is gross and the event line is net, so the excess is
conservative by the control's own cost.

The headline t is **Welch's unequal-variance t between the per-event net returns and the control's
returns**, which is the stricter of the two defensible readings of "net excess". The plain t of the
per-event net returns is reported beside it, so both readings are answered either way. The bar is
applied to the Welch excess t.

## 8. What is reported

1. The full window, 1994-2025: event count, gross mean, cost, net mean, t, control, excess.
2. The same with the control beside it.
3. **The 1994-2018 subsample separately**, because 2019-2025 is already spent and must not carry the
   conclusion. A result that exists only in the spent subsample is not a result.
4. The per-year table and the era split (pre-2013 versus 2013 onward) descriptively, since the clock
   and the policy regime both change there.

## 9. Forbidden

No varying the hold, no varying the entry rule, no dropping the 1990s or the crisis years, no
selecting on the result, no switching instrument, and no searching for a subsample that works after a
fail. If the excess does not clear, the write-up says so in the first line and stops.

---
Frozen 2026-12-11 06:31 EET. SHA-256 in `REGISTER_prefomc_1994.sha256`.
