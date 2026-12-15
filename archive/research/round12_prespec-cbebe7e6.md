# Round 12 prespecification — frozen before any result was computed

Written: 2026-12-06, 05:35 EET (before any backtest output existed in this run).
Rule: nothing below changes after results are seen. Every config is counted in the
multiple-testing budget, including the ones that fail.

## Goal
Find a rule a $5,000 Funding Pips 2-Step Standard evaluation can be traded with, at a
pass rate meaningfully above a coin-flip baseline. Bar for a "survivor": net Sharpe
>= 0.77 in BOTH the discovery and the holdout window, and Bonferroni-adjusted
p < 0.05 over the 11 configs tested here (p < 0.00455), plus a challenge simulation
against a matched-risk coin-flip baseline.

## Data (new this round; index intraday was the gap in round 11)
- ES and NQ continuous 1-minute futures, 2016-05-29 -> 2026-10-20, from the public
  Hugging Face dataset `syncster-data/historical-market-data`
  (data/futures/1m/ES.parquet, NQ.parquet). Timestamps UTC, converted to
  America/New_York. RTH only: 09:30-16:00 ET, bars 09:30..15:59.
- Cross-check only (too short for a holdout): SPX500USD, NAS100USD, US30USD,
  US2000USD, DE30EUR 1-minute CFDs from the same dataset, 2023/2024 -> 2026-10.
- VIX 1-minute from the same dataset is too sparse/unordered to use as a signal
  (9,302 rows over 36 years, unsorted); volatility filters use realised volatility
  computed from the price data itself.

## Windows
- Discovery: 2016-06-01 .. 2021-12-31 (used for every sizing/vol scale decision).
- Holdout: 2022-01-01 .. 2026-10-20 (never used to choose anything).
- Sharpe annualised on daily returns, 252 trading days. Costs charged per round trip.

## Costs (deliberately generous)
- ES: 1.00 index point per round trip (~1.7 bp at 6000; the actual tick is 0.25).
- NQ: 2.00 index points per round trip (~0.9 bp at 22000).
- Applied once per trade (entry+exit). No cost for a day with no trade.

## Sizing (fixed in advance, no lookahead)
- Stop-based configs (B1, B2, B3, C1, C2, C3, C4): risk 1% of equity per trade, as the
  ORB paper specifies, with notional capped at 20x equity (Funding Pips index
  leverage is 1:20). Daily return = 1% x (P&L in R), capped by the notional limit.
- No-stop configs (A1-A4): fixed notional of 1x equity per trade, scaled later only by
  a single multiplier computed from DISCOVERY-period volatility.

## Configs (11, all counted)
A1. Gao, Han, Li & Zhou (2018), "Market intraday momentum", JFE 129(2):394-414, on ES.
    Signal = return from the previous session's 16:00 ET close to 10:00 ET today.
    At 15:30 ET: long if signal > 0, short if <= 0. Exit at the 16:00 ET close.
A2. A1 on NQ.
A3. A1 on ES, two-signal version from the same paper: trade only when the first
    half-hour signal (prior close -> 10:00) and the twelfth half-hour return
    (15:00 -> 15:30) have the same sign; no trade otherwise.
A4. A1 on ES with the paper's volatility conditioning: trade only on days when
    20-day realised daily volatility exceeds its trailing 250-day median.
B1. Zarattini & Aziz (2023), "Can Day Trading Really Be Profitable?", SSRN 4416622,
    opening-range breakout, applied to NQ (their QQQ analog). First 5-minute candle
    09:30-09:35 ET sets the side (close > open = long, close < open = short, doji = no
    trade). Entry at the 09:35 open. Stop at that candle's low (long) / high (short);
    R = |entry - stop|. Target 10R. Otherwise exit at the 16:00 close. One trade a day.
B2. B1 on ES.
B3. B1 on NQ with the relative-volume filter from the same authors' follow-up work:
    trade only if the first 5-minute volume >= 1.5x its trailing 20-session average.
C1. Classic 30-minute opening-range breakout (the rule as published on forums and
    YouTube trading channels): range = 09:30-10:00 ET high/low. After 10:00, enter on
    the first 1-minute close outside the range; stop at the opposite side of the range;
    target 2R; otherwise exit at the 16:00 close. One trade a day. ES.
C2. Previous-day high/low breakout (widely published intraday rule): after 10:00 ET,
    enter on the first 1-minute close above the previous RTH session's high (long) or
    below its low (short). Stop = 0.5 x the previous day's RTH range. Target 2R,
    otherwise exit at the 16:00 close. One trade a day. ES.
C3. Overnight gap fade (widely published): if |open(09:30)/prior 16:00 close - 1| >=
    0.4%, trade toward the prior close at the 09:45 open. Stop 0.5% adverse from entry.
    Exit at the prior close (target) or at 16:00. One trade a day. ES. Days where the
    day-over-day jump exceeds 2% are treated as probable roll artefacts and skipped.
C4. VWAP reversion (widely published): from 11:00 to 15:00 ET, if a 1-minute close is
    >= 1.5 session-sigma below the session VWAP (sigma = stdev of 1-minute returns so
    far x sqrt(minutes elapsed)), buy. Exit at VWAP touch or 16:00 close. Stop at
    2.5 sigma below entry. One trade a day. ES.

## Challenge simulation (frozen)
Funding Pips 2-Step Standard, $5,000, $39 fee. Phase 1 target 8% ($400), Phase 2
target 5% ($250). Daily loss limit 5% ($250) of the higher of opening balance/equity,
breach = fail. Max loss 10% static ($500 floor), breach = fail. Minimum 3 trading days
per phase. No time limit.
- Method: stationary bootstrap of the strategy's daily return series (mean and
  distribution preserved, 1,000-day blocks), 20,000 paths per config, each path a fresh
  $5,000 account through Phase 1 then Phase 2. Report pass rate and median days.
- Baseline: the same daily series with the sign of each day's return randomised
  (zero-mean, same volatility and tail shape), same simulation, 20,000 paths.
- Sizing for the sim: returns scaled by a single multiplier set from DISCOVERY only, to
  target 10% annualised volatility of the account.
- Also reported, clearly labelled as a model: a Gaussian sweep of Sharpe vs pass rate at
  5%, 10% and 20% annual volatility, to show how the barriers (8% up, 10% down, no time
  limit) and the daily limit interact. This answers "what Sharpe does 70% need" for a
  given sizing, which round 11 answered only for one sizing.
