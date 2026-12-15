# FROZEN SPECIFICATION: USDJPY opening-range cell, 90-minute range, 16:00 London exit

Frozen 12 December 2026, 06:55 Africa/Cairo (04:55 UTC). Frozen before the first forward signal is generated.
Nothing in this document may change once the hash below is recorded. Any ambiguity discovered later is
resolved by stopping the run, not by editing the rule.

The construction is copied from the registered grid cell `orb_grid.cell('USDJPY', orb=90, eh=16)`, the cell
carried in ledger T525 / T534 / T854. No parameter is re-optimised, no filter added, nothing adjusted.

---

## 1. Instrument and bar frame

- Instrument: USDJPY spot, one trade per session at most.
- Bars: 1-minute, London wall clock (`Europe/London`, DST-aware). A bar belongs to the London calendar day of
  its timestamp.
- Historical build: the true-UTC panel `/downloads/data/m1_USDJPY_utc.npz`, converted UTC to London.
- Forward build: the same archive family the panel was built from (HistData 1-minute ASCII), whose stamps are
  New York local time, converted `America/New_York` to `Europe/London`. No constant offset is added anywhere.

## 2. Session and day-coverage rule

- Session: the bars with London hour 08:00 to 15:59 inclusive, 480 minutes.
- A session is **eligible** only if it contains at least **470** of those 480 minutes. This is the cell's own
  `minbars = int(60 * (16 - 8) * 0.98)` and not an added filter.
- **Resolution of an ambiguity, stated before the run, as the standing rule requires.** The coverage rule can
  remove sessions, so its cost is recorded here. On 2016-2025 at the settled basis it removes **126 sessions
  averaging -0.1256R**: the eligible arm is +0.0876R on n 2,433 and the every-session arm is +0.0771R on
  n 2,559. The rule is kept because it is part of the registered cell, and its removal is stated with that
  count and that net rather than discovered later.

## 3. Opening range

- The first 90 bars of the eligible session: 08:00 to 09:29 London.
- Range high `rh` = the maximum high of those 90 bars; range low `rl` = the minimum low.

## 4. Signal

- The first bar at index 90 or later whose high is above `rh` or whose low is below `rl`. Earlier bars are
  ignored. If no bar in the session breaches, there is no trade and the session is recorded as NOBREAK.
- If the same bar breaches both sides, the direction is long when that bar's open is at or above the range
  midpoint `rl + (rh - rl)/2`, otherwise short.

## 5. Entry, stop, risk

- Long: entry = the greater of the signal bar's open and `rh`. Stop = `rl`.
- Short: entry = the lesser of the signal bar's open and `rl`. Stop = `rh`.
- Entry is therefore at the level or worse, never better. `risk = |entry - stop|` in price; `risk_pips = risk / 0.01`.
- If `risk <= 0` the session is recorded as NORISK and no trade is taken.

## 6. Exit

- Stop first: the first bar whose adverse excursion against the position reaches `risk` closes the trade at the
  **worse of the stop and that bar's open**, which is how a gap through the stop is filled.
- Otherwise the trade closes at the **close of the last bar of the session**, 15:59 London.
- No target, no trailing stop, no time stop, no partial. "16h" in the ledger name means the 16:00 London exit
  hour, not a sixteen-hour hold: the maximum hold is 6.5 hours.

## 7. Costs, at the settled basis (ledger T952, user-stated commission, firm-measured average spread)

- Commission: 5.00 USD per standard lot round turn. On 100,000 USD notional that is `0.005 * P` pips.
- Spread: the firm-measured weekly average 0.56 bp of price, which is `0.0056 * P` pips.
- **Round turn = 0.0106 * P pips**, where P is the entry price. At P = 109.833 that is 1.164 pips, matching
  `cost_basis_settled.csv`.
- `cost_R = cost_pips / risk_pips`.
- Slippage, stated rather than assumed zero: **0.3 pips added on stop exits only**, and 0 on clock exits, on
  top of the construction's own worse-of fill. At the measured stop share of 41.6 percent and the measured
  mean risk of 26.46 pips that is 0.0047R per trade on average, and it is charged on every row.
- No financing, no swap, no commission rebate, no rebate on the spread.

## 8. Position size in the record

- One R per trade, fixed fractional, no compounding. The record is in R, so the money decision stays separate.

## 9. Data protocol for the forward record

- One pull per completed calendar month, from the same archive family as the panel, pulled **once**, its
  sha256 logged in `paper_data_log.csv` with the pull timestamp.
- **No re-pull, no repair, no backfill, no substitution of a better price.** A month whose first pull fails
  stays missing: its sessions are recorded as MISSING and are never filled in later.
- The monthly file is converted with the DST-aware chain in section 1. One further handling rule, fixed here
  before the freeze: the archive carries occasional duplicate minute stamps (57 in 2026-07, 28 of them on
  2026-07-30 alone). Within a duplicated minute the open is the first, the close the last, the high the highest
  and the low the lowest, so the extremes survive and no minute is counted twice. Nothing else is done to the
  file.
- **The record starts with the first calendar month that completes after this freeze, which is December 2026,
  pulled at its first availability.** Months published before the freeze are not part of the record. They are
  reported separately as a retrospective out-of-sample check and are never pooled with it, because having been
  seen they can no longer serve as an unread record.

## 10. Row schema, one row per session

`date, session_minutes, eligible, range_high, range_low, breakout_time, direction, entry, stop, risk_pips,
exit_time, exit_reason, gross_R, cost_R, net_R, data_month, data_sha256, pulled_at, notes`

- **Every session in the calendar gets a row**, including sessions where the rule does not trade. Non-trading
  sessions carry `exit_reason` of NOSESSION (no bars in the window at all), COVERAGE, NOBREAK, NORISK or MISSING,
  with gross and net left blank. The
  record cannot be trimmed to the interesting days.

## 11. Review schedule, pre-registered

- **Descriptive looks**: the first business day of each month from 1 February 2027, computing n, mean net R,
  cumulative R, peak-to-trough drawdown, worst trailing 30-trade sum and the running t. These looks are
  descriptive. No claim, no confirmation and no bar applies at them.
- **The one formal test**: at the pre-registered end date **1 January 2030**, a one-sided t-test of mean net R
  greater than zero at alpha 0.05. That date is three years of forward record, about 730 sessions. At the
  measured sd of 1.473R it detects 0.109R per trade at 80 percent power. **A null result on that date does not
  refute a 0.075R edge; it fails to confirm it.** That is stated here so the result cannot be read as more
  than it is.
- Multiplicity: the three stop rules below are one-directional sequential monitors and the single formal test
  stands unadjusted. Stopping early and then declaring failure is a decision, not a test, and will be recorded
  as a decision.

## 12. Stopping rules, pre-registered, any one ends the run

- **S1** Cumulative drawdown from the running peak exceeds **43.3R**, the largest drawdown measured on this
  construction over 2005-2025.
- **S2** Any trailing 30-trade sum falls below **-21.6R**, the worst 30-trade stretch measured over 2005-2025.
- **S3** The running mean net R has t of -2.0 or lower at any look with n of at least 200.
- **S4** Data integrity, which suspends rather than stops: more than five consecutive sessions missing inside a
  month that was pulled. The run resumes when the data is complete, and the missing sessions stay recorded.

If S1, S2 or S3 fires, the rule is failed and **no re-parameterisation is permitted**. The family stops, as
every other closed family in this programme has stopped.

## 13. What this run is not

- Not live. Paper only, and every row says so. A live stake needs the user's explicit approval, which has not
  been given.
- Not a confirmation machine. At the measured edge the forward record needs years to reach a bar of 2. Its
  practical value is to fail early, not to pass.

---

## 14. Note appended 12 December 2026, 08:06, on the parent's instruction. Sections 1 to 13 are unchanged.

**The cost basis in section 7 charges more than the historical figure this record will be compared with.**
The registered trade list behind the +0.0876R figure charges a flat 1.164 pips per round turn and no
slippage. Section 7 charges `0.0106 x P` pips plus 0.3 pips of slippage on stop exits, and 41.6 percent of
trades stop. On the same 2016-2025 sessions that is a cost of **0.0760R against 0.0634R**, so the record
this section governs starts from a lower base than the historical number:

| basis, 2016-2025, n 2,433 | gross | cost | net | t |
|---|---|---|---|---|
| flat 1.164 pips, no slippage (the historical figure) | +0.1510R | 0.0634R | **+0.0876R** | 2.93 |
| section 7 as written (0.0106P plus 0.3 pips on stops) | +0.1510R | 0.0760R | **+0.0749R** | 2.49 |

**The number to quote for this record is +0.0749R at t 2.49, not +0.0876R at t 2.93.** The cell is
unchanged and nothing here is a re-parameterisation; the two documents were describing different objects,
and the smaller one is the true one for the comparison the forward record will make. Source: ledger T990.

A reader who starts at this specification and stops here should not leave with the larger figure.
