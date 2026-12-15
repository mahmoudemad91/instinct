# Harness handoff (rebuilt 2026-12-07)

Original Round 12 code is gone. This is an independent rebuild from the spec in
HANDOFF-272cf280.md, plus the pass-rate sim and the forward recorder.

## Data
`/downloads/data/hist/{PAIR}_{YEAR}.zip` - HistData ASCII M1, 2015-2024, GBPUSD + EURUSD.
Timestamps are EST fixed (UTC-5); prep adds 5h. `/downloads/data/m1_{PAIR}.npz` holds
t (int64 epoch s, UTC), o/h/l/c. Rebuild with `python3 prep_data.py GBPUSD EURUSD`.

## Run the rule
`python3 range_break.py` - asia_range_break_time on 2019-01-01..2024-07-01, both pairs.
Spec: range = high/low of 00:00-07:00 UTC, first break after 07:00 fills at the boundary
(or at the bar open if gapped), stop at the opposite side, exit at 16:00 Europe/London,
one trade per session, skip if risk < 25% of range width.
Rebuild result: GBPUSD gross +0.076R, EURUSD -0.001R on that window. The original reported
+0.211 / +0.179 and could not be reproduced: 8 variants (`variants.py`) and a +-3h clock
shift sweep (`shift_sweep.py`) all land at +0.01 to +0.09R on cable. Do not quote the
original numbers as reproduced.

## Pass rate
`python3 passrate.py` - builds the 2015-2024 net R sequence (`/downloads/data/trades_rebuild_2015_2024.csv`),
then a day-level bootstrap (a day is the unit, both pairs together) through 2 Step Standard:
phase 1 +8%, phase 2 +5%, daily loss 3% of the day-open balance, static max loss 10% of the
phase starting balance. `python3 param_sim.py` does the same on a parametric win/loss shape.
Results in `/downloads/data/passrate_results.csv`. `python3 streaks.py` prints the raw tails.

## Forward recorder
`python3 forward.py range` at 07:05 UTC, `python3 forward.py settle` after 16:00 London.
Yahoo 5m bars, paper only, log at `/downloads/harness/forward_log.csv`. Wakes: 07:05 UTC
one-shot on 7 Dec, cron 18:05 Cairo Mon-Fri, weekly scorecard Fri 18:35 Cairo.

## Ruled out / known
- Cost basis: GBPUSD 1.69bp round trip, EURUSD 1.28bp (original's).
- HistData M1 has holes; gross is capped at -1R so a data hole is not read as a gap loss.
- The 3% daily limit cannot survive two 1R stops on the same day at 1.5% risk (3.15%).

## GBPJPY (2026-12-07 03:00)
Data: /downloads/data/hist/GBPJPY_{YEAR}.zip, npz at /downloads/data/m1_GBPJPY.npz. Pip 0.01.
Cost: 2.0bp round trip (1.8 pip spread + slippage). Cable 1.69bp for comparison.
Measured: GBPJPY median daily range 84bp vs cable 74bp; Asian range 30bp vs cable 20bp, so
cost is 6.7% of the Asian range vs 8.4% on cable. Gross falls by the same proportion
(gross/cost 0.93 vs 0.94), so net is the same: -0.005R. The pair does not fix the ratio.
Sweep (`gbpjpy.py`, 23 cells): range break net -0.005R; fade of the break gross -0.071 to
-0.111R (backwards, not weak); overnight long 22:00-06:00 UTC gross +3.24bp t 3.93, net
+1.24bp t 1.51, 2016 -2,201bp (Brexit); first London hour momentum +2.10bp gross, +0.10 net.
Daily Donchian 20/10 (`don_grid.py`): net +44bp/trade, t 2.43, 0.27R, 11.4 trades/yr, 8/10
years positive, and absent on cable (all 18 cable cells negative). Trend filter into one
intraday trade a day: nothing. Intraday Donchian H1/H4/H12 (`don_intraday.py`): frequency and
t trade off directly - best H4 50/20 is +0.109R t 1.49 at 40 trades/yr.
Verdict: nothing clears |t| 3.64 at M~730; nothing is within 10x of a challenge's required
0.18R/day. Do not re-run this family expecting a different answer.

## GBPUSD families not tested before (2026-12-07 03:05)
`gbpusd_families.py`, `carry_block.py`. Cost 1.69bp. Range break and Donchian not re-run.
Drift: long 22:00-06:00 UTC gross +2.32bp t 4.30, net +0.63bp t 1.16, 7/10 years positive,
2016 -695bp and 2022 -344bp. Short is the exact mirror (-4.30). Monday only: gross +3.07 t 4.17,
net +1.38 t 1.87. 21:00-07:00 and 23:00-07:00 are weaker and net negative.
Momentum: every cell gross 0.1-0.4bp, t under 0.5. Nothing.
Mean reversion: fade first touch of the edge gross -0.03 to -0.10R (t -1 to -1.6); fade the break
gross -0.11 to -0.13R (t -4.3, -6.9). Decisively negative: continuation is the right direction.
Carry in blocks: Mon 22:00 -> Wed 06:00 +3.08bp gross, net +1.39 (t 1.89), 52/yr. Mon 22:00 ->
Fri 06:00 +6.28 gross, net +4.59 (t 1.30), 2.4%/yr. Mon 22:00 -> Fri 22:00 (days included) -2.71
gross: the drift is overnight only.
Verdict: nothing clears |t| 3.65. Cable's carry is real gross and worthless net at retail costs.

## ROLLOVER ARTIFACT - read before any drift test (2026-12-07 03:11)
HistData M1 bid steps down 2-3bp in the 5 minutes into 22:00 UTC (17:00 New York) and partly
recovers over the next 30 minutes. Measured 21:55-22:00: AUDNZD -3.36bp, GBPJPY -2.62, AUDUSD
-2.40, GBPUSD -1.66. Any rule entering at the 22:00 open buys that step and books it as profit.
AUDNZD 22:00-06:00 looked like +6.73bp t 12.88 net +4.06 (10.5%/yr). Moving the entry to 22:30
gives +1.00, to 23:00 -0.49; all six pairs are negative by 23:00. The cable +2.32bp (t 4.30)
and GBPJPY +3.24bp (t 3.93) "carry" numbers are the same artifact.
RULE: never enter at 22:00 UTC on this data. Use 23:00 or later.

## AUD family (2026-12-07 03:10)
aud.py, aud_diag.py, aud_diag2.py, carry_fix.py. Cost: AUDUSD 2.11bp, AUDJPY 2.42, AUDNZD 2.68,
AUDCAD 2.92 (assumed retail spread + 1bp).
Cost as % of median daily range: GBPUSD 2.29 (best), AUDUSD 2.41, AUDJPY 2.62, GBPJPY 2.87,
AUDCAD 4.34, AUDNZD 5.12.
Range break net: AUDUSD -0.027R, AUDJPY -0.009, AUDNZD -0.109, AUDCAD -0.086. Momentum and fade
all negative gross. Donchian daily/4h negative on all four except AUDJPY 50/20 (+15bp, t 0.44, n 65).
Crash, worst single night: AUDJPY -824bp, AUDUSD -394, AUDCAD -237, AUDNZD -118; worst 20 nights
sum AUDJPY -4,986bp. AUDJPY is the crash pair and the weakest raw drift.
Verdict: nothing on AUD clears. The AUD family is closed.

---

## ROUND: INDEX ARTIFACT TEST (NAS100 Mon+Tue overnight; pre-FOMC drift)

Data: `data/ndx_1d.json` (^NDX cash, 2514 daily bars 2016-12-05..2026-12-04),
`data/nq_1d.json` (NQ=F daily), `data/nq_1h.json` (NQ=F 1h, 17405 bars, 730d),
`data/nq_5m.json` (60d), `data/ndx_1h.json` (^NDX 1h, regular hours only, 730d),
`data/fomc_dates.json` (77 announcement dates 2015-2024 parsed from
federalreserve.gov fomchistorical20XX.htm; 62 fall inside the ^NDX sample).
Scripts: `fomc_dates.py`, `index_audit.py`..`index_audit5.py`, `fomc_windows.py`, `roll_check.py`.

### 1. NAS100 Mon+Tue overnight: DEAD
Two readings of "Mon+Tue overnight":
- night ENDING Mon/Tue: +5.60bp (n987 t1.86) vs +4.23 (n1526 t1.93). Nothing.
- night STARTING Mon/Tue: +9.76bp (n988 t3.75) vs +1.53 (n1525 t0.64), diff +8.22 t2.33.
  Weekday split of that reading: after Mon +9.92, Tue +9.61, Wed +1.14, Thu +2.19, Fri +1.27.
Four ways it dies:
- 2020 alone: +39.83 vs -13.86 = +53.7bp differential. Drop 2020 -> +3.10bp t0.92.
  Drop 2022 -> +4.31 t1.21. Yearly diff: 2017 +0.28, 2018 -0.27, 2023 -7.59, 2024 -12.17.
- Tradeable instrument disagrees: NQ futures same nights (2y) -5.23 vs +8.26, diff -13.49.
  Cash over the same 2y: +6.59 vs +4.98, diff +1.61 t0.21.
- Last five years: 2022-2026 cash diff +5.47 t1.05.
- Entry shift (futures, 1h grid, 730d): 16:00 +6.6, 18:00 +2.3, 19:00 +3.7, 21:00 +4.0, 23:00 +3.3.
Unconditional drift is the whole story: all nights +4.77bp t2.68; all days close-to-close +7.95 t2.73.
Gross +9.7%/yr on notional under the Mon/Tue reading; net +5.7..+7.2%/yr at 2-4bp spread
+0.5-1.5bp/night financing -- all of it 2020.

### 2. Pre-FOMC drift: reproduces only on the Lucca-Moench window, and not as claimed
^NDX cash, 62 events 2016-12..2024-12, entry/exit anchored to cash session (16:00 close,
09:30 open):
- day-1 close -> day-0 open (LM window): +51.77bp t3.00 win64.5%. Control same window
  on non-FOMC days +11.83 t3.56. EXCESS +39.9bp, t~2.3.
- day-0 session 09:30-16:00 (contains the 14:00 release): -6.50bp t-0.38. Control +3.40.
  -> the return is NOT in the announcement bar and NOT in the settlement bar.
- day-1 close->close +26.72 t1.43; night into day-0 +25.04 t1.82.
- exit at announcement OPEN +51.8 vs exit at announcement CLOSE +18.5: holding through
  the announcement throws away 33bp.
- entry shifts: 2 days before +37.3 t1.24; 1 day before +26.7 t1.43; day-1 close +51.8.
- 2022 carries the overnight leg (+95.7bp); drop 2022 -> +13.1 t0.88.
- net after 3bp round trip + 1bp financing: +21.0bp t1.53.
- cannot be tested in NQ futures: only ~8 events inside the 730d 1h history.

### 3. Feed artifacts (both findings are index/CFD feeds)
- No bid-step anywhere in the 24h cycle on NQ 1h. Hourly means over 730d: max |2.53bp|
  at 13:00 ET (t1.38); every hour |t|<1.8; profile symmetric. Nothing like HistData's
  -2..-3bp at 22:00 UTC.
- DANGER SPOT: CME halt 17:00-18:00 ET. Yahoo carries 6-8 bars in those hours across
  730 days. Any window starting at 17:00 ET computes -66 to -114bp (t-3.0 to -5.8).
  Missing-bar artifact, not a price artifact.
- Quarterly roll: 8 roll dates in sample. 08:00-09:00 ET bars on those dates move
  +93/-86/+58/-56bp. Signs alternate -> expiry volatility, not a consistent splice.
  No month-of-year pattern in the 16:00 or 19:00 bar.
- ^NDX cash opens are clean: 0 of 2512 cases of open == prior close; 1.8% of overnight
  returns under 1bp.

---

## ROUND: UNTESTED FAMILIES (cross-sectional, calendar, event days, cointegration)

Data: `data/fx/{SYM}_1d.json` (Yahoo daily 2011-12..2026-12 for EURUSD, GBPUSD, USDJPY,
USDCHF, USDCAD, AUDUSD, NZDUSD, EURGBP, AUDNZD, AUDCAD) + existing HistData M1 for NFP.
Scripts: `fetch_fx.py`, `xsec.py`, `calflow.py`, `nfp.py`, `coint.py`, `coint2.py`,
`eurgbp.py`, `zfam.py`. 152 new cells, M about 950, bar |t| 3.7.

### 1. Cross-sectional currency momentum: DEAD
7-currency panel (EUR GBP JPY CHF AUD NZD CAD vs USD), long top k / short bottom k,
k=2,3; lookback 5/20/60/120; hold 1 or 5 days; 2bp round trip per leg.
Every gross is 0 or negative: best gross +0.38bp/d (L5 k2 h5, t0.51); best net +0.46bp/d
(t0.58) on the contrarian side L20 k2 h5. All 22 cells net negative or flat.
Year-by-year on the best gross config: 8 of 15 years negative.

### 2. Month-end / turn-of-month dollar flows: DEAD
Dollar = equal-weight short of the 7 currencies. 36 windows (entry -0..-5d, exit +0..+5d),
n=180 each. Best |t| is 1.45 (-1d to +1d, +6.74bp gross, net +5.24, t1.13). Nothing above
|t| 1.5 in 36 cells, which is what pure noise looks like. Shift test kills it: the same
window moved one day later is -0.20bp.

### 3. NFP: DEAD, and my first pass was a DST artifact
First pass with a fixed 13:30 UTC bucket gave -4.56bp t-2.79 on cable, -4.47 t-2.49 on
EURUSD, -4.73 t-2.26 on AUDUSD in the "release" bar. That is a DST error: NFP is 08:30
America/New_York, which is 13:30 UTC in winter and 12:30 UTC in summer. A fixed 13:30
bucket catches the release in only 5 months of the year.
Re-aligned to 08:30 ET, 118 releases 2015-2024:
  cable release bar -0.74bp t-0.75 | EURUSD -1.32 t-1.06 | AUDUSD -0.45 t-0.31
  control (non-NFP Fridays, same clock time): -0.07, +0.27, +0.23
Pre-release, post-release, 2h either side: every bucket |t| < 1.5. Nothing.

### 4. Cointegration / z-score reversion: one live candidate, below the bar
Half-lives from AR(1) on the 250d z: EURGBP 36d, AUDCAD 42d, AUDNZD 55d.
Grid on EURGBP (net of 2.20bp), look x entry-z x exit-z:
  look60 entry1.75 exit0.25 max120: 83 trades +53.92bp t2.96 win 80.7%
  look60 entry2.00 exit0.25:       65 trades +55.82bp t2.58 win 76.9%
  look40 entry1.75 exit0.25:      106 trades +40.36bp t2.77 win 79.2%
  18 of 27 cells positive. Excluding the best 3 trades: +41.1bp.
  shift test (entry delayed): 0d +53.9 t2.96, 1d +44.6 t2.65, 2d +38.4 t2.22, 3d +27.0 t1.51.
    Decays smoothly rather than flipping - the correct signature for reversion.
  year by year: 10 of 15 positive; 2016 -68, 2019 -77, 2013 -46 are the bad ones;
    2020 +276 (3 trades) is the best.
  worst single trade -524bp; profile is 80% wins with rare large losses.
AUDCAD: 75 trades +31.33bp t1.36 (look60 entry1.75). AUDNZD: 65 trades +2.64bp t0.13.
So it is EURGBP-specific, not a family effect, which is a reason for caution not comfort.

---

## ROUND: EURGBP CANDIDATE — OUT OF SAMPLE, COST, FREQUENCY, CHALLENGE SIM

Rule: 60-day z of log price; enter against the move when |z|>1.75; exit when |z|<0.25
or after 120 trading days; one position per pair at a time. Net of each pair's round trip.

### 1. Out of sample (params fitted on 2011-2018 only)
Best in-sample set was look40 entry2.0: 38 trades +65.85bp t1.81 -> OOS 2019-2026
41 trades +43.83bp t2.33. The reported set (look60 entry1.75): in-sample +43.93 t1.32,
OOS +62.36 t3.36. It does not decay. On the 4-pair cluster the monthly portfolio t is
3.20 (2011-18) and 3.64 (2019-26). PASSES.

### 2. Cost sensitivity (EURGBP, look60 entry1.75)
1.5bp +54.62 t3.00 | 2.2bp +53.92 t2.96 | 3.0bp +53.12 t2.92 | 4.0bp +52.12 t2.87.
Cost is about 4% of the average trade. Not fragile.

### 3. Frequency: the lookback lever fails, breadth works
Shorter lookback / lower threshold on EURGBP alone: 11.4 trades/yr at +24.79bp t1.69
(+2.8%/yr). The edge dilutes in proportion to the extra trades. No gain.
Breadth: same rule on 19 crosses. Individual monthly t: GBPCHF 3.06 (+78.9bp/mo),
EURGBP 2.93, CADCHF 2.71, EURCHF 1.97, AUDCAD 1.34, EURCAD 1.27 ... and the JPY crosses
negative (CHFJPY -1.54, CADJPY -1.02, GBPJPY -0.40).
4-pair CHF/GBP-EUR cluster (GBPCHF CADCHF EURGBP EURCHF): 306 trades, 20.8/yr,
mean +57.3bp, monthly portfolio t 4.87 over 148 months, 75% positive months, +3.6%/yr
per pair slot. Worst trade -638bp.
SELECTION CAVEAT: the 4 were picked from 19 by mean return. 2000 random 4-pair draws
reach monthly t 4.68 at the maximum vs the cluster's 4.87, so the cluster t is barely
above what cherry-picking gets you. The defensible unit is EURGBP alone (monthly t 2.93),
which was on the prior list before any test was run.

### 4. Challenge sim (2 Step Standard, +8% target, 10% static max loss, 1% risk/trade, 1R=100bp)
Cluster: pass 97.1%, breach 2.9%, median 12 trades to +8% = 6.9 months. Real path reached
+8% at trade 32 (2013-08-13, 16.8 months). Max DD on the real path -12.7% (after passing).
Worst 5-trade run -10.41%, worst 10-trade run -9.27% -> a bad run alone breaches the rule
if it lands before the buffer is built.
EURGBP alone: median 26 months to +8%. Unusable alone.

### 5. The risk that decides it: EURCHF is short volatility
On 2015-01-15 the 60-day z on EURCHF was -1.16, just under the 1.75 entry, so the rule had
no position going into the SNB de-peg (1.2008 -> 0.994 in one day, -17%). That is luck, not
design. At z -1.8 it would have been long EURCHF into a -1700bp move = -17R = the account
gone at 1% risk. Any mean-reversion book on CHF crosses is short a peg.

### 5b. CORRECTION to the SNB section above
The book was NOT short the peg. Positions across 2015-01-15:
  GBPCHF opened 2015-01-01 closed 2015-02-19 +629bp (short GBPCHF = long CHF into the de-peg)
  EURCHF no position (z -1.16), entered 2015-01-16, +519bp
  CADCHF entered 2015-01-16, +815bp
The reversion rule was long CHF because CHF had been pinned at the floor for three years.
So the tail is two-sided, not a one-way short-vol bet: on a 17% single-currency day the P&L
is decided by which way the z-score leaned, worth about 1600bp either way.

### 5c. Tail handling
Dropping EURCHF does not remove the tail: 3-pair book 235 trades, 16.0/yr, +63.1bp,
monthly t 4.75, worst trade still -638bp (GBPCHF 2019-05-15). Every remaining pair is a
CHF cross, so the exposure is the currency.
Stops make it worse (as expected for reversion):
  no stop 97.1% pass / 2.9% breach | 400bp 92.8/7.2 | 300bp 95.3/4.7 | 250bp 97.3/2.7
Risk sizing, both phases, 4-pair cluster:
  1.00%: phase1 6.9 mo, phase2 4.0 mo, breach 2.9%, worst 5-run -10.41%
  0.75%: 9.8 / 5.8 mo, breach 1.1%, worst 5-run -7.81%
  0.50%: 15.0 / 9.2 mo, breach 0.2%, worst 5-run -5.20%
About 11 months median to clear both phases at 1% risk. There is no setting that is fast
and safe at once; that trade-off is the strategy.

---

## FORWARD PAPER RECORD: Z-SCORE REVERSION (armed 2026-12-07)

Script: `reversion.py` (eval | status | weekly). State: `reversion_state.json`
(started 2026-12-07). Log: `reversion_log.csv`, one row per pair per session.

Books
  A  EURGBP alone
  B  GBPCHF + EURGBP + CADCHF + EURCHF, equal weight per pair slot (EURGBP logged as "A+B")

Rules, frozen as backtested and not to be re-optimised
  z = 60-day z of log close, sample std (ddof=1)
  entry at a close when |z| > 1.75, direction = -sign(z), filled at that close
  exit at a close when |z| < 0.25, or when bars held > 120
  one position per pair; the bar that exits cannot re-enter
  round-trip cost charged at exit: EURGBP 2.20, GBPCHF 2.60, CADCHF 2.80, EURCHF 2.00 bp
  1R = a 100bp move in the pair = 1% of the account at 1% risk per trade

PRICE SERIES AND WHY
The record uses Yahoo HOURLY bars reduced to the 22:00 UTC close (the New York close),
because that is same-day and is the boundary the recorder evaluates at. The backtest used
Yahoo's daily bar, which closes at 00:00 UTC. Both are the spot mid of the pair a retail
account trades, so both are holdable - unlike a cash index, which is what killed the
pre-FOMC idea. The two series are not identical:
  z correlation 0.963 (GBPCHF) to 0.977 (EURGBP), mean |dz| 0.16-0.20
  entry-decision disagreement 4.9-7.2% of days; ~85-90% of entry days shared
Backtested on the 22:00 series over its 719-day history with the frozen rules:
  EURGBP 13 trades +50.5bp t4.36 | GBPCHF 12 +70.6bp t2.21
  CADCHF 17 +46.7bp t1.52 | EURCHF 16 +56.3bp t3.31
All four positive and in line with the daily-series means (+54, +75, +62, +38), so the
series change does not remove the effect. It does mean roughly 1 day in 15 the record will
take a trade the original backtest would not have.

CHF TAIL LOGGING (Book B)
Every session logs, per CHF pair: dist_to_2015_pct (how far today's price sits from the
Jan-2015 extreme close), hist_worst_1d_pct (the pair's worst single day, GBPCHF -16.4%,
CADCHF -16.2%, EURCHF -17.2%), and tail_R_if_2015 (the R that worst day would cost an open
position: 16-17R). The status print states the aggregate "a 2015-style move would be X R
against the book" whenever a CHF position is open.

WAKES
  wakeschedule-01M97NVQ84SBQVGW47BZ4S322E  cron 15 0 * * 2-6 Cairo, threshold 20
  wakeschedule-01M97NVRQRKGJGG6HBC0F84P4R  cron 45 18 * * 5 Cairo, threshold 30
Reports to main only on an open, a close, a failure, or the weekly scorecard.
