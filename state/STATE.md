# State at 18:33, 16 Dec

## Framing
The 60-day window is the owner's own deadline, not the firm's rule. FundingPips T&Cs 8(c)(i)(3) and 8(c)(ii)(1):
8 per cent then 5 per cent "with no time limit". All current work is the no-deadline case.

## Closed tonight
- Realistic band, breach-limited: out/BAND.md (160 rows), headline out/BAND_HEAD.json. Four components at 0.8 per
  component and rho 0.4: 19.4 per cent (normal) / 21.0 (t3) pass inside 60 days at 1.4 per cent risk.
- 60-day frontier at a fixed 1 per cent risk, Sharpe 0.5 to 5.0, one to six components, rho 0/0.2/0.4:
  out/FIXED1_ALL.json (360 cells). 70 per cent inside 60 days needs about 3.8 to 4.6 per component.
- Multiple-attempt arithmetic: out/ATTEMPTS.json. Arithmetic only, never a recommendation; "churning and burning"
  is a forbidden practice in the firm's terms.
- Microstructure: closed. HFT, latency arbitrage and tick scalping are forbidden by name.
- No-deadline grid: out/ND3_v0.158_part0..7.json. Eventual pass, breach, median and 90th percentile days.
- Volatility inversion: out/VOLQ.json. Lower account vol at the same Sharpe is better with no deadline.
- Risk curve and daily-loss rule and decay: out/RISKSWEEP.json, out/DECAY.json. Every pass-maximising risk subject
  to a 12 or 18 month median is at or below the 1 per cent cap.
- Trend: out/TREND_v1.json, out/TREND_v2.json. Net -0.09 (TSM 200d) and -0.08 (Donchian 100d), both inside the null.
- Cross-sectional momentum: out/XSMOM.json. Net 0.01, inside the null.

## Open
1. Carry: NOT TESTABLE on data/bars_v2 (price bars only, no rates, no forward points, no swap data). Needs a named
   rate source before it is run. Do not proxy it from prices.
2. Nothing measured reaches the 0.6 per component line. The programme's own best cell is 0.90 and is not established.
3. Daily-loss rule is now inside risksweep.py; the no-deadline grid in nodeadline3.py does not yet include it. If the
   grid is re-quoted at risk above 1.25 per cent, add the daily limit first.

## Standing constraints
1 per cent risk cap, breach strictly below 10 per cent, no owner decisions made on his behalf, no gate claimed or
approved, no recommendation to open multiple accounts.

## Ambiguities carried in every table
Phase 2 target modelled from the phase-2 starting balance; 10 per cent floor modelled static at the original starting
size across both phases. Both are the harder reading, so numbers are conservative on both counts.

## Entry and exit experiment (closed 18:39)
Verdict FAILED on criteria 1 and 2, corrected p 1.0. A: 2,007 trades, gross +0.0275 R [-0.0082, +0.0617], net Sharpe
0.27. B: 1,062 trades, gross +0.1234 R [-0.0040, +0.2483], net Sharpe 0.49, median -1.0000, top 1 per cent of trades
carry 77.3 per cent of net. Criterion 3 did not fire: stable across both halves and across four of five instruments.
Experiment C not run. Files: PREREG-ENTRY-EXIT.md, entryexit.py, verdict.py, period.py, out/ENTRYEXIT_*.json.
Two faults found and fixed before any number was believed: a one-day look-ahead in the daily filter state, and a
maximum-holding arithmetic error (ten four-hour bars instead of forty).

## Round six (19:16)
Portfolio-contribution test: full portfolio of ten sleeves passes 0.0 percent, breaches 82.2 percent, aggregate drift
negative (-1.3 percent a year at the cap). Every leave-one-out pass contribution is zero or negative. Demeaned
validation of the same series passes 50.5 percent, so the machinery is sound and the zero is the drift.
Files: portfolio_run.py, out/PORTFOLIO_CONTRIB.json, out/PT_frame.pkl, out/SLEEVE_F*.csv.
Event-invalidation exit on the conditional entry: premise fires 51 times in 2,007 trades (2.5 percent), net mean
+0.0144 R against +0.0186 for the baseline exit. Premise-based exit is close to a no-op here because the daily
compression-and-alignment state changes far more slowly than a trade lasts.
Files: entryexit.py (invalidate=True), out/LEADLAG.json (cross-asset null), out/*_DAILY.csv (daily run).
