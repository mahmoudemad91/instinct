# Reconciliation: his Phase 1 list against the 764-row ledger

Prepared 10 December 2026, Cairo. Stage one of the discovery programme.

**Sources.** `trial_ledger.csv` (763 rows, T001 to T763), plus T764, which the bar calibration audit
appended after that file was written, so the count in force is 764. `ledger_index.csv` for the claim
line on each row. `METHOD_NOTES.md`. The direction document of 9 December, used only where I had
already confirmed the row it cites. Nothing was loaded, nothing was estimated, no backtest was run,
no row was edited and no past verdict was revisited.

**What this document does.** It takes the 94 named hypotheses in his Phase 1 (A25, B15, C15, D12,
E12, F15) and answers one question for each: is this already in the record, and if so what killed it
and on which row. Where the record has no row, it says so. It does not rank, score or recommend.

**Status words, used consistently.**

| Status | Meaning |
|---|---|
| DEAD | Tested and rejected in the record, on a row that is cited |
| UNCLOSED | Preregistered and no outcome recorded anywhere on the row |
| PARTLY | Tested, but the row answers a different question from the one named |
| UNTESTED | No row at all |
| DATA-BLOCKED | No row, and the data does not exist on disk |

**New** means the item is a genuinely different mechanism rather than the same mechanism carried to
another instrument. That distinction is the whole argument in section 9.

---

## 1. The headline numbers

| | |
|---|---|
| Named hypotheses in his Phase 1 | 94 |
| Already tested and rejected in the record | 32 |
| Preregistered and never closed out on the row | 5 |
| Tested, but the test does not answer the question | 13 |
| No row at all | 36 |
| No row, and the data does not exist on disk | 8 |
| Of the untested, genuinely a new mechanism | 21 |

The ledger itself: 763 rows, of which 438 are `run`, 78 `preregistered`, 24 withdrawn at T575, 10
blocked, and the rest are corrections, records and diagnostics whose status field carries the finding.

Two readings of that table are both wrong, so I will name them. The first is that 36 untested items
means there is a lot of open ground. Fifteen of those 36 are the same mechanism on a different
instrument, and the record is unusually clear that this transfer does not work: 11 of 13 instruments
are negative on the sweep-reclaim construction (T649), EURUSD is no more mean-reverting than four
other pairs on cost or on reversion (T701), the six-pair fade is three times worse than the
EURUSD-only version on the measure that decides the book (T712), and the rank form reverses sign
between training and holdout (T722). The second wrong reading is that 32 dead means his list is
exhausted. It does not: the dead 32 are concentrated in breakout, trend and reversal families, and
the untested remainder contains one mechanism with no row anywhere in the file, which is
cross-market transmission.

---

## 2. Area A. Foreign exchange

### A. FX

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | Trend following | **DEAD** | T001-T016, T200-T234, T221-T229, T565-T568 | N |
| 2 | Time-series momentum | **DEAD** | T099-T127, T200-T211, T540 | N |
| 3 | Cross-sectional momentum | **DEAD** | T071-T080, T235-T254, T722 | N |
| 4 | Short-term mean reversion | **DEAD** | T521, T558, T559-T562, T619, T650-T652, T724 | N |
| 5 | Long-term mean reversion | **DEAD** | T522, T572, T621 | N |
| 6 | Volatility contraction and expansion | **UNCLOSED** | T065-T066, T517, T619 | N |
| 7 | Breakout continuation | **DEAD** | T146-T190, T543, T549, T709 | N |
| 8 | Failed breakouts | **DEAD** | T017-T040, T550, T634-T640 | N |
| 9 | Liquidity sweeps and reversals | **DEAD** | T420-T430, T499, T515, T612, T613, T647, T649 | N |
| 10 | Opening-range breakouts | **DEAD** | T146-T190, T543-T544, T549, T525, T755, T503-T505 | N |
| 11 | London session anomalies | **UNCLOSED** | T041-T052, T636, T638 | N |
| 12 | New York session anomalies | **UNTESTED** | T507-T513, T531 | N |
| 13 | Asian session behaviour | **DEAD** | T146-T150, T515 | N |
| 14 | Session transitions | **DEAD** | T542, T567 | N |
| 15 | Overnight gap behaviour | **DEAD** | T518, T718, T748 | N |
| 16 | Weekend effects | **DEAD** | T518 | N |
| 17 | Day-of-week effects | **DEAD** | T520 | N |
| 18 | Month-end and quarter-end flows | **UNCLOSED** | T061-T064, T524 | N |
| 19 | Currency strength and weakness | **DEAD** | T315-T356 | N |
| 20 | Relative-value and pair-spread strategies | **DEAD** | T522, T705, T713 | N |
| 21 | Carry and momentum combinations | **UNCLOSED** | T067-T070, T123-T127 | N |
| 22 | Volatility-adjusted momentum | **UNCLOSED** | T099-T127, T065-T066 | N |
| 23 | Multi-timeframe confirmation | **UNTESTED** | T723, T724, T725 | Y |
| 24 | Trend exhaustion | **UNTESTED** | none | Y |
| 25 | Market regime transitions | **DEAD** | T357-T375, T526, T523, T760-T762 | N |

Why each one landed where it did:

- **1. Trend following.** Turtle 20/10 and 55/20 preregistered and never closed out on the row. The later panels did the work: ten structures at three cost multipliers (T200-T234), moving-average trend net Sharpe 0.05 to 0.17 on a 42-market panel (T221-T229), and the daily Donchian panel where 19 of 29 cells draw deeper than the book's -23.1R at 1.7 trades per 60 days (T565, T568).
- **2. Time-series momentum.** Wide panel net Sharpe -0.34 to +0.11 (T099-T127). T540 is the cleanest kill: +75.0bp a month against buy-and-hold's +98.2bp on the same days, excess -23.2bp at t -0.82, negative on four of five instruments.
- **3. Cross-sectional momentum.** T236 Sharpe 0.026 at t 0.12. T080 anti-predictive at -0.35 commission-only, -0.49 to -0.60 with financing. T722, the rank form on twelve costed pairs, is positive held out and negative in training in three of four cells, so it fails the both-halves gate.
- **4. Short-term mean reversion.** T521 (1 ATR move, 3-day hold, 8 majors) and T572 (29-pair z-score) both dead. T559's one fitted corner died on the neighbour check (T562). T619: all 36 cells negative after cost with gross already flat. T650-T652: gross edge 1.5 to 2.8 percent of the move, below cost at every size.
- **5. Long-term mean reversion.** T522 pooled sign flips between halves and neither reaches t 2, dying on absence of effect rather than on cost. T621's near miss is a held-out-only phenomenon: best training cell +0.0184R, its held-out -0.0068R at the 36th percentile of the shuffle.
- **6. Volatility contraction and expansion.** Volatility scaling was preregistered at T065-T066 and no outcome was ever recorded on the row. T517 (ATR stop) is a different question and it is dead: the wide stop cut the round turn from 0.26R to 0.11R and gross went to zero at the same time. Compression-then-expansion has no row.
- **7. Breakout continuation.** 126 cells then 333 cells across 37 instruments. T709's control is decisive: a level-break continuation is negative on all six pairs in both halves.
- **8. Failed breakouts.** The preregistered Connors-style fade (T017-T040) was never closed out. The London opening-range fade was tested on all 21 crosses with correct geometry: 0 of 189 cells positive in both halves (T550). T634/T635 were withdrawn for a stop on the profit side, but T550 carries the rejection.
- **9. Liquidity sweeps and reversals.** Pooled 18 cells at -0.065R with cost equal to the whole loss (T420). Asia-range sweep and reclaim -0.3621R training, -0.3133R validation (T515). Round-number sweeps: no cell passes (T613). One instrument survives (EURUSD k10 1R, +0.1071R held out, short-only, T628) and eleven of thirteen instruments are negative (T649).
- **10. Opening-range breakouts.** The family produced one lead, nine USDJPY and GBPJPY cells, and T755 rejected it as selection-exposed and tail dependent: the top 1 percent of trades carry 63 percent of total R and what remains is indistinguishable from zero. Best cell t 3.87 against a 4.3 bar. NAS100 separately dead (T503).
- **11. London session anomalies.** The four-hour session block study (T041-T052) is preregistered with no recorded outcome. What was run is adjacent: the fade's edge is hour-invariant and a finer entry hour adds cost not edge (T636), and the spread by London hour is a cost table, not a signal (T638).
- **12. New York session anomalies.** The New York fair-value-gap continuation is dead at the first gate (gross negative in three of four cells, T507). The preregistered second-session test (T531) was withdrawn with the gate. No row tests a New York session effect on its own.
- **13. Asian session behaviour.** The Asian range breakout cells were positive on EURUSD, GBPUSD and USDJPY (t 2.10 to 4.20) and dead on gold at -0.147R with a -230R drawdown (T150), but they are nine cells out of the 333-cell grid and fall under the same selection rejection (T549, T755). Asia-range sweep and reclaim is negative on all eight pairs (T515).
- **14. Session transitions.** The overnight index effect is real and is a subset of the equity premium (T542). The overnight and intraday split quotes a harness gross t of 4.30 against a net t of 1.16 on a different window (T567).
- **15. Overnight gap behaviour.** Positive at the Sunday open (+0.0444R held out, t 3.78) and dead at the Monday 08:00 open (+0.0005R), which is the only executable version (T518). The G1 overnight construction clears the gate and is far too rare to matter (T718), and it reproduces exactly (T748).
- **16. Weekend effects.** Same row: the effect exists in the window nobody can trade and vanishes at the first executable open.
- **17. Day-of-week effects.** 17,242 sessions pooled across six indices: every weekday within 1bp of zero gross against a 2bp round turn.
- **18. Month-end and quarter-end flows.** The 16:00 London fix study into month end is preregistered with no recorded outcome. Turn of month was run and is dead, with the caveat that the control was not per-session (T524).
- **19. Currency strength and weakness.** 42 rows. T316 Sharpe -0.170 at t -0.78, and every out-of-sample cell is negative across three conditioning variables.
- **20. Relative-value and pair-spread strategies.** Family B (long laggard against leader) is dead on all four cells (T705). Pairs are almost uncorrelated (mean 0.05) so diversification works and still does not help, because four of six cells have no edge to diversify (T713).
- **21. Carry and momentum combinations.** Carry is preregistered on 327 months and no outcome was recorded on the row. The only carry-adjacent runs are VIX conditioning of a carry plus IBS pair (T123-T127), where the gated book is 1.08 against 1.04 out of sample, which is not a result.
- **22. Volatility-adjusted momentum.** The wide panel already ran at a 10 percent vol target and is dead. The scaling study itself (T065-T066) is unclosed.
- **23. Multi-timeframe confirmation.** T723 states the position precisely: no row tests a higher timeframe setting direction with a lower one timing the entry. The adjacent forms are dead: gross edge is flat across bar sizes while cost falls (T724), and the higher-timeframe form dies as a stop-out machine with a median trade of -1R (T725).
- **24. Trend exhaustion.** No row. The nearest rows are a blend study (T554) and the exit-geometry work on medians (T708), neither of which tests exhaustion.
- **25. Market regime transitions.** The quintile conditioning looked strong and was withdrawn with the stored prior_R series (T576-T579). The point-in-time rebuild closed it: at the frozen 0.9074 cut the gate keeps the worse half, earns +0.0033R held out at a return-to-drawdown of 0.05 against 17.3 claimed, and sits at the 0.9th percentile of its own shuffle (T760). The stored ladder ran backwards because the numerator contained the trade day's own range (T761). The gate is closed, not unproven (T762).

---

## 3. Area B. Gold

### B. Gold

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | London breakout | **DEAD** | T543, T549, T545 | N |
| 2 | New York breakout | **DEAD** | T508-T512, T514 | N |
| 3 | Asian-session range expansion | **DEAD** | T150 | N |
| 4 | Gold/USD relationship | **UNTESTED** | none | Y |
| 5 | Gold/real-yield relationships | **DATA-BLOCKED** | T547 | Y |
| 6 | Gold volatility regimes | **UNTESTED** | T517, T549 | N |
| 7 | Intraday mean reversion (gold) | **UNTESTED** | T619 | N |
| 8 | Trend continuation (gold) | **DEAD** | T549, T566 | N |
| 9 | Failed breakouts (gold) | **UNTESTED** | T550 | N |
| 10 | News-independent volatility expansion | **UNTESTED** | none | Y |
| 11 | Weekly and monthly seasonality (gold) | **UNTESTED** | T524, T385 | N |
| 12 | Gold versus silver relative value | **DATA-BLOCKED** | T547 | N |
| 13 | Momentum after large daily moves (gold) | **UNTESTED** | T521, T704 | N |
| 14 | Overnight reversals (gold) | **UNTESTED** | T558 | N |
| 15 | Volatility compression before expansion (gold) | **UNTESTED** | none | Y |

Why each one landed where it did:

- **1. London breakout.** Gold is one of the 14 then 37 instruments in the opening-range grid. T545 records that cost is an upper bound on every gold row, so the gold cells fail by more than their printed number, not less.
- **2. New York breakout.** The 15:30 range with a prior-level filter: training -0.0893R at t -3.42, validation -0.0524R at t -2.28, on the corrected build (T511, T514).
- **3. Asian-session range expansion.** Net -0.147R at t -4.78 with a -230R maximum drawdown, 1,484 trades.
- **4. Gold/USD relationship.** No row conditions gold on a dollar index or on the currency panel. T523 is an FX-internal regime test and T150 is a session breakout.
- **5. Gold/real-yield relationships.** No yields or TIPS series exists in the bundle. T547 records what each panel actually spans.
- **6. Gold volatility regimes.** T517 tested a volatility stop on eight FX pairs, not a volatility regime on gold. The grid does not condition on volatility.
- **7. Intraday mean reversion (gold).** The stretched-close reversion test ran on three FX pairs only. Gold has no reversion row.
- **8. Trend continuation (gold).** The grid cells are the test and they are dead. The Elliott wave proxy was run on the FX panel and is dead on the bar and on frequency (T566).
- **9. Failed breakouts (gold).** The mirror arm covered 21 FX crosses, not gold.
- **10. News-independent volatility expansion.** No row, and no announcement calendar exists to define news-independent.
- **11. Weekly and monthly seasonality (gold).** Turn of month was indices (T524). The monthly figures in T385 are opening-range hit rates by month, not a seasonality signal.
- **12. Gold versus silver relative value.** No silver panel in the bundle.
- **13. Momentum after large daily moves (gold).** Both ran on FX. T704 is the closest construction and it refuted its own mechanism on six FX instruments.
- **14. Overnight reversals (gold).** Eight FX majors.
- **15. Volatility compression before expansion (gold).** No row, and no volatility-state conditioning anywhere in the gold cells.

---

## 4. Area C. Indices

### C. Indices

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | Opening-range breakout | **DEAD** | T503-T505, T543, T549 | N |
| 2 | Opening-range reversal | **UNTESTED** | T550 | N |
| 3 | Gap continuation | **UNTESTED** | T518 | N |
| 4 | Gap filling | **UNTESTED** | T718 | N |
| 5 | Overnight inventory reversal | **PARTLY** | T542 | N |
| 6 | Previous-day high and low behaviour | **PARTLY** | T612, T647, T613 | N |
| 7 | RSI-based mean reversion | **DEAD** | T134, T145, T538-T539, T754-T759 | N |
| 8 | Multi-day momentum | **DEAD** | T200-T234, T548 | N |
| 9 | Trend-day identification | **PARTLY** | T646 | Y |
| 10 | Volatility regime strategies | **PARTLY** | T357-T375, T065-T066 | N |
| 11 | Intraday seasonality | **DEAD** | T548 | N |
| 12 | Weekly momentum | **DEAD** | T235-T254, T548 | N |
| 13 | Failed auction and breakout concepts | **UNTESTED** | none | N |
| 14 | Relative strength between indices | **UNTESTED** | T722 | N |
| 15 | Overnight versus regular-session behaviour | **PARTLY** | T542, T567 | N |

Why each one landed where it did:

- **1. Opening-range breakout.** NAS100: net -0.0118R, gross +0.0225R against a 0.0342R round turn, so cost alone kills it (T503). NDX100, SPX500, GER40, FTSE100 and JP225 are cells in the 333-cell grid and die with it (T549).
- **2. Opening-range reversal.** The mirror arm was 21 FX crosses. No index fade row exists.
- **3. Gap continuation.** The gap rows are FX. T520 and T524 are index calendar effects and both are dead, which is contrary evidence rather than a test.
- **4. Gap filling.** The overnight gap construction is EURUSD.
- **5. Overnight inventory reversal.** Tested on the index signal and the effect is a subset of the equity premium, market-neutral version +2.25bp before two round turns of 2.3bp. That is about the index, not about an index position.
- **6. Previous-day high and low behaviour.** Tested on FX prior-session extremes and round numbers. The index version is inside the opening-range grid, which is a different construction.
- **7. RSI-based mean reversion.** Rejected on its own registered metric: incremental net return -0.351bp a day at t -0.27 against a 4.3 bar, caused by exposure rather than by signal (T754, T759). Carried back to 1971 it is -49.5bp a year before 2000 (T539). The crypto version is +0.298 Sharpe at monthly t 1.06 on 78 episodes with the top five days carrying 111 percent of net (T145).
- **8. Multi-day momentum.** The 42-market panel includes the equity indices and the whole family is dead. Intraday momentum inside six indices is 0 of 108 cells (T548).
- **9. Trend-day identification.** T646 measures the fact that the banked book earns on 41 of 2,508 days, which is why a trend-day filter looks attractive. No row tests a rule that identifies the day in advance.
- **10. Volatility regime strategies.** Tested as FX regime conditioning and withdrawn; the volatility scaling study is unclosed. No index volatility regime row.
- **11. Intraday seasonality.** First against last 30, 60 and 120 minutes on six index and gold instruments, 108 cells, none clears 3.2.
- **12. Weekly momentum.** Monthly cross-sectional momentum is dead (T236) and the intraday versions are dead (T548). No weekly row exists, and weekly is between two dead horizons.
- **13. Failed auction and breakout concepts.** No index row. The FX fade is the nearest construction and it is dead (T550).
- **14. Relative strength between indices.** The rank form is FX. No index-versus-index spread row exists.
- **15. Overnight versus regular-session behaviour.** Both rows are about the FX expression of the index overnight effect. The index-versus-its-own-session comparison has no row.

---

## 5. Area D. Cryptocurrency

### D. Crypto

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | Time-series momentum | **DEAD** | T138-T142 | N |
| 2 | Cross-sectional momentum | **DEAD** | T143, T077 | N |
| 3 | Volatility breakout | **UNTESTED** | none | Y |
| 4 | Funding-rate anomalies | **DATA-BLOCKED** | none | Y |
| 5 | Weekend versus weekday behaviour | **UNTESTED** | none | N |
| 6 | Trend and mean-reversion regimes | **PARTLY** | T138-T142 | N |
| 7 | Liquidation-driven price behaviour | **DATA-BLOCKED** | none | Y |
| 8 | Relative strength | **PARTLY** | T143 | N |
| 9 | Volatility clustering | **UNTESTED** | none | Y |
| 10 | Multi-day reversal | **UNTESTED** | none | N |
| 11 | Cross-asset transmission | **UNTESTED** | none | Y |
| 12 | Market regime changes | **UNTESTED** | none | Y |

Why each one landed where it did:

- **1. Time-series momentum.** Best cell net Sharpe 0.320 at t 0.69, halves 0.79 and -1.08. Fifty-five months, so the test has almost no power either way, and it does not clear the bar.
- **2. Cross-sectional momentum.** Net Sharpe 0.209 at a monthly t of 0.59 over 95 months on three coins. The 35-market panel included three crypto assets and is dead (T080).
- **3. Volatility breakout.** No row.
- **4. Funding-rate anomalies.** No funding history in the bundle. His own instruction is to use funding data only where reliable history exists, and it does not.
- **5. Weekend versus weekday behaviour.** No crypto row. The FX weekend gap row (T518) is a different market and a different mechanism.
- **6. Trend and mean-reversion regimes.** The trend cells are the only crypto rows and they do not condition on regime.
- **7. Liquidation-driven price behaviour.** No liquidation or open-interest series.
- **8. Relative strength.** Three coins, one formation, dead at t 0.59.
- **9. Volatility clustering.** No row.
- **10. Multi-day reversal.** No crypto row.
- **11. Cross-asset transmission.** No row for any market.
- **12. Market regime changes.** No crypto row.

The whole crypto record is 55 to 95 months on three coins. At that length no cell can clear a 4.3
bar whatever the true effect is, so these rows are weak evidence in both directions rather than
rejections.

---

## 6. Area E. Cross-market and macro

### E. Cross-market

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | Equity-index to FX transmission | **UNTESTED** | none | Y |
| 2 | Oil to CAD transmission | **UNTESTED** | none | Y |
| 3 | Gold to currency relationships | **UNTESTED** | T523 | Y |
| 4 | Bond-yield to FX relationships | **DATA-BLOCKED** | T547 | Y |
| 5 | Dollar-index relationships | **UNTESTED** | T315-T356 | Y |
| 6 | Risk-on and risk-off baskets | **UNTESTED** | none | Y |
| 7 | Commodity currency relative strength | **UNTESTED** | none | Y |
| 8 | Intermarket momentum | **UNTESTED** | none | Y |
| 9 | Volatility-index signals | **PARTLY** | T123-T127 | Y |
| 10 | Cross-market lead-lag relationships | **PARTLY** | T713 | Y |
| 11 | Correlation regime changes | **PARTLY** | T713, T722 | Y |
| 12 | Macro surprise reactions | **DATA-BLOCKED** | T137, T060 | Y |

Why each one landed where it did:

- **1. Equity-index to FX transmission.** Zero rows. Every signal in 763 rows is computed from the instrument being traded, from a positioning series on that instrument, or from an FX-internal cross-section.
- **2. Oil to CAD transmission.** WTI and Brent exist in the panel (T549) and are used as traded instruments, never as signals for another market.
- **3. Gold to currency relationships.** T523 is an FX-internal regime filter applied to a gold-adjacent question, not a gold signal used on a currency.
- **4. Bond-yield to FX relationships.** No yield series in the bundle.
- **5. Dollar-index relationships.** The currency-level work builds an FX-internal dollar factor from six to eight currencies. That is not an external dollar index and it is dead.
- **6. Risk-on and risk-off baskets.** No row constructs a basket. T713 measures FX-FX correlation only.
- **7. Commodity currency relative strength.** No row conditions a commodity currency on its commodity.
- **8. Intermarket momentum.** No row.
- **9. Volatility-index signals.** VIX level and five-day change were run as gates on a carry plus IBS pair. The gated book is 1.08 against 1.04 out of sample and the threshold was chosen in sample (T126). That is the only VIX row in the record and it is not a signal family test.
- **10. Cross-market lead-lag relationships.** T713 measures correlation between FX pairs and stops there. No cross-market lead-lag test exists.
- **11. Correlation regime changes.** Correlation is measured once, as a diversification input. No regime definition is tested.
- **12. Macro surprise reactions.** T137 is blocked for want of an FOMC calendar in the bundle, and T060's index leg is blocked for want of history. The surprise series needs a consensus forecast feed, which the bundle does not carry.

---

## 7. Area F. Less conventional families

### F. Less conventional

| # | Hypothesis | Status | Ledger rows | New |
|---|---|---|---|---|
| 1 | Volatility risk premia | **DATA-BLOCKED** | none | Y |
| 2 | Trend exhaustion | **UNTESTED** | none | Y |
| 3 | Price acceleration and deceleration | **UNTESTED** | T650 | Y |
| 4 | Autocorrelation-based signals | **UNTESTED** | none | Y |
| 5 | Variance ratio anomalies | **UNTESTED** | none | Y |
| 6 | Intraday volatility seasonality | **UNTESTED** | T041-T052, T638 | N |
| 7 | Return asymmetry | **PARTLY** | T642, T646, T699 | Y |
| 8 | Conditional momentum | **DEAD** | T722, T315-T356, T123-T127 | N |
| 9 | Regime-dependent reversal | **DEAD** | T526, T357-T375, T760-T762 | N |
| 10 | Multi-asset relative value | **DEAD** | T705, T706 | N |
| 11 | Adaptive holding periods | **PARTLY** | T409-T418, T490, T724 | N |
| 12 | Market microstructure patterns | **DATA-BLOCKED** | T516, T546 | Y |
| 13 | Statistical arbitrage | **DEAD** | T572, T522, T705 | N |
| 14 | Cointegration and spread reversion | **PARTLY** | T522, T705 | Y |
| 15 | Volatility breakout after compression | **UNTESTED** | none | Y |

Why each one landed where it did:

- **1. Volatility risk premia.** No options data. Implied volatility, skew and the implied-minus-realised spread are all untestable with what is on disk.
- **2. Trend exhaustion.** No row.
- **3. Price acceleration and deceleration.** T650 fades a displacement in level, which is a different construct from acceleration.
- **4. Autocorrelation-based signals.** No row.
- **5. Variance ratio anomalies.** No row.
- **6. Intraday volatility seasonality.** The session block study is unclosed and T638 is a spread table. No volatility seasonality row exists.
- **7. Return asymmetry.** Tail dependence is measured repeatedly as a gate, but no asymmetry signal is tested.
- **8. Conditional momentum.** Three separate conditioning schemes on momentum, all dead.
- **9. Regime-dependent reversal.** The regime filter family was withdrawn with the stored series and closed on the point-in-time rebuild (T760-T762).
- **10. Multi-asset relative value.** Family B and family C of the pre-registered trio, both dead on their own bars.
- **11. Adaptive holding periods.** Three exit variants and three bar sizes were tested, and the time exit is the one that holds. No rule that adapts the holding period to state exists.
- **12. Market microstructure patterns.** The panels are one-minute bars with no volume, no bid-ask direction and no tick data. T546 records what the sweep can and cannot see.
- **13. Statistical arbitrage.** Three constructions, all dead, and the failure is the absence of an effect rather than the round turn (T522).
- **14. Cointegration and spread reversion.** Spread reversion was tested as a z-score and as a leader-laggard spread. Neither is a cointegration test with an estimated hedge ratio and a stationarity check, so the specific hypothesis is untested.
- **15. Volatility breakout after compression.** No row.

---

## 8. What the reconciliation changes in the record, and what it does not

**One row changed status since the direction document of 9 December.** That document called the cable
`prior_R` regime gate "unproven, not dead, the highest priority in the record". T760 to T762, written
later the same evening, closed it. On a point-in-time rebuild at the frozen 0.9074 cut the gate keeps
the worse half of the book, earns +0.0033R held out at a return-to-drawdown of 0.05 against 17.3
claimed, and sits at the 0.9th percentile of its own shuffled distribution. The stored quintile ladder
ran backwards because the stored numerator contained the trade day's own range. So A25 and F9 are
dead, not unproven, and the re-test that the direction document wanted put ahead of any new research
has already been done and has failed.

**Two unverified constructions remain unverified.** The opening-range V1 partial exit is
unreproducible and its engine credited targets after the stop had been hit (T489, T506). The VWAP
deviation family never tested its own hypothesis: the entry threshold was hard-coded so all four k
cells selected the same trades (T614), and the reversion arm entered a few pips from its stop with a
far target (T615). Neither is a statement that those mechanisms do not work. Both are cheap to
rebuild and both should be re-run before the record is archived, because they are the only two places
where a dead verdict rests on a defective test.

**Five families are unclosed.** T001-T016 (Turtle 20/10 and 55/20), T041-T052 (four-hour session
blocks), T061-T064 (month-end fix flow), T065-T066 (volatility scaling) and T067-T070 (carry) are
preregistered with no outcome recorded anywhere in the ledger. For carry and the session blocks that
is the whole family. A reader in March cannot tell "died" from "never ran", and the multiplicity count
cannot be settled while five preregistered cells have no terminal state. Closing them is five runs
and it belongs in the register as housekeeping, not as new research.

**Nothing here touches 2016 to 2025.** Every row cited is a completed result. The holdout question he
was asked (whether the new programme may use that window) is still open, and the register in the
fourth document cannot assign a final-test period until he rules on it.

---

## 9. Where the genuinely new ground is

Collapsing the 21 untested new-mechanism items by mechanism rather than by instrument gives six
families, and one of them is far ahead of the rest:

| Family | Items | Why it is new |
|---|---|---|
| Cross-market transmission | E1, E2, E3, E5, E6, E7, E8, D11, B4 | No row in 763 computes a signal from a market other than the one being traded |
| Volatility state transitions | B15, F15, D3, D9, B10 | No row conditions a trade on a compression-then-expansion state |
| Trend exhaustion and path shape | A24, F2, F3 | No row uses acceleration or deceleration |
| Serial dependence structure | F4, F5 | No autocorrelation or variance-ratio row exists |
| Multi-timeframe direction with entry timing | A23 | T723 states that no row tests it |
| Scheduled-event windows | E12 (data-blocked) | T137 blocked for want of a calendar |

The second document turns these into hypotheses. The count is small and it should be: his own rule
says a parameter variation is not a new hypothesis, and the record shows that a mechanism carried to
a new instrument is usually the same test with a worse cost basis.

---

## 10. Limits of this document

- Every status is my reading of the row's own note. Where a note is ambiguous I have said so in the
  reason rather than resolved it. The ledger is append-only and I have not appended.
- The 764 rows are not 764 independent tests. The multiplicity count in force is about 6,654 cells,
  because many rows are grids: 126 cells at T543, 333 at T549, 189 at T550, 72 at T612 and T613.
  The register design in the fourth document is built around that distinction, because the bar is
  computed on cells and the ledger records rows.
- I have not re-derived any result. Where a row's note and a later correction row disagree, the later
  row governs and I cite the later one.
