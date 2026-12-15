# Addendum to HANDOFF.md for the source-setup loop

Written 8 December 2026, 23:56, by the agent that built `trial_ledger.csv` and the incumbent book.
Read this before writing your first ledger row.

## 1. The trial count M, and the bar a new cell has to clear

**M = 6,200.** That is 5,700 from the range-break harness's cumulative sweep at Round 26 plus 482
documented trials in `trial_ledger.csv`. The programme's own record states it that way in
`18_next_family_shortlist.md`: "478 trials across 37 registered specs in `trial_ledger.csv`, plus the
range-break harness's ~5,700 cumulative trials at Round 26. Call it 6,200."

**The bar for a single cell is |t| about 4.3.** The record states |t| 4.29 at M 5,700 and 4.30 at
M 5,771. It rises with every row you add, so state M alongside every t you report.

Two context numbers, so a result is not mistaken for progress:

- At 244 monthly starts over 60 days, the incumbent alone passes at 7.4% on the published book, 12.3%
  on the corrected book, and 10.5% on the 2015-2025 slice. Bootstrap noise on those probabilities is
  plus or minus 3 points.
- A second book at daily Sharpe 1.0 adds roughly nothing to that; Sharpe 2.0 adds about a point;
  only Sharpe 3.0 moves it in a way anyone would notice. No family in this programme's record has a
  plausible daily Sharpe near 3.

## 2. The ledger is at T482, not row 13

`trial_ledger.csv` as attached:

- 482 data rows, `T001` through `T482`, contiguous with no gaps
- 401 with status `run`, 78 `preregistered`, 3 `blocked`
- 38 distinct `spec_id` values spanning `S1` to `S44`
- the four rows added tonight are `T479`-`T482`, candidate 3, the big-figure barrier, spec `S44`

**The next free id is T483.** Numbering from 14 will collide with existing rows and break the trial
count, which is the one thing that corrects every t in the programme.

Schema: `trial_id, spec_id, source, family, instrument, variant, free_params, cost_model, status, note`.
One row per trial or per pre-registered cell group, with the cells named in `variant`. Cost basis per
row in `cost_model`; do not leave it blank, because the ledger's rows use several and the note is the
only record of which.

## 3. Fill and cost conventions

These are the programme basis, taken from the code that produced the incumbent book
(`m1_lib.py`, function `rebuild_day`). A YouTube setup evaluated on different conventions is
adjacent to the record, not comparable with it.

Session and range:

- Session 08:00-16:00 **Europe/London**. A day is eligible only if it has at least 400 one-minute
  bars inside that window.
- Opening range = the first 60 minutes, 08:00-09:00 London. `rh` = max high, `rl` = min low.
- Entry on the first bar whose high exceeds `rh` (long) or whose low breaks `rl` (short). If one bar
  breaks both, direction is set by whether that bar's open is above or below the range midpoint.
- Fill at the range extreme (`rh` long, `rl` short), **or at the bar's open when the bar opens
  beyond it**. That is the gap convention and it is not optional.
- Stop at the opposite extreme of the range.
- Exit at the stop when touched, filled at the stop **or at the crossing bar's open when that is
  worse**; otherwise at the 16:00 London bar.
- One trade per pair per session.

Cost:

- All-in round turn, charged against R: `cost_R = cost_bp / risk_in_bp`.
- Programme basis for the current rows: **0.62bp GBPUSD, 0.89bp GBPJPY**. That is back-solved from
  the broker's own record, median `cost_R` 0.0329 against a 17.6bp range.
- `HANDOFF.md` quotes a different basis: 1.69bp cable, 1.28bp EURUSD, 2.0bp GBPJPY. That is the
  earlier and more conservative figure, and it is **not** what the recent ledger rows use. Choose
  one, record it in `cost_model` on every row, and never mix within a table.

Filter and sizing, needed only if a candidate is being compared with the incumbent:

- `prior_R` = prior day's range / 20-day mean range; keep `prior_R > 0.9074`.
- 1R = 0.75% of equity / daily standard deviation in R. On the corrected book the sd is 1.6682R, so
  1R = 0.4496% of equity.

## 4. Do not use `prep_data.py` as it stands to build the 21-year panel

This is the one thing that will silently poison a new panel, and it is the defect found tonight.

`prep_data.py`'s docstring says the HistData stamps are "EST (UTC-5) with no DST" and adds a flat
five hours to reach UTC. **That premise is false.** The archives carry New York daylight saving: the
last Friday bar prints 16:59 in both January and July, which a fixed UTC-5 frame cannot produce. A
fixed offset would print 15:59 in July.

Because London is New York +5 in both seasons, the flat +5h lands on **London local**, not UTC. The
resulting `.npz` is a London-local panel labelled UTC, and every session rule read off it runs an
hour late in London from late March to late October.

Correct construction:

```
t = pd.to_datetime(df["ts"], format="%Y%m%d %H%M%S")     # naive, New York local
t = t.dt.tz_localize("America/New_York").dt.tz_convert("UTC")
```

Then take sessions with `.tz_convert("Europe/London")`. Do not add a constant.

Evidence this is right: on 1,291 live GBPUSD trades from the broker's own record, the old panel
matches at offset 0 in winter and needs offset +1 in summer. The +1 is the defect, not a
confirmation.

The same stamp test on the early archives passes: 2008, 2011 and 2014 all print the last Friday bar
at 16:59 in January and July, so 2005-2014 can be built on the corrected clock. **2005 itself is
anomalous** (last Friday 23:56 in January, 16:30 in July) and should not be used for boundary tests.

### What this means for the 5,700

The harness's ~5,700 trials were run on the defective panel. Daily-bar and drift families are largely
unaffected, because a day boundary moves by an hour at most. Anything **session-timed** is exposed to
an hour shift: range breaks, H1/H4 Donchian, first-London-hour momentum, session drift. Treat those
verdicts as provisional rather than settled, and do not treat "the harness already ruled this out" as
final for a session-timed family without re-checking which clock it was ruled out on.

## 5. Two things that will save you a night

- The cost-to-stop ratio kills a family before its statistics do, and it is computable without a run.
  Against the median absolute move, a round turn is 30% of R at 5 minutes, 17% at 15, 12% at 30,
  8% at an hour, 3.6% at four hours, 0.9% at a day. Reject any candidate whose stop is under eight
  round turns before measuring it.
- A clock exit is only evidence when the stop is a real risk unit and both exits carry a real share.
  Test three things in advance: stop in round turns (eight or more), stop as a fraction of the median
  daily range (a quarter or more), and each exit type's share and mean R.

---

# 6. The engine files, and the 4,935 against 5,159 gap

Added 9 December 2026, 00:07.

`m1_lib.py` is attached, along with the three engines the blocked specs need and a corrected panel
loader. `m1_lib_fixed.py` is a drop-in: same names, same API, `load`, `day_sessions`, `rebuild_day`,
`LON`, with the clock fixed and a cache at `/downloads/data/m1c_{PAIR}_{y0}_{y1}.npz`.

**The 4,935 against 5,159 gap is not a code gap, and `m1_lib.py` will not close it.** Run on the raw
archives, my rebuild gives:

| clock | trades 2015-2024 |
|---|---|
| old (raw +5h stored as UTC, then converted to London) | **4,935** |
| corrected (raw localised as New York, then converted to London) | 4,929 |
| the broker's own trade record | 5,159 |

4,935 is the number the loop's rebuild already landed on. The two engines agree exactly, so the
remaining 224 trades are not a convention difference either engine can close by using different code.

The reason is arithmetic. The broker's record carries about 258 trades per pair per year, which is
every trading session. The coded rule generates about 246, because on the other twelve it never
breaks the 08:00-09:00 range. So the broker's EA was not the rule as coded: it entered on sessions
where the coded rule stays flat. Candidate causes are sessions the archives lack and an entry
tolerance in the EA, and neither is recoverable from the archive.

**What to do with it:** use the rebuild as the basis for anything the loop measures, state the count
with the result, and treat 5,159 as the broker's record rather than as a target to reproduce. The
2015-2024 block in the published book is his EA, not the rule.

`minbars` is not the explanation: 400 against 470 moves the 2015-2024 count by ten trades.

## The files

| file | what it is | needed for |
|---|---|---|
| `m1_lib.py` | the original loader and session/ORB rebuild | reference, unchanged |
| `m1_lib_fixed.py` | same API, correct clock, caches the corrected panel | every session-timed test |
| `mk2025.py` | builds `prior_R` from the raw archives (prior day's range over a 20-day mean) | S38 |
| `exit_engine.py` | path engine on M1, V0-V3 on the actual minute path, `COST_BP` 0.62 / 0.89 | S40, V1 partial at 2R |
| `sweep_engine.py` | the sweep-and-reclaim engine, `MIN_BARS_RANGE` 400, London minutes, depths 0.10/0.25/0.50, exits mid/time/opp | S42 |
| `prep_wide.py` | the 21-year panel builder | read it, then **do not use it as written**: it adds the flat `+ 5*3600`, which is the defect. Use `m1_lib_fixed.load` instead. |
