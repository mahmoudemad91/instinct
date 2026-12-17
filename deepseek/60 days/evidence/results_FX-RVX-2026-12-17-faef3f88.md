# Results: FX-RVX-2026-12-17 — relative-value breadth across 21 currency spreads

**Verdict: breadth buys the frequency and loses the edge. Twenty-one spreads fire 21.9 trades per 60
days, 79% of the 27.7 the 8R target needs, at minus 0.073R a trade, which is minus 1.6R per 60 days
against the +8 required. Every pre-registered failure condition is met, and even the counterfactual in
which every spread delivered the registered single-spread edge produces 4.5R per 60 days, not 8.**

Registration FX-RVX-2026-12-17, sha256 3a53f7d350908a80e8447f332dfb7388cee2b33cf5851653366087f7d77b4c48,
13,020 bytes, frozen 2026-12-17T09:08:46Z before any cross-spread or portfolio statistic was computed.

## 1. What was tested, and the engine check

The registered single-spread rule (60-session z, entry at |z| >= 2 at the next session open, stop 1.0 SD
beyond entry, exit at |z| <= 0.5 or after 10 sessions), applied unchanged to all 21 pairs of the seven
currencies with one-minute data: EUR, GBP, JPY, CHF, AUD, NZD, CAD. Each spread is S = ln(V1) - ln(V2)
where V is the dollar value of one unit of the currency, so the dollar cancels exactly and the hedge
ratio is 1.0 with nothing estimated. No per-spread tuning, no exclusions, no selection: the universe is
every pair.

Data: 159 HistData one-minute annual archives, 479 MB, sha256 in `data_manifest.csv`; 2003-2025, with
NZDUSD starting 2005 (the vendor has no earlier file). Sessions are 17:00-to-17:00 New York, minute
closes only, sessions with fewer than 600 joined minutes dropped.

Engine check before the freeze: re-running the already-registered EURUSD/GBPUSD spread reproduced that
registration's published result — 147 trades, +0.221R gross, +0.205R net, t 1.97, 1.05 trades per 60
days, maximum drawdown 6.5R, against the registered 147 / +0.219 / +0.202 / 1.95 / 1.05 / 6.5. The
implementation is the same one that produced the result being generalised.

## 2. The portfolio at measured cost

| window | trades | trades/60d | gross R | net R | median | win % | pooled t | monthly t | months | R/60d | cum R | maxDD R | ex-top-1% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full 2003-2025 | 3070 | 21.93 | -0.0529 | -0.0730 | -0.641 | 40.6 | -2.73 | -2.11 | 274 | -1.60 | -224.1 | 277 | -0.104 |
| in-sample 2003-2016 | 1768 | 20.75 | -0.1015 | -0.1184 | -0.812 | 39.2 | -3.00 | -2.41 | 166 | -2.46 | -209.4 | 229 | -0.149 |
| out-of-sample 2017-2025 | 1302 | 23.77 | +0.0131 | -0.0113 | -0.489 | 42.5 | -0.34 | -0.24 | 108 | -0.27 | -14.8 | 81 | -0.042 |

Cost arms, full sample and out-of-sample:

| arm | full mean net R | full R/60d | OOS mean net R | OOS R/60d |
|---|---|---|---|---|
| zero cost | -0.0529 | -1.16 | +0.0131 | +0.31 |
| measured | -0.0730 | -1.60 | -0.0113 | -0.27 |
| double | -0.0931 | -2.04 | -0.0357 | -0.85 |

Equal-spread weighting (each spread counted once, so no single high-frequency spread can carry the
book): mean -0.085R per 60 days, median -0.047R,
6 of 21 spreads positive.

The 20-session robustness variant is worse, not better: 5445 trades, 38.89 per 60 days,
-0.0616R net (monthly t -2.48), -2.39R per 60 days;
out-of-sample 41.41 trades per 60 days at -0.0798R, -3.31R per 60 days.
Doubling the frequency halves the per-trade edge and does not reach the target either.

Bootstrap (10,000 resamples of calendar months): the probability of a mean at or below zero is
0.986 on the full sample and 0.596 out of sample. The full-sample negative
is not a noise reading; the out-of-sample figure is indistinguishable from zero.

## 3. Frequency: this part works

The single spread fired 1.05 times per 60 days. The book fires 21.93, which is 79% of the 27.7
trades per 60 days the 8R target needs at the registered per-trade edge. Episodes are genuinely
staggered rather than clustering: mean concurrent positions 3.41 against an
independent-null mean of 2.88 from the same trade counts and holding times with
randomised entry dates, and a maximum of 14 against a null mean maximum of
11.02 (95th percentile 13.0). 29% of
days carry five or more positions.

The spreads are also not one bet repeated: mean pairwise correlation of daily spread returns is
0.099 (range -0.75 to 0.892), and five principal components
carry 90% of their variance, the first carrying 37%. So 21 spreads are roughly
five to seven independent bets. Breadth is real. It is simply not where the problem was.

## 4. The edge: this part does not replicate

| spread | trades | gross R | net R | t | trades/60d | stop pips | cost pips | break-even pips | win % | stop-outs % |
|---|---|---|---|---|---|---|---|---|---|---|
| EURGBP | 147 | +0.221 | +0.204 | +1.97 | 1.05 | 80 | 1.03 | +17.7 | 49.7 | 38 |
| AUDCAD | 156 | +0.178 | +0.157 | +1.56 | 1.11 | 119 | 2.04 | +21.2 | 46.8 | 42 |
| EURJPY | 159 | +0.055 | +0.044 | +0.46 | 1.14 | 201 | 1.76 | +11.0 | 42.8 | 45 |
| GBPCHF | 138 | +0.045 | +0.026 | +0.25 | 0.99 | 200 | 2.87 | +9.0 | 45.7 | 49 |
| CADCHF | 159 | +0.036 | +0.017 | +0.17 | 1.14 | 118 | 1.84 | +4.3 | 41.5 | 48 |
| EURAUD | 153 | +0.021 | +0.004 | +0.05 | 1.09 | 215 | 2.76 | +4.5 | 45.1 | 47 |
| AUDJPY | 149 | +0.011 | -0.002 | -0.02 | 1.06 | 158 | 1.64 | +1.8 | 41.6 | 48 |
| NZDCHF | 136 | +0.019 | -0.006 | -0.06 | 0.97 | 108 | 2.21 | +2.1 | 44.1 | 46 |
| EURCHF | 147 | +0.013 | -0.032 | -0.30 | 1.05 | 87 | 2.17 | +1.2 | 38.1 | 47 |
| NZDJPY | 132 | -0.015 | -0.033 | -0.31 | 0.94 | 152 | 2.12 | -2.3 | 40.9 | 48 |
| EURNZD | 140 | -0.020 | -0.041 | -0.44 | 1.00 | 272 | 4.64 | -5.4 | 40.0 | 45 |
| CHFJPY | 155 | -0.033 | -0.052 | -0.58 | 1.11 | 152 | 2.21 | -5.1 | 42.6 | 44 |
| CADJPY | 146 | -0.060 | -0.072 | -0.71 | 1.04 | 154 | 1.58 | -9.2 | 39.7 | 51 |
| GBPJPY | 140 | -0.082 | -0.093 | -0.94 | 1.00 | 280 | 2.36 | -23.0 | 39.3 | 51 |
| GBPCAD | 146 | -0.078 | -0.094 | -0.98 | 1.04 | 232 | 3.01 | -18.1 | 39.0 | 49 |
| EURCAD | 144 | -0.087 | -0.103 | -1.06 | 1.03 | 173 | 2.30 | -15.0 | 37.5 | 53 |
| NZDCAD | 143 | -0.149 | -0.174 | -1.84 | 1.02 | 118 | 2.51 | -17.6 | 35.0 | 56 |
| GBPAUD | 154 | -0.225 | -0.241 | -2.88 | 1.10 | 275 | 3.58 | -61.7 | 34.4 | 52 |
| AUDCHF | 155 | -0.265 | -0.285 | -3.25 | 1.11 | 116 | 1.84 | -30.8 | 34.2 | 61 |
| AUDNZD | 135 | -0.249 | -0.287 | -3.30 | 0.96 | 124 | 3.59 | -30.8 | 34.1 | 54 |
| GBPNZD | 136 | -0.502 | -0.524 | -1.39 | 0.97 | 337 | 5.86 | -169.1 | 39.7 | 51 |

Six of 21 spreads are positive over the full sample; the median spread is -0.041R. The
cross-sectional mean is -0.0757R with a standard error across spreads of 0.0351,
so the dispersion of 21 spread means is centred two standard errors below zero rather than scattered
around the registered +0.20R. Dropping the five worst spreads still leaves the book at -0.003R a trade,
and dropping the five best leaves it at -0.126R. There is no trimming that produces an edge, only
trimming that produces zero.

The distribution of trade outcomes says why: 48.7% of trades end at the stop, 30.1% at the time stop and
only 21.1% reach the reversion target. The premise that a two-sigma cross deviation mean-reverts holds
for one spread in this set and fails across the rest.

In-sample and out-of-sample, per spread:

| spread | IS trades | IS net R | IS t | OOS trades | OOS net R | OOS t |
|---|---|---|---|---|---|---|
| EURGBP | 85 | +0.152 | +1.14 | 62 | +0.277 | +1.68 |
| AUDCAD | 90 | +0.013 | +0.10 | 66 | +0.353 | +2.31 |
| EURJPY | 94 | -0.047 | -0.39 | 65 | +0.175 | +1.14 |
| GBPCHF | 89 | +0.019 | +0.15 | 49 | +0.038 | +0.22 |
| CADCHF | 92 | +0.029 | +0.24 | 67 | -0.001 | -0.00 |
| EURAUD | 91 | +0.046 | +0.37 | 62 | -0.057 | -0.40 |
| AUDJPY | 82 | -0.155 | -1.22 | 67 | +0.185 | +1.21 |
| NZDCHF | 75 | -0.035 | -0.25 | 61 | +0.029 | +0.19 |
| EURCHF | 82 | -0.190 | -1.44 | 65 | +0.168 | +1.00 |
| NZDJPY | 70 | -0.109 | -0.78 | 62 | +0.052 | +0.32 |
| EURNZD | 81 | -0.055 | -0.45 | 59 | -0.021 | -0.15 |
| CHFJPY | 92 | +0.048 | +0.39 | 63 | -0.197 | -1.55 |
| CADJPY | 85 | -0.108 | -0.78 | 61 | -0.023 | -0.15 |
| GBPJPY | 86 | -0.169 | -1.40 | 54 | +0.029 | +0.17 |
| GBPCAD | 86 | -0.065 | -0.51 | 60 | -0.137 | -0.93 |
| EURCAD | 82 | -0.272 | -2.25 | 62 | +0.119 | +0.75 |
| NZDCAD | 86 | -0.166 | -1.35 | 57 | -0.187 | -1.25 |
| GBPAUD | 88 | -0.268 | -2.50 | 66 | -0.205 | -1.54 |
| AUDCHF | 86 | -0.171 | -1.38 | 69 | -0.427 | -3.53 |
| AUDNZD | 71 | -0.272 | -2.41 | 64 | -0.304 | -2.25 |
| GBPNZD | 75 | -0.875 | -1.29 | 61 | -0.092 | -0.68 |

Out of sample 10 of 21 spreads are positive and the pooled figure is +0.0131R gross,
-0.0113R net. That is the cost line again, exactly as the 20-session variant of the single
spread was: gross earns the round turn, net earns nothing. The five best out-of-sample spreads average
+0.231R on 5.93 trades per 60 days, which is 1.37R per 60 days — and the same five average -0.045R in
sample. Selection after the fact buys a sixth of the target.

## 5. What breadth does to the arithmetic

At 21.93 trades per 60 days the book needs 0.365R net per trade to make 8R. It delivers
-0.073R. Even if every one of the 21 spreads had delivered the registered single-spread
edge of +0.204R, the book would produce 4.47R per 60 days: 44% short of the target, with no cost, no
selection and no bad luck involved. Breadth alone was never sufficient; it needed the edge to survive as
well, and the edge is what failed.

The one thing this changes in the programme's picture: the constraint was described as magnitude versus
frequency trading off along the cost line. At the level of the object class that is right, but the
sharper statement is that the single-spread magnitude was a property of one spread, not of the class.
Across 21 spreads the per-trade edge is zero before cost and negative after it, and the frequency that
breadth supplies is then worthless.

A second number worth keeping: 12.8% of all days in the sample had at least 8R of gross profit in the
trailing 60 days, inside a book that lost 162R gross. Hitting 8R inside 60 days is not by itself
evidence of an edge, and any future result that quotes "we would have passed" has to clear that base
rate.

## 6. The asymmetry, and what the portfolio does to it

The registered report's asymmetry reproduces exactly: within EURGBP, the side that is short sterling
when sterling is rich took 74 trades at +0.451R (t +2.91),
and the other side 73 trades at -0.045R (t -0.34).

The portfolio says the asymmetry is not a sterling factor. Across the six spreads containing sterling
the mean is -0.120R, and excluding EURGBP it is -0.185R: GBPNZD -0.524, GBPAUD -0.241, GBPCAD -0.094,
GBPJPY -0.093, GBPCHF +0.026. The one paying side of the one paying spread does not extend to any other
expression of sterling. EURGBP contributes +30.1R to a book that loses 224.1R; without it the other
twenty lose 254.2R.

Directionally the book is symmetric and symmetric in its failure: long-side trades average -0.080R over
1,563 trades, short-side -0.066R over 1,507.

## 7. Risk concentration, which is a separate problem

At 1% risk per position the book is not investable even if the edge existed. Mean concurrent positions
3.41, 95th percentile 8, maximum 14 — up to 14% of the account at
risk at once. The worst single day is -50.5R gross and the first percentile of daily P&L
is -3.16R. A 5% daily loss limit is breached by the worst day several times over. Maximum
drawdown of cumulative daily mark-to-market is 227R.

So breadth has a second, structural cost the single spread did not have: twenty-one independent 1%
positions are a portfolio-level risk problem, and any future breadth design needs a portfolio risk cap,
which would be a new registration.

## 8. Deflation and the pre-registered failure conditions

Deflated bars: 2.82 (Bonferroni, 21 one-sided tests), 3.04 counting the 20-session variant, 4.53 (the
programme's count-implied bar). The portfolio's out-of-sample monthly t is -0.24. It does
not merely miss the bar; it is on the other side of zero. The best single-spread t anywhere in the book
is +1.97, below any deflated bar, so no individual spread survives either.

1. OOS portfolio mean net R positive — no, -0.0113R. **Fail.**
2. OOS monthly t >= 2.82 — no, -0.24. **Fail.**
3. Portfolio net R per 60 days >= 8.0 — no, -0.27R out of sample and -1.60R
   full. **Fail.**
4. In-sample and out-of-sample means opposite in sign — both negative, so no contradiction. Pass.
5. Mean net R excluding the top 1% positive, and double-cost arm positive — -0.104R and
   -0.0357R. **Fail.**

Verdict, as registered: **nothing**.

## 9. What this establishes and what it does not

- It establishes that the registered single-spread result does not generalise. Across the exhaustive
  universe of 21 crosses on the same seven currencies, with the same rule and the same costs, the
  per-trade edge is negative and the aggregate fails every bar. The one spread that worked is the best
  of the 21, which is the most favourable place for it to be and is still only t 1.97.
- It establishes that breadth supplies frequency (21.9 trades per 60 days, staggered rather than
  clustered) and that frequency is not the binding constraint it looked like: at 21.9 trades the
  required per-trade edge is 0.365R, and no family in this programme has produced 0.365R.
- It does not establish that relative value is dead as a category. It tests one construction (equal
  notional, exact 1.0 hedge, fixed z thresholds, fixed 10-session cap) on one data set at one cost
  level. A regression hedge, a different holding rule or a portfolio risk cap are different
  registrations, and given the dispersion here (five spreads above +0.15R out of sample, fifteen
  negative in sample) the prior on any of them should be low.
- It does not rescue the underlying single-spread result, which remains t 1.77 out of sample and
  unestablished. The aggregate being negative makes that rescue less likely rather than more.

## 10. Files

- `registration_FX-RVX-2026-12-17.md` — the frozen pre-registration (sha256 above).
- `data_manifest.csv` — 159 archives, byte sizes and sha256.
- `per_spread_final.csv`, `per_spread.csv` — per-spread and per-window statistics.
- `trades.csv` — every trade, both arms, with entry/exit dates, R, gross, net and cost.
- `res_port.json`, `res_diag.json` — portfolio, concurrency, correlation and PCA figures.
- `fig_FX-RVX.png` — cumulative net R, per-spread means, concurrency distribution.
- `engine.py`, `run_all.py`, `portfolio.py`, `diag.py` — the code, as run.
