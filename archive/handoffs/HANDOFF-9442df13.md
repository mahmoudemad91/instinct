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

## ROUND 14 - the four untested areas, indices excluded (7 Dec 2026)

Order given: 19-cross portfolio first, then XAUUSD, then weekend/holiday gaps, then
cross-asset gates. Indices excluded (no DAX, S&P, Dow, NAS100). Gold stays in.

### 1. THE 19-CROSS PORTFOLIO - breadth is a mirage
Same rule everywhere: 60-day z of log close, entry |z|>1.75 at the close, exit |z|<0.25
or 120 sessions, equal risk per slot, cost charged at exit, portfolio = daily MTM / cap.
181 months, 2011-2026.

| book | trades | /yr | slots used | %/yr per slot | monthly t | maxDD | worst 5-run |
|---|---|---|---|---|---|---|---|
| full 19, cap 6 | 682 | 45.5 | 5.59/6 | +1.6 | +1.34 | -17.2% | -41.70R |
| 14, CHF excluded, cap 6 | 647 | 43.1 | - | +0.8 | +0.68 | -18.8% | -39.55R |
| full 19, cap 4 | - | - | - | +1.3 | +0.97 | -18.6% | - |
| full 19, cap 10 | - | - | - | +1.5 | +1.48 | -11.2% | - |
| full 19, no cap | - | - | - | +0.5 | +0.82 | -6.8% | - |
| 4-pair CHF/GBP cluster, cap 4 | 306 | 20.4 | 2.21/4 | +2.9 | **+3.97** | -4.8% | -10.40R |
| single GBPCHF | - | - | - | +3.7 | +2.45 | -15.6% | - |
| single EURGBP | - | - | - | +3.1 | +2.58 | -13.7% | - |
| single CADCHF | - | - | - | +3.2 | +2.25 | -10.7% | - |
| single EURCHF | - | - | - | +1.8 | +1.89 | -7.9% | - |

ANSWER TO THE QUESTION ASKED: portfolio t (1.34) is BELOW the best single pair (EURGBP 2.58)
and far below the 4-pair cluster (3.97). Breadth is not real: the crosses are the same bet
repeated. Excluding CHF removes the whole result (t 0.68).

Selection test (port_rand.py, 200 random 4-pair draws, same framework): mean monthly t +0.71,
sd 0.91, 95th pct +2.32, max +3.58. The real 4-pair cluster at 3.97 beats every draw (0%).
The full-19 book at 1.34 is beaten by 25.5% of random draws, i.e. indistinguishable from a
random 4-pair book.

BUG FIXED: the first version marked positions at their cumulative LEVEL instead of the day's
change (-346%/yr, t -11.12). Fixed by tracking the last mark and accumulating daily changes.
The -346% figures are void.

### 2. XAUUSD - dead across the family, with one selection artifact
Series: HistData gold M1 fetch failed (HTTP 200, 0 bytes). Fallback GC=F COMEX front-month
via Yahoo: 3,771 daily bars 2011-12 -> 2026-12, 13,667 hourly 2024-07 -> 2026-12.
XAUUSD=X spot returned nothing. GC is a front-month continuous series: roll jumps of roughly
0.2-0.5% are embedded, which adds noise to returns and slightly contaminates level z-scores.
Gold cost from gold's own tick: GC 1 tick 0.10 = 0.38bp on 2,600 + ~0.12bp commission
= 0.5bp round trip. Retail XAUUSD CFD is ~2.5bp on spread alone plus ~1.1bp/DAY financing,
so a 27-day CFD hold carries ~32bp. GC is the tradeable series; no currency cost reused.

2015-2024 window: median daily range 1.16% of price, annualised vol 14.8%, 1186 -> 2618.

Daily families, net of 0.5bp (18 Donchian cells, 4 momentum, 1 z-reversion, 5 weekday, 3 break):
- Donchian, 18 cells: every t between -0.26 and +0.99. Best 50/10 +36.6bp, t 0.99.
- z-reversion 60/1.75: 46 trades, +3.41bp, t 0.05. Nothing.
- momentum 120d->20d: +22.5bp, t 2.73 on 2,371 OVERLAPPING 20-day trades. Non-overlapping
  version (one signal every 20 days): +1.43bp, t 0.04. As a continuous book rebalanced monthly:
  +38.4bp/mo, monthly t +1.03, 63/120 positive months, ~+4.6%/yr. Dead.
- weekday drift long, open->close: Mon -8.61 t -2.15, Tue +2.08 t 0.57, Wed -1.79 t -0.54,
  Thu +2.55 t 0.67, Fri +2.05 t 0.50. Nothing.
- prior-day extreme stop entry -> same-day close: LOOKED LIKE t 10.5, 10/10 years, both
  sides positive. IT IS A SELECTION ARTIFACT. Two errors found and fixed:
  (a) when the day gapped through the level the fill was booked at the level instead of the
      open, so the overnight gap was counted as profit. Fixed to fill at max(level, open).
  (b) the routine skipped days where BOTH extremes were broken (303 days, mean -55bp each),
      which cannot be known at entry. Those whipsaw days are the losses.
  Honest decomposition: gap-through subset (fill at the open) -1.36bp t -0.44; genuine
  intraday stop fill +9.04bp t 4.71 (still excludes the ambiguous days); hourly path version
  which resolves the ordering correctly +8.18bp t 1.32 over 415 trades. NOT a candidate.
  Fill-buffer sensitivity (0/2/5/10/20/40bp) does survive to t 4.81 at 40bp, so the direction
  is real; the magnitude is what the selection was paying for.
Session families on the hourly sample (730 sessions, SHORT - probe only):
  session range break +9.33bp t 2.16 (558 trades), failed-break fade -34.39bp t -7.53,
  drift long 07->21 UTC +2.07bp t 0.44. Break t 2.16 is under the bar and the sample is 2.4y.

### 3. WEEKEND AND HOLIDAY GAPS
7 FX pairs, M1 2015-2024, 3,611 weekend events. Gap = last bar before the weekend hole ->
first bar after, in ATR(14) units. Costs per pair.

Continuation is negative in EVERY bucket and horizon; fade is the mirror. Fade, exit 1 day
after the open, net:
| bucket | n | fade net | t | t, entering 1h late |
|---|---|---|---|---|
| 0.00-0.25 ATR | 2940 | +0.10bp | 0.12 | -4.03 (t -4.73) |
| 0.25-0.50 | 483 | +7.47bp | 2.91 | -5.02 (t -1.92) |
| 0.50-1.00 | 148 | +8.20bp | 1.67 | -8.70 (t -1.59) |
| 1.00+ | 40 | +46.02bp | 4.76 | +22.01 (t 2.17) |
Most of the fade is captured in the first hour after the Sunday open: the 1.00+ bucket keeps
only 26% of its gap after an hour but ~half the P&L is gone by then. So the direction is real
and the tradeable magnitude is not there at a fill you can actually get. Under the bar.
Holiday/midweek gaps: only 36 events, all in the smallest bucket, continuation +17 to +60bp
at t 1.2-2.0. n too small to mean anything.
Gold weekend gaps (GC 1h, 121 events, 2024-2026): best cell t 2.26. Nothing.

### 4. CROSS-ASSET GATES - one third of it could be run
BLOCKED: VIX and US 10y are unavailable. Yahoo returns HTTP 429 for every symbol from this
host (the earlier 19-cross and gold fetches used up the quota), FRED times out, stooq serves a
JS proof-of-work wall. Nothing was substituted for VIX or yields.
Dollar gate only, built from the same FX series as the signals (EUR 57.6, JPY 13.6, GBP 11.9,
CAD 9.1, CHF 3.6; SEK 4.2 dropped and weights renormalised). It is a proxy: +15.4% over
2015-2024, and its level path is not DXY's. Only the 20-day return sign is used.
Three pre-specified gates were planned, none swept: dollar 20d return > 0, VIX > its 252d
median, 10y 20d change > 0. Only the first ran.

| signal | base n / net / t | dollar rising | dollar falling |
|---|---|---|---|
| GBPUSD Donchian 20/10 | 145 / -15.74 / -1.20 | 79 / -19.72 / -1.09 | 66 / -10.97 / -0.57 |
| EURUSD Donchian 20/10 | 142 / -26.96 / -2.10 | 79 / -46.56 / -2.44 | 63 / -2.38 / -0.15 |
| GBPJPY z-reversion 60 | 51 / +11.75 / 0.22 | 27 / +43.18 / 0.86 | 24 / -23.62 / -0.24 |
| AUDUSD momentum 20/20 | 3077 / -13.03 / -2.86 | 1625 / -8.02 / -1.26 | 1452 / -18.64 / -2.85 |
No gated variant becomes profitable at significance. Best gated |t| 2.85 and its net is
-18.64bp. Gating splits the losses, it does not find an edge.

### M AND THE BAR
Cells added this round: gold ~39, gaps ~28, gates ~8 => M goes from ~950 to ~1,025.
Bar for a single cell at 5% after 1,025 tests: |t| ~ 3.9.
Expected cells clearing that by chance: 1,025 x 4.9e-5 = 0.05, i.e. none.
We found none. There is no ambiguity here to resolve.

## DATA PATH HARDENING for the reversion record (7 Dec, after the Yahoo 429)

Yahoo 429'd the four reversion symbols at 09:30:41 (0.0s response = edge block) and served
8/8 successfully at 09:32:12. Cause: my own bulk research pulls (19 crosses at two ranges,
gold 15y daily + 730d hourly). The evaluator makes four 120-day hourly requests, which is not
what trips it. Keep Yahoo research fetches out of 22:00-22:30 UTC anyway.

reversion.py changes (backup at reversion.py.bak):
- CACHE at /downloads/data/cache/{PAIR}X_1h.csv, seeded from the 09:17 json pulls: 17,212
  hourly bars per pair from 2024-02-20. Every successful fetch merges into it, never overwrites.
- RETRY LADDER: 3 attempts alternating query2/query1 with rotating UA and 15s/25s backoff; once
  the first pair fails all three the rest get one attempt, so a total outage costs ~45s.
- SESSION GUARD (a real hole, now closed): the session price is the close of the 21:00 UTC bar.
  The old code took the last bar at or before 21:00, so a missing 21:00 bar silently wrote the
  20:00 close as the day's close. Now the session only counts if the 21:00 bar exists, and a bar
  stamped inside the last 10 minutes is refused as still-forming. Verified: 720 settled sessions
  returned; with the clock at 21:45 UTC the forming bar is refused.
- LOUD FAILURE: an absent expected session now prints DATA MISSING with each pair's last settled
  session and exits 3. Before, it printed "nothing to evaluate yet", which hid the miss.
- LATE WRITE: the 22:00 close is session-defined, and Yahoo keeps 730 days of hourly, so a run
  that lands later the same night or next morning writes the correct price, stamped with when.
- RV_NOW / RV_ATTEMPTS env vars exist for testing the clock and the ladder.

Tested end to end on copies of the state and log: synthetic payload with today's 21:00 bar wrote
exactly four rows for 2026-12-07; blocked fetch printed DATA MISSING and exited 3 with no row.
Real log still absent, real state still started 2026-12-07 with no positions.

Second source tested and NOT used: ECB daily via frankfurter.dev covers all four pairs (GBPCHF
and CADCHF derivable from EUR legs) but it is the 16:00 CET fixing, so it would change the price
basis and the z mid-record. Cross-check only.

Pre-flight wake at 23:00 Cairo on 7 Dec. The 10:15 VIX/yield retry wake was deleted: main said
not to spend retry budget there until the user decides.

## ROUND 15 - forex-only discovery, six untested families (7 Dec 2026)

Data: local M1 for 7 pairs (GBPUSD EURUSD GBPJPY AUDUSD AUDJPY AUDNZD AUDCAD) 2015-2024, plus
the local daily/hourly json. No Yahoo network calls, so the reversion record's path was untouched.

### THE BUG THAT KEEPS COMING BACK
Skipping sessions where BOTH extremes of the prior range get broken is selection you cannot
execute. Compression family: skipping them gave +9.83bp gross, t 19.45, 13,445 trades. Resolving
every break from M1 and including those days gives +0.74bp, t -3.54. Gold did the same thing at
t 10.41 in round 14. ALWAYS resolve the break order from M1.

### ITEM 1 compression -> expansion (M1-resolved, net, 7 pairs pooled)
all days h1 15,412 (1,541/yr) gross +0.74 net -1.48 t -3.54 | NR4 h1 4,464 (446/yr) +1.63 / -0.59 / -0.80
NR7 h1 2,626 (263/yr) +0.91 / -1.30 / -1.36 | ATR contraction h1 148 (15/yr) +2.50 / +0.29 / t 0.08
Compression raises gross follow-through 0.74 -> 1.63 (NR4) -> 2.50 (ATR contraction). Average round
trip is ~2.2bp, so net is negative or zero everywhere. Mechanism real, cost bigger. DEAD.
The fade of the same break is the exact mirror; only the cost differs. The informative fade is the
failed-break version (run on gold, not run here).

### ITEM 2 intraday reversion (M1 -> hourly and 5-min, net)
hourly z 24h look entry 2.0: 16,637 (1,664/yr) gross +0.91 net -1.30 t -4.75
hourly z entry 2.5:          9,318 (932/yr)  +0.76 / -1.41 / -3.69
5-min z 5h look entry 2.0: 108,658 (10,866/yr) +0.47 / -1.75 / -36.52
session-average reversion (VWAP substitute): 20,951 (2,095/yr) -1.56bp; every pair negative
  (GBPJPY -2.93 t -3.60, AUDNZD -1.52 t -4.01, AUDCAD -1.98 t -3.49, AUDJPY -2.02, AUDUSD -1.46,
   GBPUSD -0.66, EURUSD -0.37)
Gross positive at every frequency, so the reversion is real and 0.5-0.9bp. Cost 1.3-2.9bp. Trade
count is NOT the constraint: 10,866/yr at 5-minute. No volume in the M1 feed, so VWAP was replaced
by the running session average and labelled as such.

### ITEM 3 the 16:00 London fix (30-min bars from M1, Europe/London, 17,330 pair-days)
Pooled bucket means bp: 14:00 -0.21, 14:30 +0.04, 15:00 -0.04, 15:30 -0.17, 16:00 +0.19,
16:30 -0.15, 17:00 +0.11, 17:30 -0.05. Pre-fix (15-16) +0.03bp, post-fix (16-17) -0.03bp.
Fade the pre-fix move: -2.15bp net, i.e. pure cost, mean per-pair t -8.35. No drift, no reversal,
and the fix print itself is +0.19bp = a quarter of the spread. DEAD.

### ITEM 4 synthetic triangulars
EURGBP vs EURCHF/GBPCHF hourly 2024-2026 (17,191 bars): residual sd 1.62bp, mean -0.99bp,
p1 -8.9 p99 +0.9; |resid| >2bp 8.97% of the time, >5bp 3.58%, >10bp 0.61%. Cross leg alone 2.20bp.
GBPUSD vs GBPJPY/AUDJPY x AUDUSD M1 (3.59m bars): sd 0.71bp, p0.1-p99.9 -5.1 to +5.5bp, four-leg
cost 8.64bp. The residual's whole range is narrower than the cost of expressing it. Not arbitrageable
for a retail account in principle, not just in practice. The large excursions are stale prints on
one leg. DEAD. (EURGBP has no M1 in this set, hence the two-year hourly for the exact triangle.)

### ITEM 5 multi-day swing momentum (NON-OVERLAPPING, net, 7 pairs pooled)
ret3 h3 6,027 -0.03/-2.24/t-1.71 | ret3 h5 3,619 -1.11/-3.33/-1.53 | ret5 h3 -0.27/-2.49/-1.91
ret5 h5 3,612 -3.70/-5.92/-2.68 | ret10 h5 3,605 -3.96/-6.18/-2.80 | Don10 h3 1,092 -4.76/-6.94/-2.16
Don10 h5 654 -4.57/-6.77/-1.23 | MA5/20 h5 242 -5.04/-7.28/-0.87
Five-day holds are negative in GROSS. The fade is therefore +3.7 to +5.0 gross, ~+1.5 to +2.8bp net
at |t| 2.7-2.8: the reflection of a loser, under the bar. DEAD.

### ITEM 6 seasonality - and a data finding that matters for every future intraday test
ROLLOVER, QUANTIFIED: mean hourly return by UTC hour, 7 pairs pooled, hour 21 is -2.46bp and hour 23
is +2.05bp, in ALL SEVEN pairs (21h -1.01 to -4.18, 23h +1.03 to +3.19). This is the HistData 22:00
UTC bid step plus recovery. ANY window containing 21:00-23:00 UTC measures the feed. My first
overnight column was exactly that window and gave weekday t of 4.15/6.95/8.82/2.79/7.71, all
positive. All artifact, void.
Clean weekday, 00:00->20:00 UTC, one obs per pair-weekday: Mon +2.90 t 3.28, Tue +1.10 t 1.47,
Wed +1.52 t 1.48, Thu -1.70 t -3.76, Fri -4.75 t -4.53. Months: max |t| 2.02 (Feb -60bp).
FRIDAY, the one nearly-alive cell: short 00:00->20:00 UTC net of cost = +6.97bp/Friday. Pooled
t 6.74 on 3,632 pair-days (correlation-inflated); honest version is one obs per week (519 weeks)
+6.97bp t 3.77. 8 of 10 years positive, negative in all 7 pairs, negative in BOTH halves for all 7
pairs, per-pair t 1.81-3.02, worth +3.6%/yr per pair per unit of notional. Below the 3.91 bar and
it is a seasonality cell, so NOT a candidate. OOS check on 2011-2014 failed: Yahoo FX daily bars
have open = prior close to within 0.5-0.9bp, so they cannot measure an intraday window. Also note
for future work: never use Yahoo FX daily OPEN for anything.

### M
~52 cells added, M ~1,025 -> ~1,077, bar |t| 3.91 at 5%. Expected false positives among the new
cells 0.002. Largest new t is Friday at 3.77. Nothing is a candidate.

## selgate.py - THE BOTH-EXTREMES SELECTION GATE (added 7 Dec, mandatory)

No equivalent test existed in the harness before this. Two bugs of the same class in one day
(compression +9.83bp/t 19.45 -> +0.74bp, gold t 10.41) forced it.

selgate.py provides:
- causal_break(): walks a session's bars in order and stops at the decision bar. Never sees the
  future. Returns side, price, bar. If one bar contains BOTH extremes it returns both candidate
  fills and marks the case ambiguous instead of dropping it.
- outcome_label(): separate function, looks only at bars AFTER the decision. Later touches of the
  other extreme are labels, never entry filters. The entry rule never calls it.
- bounds(pnl_long, pnl_short): conservative bracket for same-bar ambiguity - the mean if every
  ambiguous case resolved favourably and if every one resolved unfavourably. Rule: a candidate
  whose LOWER bound is not positive is not a candidate. No tick data for these pairs, so bounds
  are the honest answer.
- fixture(): two synthetic sessions sharing every bar up to the decision bar, one where the
  second extreme breaks later and one where it never does. Asserts eligibility, decision bar,
  side and price are identical. Also asserts the fill is the OPEN when a bar gaps through the
  level (the round-14 gold bug) and that same-bar ambiguity returns bounds. 8 checks.
- require_gate() / precondition(): raise unless the fixture passes.
- audit(events, session_of, prior_of): re-derives each recorded entry from data truncated at its
  own decision bar and reports mismatches.

EVERY research script that reports a candidate must call selgate.precondition() first.
The range-break forward recorder places stop entries, so run audit() over its log the first time
it logs an actual break. The reversion books are close-to-close z-scores with no range logic, so
this bug class cannot apply to them; their frozen rules are untouched.

## ROUND 16 - forex discovery round 2, six areas (7 Dec 2026)

1. FAILED-BREAK FADE: 15,528 breaks, 37.0% fail (per pair 34.8-39.3%), 63.0% hold. Fade the
   failure net: h1 5,741 (574/yr) gross -0.51 net -2.73 t -4.78; h2 +0.39/-1.83/-1.91;
   h3 +0.28/-1.94/-1.60. Gross ~0 at every horizon. Knowing a break failed says nothing. DEAD.
2. LONG-HORIZON TREND (6 pairs, 181 months, 2011-12..2026-12, equal weight): 1m monthly LS
   -0.82%/yr t -0.75 mdd -21.7% turn 51%; 3m -0.80 t -0.71; 6m -0.15 t -0.14; 12m LS +0.39
   t 0.32; 12m LO +1.65% t 1.07 mdd -9.0% turn 25%; 12m quarterly LS -0.56. Every cell negative
   except 12m long-only. Cost at this turnover is ~0.1%/yr, so it is not a cost story. DEAD.
3. MULTI-PAIR CONFIRMATION: momentum gets WORSE with agreement (-13.55 gross unfiltered ->
   -18.61 at 5 of 7 -> -41.74 at 7 of 7, t ~-2). 3 of 7 never binds for momentum (qualifies on
   128 of 128 dates). Donchian 3 of 7: 41 trades gross +9.44 net +7.37 t 0.24. Donchian 5 of 7
   and 7 of 7: ZERO qualifying dates in ten years. DEAD.
4. OWN-VOL GATE (20d vol vs own trailing 252d, terciles fixed, no sweep): 21 per-pair cells.
   Pooled low vol +12.57bp net (mean per-pair t +0.43), mid -17.82 (t -0.66), high -0.64
   (t -0.18). 5 of 7 pairs positive in low vol. But AUDJPY low vol +76.1 t 2.74 IS the pooled
   number. Largest |t| 2.74. Only 2 of 4 planned families gated (Donchian + momentum).
5. SESSION HANDOVERS (Tokyo 00:00-07:00 UTC into 07:00-08:00; London into NY open in
   America/New_York): cont gross -0.16 to +0.56bp, every net negative, |t| 8-16 = the cost being
   near-deterministic vs a tiny dispersion, NOT a signal. DEAD.
6. DOLLAR-FACTOR RESIDUAL: PC1 of the 7 pairs' daily returns, 47% of variance, loadings all
   negative (-0.17 AUDNZD to -0.49 AUDUSD). Residual reversion 20d/60d: 1,052 trades, +9.09bp,
   mean per-pair t +0.42, best cell AUDNZD 60d +32.3 t 1.78. DEAD.

M: +62 cells, ~1,077 -> ~1,139, bar |t| 3.93. Expected false positives 0.003. Largest t 2.74.

## ROUND 17 - FORGE: build the best honest strategy from the reversion mechanism (7 Dec 2026)

Scripts: forge.py (S1-S3 baseline, S5), forge2.py (A-F, the fast numpy version, canonical),
forge3.py (risk profile + challenge arithmetic at equal book risk). forge2.py is the one to
rerun: ~7s. Precomputes PG[(pair, params)] trade arrays and PM[(pair, params)] monthly sums,
so any block slice is a mask.

THE RESULT. Trading all 19 pairs with NO selection and parameters re-picked every 6 months on
the trailing 504 days: 1,865 trades 2013-07..2026, 138/yr, +17.0bp, t 3.84, monthly t 2.42,
+16.6% at 1% book risk, maxDD -2.8%, worst5 -1.4%. The hindsight 4-pair cluster over the same
period: +60.9bp, monthly t 4.87, +42.0%, maxDD -3.1%. The forged version is ~40% of the cluster
on the same drawdown, and the selection step is why.

1. RULE-BASED SELECTION (phi of 60d z < 0.95 in both halves of trailing 504d, HL ratio <= 2.5,
   >= 3 trades, top 4, 6-month blocks, past data only):
   criterion          n   mean_bp    t  monthly_t  final%@1% maxDD%@1% worst5  final/DD
   halflife          232   +28.8  +2.05   +1.85     +16.7    -7.4    -3.5    2.3
   trailing_pnl      215   +34.8  +2.44   +2.45     +18.7    -7.9    -3.5    2.4
   low_vol           237   +24.0  +1.65   +1.53     +14.2    -7.4    -4.6    1.9
   halflife+trailpnl 229   +33.8  +2.44   +2.23     +19.4    -7.4    -3.5    2.6
   no_selection     1218   +21.1  +3.13   +1.80     +13.6    -3.7    -2.4    3.7
   FROZEN_4 (hindsight) 276 +60.9 +5.40   +4.87     +42.0    -3.1    -2.6   13.5
   Selection buys +3 to +14bp of edge and doubles the drawdown. Best risk-adjusted book has no
   selection in it. Half-life (the structural criterion) is the weakest; trailing P&L is best.
2. MULTI-LOOKBACK: z20 +9.0bp t 2.33, z60 +12.7 t 1.78, z120 +35.4 t 2.84. The edge is at the
   long end, not spread across the three. Pooled t 4.01 is one event counted three times;
   concurrency avg 30 open, max 51. Not a book. REJECT as specified.
3. FASTER EXITS: 0.75/60 -> 1,645 trades, 111.6/yr, +14.3bp, t 2.77, hold 17.7d, occupancy
   43.6% vs 0.25/120's 1,282 / 87.4 / +12.7 / 1.78 / 30.6d / 58.8%. Better on all three axes.
   0.75/20 breaks it (+5.8bp). Adopted.
4. SIZING: vol-scaled +16.5% vs flat +16.7% (maxDD -6.7 vs -7.2) -> no protection, because the
   franc shock came in the calmest vol. Per-currency cap binds on 0 of 232 trades -> decoration.
   Tail/edge: GBPCHF 1645bp/74.7bp = 22x, EURCHF 1721/37.8 = 46x. No size makes that survivable
   and still leaves the edge worth collecting. Jan-2015: book was SHORT GBPCHF (+629bp) and held
   no CADCHF/EURCHF. Net positive by luck; long the three CHF pairs it would have been -48R.
5. 45-DAY ARITHMETIC (the ceiling): 2.1 trades per 45 days at 1% book risk -> expected +0.15%.
   +8% needs 111 trades = 6.5 years. At the sizing where the historical maxDD is exactly 10%:
   pass 2.4% for the hindsight cluster, 0.0% for the honest book and for all-19. To reach a 30%
   pass rate you need 16x book risk, where the worst 5-trade run is -54% and breach is 14%.
   The challenge needs ~8x the risk the 10% rule allows. Not a strategy problem.
6. WALK-FORWARD: stable to the parameter rule (monthly t 2.18/2.12/2.42/2.12 at trailing-window
   minimums of 60/100/150/250). 12 of 14 years positive, worst 2022 -7.0bp. Shifted entry
   +14.1bp t 2.40, keeps 83% of the edge.
7. SELECTION vs EFFECT: broad effect (no selection) +21.1bp monthly t 1.80; best causal selection
   +34.8bp monthly t 2.45; hindsight max +60.9bp monthly t 4.87 = rank 1 of all 3,876 4-pair
   books. Split-half: top-20 by first half average second-half monthly t 2.76 vs 1.35 for the
   average book, half-to-half correlation +0.35 -> selection persists at ~half strength. So of
   the 60.9bp: ~21 effect, ~14 recoverable, ~26 hindsight premium.
   Cluster is not peg-driven (EURCHF +42.0bp after Jan-2015 vs +20.4 during; EURGBP +70.6 vs
   -6.2) and not one pair wide (dropping EURCHF: +67.3bp, monthly t 4.74, better than with it).

M: +~28 cells, ~1,139 -> ~1,167, bar |t| 3.94. Forged book t 3.84 and monthly t 2.42 are both
under the bar: it is the best honest version and still not a candidate. Cluster t 5.40 is over
it and is the maximum of a 3,876-cell search.

OPEN: the cluster has 15 positive years of 15 at 20 trades/yr. Smoother than a real edge should
be, artifact not found. Forward record is the only test.

CORRECTION LOG: the first selection table sent to main had four uncomputed cells (halflife,
low_vol, halflife+trailpnl risk columns, and a mismatched drawdown for trailing_pnl). Corrected
in a follow-up with the table above. Lesson: the risk columns were never printed by forge2.py
section A; do not fill a table from adjacent statistics.

## ROUND 18 - push the lookback out, retune, JPY exclusion, final walk-forward (7 Dec 2026)

Script: forge4.py (~8s). Sections S1 ladder, S2 grid, S3a ex-JPY, S3b sides, S4 walk-forward,
S5 decade split.

CORRECTION TO THE BASELINE: the forged book from round 17 is +16.6% / -2.8% = ratio 5.9. The
"ratio 3.7" that was being quoted is the no-selection FROZEN-RULES book (13.6/3.7). Always
recompute the ratio from final% and maxDD%; do not carry one across rows.

S1 LOOKBACK LADDER (19 pairs, entry 1.75 exit 0.25 maxhold 120 held fixed):
  z20  2888 213.9/yr  +9.0bp  t 2.40  mt 2.53  +13.7%  -4.8%  ratio 2.83
  z60  1349  99.9     +12.7   t 1.83  mt 1.80   +9.0   -6.4   1.42
  z120  799  59.2     +36.6   t 3.06  mt 2.70  +15.4   -7.7   2.00
  z180  584  43.3     +48.0   t 2.94  mt 2.91  +14.7   -6.9   2.14
  z250  473  35.0     +34.3   t 1.70  mt 1.87   +8.5   -7.5   1.14
  z500  312  23.1     +78.4   t 2.83  mt 2.00  +12.9   -3.2   4.00
Rises to 180, dips at 250 (same dip in the ex-JPY table, so it is in the data), jumps at 500.
maxhold 120 is a mismatch for z500 (the z barely moves in 120 days) - the S2 grid corrects it.

S2 GRID ON z500 (4 entry x 3 exit x 3 maxhold = 36 cells). Entry is INTERIOR at 1.75. Exit and
maxhold are both at the BOUNDARY (ratio rises monotonically to exit 0.75 and maxhold 2x lookback),
so 0.75/1000 is the edge of the grid, not an optimum. Best cell with >=150 trades:
entry 1.75 / exit 0.75 / mh 1000 -> 255 trades, +107.7bp, t 4.15, mt 3.81, +14.5%, -2.3%,
ratio 6.39. The 2.5-entry rows show the small-sample trap: entry 2.5 / exit 0.75 / mh 500 gives
ratio 7.48 on 120 trades and a 1.6% drawdown, which is a handful of winners, not a better rule.

S3a JPY EXCLUSION CONFIRMED AT EVERY LOOKBACK (pre-specified, one exclusion):
  mean bp, all 19 -> 14 ex-JPY: z20 9.0->11.0, z60 12.7->24.3, z120 36.6->48.4, z180 48.0->68.8,
  z250 34.3->57.5, z500 78.4->116.7. The five JPY crosses ALONE at z500: 83 trades, -27.5bp,
  t -0.43, -16.0% drawdown. Yen crosses trend, they do not revert. Cleanest result of the round.
S3b LONG vs SHORT on z500: symmetric. long 150 tr +81.8bp t 2.05 ratio 1.79; short 162 tr +75.2bp
  t 1.95 ratio 1.89. No carry asymmetry.

S4 FINAL WALK-FORWARD (lookback, entry, exit, maxhold all re-picked each 6-month block on the
trailing 756 days, 36-cell grid, min 25 trailing trades):
  WF 14 ex-JPY   330 tr 24.4/yr +70.0bp t 4.07 mt 3.47 +16.5% -2.5% ratio 6.49  +1.22%/yr
  WF 19 pairs    620 tr 45.9/yr +36.5bp t 2.85 mt 1.97 +11.9% -5.3% ratio 2.23
  z60 frozen    1296 tr 96.0/yr +23.4bp t 3.56 mt 2.47 +16.0% -3.2% ratio 5.06
  z60 ex-JPY     972 tr 72.0/yr +31.5bp t 4.57 mt 3.16 +21.9% -3.7% ratio 5.90
  z180 ex-JPY fix 378 tr 28.0/yr +66.2bp t 3.93 mt 2.94 +17.9% -3.6% ratio 4.95
  z500 all19 fix  206 tr 15.3/yr +126.4bp t 3.32 mt 2.78 +13.7% -3.6% ratio 3.77
  Same return, smaller drawdown, 4x the per-trade edge, a sixth of the trades. Ratio 6.49 vs 5.90
  = ~10% better, not a doubling. The 19-pair WF at 2.23 shows the JPY exclusion does most of the
  work, not the lookback; the fixed long-lookback cells alone (4.83-5.23) are NOT better than
  z60 ex-JPY frozen (5.90). Only the combination improves, which is where I have least evidence.
  Block-level trade counts for z500 blocks are 2-15, far too few to be selecting on.

S5 DECADE TEST: NOT a 2010s artefact - the reverse. 14 ex-JPY, 2011-18 vs 2019-26 mean bp:
  z20 +4.3 (t 0.64) / +16.6 (t 3.78); z60 +13.3 / +33.8; z120 +47.6 / +49.1; z180 +76.8 / +61.8;
  z250 +70.6 / +47.1; z500 +125.7 (t 2.10) / +111.7 (t 3.49). The FAST lookbacks are the
  decade-dependent ones (all-19 z20 is -1.2bp in 2011-2018). WF book: 2013-18 213 tr +45.5bp
  t 2.34; 2019-26 117 tr +114.6bp t 3.48.

CEILING: ratio 6.49 with a 2.5% maxDD -> 4x book risk to reach the 10% limit -> ~4.9%/yr ->
8% in ~1.6 years (was 2.0). Verdict on the 45-day challenge unchanged.

BEST HONEST CONFIG: 14 pairs ex-JPY, z 180-500, entry 1.75, exit 0.75, maxhold 2x lookback.
20-25 trades/yr, +70 to +120bp/trade, ~+16% over 13.4y at 1% book risk, 2.5% maxDD.
M ~1,231, bar |t| 3.94. WF t 4.07 clears it by 0.13 after 64 cells - not a pass.

METHOD NOTE: the round-17 walk-forward was structurally rigged toward fast lookbacks. Its
eligibility rule required 150 trades in a 504-day trailing window, which a 500-day z cannot
produce. Any parameter whose natural trade rate is below the eligibility threshold will never
be selected no matter how good it is. Scale the threshold to the parameter, or use a trailing
t-statistic, and always check that the winner was actually eligible.

## ROUND 19 (forge5.py): dislocation sizing and compression on the 14-pair walk-forward book
Baseline reproduced in forge5's daily-close engine: n330, +70.0bp, t4.07, +16.5%, dd -2.5%, ratio 6.62 (forge4 said 6.49; small engine difference, comparisons below use 6.62 same-engine).
L1 size by |z|/entry_z, caps 1.5x/2x: ratio 6.86 / 7.12 (avg exposure 1.12 / 1.13). Split-half 2013-18: 2.72 -> 2.78 / 3.03; 2019-26: 4.24 -> 5.00 / 5.16. Spearman(|z|/entry, pnl) = -0.04, so no monotone edge; the gain is 6 trades above 1.5x entry (+392bp avg). Not material.
L2 ATR5/ATR20 gate: compressed only n90 +17.5bp t0.56 ratio 0.56; expanded only n240 +89.6bp t4.38 ratio 6.60 (= flat 6.62). Compressed trades earn ~0 in 2013-18 (+0.5bp) and are noisy later; removing them cuts final% 16.5 -> 15.4 and does not lift the ratio. NR4 secondary: NR4 n74 ratio 1.44, not-NR4 5.11.
M +6 cells (2 sizing, 2 ATR, 2 NR4) -> ~1,237, bar ~3.94. Nothing passes.
Book C params record now logs runner_ups and best_per_lookback with gap_to_pick_bp (Main request 10:01).

## ROUND 20 (forge6.py, f6one.py): learned models, walk-forward, 14 ex-JPY pairs
Features: z at 6 lookbacks, vol-normalised 1/5/20d returns, ATR5/20, vol level. Target: forward h-day return (bp, clipped 400). Pooled across pairs, retrained each 6-month block on rows whose forward window ended before the block (purged). Trade when |pred|>20bp, hold h days, no overlap, same costs. Models: HistGradientBoosting (depth3), MLP(64,32). h in 5/10/20.
Results (ratio): hgb h5 -0.20, h10 1.27 (n2054, +5.1bp, t1.42), h20 0.09; mlp h5 -0.75, h10 -0.63 (t-2.28), h20 see report. Baseline 6.62. Shuffled-label control hgb h10: -0.47.
M +6 cells (+2 shuffled controls not counted) -> ~1,243, bar ~3.94. Nothing passes; best learned t 1.42.

## ROUND 21 (fetch_hist.py, prep_data.py, e2.py/e2b.py, forge7.py, forge8.py, forge9.py)
Dukascopy datafeed times out from the sandbox (checked 10:16, curl 25s timeout; only 38 cached GBPUSD days exist). HistData M1 works: all 14 reversion pairs 2015-2024 downloaded and converted to /downloads/data/m1_{PAIR}.npz (EST+5h, UTC). Hist zips in /downloads/data/hist. CFTC TFF via publicreporting.cftc.gov gpe5-46if saved to /downloads/data/cot_tff.json (6 ccy futures, 2010-2026).
1. Asian range break (00-07 UTC range, opposite-side stop, 16:00 London exit), 14 pairs, 2015-2024: n35,104, gross +0.09bp, net -2.55bp, t-14.9. Every year negative net. Dead.
2. Independent-source check of z-reversion (forge7): walk-forward 2017H2-24 on M1 20:00UTC closes n102 +173bp t6.51 monthly t4.5 ratio 9.93; same engine on Yahoo same window n114 +167bp t6.03 ratio 11.09. Edge is not a Yahoo artefact. Not a new sample in time (same edge found on Yahoo), so not a pass.
3. Learned trees with intraday features (forge8): h5 ratio 0.91 (n1397, t1.16), h10 -0.08, shuffled control -0.53.
4. COT (forge9): standalone follow ratio -0.78 (t-2.08), fade 0.49 (t0.47). As condition on the 6.62 book: crowd-opposed n192 ratio 6.78, crowd-aligned n138 ratio 1.96. No material change.
M +11 cells -> ~1,254, bar ~3.94.

## ROUND 22 (forge10.py, forge11.py): how challenges are passed, and the pass arithmetic
CORRECTION to every earlier ratio: drawdown was measured on closed-trade equity by exit date. Marked to market daily (forge11.py) the 6.62 book has maxDD -5.2% not -2.5%: ratio 3.20, worst day -1.67%. Annual return 1.19%/yr at k=1; sized to a 10% MTM drawdown (k=1.92) about 2.3%/yr, not 4.9%. Yahoo daily closes still hide intraday extremes, so true MTM DD is worse.
Trade stats of the book: win 69.4%, payoff 0.80, profit factor 1.82, max 7 consecutive losers, 24 trades/yr.
Challenge sim (+8% before -10% static within 32 sessions), historical fresh attempts, MTM: k=4 pass 4.2% (timeout 94%); k=20 34% (bust 10%, 5%-daily-limit bust 30%); k=40 40.6% (daily-limit bust 49%); no daily limit: k=40 pass 53% bust 38%. Zero-edge control (same vol, demeaned) k=20/40: 49.8%/53.1% vs with-edge 55.9%/57.3%. Gambler's ruin no time limit: 55.6%.
Sources: propsim.markets/prop-trading-index (2026-11-30), financemagnates FPFX 2024-09-18, propdatalab.com/prop-firm-pass-rates (2026-10-02), fundednext Feb 2026 payout report, matanalabs.com prop-challenge-reality-check, completetradersedge breached-vs-passed.

## ROUND 23 (forge12-15, mkh1.py): FundingPips 2-Step Standard rules rerun, and search for the pass-probability objective
Rules: help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard (checked 10:46 Cairo). P1 +8%, P2 +5%, static max loss 10% (equity incl. floating, touch = breach), daily loss 3% or 5% of max(open balance, open equity), incl. floating, reset 22:00 UTC winter, min 3 trading days (none with 3% add-on), NO time limit, inactivity breach after 30 days with no completed trade, 1:100 forex, 14 reversion pairs all listed, target needs open trades closed. Master: no overnight/weekend holding without Swing add-on (forex 1:30, $10/lot), 35% consistency on On Demand only, strike system at 1% loss per trade idea. $100k fee $652 (app.fundingpips.com checkout).
Sim (forge12/15, daily-close marks = floor on bust risk, 494 overlapping starts): slow 14-pair book k=10 funded 25.5%; 3% daily limit worse; inactivity rule kills it unless a filler trade every <30 days. Intraday hourly MR (forge13, 36 cells, train 2015-19 / test 2020-24): no edge; best train cell +2.0bp t1.6 -> test +0.8bp t0.8. z20/z60/z120 books funded 7-20%. Portfolio circuit breaker (flatten at -2.5% from day baseline) lifts the slow book to 38-62% funded but unstable across halves and tuned on the same history.
M ~1,296 (36 intraday cells, 3 re-admitted rules, 3 breaker settings), bar ~3.95.

## ROUND 24 (forge16.py, forge17.py): FundingPips 3% daily, 45 days
Slow 14-pair book, MTM daily close, 3% daily, 10% static, 32 sessions per phase, 1,140 start dates: best P1<=45d 22.8% (k=80, 5.7x/trade, bust 46%); best FUNDED 7.3% (k=60, no breaker, bust 47%). Circuit breakers (1%, 2%) lower the 45-day rate. Fee $652: ~$8-9k per funding at 7%.
Shape-agnostic MC (forge17): needs expectancy >=0.2R/trade at ~3 trades/day and 0.75% risk for 82-88% P1; zero-edge coin flips at 2.9% risk pass ~55% P1 / ~36% funded (churn-and-burn, prohibited by FundingPips terms).

## ROUND 25 (forge17b.py, forge18.py, forge19.py, forge20.py): the 55%/2:1 shape
Priced it first (forge17b, E=+0.65R, 3% daily, 10% static, 32 sessions/phase): 1 trade/day at 0.5% risk -> P1 80.0%, funded 75.6%; 0.75% -> 92.4%/90.5%; 1.0% -> 96.6%/95.5%; 1.5% -> 97.7%/96.3%. 2 trades/day at 0.5% -> 99.1%/99.0%. At 0.5-1% risk the 3% daily floor never binds. So if the shape were real the challenge is nearly a formality; the whole problem is the edge, not the sizing.
Then tested whether the shape exists at daily scale, 14 ex-JPY pairs, 2012-2026, round-trip costs, 6-month walk-forward with selection on trailing net expectancy:
 - Donchian breakout + 2R target (45 param sets/pair, 630 cells): every one of the 45 pooled cells negative in sample (best -0.035R). OOS 1,602 trades: win 36.3%, payoff 1.47, E -0.094R, t -3.14; negative in 10 of 13 years.
 - MA cross + 2R (504 cells): OOS 791 trades, win 36.7%, payoff 1.51, E -0.076R, t -1.75.
 - Breakout with 200-day filter, stops to 3 ATR (378 cells): OOS 1,601 trades, win 39.7%, payoff 1.28, E -0.080R, t -2.98.
 Realised payoff is 1.3-1.5 not 2.0 (timeouts, gaps). Breakeven at 1.47 payoff is 40.5% wins; realised 36.3%.
Pass probability of the realised breakout shape (forge19, real calendar, 15.3 trades/45d): 1% risk -> 16.1% P1 / 3.4% funded; 2.5% risk -> 32.2% P1 / 9.9% funded with 55% daily-limit breaches. Win-rate sensitivity at 0.5% risk, payoff 1.47: 45% -> 3.2% P1, 55% -> 19.0%, 60% -> 34.0%.
Record length: breakeven at 2:1 is 33.3%. 50 trades = 3.1 sigma above it, 85 = 4.0 sigma (our bar). Telling 55% from 45% needs ~200 trades for 2 sigma, ~445 for 3 sigma. 0.65R at 0.5% risk, 1 trade/day implies 0.33%/day, ~7%/month.
M +1,512 cells (630+882) -> M about 2,826, bar |t| about 4.0.

## ROUND 26 (forge21.py, forge22.py, forge23.py): classic CTA trend, trailing stops, large targets
Chandelier family (Donchian entry, chandelier trail 3/5/8 ATR, initial stop 2-4 ATR, holds 60-250d), 14 ex-JPY pairs, 108 cells/pair: OOS 1,036 trades, win 30.0%, payoff 1.61, E -0.171R, t -4.30, negative 11 of 13 years.
Wide trail (8/10/12 ATR, 250-500d) + Turtle System 2 (entry N breakout, exit opposite M-day extreme, 4-6 ATR or no stop): OOS 1,315 trades, win 32.0%, payoff 1.37, E -0.148R, t -5.03.
JPY crosses (CADJPY CHFJPY EURJPY GBPJPY NZDJPY), 585 cells: OOS fixed 2R -0.108R (t -2.10, n582), chandelier -0.117R (t -1.15, n290), turtle -0.049R (t -0.73, n384). Nothing positive.
Why payoff never reaches 2.5-3.5: R denominator is the initial stop while the trail gives back part of the peak, and this universe of crosses mean-reverts. Only cells with payoff 10-17 had 33-38 trades in 14 years and died out of sample.
Pass sim (3% daily, 32 sessions/phase): chandelier at 2.5% risk 23.4% P1 / 12.9% funded with 51% daily breaches; turtle 16.0% / 3.7%; JPY turtle at 1.5% risk 41.9% P1 / 21.8% funded on n=384 (too few trades to trust). All of these are variance capture on negative-expectancy series.
M +2,853 cells -> M about 5,700, bar |t| about 4.2. Four trend families, two universes, ~5,000 OOS trades: nothing positive.

## ROUND 27 (fetch_alt.py, forge24-27.py): universe opened to metals, indices, crypto, energy
Gates run: selgate fixture PASS (printed at the top of every forge24-27 run). Index work uses futures (NQ=F etc); the ^NDX-vs-NQ comparison was measured, not assumed: F2R 20/2/20 gave ^NDX +0.170R vs NQ +0.278R, chandelier ^NDX +0.262R vs NQ +0.179R, so no monster session-gap edge in this engine, and neither is usable anyway. Roll-gap scan: bars with >2 ATR overnight gaps 0.3% GC, 1.8% SI, 0.0% NQ, 0.1% ES, 0.1% CL, no roll-weekday clustering. Data in /downloads/data/alt/ (Yahoo, 20y).
Walk-forward trend on 15 instruments, families pooled: metals +0.160R (t 1.58) but top 5 trades are 87% of the total and monthly-mean t 0.74; indices +0.115R (negative without the top 5, monthly t 1.29); energy +0.102R (negative without top 5); crypto +1.369R (t 3.55). Only crypto survives concentration and clustering checks.
Crypto fixed cells, no selection, 9 coins (BTC ETH SOL ADA XRP DOGE LTC BCH LINK), stop-based so R is a risk unit: all 7 cells positive, 9/9 coins positive. CH 20/2/3/250: n=1,363, win 40.7%, payoff 2.87, E +0.424R, t 7.77, monthly-mean t 5.39, positive 11 of 13 years (2022 -0.09, 2025 -0.06). F2R 20/2/20: n=1,792, E +0.173R, t 5.57. TU 55/20/6: E +0.545R, t 3.50.
Challenge reality: FundingPips lists 2 crypto pairs (crypto 1:2 leverage, 0.04% commission) plus gold and silver, 7 cash indices, 2 energies. So the usable crypto book is BTC+ETH only. Pass sim on the calendar 45-day clock: BTC+ETH CH20+F2R20 at 1.5% risk 34.2% P1 / 17.0% funded (daily 37.6%); at 2.0% 41.0% / 21.6% (daily 41.5%). Fee $652 -> about $3,000 per funding. Best of anything tested (FX reversion book: 7.3%).
Method fix this round: passsim now uses a calendar-day grid with H=45 calendar days (the earlier session-count grid over-counted the window for sparse books).

## CRYPTO TREND PAPER RECORDER (armed 2026-12-07)
crypto_trend.py, paper only, no orders. BTC-USD and ETH-USD, Yahoo daily bars (00:00 UTC), complete days only.
Cells, exactly the ROUND 27 fixed rules, no re-optimisation:
  CH20  Donchian(20) close breakout, stop 2 ATR(20), chandelier trail 3 ATR(20) from the prior bars' peak, max 250 bars
  F2R20 Donchian(20) close breakout, stop 2 ATR(20), fixed 2R target, max 20 bars
Risk 1.5% of equity per trade. FundingPips terms applied: 1:2 crypto leverage cap on notional, 0.04% commission per side charged both ways (in R, so net_R is after costs). Every row logs close, atr20, hi20, lo20, entry, stop, target/trail, notional_usd, risk_usd, comm_per_side_usd, days_held, gross_R, comm_R, net_R, pnl_usd, equity.
Files: crypto_trend_state.json (armed 2026-12-07, anchor 2026-12-06, no backfill), crypto_trend_log.csv (first written at the first trade), crypto_trend_params.json.
Wake: wakeschedule-01M985APD0AKRF2H36R7W0VFSR, daily 03:10 Cairo (01:10 UTC, after the UTC bar close), threshold 25, runs `python3 crypto_trend.py eval`. Separate from the FX wakes; eval_all.py untouched.
Verification: test_crypto_recorder.py rewinds a COPY of the state to 2026-10-01 in /tmp and re-evaluates. It reproduced the forge24 engine trade for trade on both pairs and both cells (BTC CH20 +4.33R vs engine +4.32R; ETH CH20 +0.26 vs +0.25; the F2R chains match to 0.01R, the difference being 8bp commission vs the engine's 10bp cost). The live state was never touched by the test.

## ROUND 28 (forge28.py, forge29.py, forge30.py): full criteria retest of every positive candidate
Criteria: FT strip-5-best, PG purge gap, CS cost x1/x2/x3, M variants and bar, OBJ objective.
R14 14-pair reversion WF (504 cells, long-run objective): armed +69.97bp t 4.07 monthly-t 4.08; strip5 +56.88bp (81% kept). Purged rebuild (selection only on trades closed >=7d before block; 9 of 27 blocks change pick): +59.57bp, t 3.41, monthly-t 3.62, strip5 +47.62bp. Purge delta -10.40bp. Costs x3: +64.66 armed / +54.25 purged. Era split: 2013-18 +27.36bp t 1.33, 2019-26 +118.74bp t 3.58. Bar 4.2 -> fails by 3% armed, 19% purged.
A EURGBP alone (83 trades): +53.92bp t 2.96 monthly-t 2.74, strip5 +37.27, strip10 +25.99, costs x3 +49.52. First half to 2020 t 0.97, second half t 5.01. Fails bar by 30%.
B CHF/GBP cluster (306 trades): +57.25bp t 5.45 monthly-t 4.86, strip5 +45.64, strip10 +39.53, costs x3 +52.45. Passes everything; 4 correlated pairs, contains EURGBP, so not independent of A.
C9 crypto CH20+F2R20 9 coins: +0.282R t 9.54 (inflated) monthly-t 5.44, strip5 +0.263, strip10 +0.247, costs x3 +0.249. 2014-21 +0.483R (monthly 5.76), 2022-26 +0.101R (monthly 1.46).
C2 BTC+ETH: +0.435R t 6.72 monthly-t 5.90, strip5 +0.367, strip10 +0.319, costs x3 +0.406. 2022-26 +0.166R (monthly 2.04).
Pass probability (3% daily, 10% static, 45-day calendar): B 3.9% full / 2.2% stripped / 4.9% 2020-on; C9 26.0 / 25.4 / 17.4; C2 1.5% risk 17.3 / 15.9 / 13.0; C2 2.0% risk 21.6 / 20.2 / 14.6.
Conclusion: neither survivor is a fat-tail artefact (metals kept 13%, indices and energy went negative). FX book is real but under the bar once purged and wrong-shaped for the clock. Crypto is the only candidate with survivable edge plus funding odds above 10%, honest forward number 13-15%.

## ROUND 29 (morb.py, morb_run.py, morb_test.py): the ORB + Fibonacci strategy, specified and tested
Claim under test: 323 trades, 59.13% wins (191W/132L), payoff 1.43, +0.44R (+141R). His arithmetic is correct: 191*1.43-132 = +141.1R = +0.437R. Implied t about 4.5, so the record, if real, is skill or selection, not luck.
Specification: opening range = first R minutes of the US cash session (09:30 ET), R = 15 and 30. Breakout = 5-min close outside the range. Leg from range extreme to breakout close. Retracement entry at 0.5/0.618/0.786 of the leg in the breakout direction, on a 5-min close back through the level. Stop at the impulse origin. Target 2R or 1.27 extension. Continuation (with the break) and reversal (failed break, leg redrawn from the failed extreme) run separately and pooled. Data: HistData M1, NSXUSD and SPXUSD 2015-2025, 5-min bars, cash session only, EST+5. Costs 6bp round trip expressed in R. 24 cells (2 symbols x 12 variants).
Bug fixed before quoting: first pass allowed risk to go arbitrarily small at deep fibs, so cost_R exploded (payoff 0.11-0.54, E to -5.6R). Now any trade whose stop is closer than 0.3 ATR(5-min) at entry is rejected. Intrabar sequencing is conservative (stop checked before target in the same bar); entry at the close of the signal bar, management from the next bar.
Walk-forward OOS 2016-2025, purge 7d, cell chosen on trailing 365d, traded 6 months forward:
  pooled n 2189 win 36.6% payoff 1.04 net -0.261R t -10.05
  continuation n 1840 win 33.7% payoff 1.15 net -0.304R t -10.00
  reversal n 349 win 51.9% payoff 0.77 net -0.034R t -1.30
  NSXUSD n 1040 net -0.175R; SPXUSD n 1149 net -0.339R. Strip 5 best -0.276R. Costs x2 -0.518R, x3 -0.775R. 1 of 10 years net positive (2022 +0.020R).
  Gross of costs: continuation -0.011R (t -0.37), reversal +0.034R (t +1.30). The pattern has zero directional edge; the loss is commission. Median cost_R 0.192, mean 0.293, because the origin stop makes risk 0.2-0.3% of price while the round trip is 6bp.
In-sample all 24 cells negative, best R30/fib0.5/2R: NSX -0.165R (n 1238 t -5.3), SPX -0.220R (n 1421 t -7.3); worst -0.60R. Bar for 24 cells about |t| 2.5, every cell far past it in the wrong direction.
Break-even win rate at his 1.43 payoff is 41.2%; mechanical gets 36.6% at 1.04. Gap to his record is 0.70R per trade = 226R over 323 trades. Conclusion: the discretionary version is not the mechanical one. The edge in his record is in the selection, which needs his actual trade list to test.
Caveats: two index CFDs (GRXEUR fetched, not yet run; UKXGBP is 2019 only), cash-session entries, 5-min resolution, stop at the impulse origin is the tight reading (a stop 0.25 ATR beyond the origin would cut cost_R by about a third).
ROUND 29b, wider stop (stop padded 0.25 ATR beyond the impulse origin, MORB_STOP_ATR=0.25), same 24 cells, same walk-forward and purge: pooled n 2157 win 36.1% payoff 1.07 net -0.238R (t -9.75) gross -0.018R (t -0.75) mean cost 0.220R (median 0.167). cont n 1829 net -0.282R gross -0.033R (t -1.20). reversal n 328 net +0.006R (t +0.21) gross +0.069R (t +2.32). Strip 5 best -0.252R; costs x2 -0.459R, x3 -0.679R; 0 of 10 years net positive. Sign unchanged, gross still zero. Padding helps the reversal leg only (gross +0.034 -> +0.069, at the ~2.5 bar) and it nets to zero. Pickle /tmp/orb_wf_pad25.pkl. ORB spending stops here until his 323-trade list arrives.

## ROUND 30 (firstpass.py): the Reddit "One of the Most Powerful Strategies" post
Source: reddit.com/r/Daytrading/comments/1wp75t9, u/anonymussandwich, 24 Sep 2026, 0 points, 39 comments, 5-image gallery. No external links anywhere in post or thread (checked the JSON: zero non-Reddit URLs), so not a paid-signal or course funnel.
Content as written: "On Nas100 and NQ this strategy gives High RR returns as a very powerful reversal signal when paired with multi timeframe analysis. It's the DOUBLE BOTTOM." The five screenshots are NAS100 charts at 30m, 1h and 1D with a circle around a double bottom; the "multi timeframe analysis" is the same level (27,070.43) being a double bottom on 1h and 1D. One live trade shown: short 30,283.85, stop 30,203.24, target 29,940.49 = risk 80.61 pts (0.266%), reward 343.36 pts (1.134%) = 4.26R, $210 at risk.
No performance claim of any kind: no win rate, payoff, sample size, period, or expectancy. Nothing to check arithmetically. 39 comments, essentially all calling it hindsight (multiple Ws on the chart, the one circled is the one that worked); one commenter supplies the only near-mechanical rule in the thread, entry on the break of the W midpoint with the stop at the bottom of the W.
firstpass.py measures the geometry itself: random entries on NSXUSD 5-min continuous bars 2015-2025, his exact 0.266% stop and 1.134% target, max hold 5 calendar days, 6000 entries per direction, ties resolved as the stop, no costs. Target first 20.0% pooled (long 21.5%, short 18.4%), stop first 79.8%, still open 0.2%. Break-even at 4.26R is 19.0%. So his risk/reward geometry is worth about +0.05R to a random entry and roughly zero after costs; the long/short gap is the Nasdaq uptrend, not the pattern. The pattern has to lift target-first odds above 20% to be worth anything.
Verdict: not mechanisable as written. Missing and load-bearing: what counts as a low (pivot/lookback), how close the two lows must be (tolerance), what the neckline is and whether entry is on its break, on the retest, or on the first reversal close, which timeframes and what "same level" means numerically, where the stop goes (below the second low or the lower of the two, with what buffer), what the target is, and any context filter. Same finding as ORB: the edge lives in the selection. Test offered to main, not run: mechanical double-bottom proxy (two lows within X ATR, neckline break, stop under the second low) against the 20% baseline.
ROUND 30b, the double-bottom proxy (dbproxy.py): pivot low = min of a 13-bar window confirmed 6 bars later; two consecutive pivot lows within X*ATR(14) (X 0.10/0.25/0.50), separation at least N bars (6/12/24); neckline = highest high between them; entry = first 5-min close above the neckline; stop = second low; target 4.26R; max hold 5 days; one position at a time; costs 6bp NSXUSD / 4bp SPXUSD; risk filter 0.3-5% of price. 18 cells (2 symbols x 9), NSXUSD and SPXUSD 2015-2025.
In-sample target-first hit rates 16.2-27.4%, almost all 18-19.5%, against a 20.0% random baseline. Best cell NSX X0.10 N24: 27.4% on n 95 (z +1.80), +0.343R t 1.40, and only ~9.5 trades a year.
Walk-forward OOS 2016-2025, purge 7d, 6-month blocks, selection on trailing 365d: n 525, target-first 18.1%, stop 78.7%, net -0.192R, t -2.11, mean risk 0.37%. NSXUSD 18.8% (n 272), SPXUSD 17.4% (n 253). Strip 5 best -0.234R; costs x2 -0.439R, x3 -0.686R. Hit rate vs baseline: z -1.09; bar for 18 cells |t| 2.40.
Matched random baseline at the proxy's own 0.37% risk (6000 entries per direction): long 20.8%, short 18.2%, pooled 19.5%. The proxy is BELOW its own matched random entry.
Verdict: nothing clears 20% by more than noise; the best in-sample cell is under the bar and does not survive walk-forward. Stopped there, no cell hunting. This confirms the ROUND 30 reading: the double bottom as pictured is not an edge, and his 4.26R geometry is close to self-balancing noise.

## ROUND 31 (dbctx.py, dbctx2.py): does a context filter lift the double bottom above random in the same state?
He asked to apply the thread comment (a strategy only works in the right context; knowing when not to trade is the edge). Fixed variant X 0.25 ATR / N 12, no re-gridding, so the test is the filter not the grid. States computed at the entry bar, causal. Control = long entry at the same bar universe inside the same bucket, risk matched to the pattern's mean risk fraction in that bucket, same 4.26R target, same 5-day hold, ties as the stop. HistData M1 volume is all zeros, so the volume filter is a break-bar range / 20-bar average range proxy.
38 symbol-level buckets, 19 pooled, bar |t| 2.70 / 2.43. Pooled results:
  vol mid 670 19.0 vs 20.2 (-1.2, t -0.75) | high 671 17.3 vs 16.9 (+0.4, +0.26) | low 697 20.2 vs 21.2 (-1.0, -0.58)
  trend range 1996 18.8 vs 20.0 (-1.2, -1.14) | mid 44 20.5 vs 17.2 (+3.3, +0.58)
  session 09:30-11 255 16.1 vs 19.3 (-3.2, -1.27) | 11-14 189 19.0 vs 16.9 (+2.2, +0.78) | 14-16 168 22.0 vs 16.6 (+5.4, +1.85, net +0.122R) | off 1428 18.9 vs 20.8 (-1.9, -1.51)
  pday above PDH 1504 19.3 vs 19.7 (-0.4) | mid range 447 16.8 vs 20.6 (-3.9, -1.93) | near PDH 89 20.2 vs 20.9 (-0.7)
  swing above swing low 2040 18.8 vs 20.2 (-1.4, -1.25)  [the only bucket: every pattern trade is above the 100-bar low]
  sweep 0-12 374 17.1 vs 19.2 (-2.1) | 13-48 213 16.9 vs 20.6 (-3.7) | >48 1453 19.5 vs 20.5 (-1.0)
  breakrng <0.8 268 22.4 vs 20.9 (+1.5, +0.57) | 0.8-1.5 845 19.4 vs 18.4 (+1.0, +0.67) | >1.5 927 17.3 vs 20.1 (-2.9, -1.98)
Nothing clears the bar. Best bucket is 14:00-16:00 ET, +5.4pp at t 1.85, net +0.122R, 168 trades in 11 years (15/yr); era split flips it (2015-20 -0.019R, 2021-25 +0.293R) and yearly n is 3-14.
Two structural findings: (1) the trend/range filter cannot be tested on this pattern - 1996 of 2040 entries sit in the ER "range" third, so the state is collinear with the setup; (2) in the big buckets the pattern is BELOW its matched control, and where a bucket lifts the pattern it lifts the control equally (vol low 20.2 vs 21.2), which is the "property of the market, not the pattern" case he described.
No parameter selection happens in this test (variant fixed), so there is no purge gap to run; the era split is the substitute.

## ROUND 32 (macross.py): 9/21 MA cross, 3/5/15 min, with and without a linreg(100) slope filter
Claim: 9/21 cross on 3-minute with a 100-period linear regression channel, works but bleeds in chop and needs judgement.
Grid: TF 3/5/15 min x EMA/SMA x filter none/slope(100) x stop 1.0/1.5 ATR(14) x exit opposite-cross/2R x both directions, NSXUSD and SPXUSD 2015-2025 from HistData M1. 96 cells. Entry and cross exits at the next bar's open, stops and targets intrabar with the stop first. Costs 6bp NSXUSD / 4bp SPXUSD round trip (the basis used in every earlier round), charged in R, with a 1bp spread-only floor as the lower bound.
In-sample, representative cells (filter none, stop 1.5, exit cross):
  NSX 15min n 24230 gross +0.094 cost 0.44R net -0.344 net@1bp +0.021 risk 0.228%
  NSX 5min  n 74532 gross +0.061 cost 0.84R net -0.782 net@1bp -0.080 risk 0.127%
  NSX 3min  n 124490 gross +0.059 cost 1.13R net -1.072 net@1bp -0.129 risk 0.096%
  SPX 15min n 24364 gross +0.046 cost 0.38R net -0.332 net@1bp -0.017 risk 0.180%
  SPX 5min  n 73411 gross +0.044 cost 0.70R net -0.652 net@1bp -0.072 risk 0.101%
  SPX 3min  n 120617 gross +0.058 cost 0.90R net -0.841 net@1bp -0.092 risk 0.077%
The finest timeframe has the best raw signal (NSX 3min slope 1.0 cross gross +0.138R, the best cell in the grid) and the worst economics (cost 1.73R, net -1.589R), because 1 ATR on a 3-min bar is 0.063% of price and a 4-6bp round trip is therefore 1.4-1.7R.
Linreg filter: halves the trade count and adds about 0.02R gross (OOS +0.069 vs +0.048; in-sample NSX 3min 1.0 cross +0.138 vs +0.090). It does what the claimant says it does, and the gain is a fifth of the toll.
Walk-forward OOS 2016-2025, purge 7d, 6-month blocks, selection on trailing 365d: every block picked a 15-min cell. n 6324, win 19.8%, gross +0.057R (t +1.73), net -0.342R (t -10.32), 666 trades/yr, longest flat stretch 10 days, 0 of 10 years net positive. NSXUSD gross +0.069, SPXUSD +0.051.
Cost ladder on the OOS book: 1bp floor -0.029R (t -0.88), basis -0.342R, x2 -0.741R, x3 -1.140R. Mean risk 0.195% of price, mean cost 0.40R.
Bar for 96 cells |t| 3.02. Nothing clears; the gross edge is 0.057R at t 1.73 and it does not survive even a one-basis-point toll.
Data note: the intraday feed holds NSXUSD, SPXUSD, GRXEUR and UKXGBP (2019) only. There is no oil in it; CL exists only as Yahoo daily bars in the alt set, which cannot support a 3-minute test. Did not go looking.

## ROUND 33 (fund45.py): pass probability with ONE 45-day budget across both phases
He asked for "in and out 45 days": a single 45-calendar-day window covering phase 1 (+8%) and phase 2 (+5%), not 45 days each. Clock never restarts. Daily 3% on the day-open balance, static 10% (phase 1 from account start, phase 2 reset to the phase-2 starting balance, which is the firm's rule for the second account). Day = calendar day, P&L aggregated by exit date, daily P&L = risk% x the day's R sum in percent of the phase's starting balance, no compounding (same convention as every earlier pass figure). Daily limit tested on realised day P&L, not intraday floating, so every figure is an upper bound. Starts every 3 calendar days, windows overlap.
  book      risk  sample       P1%   funded45  (45-each, old)  daily%  maxloss%  open%   med days (IQR)
  BTC+ETH   1.5   2014-2026    34.7     11.3      (17.3)         46.3     0.0      42.4    30 (21-39)
  BTC+ETH   2.0   2014-2026    41.1     16.2      (21.6)         51.8     0.5      31.5    29 (20-38)
  BTC+ETH   1.5   2022-2026    31.6      8.9      (13.0)         68.4     0.0      22.7    32 (24-40)
  BTC+ETH   2.0   2022-2026    33.5     12.5      (16.0)         73.3     1.5      12.6    29 (22-39)
  9 coins   1.5   2014-2026    38.3     25.8      (26.0)         66.9     0.1       7.2    14 (8-22)
  9 coins   1.5   2022-2026    27.4     18.8      (18.5)         81.2     0.0       0.0    11 (6-18)
No 45-day cap, 180-day window, funded paths only: BTC+ETH 1.5% funded 33.7% of starts, median 57 days (q1 38, q3 90); 2.0% 33.1%, median 46 (29-68); 2022+ 1.5% 18.0%, median 44; 9 coins 28.0%, median 15.
Findings: (1) the single window costs BTC+ETH about a third of its funding odds (17.3 -> 11.3 at 1.5%, 21.6 -> 16.2 at 2.0%) and costs the 9-coin book nothing (median pass 14 days). (2) The 3% daily limit is what kills attempts, 46-81% of them; the static 10% drawdown kills 0.0-1.5%. (3) 45 days is a binding constraint for BTC+ETH: median time to funded with no deadline is 57 days, so the deadline keeps only the fast third of the passes. (4) Raising risk 1.5 -> 2.0 buys about 4-5 points of funded rate and pushes the daily-breach rate up 5-7 points.

## ROUND 34 (regime.py): BTC+ETH book by regime, and funded odds inside each regime
Data start: Yahoo BTC-USD daily begins 2014-09-17, ETH-USD 2017-11-09. With the 20-day Donchian plus ATR warmup and the walk-forward start, the book's first trade is 2015-01-03, so the sample is 776 trades to 2026-12-07 (+340.2R) and is BTC-only before Nov 2017. Nothing earlier is honestly available in this feed.
States taken from BTC's own series at each trade's entry and applied to both instruments. Tercile cut points are the sample's own: trailing 90-day return -7.3% / +27.3%, realised 30-day vol 44% / 66% annualised. Halving window = 548 days after 2016-07-09, 2020-05-11, 2024-04-20.
trend: bear 258 +0.379R (monthly t 2.35, 28.8% of P&L) | chop 258 +0.494 (3.13, 37.5%) | bull 260 +0.441 (3.43, 33.7%). All three positive.
vol: low 270 +0.734 (3.96, 58.2%) | mid 261 +0.372 (2.73, 28.5%) | high 245 +0.184 (1.81, 13.2%).
halving: 18m after 298 +0.372 (2.86, 32.6%) | rest 478 +0.480 (4.32, 67.4%).
era: 2014-17 123 +0.812 (4.44) | 2018-21 286 +0.633 (4.27) | 2022-26 367 +0.161 (1.38).
era x vol expectancy: 2022-26 high vol -0.270 (55 trades), low +0.363 (174), mid +0.080 (138); 2018-21 high +0.332, low +1.574; 2014-17 high +0.271, low +1.224. The decay is inside every vol bucket, so it is not a vol-regime story; and every trend tercile is positive, so it is not a trend-regime story either.
Funded odds, one 45-day budget / 180-day no deadline, 1.5% and 2.0%: bear 2.0/11.4 and 3.8/12.5; chop 2.0/17.1 and 4.7/23.4; bull 4.1/14.5 and 6.0/22.4; high vol 1.7/4.8 and 2.2/4.6; mid vol 2.0/17.0 and 2.3/21.3; low vol 5.7/24.0 and 9.0/25.5; halving window 5.9/13.7 and 7.5/14.8; rest 7.1/22.7 and 10.5/21.2. Median days to funded inside a regime 46-123.
Every regime-filtered book funds worse than the unfiltered one (11.3% at 1.5%): thinning the calendar cuts the daily-breach rate from 46% to 17-26% and cuts the funded rate harder, because +8% in 45 days needs throughput, not selectivity. Regime selection improves expectancy per trade and destroys the clock.
Answer to the question he asked: the book does not need one third of the calendar, it needs the pre-2022 market, and that era is 41% of this sample and gone.

## ROUND 35 (sweephold.py): does a swept Asian level hold more in London than in New York?
Claim: a trader logging his own gold setups reports zones holding ~64% in London vs ~42% in New York, a 22-point gap.
Test: Asian range 19:00-03:00 ET; London window 03:00-05:00 ET; New York window 09:30-11:30 ET (bars converted from the feed's fixed EST clock to America/New_York so DST is handled). Event = a bar trades beyond the Asian high (or low) inside the window and a later bar in the same window closes back inside. Holds = price does not trade more than X ATR(14) beyond the swept extreme within N bars. X 0.10/0.25/0.50, N 12/24/48 (5-min bars), 9 cells.
No intraday gold in the feed, so this ran on NSXUSD, SPXUSD and GRXEUR as a session proxy and is not a test of his gold number.
Pooled hold rates and the session gap: X0.10 N12 19.4 vs 18.3 (+1.1, t 1.44); X0.10 N24 14.8 vs 13.9 (+0.9, 1.29); X0.10 N48 11.4 vs 11.1 (+0.3, 0.48); X0.25 N12 23.3 vs 21.6 (+1.7, 2.08); X0.25 N24 17.8 vs 16.2 (+1.5, 2.07); X0.25 N48 14.1 vs 13.0 (+1.1, 1.58); X0.50 N12 30.2 vs 28.1 (+2.1, 2.36); X0.50 N24 22.7 vs 21.0 (+1.7, 2.11); X0.50 N48 17.9 vs 17.0 (+0.9, 1.17).
Largest per-instrument gap SPXUSD X0.50 N12 +3.3pp (t 2.21); GRXEUR turns negative at the wide tolerance. Bar for 27 instrument-level cells |t| 2.57.
Verdict: the gap is 1-2 points, not 22, in the same direction he reports (London holds slightly better). Absolute hold rates are not comparable to his 64/42 because the definition of a zone and a hold is mine, not his; only the session difference is comparable. Under 5 points and under the bar: stopped there.

## ROUND 36 (streak.py): losing streaks and drawdown distribution, BTC+ETH trend book
Method: observed streaks and drawdowns against 5,000 permutations of the same trade sequence (the shuffle destroys ordering and keeps the R distribution).
Full sample (782 trades, 2014-10-29 to 2026-12-07, 65 trades/yr, 68.5 calendar days per trade): worst losing streak 17 trades, -13.9R; mean streak 3.04, median 2. Shuffled max streak median 9, 90th 12, 95th 13, 99th 16, worst 21; the observed 17 sits at the 99.3rd percentile. Max drawdown 27.0R; shuffled median 12.1R, 90th 16.4, 95th 18.1, 99th 21.8, worst 31.2; observed at the 99.9th percentile. Longest stretch without a new equity high 99 trades = 560 calendar days. Worst streak 96 calendar days.
2022 onward (367 trades, 75 trades/yr, 24.1 days per trade): same worst streak (17, -13.9R, the recent one), mean streak 4.15. Shuffled max streak median 11, 90th 14, 95th 16, 99th 19, worst 27; observed at the 97.1st percentile. Max drawdown 27.0R; shuffled median 17.9, 90th 25.5, 95th 28.5, 99th 34.8, worst 48.4; observed at the 93.1st percentile. Longest without a new high 176 trades = 862 calendar days (2.4 years).
Account translation: 17 losses in a row is -22.7% at 1.5% risk and -29.1% at 2.0%; the 27R drawdown is -33.5% at 1.5% and -42.0% at 2.0%. A 10% max loss at 1.5% risk is only 7.0R of drawdown, against a median shuffled max drawdown of 12.1R and an observed 27.0R - the challenge account cannot survive an ordinary drawdown of this book, and the 3% daily limit is simply what gets there first.
Interpretation: losses cluster in time. The observed streak and drawdown sit above the 95th percentile of their own shuffle in the full sample, which is not what independent trades look like; in 2022+ the drawdown is at the 93rd percentile because shuffling the recent, weaker sample also produces big drawdowns.
Parameter count (his second question): recoverable variant count is about 1,500 cells before the two armed ones were chosen - forge24 family search 99 cells per instrument x 15 instruments (crypto 3 x 99 = 297), forge26 7 fixed cells x 3 coins = 21, forge27 7 cells x 9 coins = 63. Named rule changes I can point to: an initial stop was added in forge27 (before that R was not a risk unit), the cost basis went 10bp -> 8bp in the recorder, the universe was cut from 9 coins to BTC+ETH because FundingPips lists only those two, risk fixed at 1.5%, exits fixed to chandelier-3ATR and 2R. A true change log does not exist: discretionary edits made while building this book were not recorded as a count and I will not estimate one.

## ROUND 37: survey of the "to who found their edge" thread (r/Daytrading 1ye3j55, 6 Dec 2026)
Captured 40 comments from 35 distinct authors of the thread's 78 comments - every comment reachable through the best/top/new/controversial/old first pages plus the reply subtrees of the six highest-scoring ones. The cloud browser daemon timed out twice, so the remaining mid-thread replies were not retrievable. No quantified, falsifiable claim anywhere in the captured set: no win rate, no payoff, no sample size, no measured rule. The only numbers are a 4000-share position size, a "2-3% move" target range and one "3 months of break even". Nothing to test.
Classification of each author's primary claim: specific entry/exit rule 4 (Channel7media - written rules for entry/exit/risk; PerpsLab - trade the side being paid funding; Additional_Comb2077 - take small wins; sumoristrade - order-book imbalance entries); selection filter 4 (Altered_Reality1 - strategies work only in favourable conditions; Lloyd_Michael641 - become selective about which setups; Zazzy3030 - instrument/regime switch to TQQQ/SQQQ/NVDA; Tradingmakesmehappy - only trade when all timeframes align); risk or sizing change 4 (Gibborish - sized up to 4000 shares; TAS1998 - cut losses before they cascade; Phase2KenKen - sizing; orb1091 - risk-reward plus no revenge trading); frequency change 2 (Professor_Meteor - slower; Pitiful-Associate932 - able to go a week without a trade); nothing operational 21 (discipline, psychology, jokes, scepticism, "it just clicked").
Distribution: 14 of 35 give any operational content, 21 of 35 give none. Among the 14 the split is flat - 4 entry rules, 4 selection filters, 4 risk changes, 2 frequency. So this thread does NOT support the claim that operational content lives in selection and sizing rather than entries; it is even across the categories. What it does support is the other half: 0 of the 14 descriptions is specified enough to mechanise, and 0 of 35 has a number attached. Top comment (75 points) is pure discipline; second (38) is the regime point.

## ROUND 38 (anticip.py): anticipation versus confirmation on the same breakout levels
Design: levels = N-bar high/low on the test timeframe (N 20, 55) and the prior day's high/low. Anticipation = resting limit at the level, filled at the level, and when the bar opens beyond it either filled at the open ("fill") or skipped ("skip"). Confirmation = entry at the next bar's open after a close beyond the level (searched up to 20 bars). Same stop (1.0 / 1.5 ATR(14)) and target (2R), max hold 288 bars, stop checked first. NSXUSD and SPXUSD, 15-min and 60-min bars from HistData M1, 2015-2025, costs 6bp/4bp round trip in R. 72 cells (2 symbols x 2 TFs x 3 level families x 2 stops x 3 arms).
Sequential books: anticipation fills 24-54% of signals, confirmation 17.6-39.9%, so anticipation fills about 1.5x more often. Gross +0.02 to +0.14R; cost 0.16-0.63R; net negative everywhere. Best cell NSX 60min NB55 stop 1.5 anticipation -0.041R (t -1.47, gross +0.144, cost 0.19). At 15-min the toll is 0.28-0.63R and nothing is close.
Paired (every signal where both arms traded): anticipation enters 0.60-0.69 ATR better and nets +0.11 to +0.19R more than confirmation, in 22 of 22 instrument-year cells (per-year diff +0.08 to +0.25R, t 2.1-6.4). No adverse selection at all: being early is worth money per signal.
Gap cost: 1.8-4.1% of anticipation fills happen on a bar that opens beyond the level; mean slippage 0.58-1.06 ATR, worst 8-49 ATR. The skip rule changes book expectancy by at most 0.01R, so the gap cost is real per event and irrelevant in aggregate.
Book level: the two arms are within about 0.05R of each other and the sign is mixed (15-min NB20 stop 1.0: anticipation -0.541 vs confirmation -0.521; 60-min NB55 stop 1.5: -0.041 vs -0.090), because anticipation's extra fills are the marginal ones. So the per-signal advantage does not survive the extra trades it forces.
No parameter selection across blocks (arms are fixed rules), so there is no purge gap to run; the year-by-year split is the substitute. Variant count 72, bar |t| 2.92; the paired t values are event-level with overlapping windows and should be read as descriptive, the year stability is the evidence.

## ROUND 39 (appearances.py, test_appearances.py): appearance log for the two armed books
Main's instruction: log every appearance of the setup condition from 7 Dec forward, not just the ones the rule takes, for the BTC+ETH trend book and the FX reversion book, and report on Fridays.
What it logs, per appearance: date, book, instrument, cell, direction, the signal value (z, or close against the band), whether the rule took it, and if not why, plus entry, stop, target/trail, risk per unit, risk and notional in dollars, and round-trip commission. Each appearance is then resolved to its exit under the book's own exit rules and written again with exit date, days held, exit reason, exit price, gross R, cost R and net R. Skipped appearances are resolved the same way, so the skipped R is a measured number rather than a lost trade.
Skip reasons that can occur: one position per instrument (or per pair-cell) at a time, and no same-bar re-entry after an exit. Neither book has a capital constraint, so there is no "no capital" class; the crypto cell's 2x leverage cap binds on size, not entry, and is recorded in the note column when it does.
Skipped tracks are independent shadows: they never occupy the book's slot, never touch its equity, and each runs to its own would-be exit. Taken tracks mirror the book's slots and do compound at 1.5% risk.
Files: appearance_log.csv (appearances), appearance_exits.csv (resolutions), appearance_state.json (open tracks, anchors), appearance_rules.json (rule fingerprint). The two CSVs are append-only; nothing in reversion.py, crypto_trend.py, their logs or their states is written by this script.
Weekly report (Fridays, wired into the 18:45 book scorecard wake): appearances, taken rate, skip-reason breakdown, closed and open R for taken and for skipped, the book's own record alongside for reconciliation, and a rule-change line from sha256 of both book files plus a constants snapshot, so a rule edit between weeks is named rather than silent.
Wiring: `appearances.py crypto` added to the daily 03:10 crypto eval wake, `appearances.py fx` added to the 00:15 reversion eval wake, `appearances.py weekly` added to the Friday 18:45 wake. Silent unless it fails.
Armed state: 0 appearances logged. First crypto bar that can appear is 2026-12-07, complete after 00:00 UTC on 8 Dec; first FX session is the 22:00 UTC close on 7 Dec.
Self-test (test_appearances.py, synthetic series, /tmp only): all six checks pass - every band breach logged rather than only entries, skipped appearances carry a reason, crypto resolved both a target and a trail exit, FX resolved on |z| < 0.25, skipped appearances tracked to a would-be exit with R, and the crypto target exit came out +1.98R gross / +1.96R net of commission as the rules imply.
Cost of this: one script, one self-test, no research budget.

## ROUND 40 (combo.py, overlay.py): does combining the books beat the best single book, and can a daily-limit overlay rescue it
Trade lists reused, no re-optimisation: /tmp/retest_{R14,A,B,C9,C2}.pkl (R14 rebuilt from forge5.W this run, 330 trades). 1R = 100bp for the FX books, the trade's own risk unit for crypto.
CORRELATION. Daily R, full sample (2022+ in brackets): R14-C2 -0.01 (-0.02), B-C2 -0.01 (-0.02), A-C9 0.01 (0.01); monthly -0.04 to 0.08. Inside a family the books are the same bet: A-B 0.48 daily / 0.44 monthly, C9-C2 0.63 / 0.78. So there are two independent blocks only, and "all of them" is degenerate (A inside B, B's pairs inside R14, C2 inside C9).
COMBINATIONS, equal risk per R, 2014-11 to 2026-12, maxDD against the sum of the parts and return per unit of drawdown: B+C2 +492R DD 20.8R (parts 39.2R) ret/DD 23.6; R14+C2 +574R 44.1R (61.3R) 13.0; R14+C9 +1104R 75.9R (114.3R) 14.5; B+C9 +1016R 70.1R (92.1R) 14.5; A+C2 +357R 25.5R (31.7R) 14.0; A+C9 +848R 78.4R (84.6R) 10.8. Alone: B 12.6, C2 12.5, C9 11.2, R14 6.6. B+C2 draws down less than C2 alone (20.8R vs 26.4R) while earning 46% more a year, so the diversification claim is real and it is not luck.
FUNDED ODDS AT A 10% DRAWDOWN (one 45-day budget, 3% daily, 10% static, ROUND 33 rules, each sized so its own DD is 10%): R14 0.29%/R -> 0.0%; B 0.79% -> 0.0%; C2 0.38% -> 0.0%; C9 0.13% -> 0.0%; B+C2 0.48% -> 0.1%; R14+C2 0.23% -> 0.0%; A+C2 0.39% -> 0.0%. Best combination 0.1% against best single 0.0%. Crypto-weight scan 0.2-1.0 peaks at 0.83% (w 0.6) but is non-monotonic (0.07/0.14/0.14/0.28/0.83/0.62/0.14/0.14) = 12 funded paths in ~1,400 starts, so it is noise and nothing is built on it.
WHY: risk per R needed for +8% to be the EXPECTED 45-day gain, and the drawdown that implies: B+C2 1.57% -> 33%; C2 2.28% -> 60%; C9 0.87% -> 69%; R14+C9 0.70% -> 53%; R14 3.69% -> 129%; A 20.32% -> 106%. A 10% limit allows 0.48% on B+C2, a third of what the target needs. At a 10% limit the combination is a 19.6%-a-year book with a 10% drawdown - a good book, wrong shape for a 45-day clock. At 1.5% risk the combination does beat the singles but by breaking the 10% rule: B+C2 18.5% funded at 31% DD, C2 11.6% at 40%, R14 7.0% at 52%; per unit of drawdown 0.60 vs 0.29 vs 0.13.
OVERLAYS at 1.5% risk, funded% / daily-breach% / maxDD R. B+C2: none 18.5/51.8/20.8; half 17.4/49.0/20.5; stop-1.0R 17.1/50.0/16.2; stop-1.5R 18.1/51.2/18.9; cap1 0.0/0.0/13.8; cap2 6.9/42.2/24.3; cap3 12.8/49.7/18.2; half+cap3 11.3/46.2/18.1. C2: none 11.6/46.2/26.4; half 10.9/42.5/24.4; stop-1.0R 10.0/44.2/24.0; stop-1.5R 11.5/45.1/25.4; cap1 0.0/0.0/20.0; cap2 6.7/39.5/23.0; cap3 10.1/44.4/22.5; half+cap3 10.0/40.5/20.2.
VERDICT on the overlays: none reduces the breach rate without giving up more funded odds than it saves. Only the concurrency caps move the breach rate and they cost more funding than they save (cap2 on the combination: -9.6pp breach for -11.6pp funded). Structural reason: the books breach the daily limit by HOLDING positions, not by entering them - on the combination 88 days closed at -2R or worse and 19% of those were a single trade, worst -5.98R; on C2 none of the 74 breach days was a single trade, the worst is four slots exiting on one bar. The one overlay worth keeping for a different reason: the -1.0R daily stop leaves breach (50.0 vs 51.8) and funded (17.1 vs 18.5) roughly alone but cuts maxDD 20.8R -> 16.2R (-22%); single path, no bootstrap, promising and unproven. The overlay that would reach a -5.98R single-trade day is a stop on the position; the FX book has none, and adding one changes the book's rules, so it was not tested.
ASSUMPTIONS: calendar day, P&L by exit date, no compounding, realised only (funded figures are upper bounds, breach figures lower bounds); 1R per position for concurrency caps; starts every 3 days with overlapping windows so the effective sample is far smaller than the start count; M = 48 allocation cells + 11 sizing rows + 32 overlay cells, and no t-statistic is meaningful on an overlapping-window funded-odds sim.
Full tables: combo_out.txt, overlay_out.txt in this directory.

## ROUND 40b: education sources mined for testable mechanics (reading only, nothing run)
Sources read: babypips.com syllabus and carry-trade lessons (bodies are script-rendered, only the syllabus was readable), investopedia currency-correlation and currency-commodity-correlation articles in full, forex.com trading-academy lesson list, saxo learn forex page, oanda trading-strategies index, tradingview forex ideas.
Marketing call: TradingView ideas are unfalsifiable community content with no rule and no numbers; Saxo/IG/OANDA education is beginner explainers and risk warnings built to sell accounts, with only rollover/swap and hedging testable; forex.com's lesson list is the one broker page with named checkable specs; investopedia is the only source whose mechanics could be read in full.
Correction recorded: carry was already tested today as holding drift (GBPUSD Mon 22:00 -> Wed 06:00, +3.08bp gross, +1.39bp net, t 1.89, 52/yr; AUDJPY/GBPJPY the same artefact) - real gross, worthless net at retail costs. What is untested is cross-sectional carry.
Ranked list delivered to main: 1 cross-sectional carry (36 cells, needs policy-rate history), 2 correlation-spread trading (36), 3 COT extreme positioning (48, sample only 2022+), 4 post-release reversal vs follow-through on NFP/FOMC/CPI (48), 5 harmonic patterns Gartley/ABCD (24). Ichimoku noted as the MA-cross family already run (96 cells, gross +0.057R, net -0.342R), available as a 12-cell rerun on request.

## ROUND 41 (stoptest.py, corrspread.py, postnews.py): a stop on the FX book, correlation spreads, and post-release fade versus follow-through
TEST 1, STOP ON THE FX REVERSION BOOK. Answer: the stop truncates the edge and does not improve the shape.
Attribution on B's 306 armed trades (what the stop kills, what those trades would have made): 1.0R stops 146 (48%), 75 of them winners without the stop, net -101.8R; 1.5R 111 / 44 winners / -95.3R; 2.0R 93 / 28 / -94.9R; 3.0R 55 / 10 / -69.6R - the 55 trades that ran 3R against finished at +1.73R on average without a stop. Wider sample (fixed rule on all 14 pairs, 1022 trades): a 1.0R stop stops 602, 299 of them winners, -259R.
Re-simulated at 1.5% risk, immediate re-entry (the armed rule's own behaviour, since |z| stays beyond the threshold): B none 306 trades +0.574R t 5.47 +175.6R maxDD 12.3R breach 16.6% funded 1.8% (2.6% at 2.0%); B stop 1.0R 716 +0.107R +76.6R 26.5R 26.5% 2.4%; 1.5R 538 +0.185R +99.7R 28.2R 17.3% 2.4%; 2.0R 462 +0.251R +115.8R 22.3R 59.6% 1.2%; 3.0R 377 +0.375R +141.2R 25.3R 34.7% 1.9%. R14 none 329 +0.702R t 4.07 +230.8R 37.3R 23.4% 7.0%; R14 1.0R 1436 -0.067R -95.7R 111.9R 52.1% 9.6%; R14 3.0R 697 +0.121R +84.5R 79.8R 58.2% 8.9%.
Reset-gated (no re-entry until |z| < 0.25): B 1.0R 307 trades +0.229R t 2.68 +70.4R maxDD 11.6R breach 6.6% funded 1.0%; 1.5R +0.253R 13.9R 5.9% 0.6%; 3.0R +0.343R 17.9R 29.0% 0.9%; R14 1.0R +0.025R 32.8R 11.1% 0.0%.
B+C2 at 1.5% risk: none 18.5% funded / 20.8R DD; immediate re-entry 17.7 / 27.5, 20.4 / 23.5, 15.2 / 24.6, 18.8 / 23.4 for 1.0/1.5/2.0/3.0R; reset-gated 14.4 / 22.2, 16.3 / 24.1, 14.2 / 24.5, 17.5 / 23.4. Nothing beats the no-stop 18.5% beyond noise and every stop raises the drawdown.
The one shape improvement: 1.0R stop with the reset gate cuts B's daily-breach rate 16.6% -> 6.6% and leaves drawdown flat (12.3 -> 11.6R) at the cost of 60% of total R and half the funded odds. In the combination it does not help (14.4% vs 18.5%).
Caveat: fills are modelled at the stop level; 10 of 146 stop-outs at 1.0R happen on a bar that ran more than 1R past the stop (worst 4.0R), so the true stopped book is worse. The motivating tails are slow bleeds, not gaps: R14's worst is GBPCAD 2013-08-07 to 2014-01-24 at -13.52R (a 500-bar-hold cell), B's worst GBPCHF 2019-05-15 to 2019-09-05 at -6.38R.
TEST 2, CORRELATION SPREADS (91 relationships of the 14 pairs, no hindsight selection, spread = logA - logB, z60, stop |z| > 3.5, maxhold 120, both legs charged, 1R = 100bp). As specified (correlation > 0.8): 91-301 trades, +0.6 to +24.6bp, t 0.02-1.82, maxDD 15-44R, and the strip of 5 best takes the best cell to -14.0bp. The gate SUBTRACTS in all six cells against the no-gate control (-7 to -67bp). The control is profitable per trade (+22 to +68bp, t 5-9) but holds 51 positions at once on average (median 55, max 121) so the per-trade t is not an independent sample; on monthly means t is 2.47-2.96, return/DD 3.5-4.4, 73% of P&L from CHF relationships with 2013 -238R against 2015 +311R (the SNB peg and its break), ex-CHF monthly t 1.39-2.03, and funded odds at a 10% drawdown 0.0% in every cell. Correlation of its daily R with R14 is 0.007, so it is a genuinely different bet that still does not pay.
TEST 3, POST-RELEASE FADE VERSUS FOLLOW-THROUGH (144 NFP + 77 FOMC, EURUSD/GBPUSD/AUDUSD/EURGBP, M1 2015-2024 only, 1R = 20-day average daily range, entry T+30, exits T+90 and the 16:00 ET close, 2970 event-trades). NFP fade -0.019R t -0.97 (T+90) and -0.043R t -1.52 (close); NFP follow -0.037R t -1.88 and -0.013R t -0.45. FOMC fade -0.073R t -2.67 and -0.080R t -2.46; FOMC follow +0.018R t 0.65 and +0.024R t 0.75. The only cell past |t| 2 is the FOMC fade and it is a loser - the post-FOMC move continues by about +0.045R gross and the round trip eats it. NFP pays neither way; fade positive in 4 of 10 years, follow in 3 of 10; pooled fade negative in all three eras. CPI not tested: no release calendar in the data and the BLS page publishes only the next date.

## ROUND 43 (dayspass.py): days to pass with no deadline, and where the 45-day clock bites
Rules unchanged (one budget covering +8% then +5%, 3% daily loss limit on realised day P&L, static 10% per phase, no compounding, day = calendar day, trades by exit date); only the 45-day cap is removed. Each start day (every 3 days) is simulated forward 730 days. At 1.5% risk no path is still open at 730 days, so these are complete paths.
book funded@45 @60 @90 @180 no-deadline | days to pass q1/med/q3 | share of passes after d45/d60/d90
B+C2 19.3% 27.8% 37.7% 41.2% 41.2% | 32/48/67 | 53.1%/32.5%/8.5%
B 2.1% 3.4% 7.8% 32.3% 42.3% | 103/147/179 | 95.1%/92.0%/81.5%
R14 8.1% 12.5% 24.4% 44.8% 49.8% | 60/92/128 | 83.7%/74.9%/51.0%
Phase 1 alone, passing paths (days to clear +8%): B+C2 15/27/42, B 56/83/113, R14 29/54/81.
Doubling the clock 45 -> 90 days multiplies the funded rate 3.7x (B), 3.0x (R14), 1.95x (B+C2).
THE BINDING CONSTRAINT IS THE DAILY LIMIT, NOT THE STATIC ONE: at 1.5% risk, 58.8% of B+C2 attempts, 57.7% of B and 50.2% of R14 end on a single day's 3% loss; the static 10% max loss ends 0.0% of attempts for all three. A -2R day is a breach, and these books exit correlated trades the same day.
Sizing sensitivity, B+C2, no deadline: 0.75% -> funded@45 3.2%, eventual 68.8%, median 119 days, 95.4% of passes after d45, daily breaches 27.9%; 1.00% -> 7.6% / 59.2% / 88 days / 87.2% / 34.9%; 1.50% -> 19.3% / 41.2% / 48 days / 53.1% / 58.8%. Size is the only thing that gets inside 45 days and also the main killer.
Caveats: overlapping 2-year starts mean ~7 independent windows per book, so a few points is noise; at 0.5% risk 46% of B paths are still open at 730 days, which biases low-risk eventual rates down; the 45-day column reads 0.3-1.1 points off ROUND 41's figures because that run's start grid stopped 45 days from the end of the data instead of 730.
ROUND 43 addendum, mean days to pass (passing paths only, same path set): B+C2 n505 mean 51.5 (p10 17, p25 32, med 48, p75 67, p90 86, p99 147, max 160), passes inside 90d mean 45.4 (462) vs after 90d 116.4 (43); B n653 mean 144.1 (69/103/147/179/207/313/326), inside 90d 61.3 (121) vs after 163.0 (532); R14 n686 mean 100.2 (34/60/92/128/180/271/291), inside 90d 56.0 (336) vs after 142.6 (350). Means are conditional on passing; the funded rates are 41.2/42.3/49.8% of starts.

ROUND 43b, the 18-cell grid (books x size, no deadline, 730-day horizon; full table in dayspass_table_msg.txt). Funded ever / mean days: B 0.50 37.8/481 (46.5% open), 0.75 56.3/363 (1.6% open), 1.00 50.8/279, 1.25 40.6/179, 1.50 42.3/144, 2.00 40.1/113; R14 0.50 60.1/307, 0.75 49.5/183, 1.00 49.6/139, 1.25 50.6/113, 1.50 49.8/100, 2.00 55.8/80; B+C2 0.50 98.8/241 (0.2% open), 0.75 68.8/135, 1.00 59.2/94, 1.25 56.5/73, 1.50 41.2/51, 2.00 34.6/35. Funded@45 spans 0.0-24.4% (best B+C2 2.00). Static 10% max loss ends 0.0% of B and R14 attempts at every size; for B+C2 it ends 1.1-5.9% at 0.50-1.25% and 0.0% at 1.50-2.00%. Size buys days and costs pass rate; best balance B+C2 1.25% (56.5% funded, 73 days, 13.8% inside 45). Low-risk bias: B 0.50 and 0.75 and B+C2 0.50 are the only cells with paths still open at 730 days.

## ROUND 44 (rescore.py): every rejected book re-scored on the challenge measure (7 Dec, after ROUND 43)
No rule, parameter or cell changed. Each book loaded from its saved walk-forward trade list in /tmp (or by calling the same function its round called), turned into a daily R series, scored on funded@45 at 1.5% risk per R (the ranking), median/mean days to pass, daily-loss clustering (-2R losing days, daily-limit vs static-max-loss deaths), and correlation with the armed B+C2 book. 1R = the book's own convention as built (100bp for bp-denominated FX, the trade's own stop for the stop-based books, 100bp assumed for the gold prior-day fill which has no stop). Full table: rescore_out.csv, rescore_out.txt, message: rescore_msg.txt.
RANKING (funded@45 / median days / daily-limit deaths / -2R losing-day share / maxDD R / funded@45 at drawdown-matched size):
  Corr spreads control 54.7 / 11 / 44.7 / 66.3 / 516R / 0.0 | Crypto 9-coin C9 27.6 / 16 / 69.4 / 37.9 / 79R / 0.0 | B+C2 armed 19.3 / 48 / 58.8 / 30.7 / 21R / 0.2 | GBPJPY range break 9.1 / 70 / 3.9 / 0.1 / 69R / 0.0 | R14 armed 8.1 / 92 / 50.2 / 58.8 / 35R / 0.0 | Gold prior-day fill 6.4 / 131 / 0.7 / 0.1 / 8R / 3.0 | Anticipation fill 4.6 / 30 / 89.3 / 16.4 / 143R / 0.0 | Confirmation 4.2 / 31 / 75.6 / 9.7 / 210R / 0.0 | MA 9/21 cross 3.6 / 5 / 96.4 / 55.8 / 2168R / 0.0 | Breakout grid FX 3.5 / 33 / 88.1 / 16.2 / 167R / 0.0 | JPY cross 2R 3.0 / 58 / 65.4 / 14.8 / 78R / 0.0 | Donchian200 FX 2.9 / 54 / 75.6 / 11.0 / 146R / 0.0 | Crypto trend 4c 2.9 / 208 / 26.2 / 5.5 / 21R / 1.0 | Metals trend 2.6 / 116 / 26.1 / 3.1 / 31R / 0.0 | Double bottom WF 2.1 / 132 / 42.0 / 12.3 / 132R / 0.0 | B armed 2.1 / 147 / 57.7 / 35.7 / 13R / 0.0 | CTA chandelier 1.9 / 139 / 56.7 / 7.2 / 195R / 0.0 | JPY cross chandelier 1.5 / 286 / 38.7 / 4.3 / 63R / 0.0 | ORB+Fib 1.1 / 39 / 96.4 / 28.1 / 516R / 0.0 | JPY cross turtle 1.0 / 246 / 46.6 / 6.4 / 42R / 0.0 | Cash index trend 1.0 / 314 / 18.9 / 5.5 / 17R / 0.0 | Indices trend 0.8 / 245 / 34.1 / 5.8 / 30R / 0.0 | Corr spreads gated 0.3 / 220 / 69.6 / 40.0 / 15R / 0.0 | Double bottom 14-16 ET 0.3 / 283 / 40.1 / 4.2 / 18R / 0.0 | Wide trail/Turtle 0.2 / 170 / 36.7 / 3.3 / 205R / 0.0 | Energy trend 0.0 / 474 / 3.9 / 1.2 / 19R / 0.0 | FOMC follow 0.0 / - / 88.8 / 16.7 / 10R / 0.0 | NFP fade 0.0 / - / 19.2 / 4.5 / 15R / 0.0 | EURGBP alone A 0.0 / 501 / 68.1 / 50.0 / 5R / 0.0 | FOMC fade 0.0 / - / 91.8 / 19.6 / 25R / 0.0 | NFP follow 0.0 / - / 70.0 / 8.2 / 24R / 0.0 | Carry GBPUSD Mon-Wed 0.0 / - / 0.0 / 0.0 / 2R / 0.0
FINDINGS: (1) at equal risk per R the ranking measures position count, not edge - the correlation-spread control holds ~51 spread positions, swings +-5R a day, tops the list and carries a 516R drawdown (7.7x an account at 1.5%/R); sized so its own drawdown is 10%, funded@45 is 0.0% for 30 of 32 books (gold 3.0% and crypto-4 1.0% are the only exceptions). (2) The clustering hypothesis is right about the mechanism: one-position-at-a-time books have almost no -2R days (GBPJPY 0.1%, gold 0.1%, energy 1.2%, metals 3.1%) and rarely die on the daily limit (GBPJPY 3.9%, energy 3.9%, gold 0.7%) versus 96.4% for ORB and MA cross - they then die on the static 10% (GBPJPY 61.7%) and their per-trade edge is still zero. (3) The only book that escapes the daily limit AND has a positive per-trade number is the gold prior-day-extreme fill (+0.165R, 1831 trades, 0.7% daily deaths, 98.5% funded ever, maxDD 8R) - not promoted: 2024-2026, one instrument, a bull run, no stop in the rule so its R unit is an assumption; a rebuild would be a new book.
NOT REBUILT (aggregate stats only in their rounds, no dated trade list): cointegration, session effects (London fix, hour-of-day), calendar/TOM flows, weekend gap fade, cross-sectional momentum. Harmonic patterns never tested. Index overnight and pre-FOMC killed as a feed artifact, not on edge. Sweephold counted holds, never a book.
Variant count this round: 0 new cells, 0 re-optimised, nothing refitted; 32 books x 3 measures = 96 numbers, all reported including the dead ones. No selection performed, so no purge gap and no bar applies; the table is descriptive.

## ROUND 47 (gold_rebuild.py): the gold prior-day-extreme fill rebuilt as a fresh hypothesis - KILLED AT STEP 1
Risk unit implied by the rule itself: entry at yesterday's extreme, stop at the other extreme of the same day. A day that takes out both extremes is -1R by construction (the case ROUND 14 excluded as unknowable), so it is booked rather than skipped. Gold daily 2012-2026, 3771 bars, 0.5bp cost.
STEP 1: real risk unit n 3088, mean +0.092R, t 5.84, total +283.8R, maxDD 27.9R, win 48.6%, payoff 1.46, 206 trades/yr; whipsaws 391 (12.7%) at -1R. Whipsaws skipped (the artifact and what the ROUND 44 rescore row used): n 2697, +0.250R, t 15.78.
STEP 1c NULL TESTS - the decisive one: (a) synthetic random walk, zero drift, same vol, 24 intraday steps: +0.092R (sd 0.010 over 20 paths); with gold's drift +0.095R; (b) gold's own bar shapes chained (each open = last close, continuity kept, level link destroyed), order shuffled: +0.118R (sd 0.028, 0.080-0.190); (c) bars shuffled outright (invalid for a level rule, continuity destroyed): 0.000R. Gold's +0.092R is at, in fact slightly below, the mean of its own null: no edge to measure.
MECHANISM (worth keeping): the denominator is yesterday's range and the numerator is only measured on days whose range expanded beyond it. On a martingale the close sits near the middle of its own bar, which on an expansion day is already beyond yesterday's extreme, so entering at the extreme and exiting at the close books about half the expansion. Not a liquidity effect - the arithmetic of a widened day measured against a narrower prior day. It is why the rule is positive on 27 of 28 instruments.
STEP 2 history: pre-2024 daily gold exists (2012-2023); no pre-2024 intraday gold (hourly starts 2024-07). Era split, real unit: 2012-19 +0.154R t 5.97; 2020-23 +0.017R t 0.73; 2024-26 +0.034R t 1.33.
STEP 3 bull-run test: buy-and-hold on the same days in the same R units +540.7R vs the rule's +283.8R (-256.8R, t -0.82). Long side +344.8R, short side +330.1R, so both sides carry; it is not long gold with extra steps, it is worse than holding.
STEP 4 other instruments: 28 instruments, raw rule positive on 27 (silver +0.394, copper +0.227, gold +0.194, SPX +0.135 ... AUDCAD -0.064 in the range unit). The universality is the tell. On the 17 FX pairs the raw number is already <=0 because whipsaw days are about half of all days there.
DATA NOTE: Yahoo FX daily bars have open == close on 33.5% of EURUSD bars, 29.1% GBPCHF, 22.6% silver - 'exit at the close' reads a stale print. A first pass on those files returned -0.34R per trade with t -50 on every pair. FX in step 4 is rebuilt from the M1 bars into daily OHLC, never from the Yahoo daily files.
STEP 5: not run (step 1 killed it). RECORD CORRECTION: ROUND 14's 'genuine intraday stop fill +9.04bp t 4.71' carries the same construction and is contaminated; the only honest number from that round was the hourly path version +8.18bp t 1.32 on 415 trades. The ROUND 44 rescore gold row (+0.165R, 98.5% funded ever) was the whipsaws-skipped variant, i.e. the artifact at its purest.
PROPOSED GATE (awaiting main): run any level-entry rule on its own bars with the shapes chained and the order shuffled before believing it. One function, would have killed this in seconds.
Variant count: 1 rule, 1 risk unit (+ the old 100bp unit for comparison), 0 parameters tuned, 0 cells selected, buffer 0 (the 40bp buffer was not used), 28 instruments, 60 null paths.
