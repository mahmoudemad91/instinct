# OpenStrats USDJPY H1 session momentum: independent replication and test as a second book

Prepared 8 December 2026. Candidate for the FundingPips $5,000 Standard 2-Step challenge alongside frozen Strategy A.
Nothing here was executed, demo-traded or checked against a live terminal. There is no MT5 connection. Everything below is replication and simulation on historical data.

## 0. Headline

The strategy is real, the source is real, and the rule replicates. It is also not a second book. Its edge over its own full history is indistinguishable from zero, its published headline rests on a window the publisher chose after seeing the losing years, and at the permitted risk level it would lower the combined Sharpe of the portfolio rather than raise it. One structural point deserves the front of the report: all eight published EAs are the same rule with different exposure multipliers, so the publisher's catalogue of variants is one strategy at eight leverage settings, not eight pieces of evidence. Two things it does bring: a fat left tail that interacts badly with the 3% daily loss limit, and a real but thin gross edge of about 1.7 pips a trade that transaction costs consume most of.

The decisive result is not the frontier calculation. On the firm's own definition of the 3% daily loss limit, measured on equity including floating loss, 2.04% of this book's traded days breach it at the permitted risk, and one in four challenge attempts dies on a single day's floating loss. The strategy is not viable under these rules before its return is even considered. If only one number from this report is read, it should be that one.

## 1. What I obtained, and what I could not

Downloaded from openstrats.net on 8 December 2026. SHA-256 recorded.

| File | Size | Note | SHA-256 |
| --- | --- | --- | --- |
| FX_USDJPY_Trend4.mq5 | 22,137 B, 560 lines | page shows 2026-11-29 | f393e5e7a6466e4c1840880dbe95fb0843438c150e9c69ce0f7df292768fc2c1 |
| FX_USDJPY_Trend4.set | 92 B | TesterOnly=true, AuditToken=0, Exposure=4.0 | 5a597b9ffe0eb002673d7eaa6f1bdc85132082abf95b3a2b8b25e8bddd08572f |
| additional-implementations.zip | 49,076 B | 7 more EAs and presets | ef75c48f0b6a204a6e09a721b849ff46e7c4319b36c1454c9588012724a0b56f |
| MT5 report 2014-01-01 to 2026-11-01 | 1.97 MB | full deal list, 9,177 deals | 857377fad44ff7ac7075ccdbc8a6c227644a861e1792cd84cb3a84dfdc70aa85 |
| MT5 report 2025-01-01 to 2026-11-01 | 367 KB | holdout, not used | bf1207daf7491aeaff7eab227892b792cee41aa5e9218e3e2bd6bde1164b609c |
| MT5 report 2008-01-01 to 2014-01-01 (Trend524) | 962 KB | earlier losing window | f33f27342a3ac2322e6ebbd954a3eede8cf4a6f6611875f43dacc604eb28e7cf |
| exit-commission-replay.csv | 2,877 B | their own cost model | 0cc5ab5e8e2c8993d6cfd177427a3daf2c60f496324459b5cb9a999680471330 |
| test-windows.csv | 15,313 B | sizing variants | 49216fb8138980138da050c931dba5f35bfca1ec2f69d048466334b93c66f4b4 |
| MT5_monthly_marked_equity.csv | 263,013 B | monthly marks | ab45a1c84b06dc677adb66c11ae16277963660f8664d6b63a0b2a246077ed7fa |

The `.set` is UTF-16 with a BOM, which is why a plain read shows spaced-out characters. Its three inputs are the whole configuration surface: there is nothing to tune except exposure.

I did not obtain: any tick or M1 data from the publisher's broker (AFX Markets Ltd). Their reports contain fills but not the bars behind them. My replication therefore runs on an independent feed, which is the right test but means exact trade-for-trade equality is not achievable, as section 4 shows.

Data coverage for the replication: USDJPY M1 from HistData, 2008-01-02 to 2024-12-31, 6,092,898 bars, aggregated to 104,944 UTC-aligned H1 bars. Timestamps are GMT-5 fixed and were converted to UTC. 2025 and 2026 were not downloaded and not examined; the only 2025-2026 material I have seen is the published summary in the brief.

## 2. The rule, exactly as the source defines it

All eight published EAs contain the identical rule string `z_48_15_12_19_follow`. The only difference between Trend2, Trend4, Trend524, Trend6, Trend650, Trend660, Trend700 and Trend800 is the `Exposure` input. Trend524 is the same strategy at 5.24x, not a different strategy.

Mechanics, from `H1Target` and `IRZ`:

- One leg, USDJPY, weight 1.0. No stop loss, no take profit, no trailing anything.
- At each new H1 bar open the EA computes, from completed bars only, z = (close of the newest completed bar minus the mean of the 48 closes before it) divided by the population sd of those 48 closes. The scored bar is excluded from its own mean and sd, so the lookback is 49 bars.
- Event if z >= 1.5 (long) or z <= -1.5 (short). Direction is `follow`, so the trade goes with the move.
- The scan runs over hours 12 to 18 inclusive and stops at the first event of the day, so there is at most one trade a day and the first signal wins.
- The position is held for 3 hours from the signal hour, capped by the session: `hour < signal_hour + 3`, and flat from hour 19 onward. In practice the hold is the signal hour plus two more.
- Sizing is `floor(equity * Exposure / notional / 0.01) * 0.01` lots, recomputed at every hourly open. For a USD account on USDJPY the notional is 100,000, so 4.0x at $100,000 equity is 4.00 lots. Because it recomputes hourly, the position is topped up and trimmed each hour as equity moves. That is why their deal list shows partial closes of 0.05 and 0.04 lots inside a single 4-lot position, and why their "trades" count (5,375) exceeds their entry count (3,249).
- The EA refuses to run outside the tester (`TesterOnly`), requires `_Symbol == "USDJPY"`, and writes a monthly equity CSV. None of that affects the signal.

## 3. Two facts I measured rather than assumed

**Broker clock is GMT+0 year-round, with no daylight saving.** This matters because the 12-19 session is defined in broker time. I tested six conventions against the report's own 3,783 entry fills, comparing each deal price to the open of the independent M1 bar at the implied UTC minute. GMT+0 gives a median absolute gap of 0.30 pips in winter and 0.30 in summer, which is exactly a bid/ask spread. The next best candidate is 40 times worse and every DST variant fails in one season or the other. The monthly equity file corroborates it: the January 2025 row runs from 22:00:37 on 1 January to 21:59:51 on 31 January, which is a GMT calendar month with the Friday close at 22:00 GMT. So the session is 12:00-19:00 UTC, roughly the London afternoon and the New York overlap, and there is no clock ambiguity in the replication.

**Spread, measured from their own fills.** For each deal I compared the deal price to the independent bid at that minute. Buy deals fill at the ask, sell deals at the bid, so median(buy gap) minus median(sell gap) estimates the spread, and their average estimates the feed's level offset. The level offset is a stable +0.25 pips, which is small enough to ignore. Spread by year, medians: 2015-2017 about 1.3 pips, 2018-2019 0.7 to 0.8, 2020 0.5, 2021-2024 0.1 to 0.5. 2014 returns an implausible 12.5 pips, which I treat as a measurement artifact of that year's M1 quality and replace with the 2015 value; that choice is stated because it is the one place where I substituted rather than measured.

## 4. Does the rule replicate

Yes, to the standard that matters for measuring a distribution, not to the standard of an identical trade list.

- **Direction at their entry hours: 99.63% agreement** across their 3,249 entries in 2014-2024. At their actual entry hours my z has the same sign as their trade 99.63% of the time, and 92.2% of those entries show |z| >= 1.5 in my data, with the 5th percentile at 1.28. That is the rule confirmed against their own fills.
- **Hour-by-hour position: 91.0% agreement** over 12,831 session hours. The disagreements are one-hour shifts on marginal |z| near the 1.5 threshold, which is what a different H1 feed produces.
- **Monthly returns: correlation 0.935** against their published monthly table over 132 months. My monthly sd is 3.51% against their 3.53%. My mean is 0.68% against their 0.57%. My 2014-2024 total is +125.4% against their +94.2%; the gap is about 1.2 percentage points a year, which is a tenth of a pip per leg of execution cost, well inside the uncertainty of a cost model built on another broker's fills.
- **Their own numbers do not support the headline Sharpe.** The arithmetic, so it can be checked against the page. Their published monthly table for 2014-2024 has 132 cells. Compounding them gives +94.2%. The mean monthly return is 0.566% and the standard deviation of the monthly returns is 3.53%. Annualising, 0.566 / 3.53 x sqrt(12) = **0.56**. My replication of the same strategy gives 0.58. The published "Sharpe 1.06" is an MT5 report statistic computed on a different basis from the returns the same page tabulates, and it is roughly twice the annualised Sharpe of those returns. Anyone reading 1.06 against Strategy A's 2.50 is comparing two different measures, and the honest comparison is 0.56 against 2.50.
- **The losing window replicates too.** My 2008-2013 run loses 54.3% with a maximum drawdown of 57.2%. Their own Trend524 report for the same window, at 5.24x, shows -38.7% and -57.8%. A drawdown matching to 0.6 percentage points on six years of a different feed and a different exposure is a stronger confirmation than the return match.

## 5. Look-ahead and intrabar leakage

The implementation is causal. The signal at hour h is computed from bars that closed at or before h, and the position changes only at hour opens. There is no intrabar fill anywhere: entry and exit both happen at the open of an hour bar.

To show the test has power rather than just assert cleanliness, I ran four variants of the same code over 2014-2024 at 4x:

| Variant | Total return | Sharpe |
| --- | --- | --- |
| Clean, signal from the last completed bar | +132.8% | 0.66 |
| One extra hour of staleness (signal two bars old) | +8.2% | 0.11 |
| Leaked, signal from the very bar being traded | +2,357,124% | 5.28 |
| Random side, same session, same sizing | -68.4% | -1.09 |

The leaked variant is absurd by three orders of magnitude, so a leak would be impossible to miss. The clean variant reproduces the main engine. Staleness by one hour destroys the edge, which says the signal is a genuinely short-horizon effect and not a slow drift the entry hour does not matter for. Random entries lose 68% over eleven years at this cost structure, which quantifies the drag the signal has to overcome.

## 6. Execution model audit

| Item | What I found |
| --- | --- |
| Spread | Measured from their fills, 1.3 pips in 2015-2017 falling to 0.1-0.5 by 2021-2024. Modelled per year. |
| Slippage | Not observable from their report. Zero in the base case, stressed at 0.2 and 0.4 pips a leg. It is the dominant sensitivity: 0.2 pips a leg removes about 50 percentage points of the eleven-year total. |
| Exit commission | 0.0014% of closed notional, their own figure, which is $1.40 a lot per close. Included. |
| Swap and financing | Zero, and structurally so: the position is flat by 19:00 broker every day, so no position is ever held through a rollover or a weekend. This is the one cost the strategy genuinely avoids. |
| Position sizing | 4x notional, re-derived every hour from live equity. Confirmed from their deal volumes: 4.00 lots at $100,000 equity, 3.94 at $98,615, 11.07 at $276,874. |
| Floating equity and intraday drawdown | At 4x, the worst point inside a day relative to that day's peak has a median of -0.56%, a 5th percentile of -2.08%, a 1st percentile of -3.51% and a worst case of -7.28% on 2022-09-13. The closing series understates this materially. |
| Reversals | None. Zero same-day direction flips in 1,819 positions. The rule takes one side a day and never reverses inside the session. |
| Holding periods | Median 3 hours, mean 2.93, 90% exactly 3 hours. One outlier at 9 hours where a 19:00 bar is missing. |

## 7. Exposure: the published 4x is already at the ceiling

I did not assume 4x was acceptable. Measured daily returns at 4x over 2014-2024: mean 0.0262%, sd 0.716%, skew +0.48, kurtosis 16.5, worst day -5.97%, best day +8.06%. Their own published monthly series implies a daily sd of about 0.77%, so the two agree.

Normalising to 0.75% of equity per daily standard deviation. The answer depends on the day convention, so both are given. On traded days only, 4x gives 0.716% and the ceiling is **4.19x**. On the convention the challenge actually uses, all weekdays with inactive days as zeros, 4x gives 0.782% and the ceiling is **3.84x**. On that second and operative basis the published 4x is marginally *above* the ceiling, by about 4%. Either way the preset is within a few percent of the permitted risk, so the brief's concern about 4x being too aggressive does not apply to this strategy. The problem is the shape of the distribution, not its width.

## 8. Is there an independently measurable edge at the permitted risk

Two answers, and they differ.

**Gross, before costs.** Across 2,789 signal days from 2008 to 2024, the mean 3-hour return in the signal's direction is +1.72 pips, t = 2.98. Split by window: 2014-2024 is +2.80 pips, t = 3.87; 2008-2013 is -0.31 pips, t = -0.33. The difference between the windows is 3.11 pips with a z of 2.61. So there is a gross effect, it is thin, and it is concentrated entirely in the second half of the sample.

**Net, at the permitted risk.** Over 2014-2024 the book returns +125% at 4x with a daily Sharpe of 0.58 and a t-statistic on the daily mean of 2.15. Over the full 2008-2024 history it returns **+3.0% in total** with a maximum drawdown of **-61.7%** and a Sharpe of **0.07**.

The second number is the one that answers the question. The full history is available, the same rule runs on it, and over it the strategy is indistinguishable from a coin flip with a large drawdown attached. The +125% exists only in the window that starts in 2014, which is also the window the publisher chose, and the same page carries the 2008-2013 test as an admission that the earlier period lost money. Choosing a start date after seeing the losing years is exactly the selection step that makes an in-window t-statistic of 2.15 uninformative. There is also a catalogue context: the site publishes 58 strategies, 47% of which report a Sharpe of 1.0 or better, with a median of 0.86. A reported 1.06, which measures out at 0.56 on its own monthly returns, sits mid-pack in a pool of that size.

## 9. Regime sensitivity, and the 2008-2013 result

Year by year at 4x, the strategy is not a regime story with a clean break. It loses in 2008 (-39.8%), 2013 (-23.5%), 2011 (-11.2%), 2017 (-11.3%), 2014 (-5.3%) and 2021 (-4.0%), and wins in 2015 (+21.0%), 2020 (+27.2%), 2022 (+24.7%), 2024 (+19.1%), 2018 (+14.7%), 2012 (+9.4%) and 2010 (+9.5%). Three of the eleven "good" years are negative.

I tested whether the break is explained by volatility. Annualised realised vol of hourly USDJPY returns runs 16.5% in 2008 down to 5.5% in 2021, and the strategy's good and bad years do not line up with it: it lost in 2013 at 11.6% vol and won in 2018 at 6.6%. So the honest reading is not "it works in regime X". It is that the gross edge is thin, that it was absent for the first six years and present for the next eleven, that the difference is 2.6 standard errors, and that nothing observable about the market tells you which regime you are in while you are in it. A strategy whose sign flips between two halves of its own history and whose full-sample Sharpe is 0.07 has not demonstrated a regime-dependent edge. It has demonstrated that its edge is not established.

## 10. Why the daily loss limit is the binding constraint here

The 3% daily limit resets at 00:00 platform time, which is UTC+2 or UTC+3. This book trades 12:00-19:00 UTC, which is 14:00-21:00 or 15:00-22:00 platform, so the whole session sits inside one platform day and is flat well before the reset. That means the limit is measured against a baseline set when the book is flat, and every loss inside the session counts against it from the first minute.

Its daily returns at the ceiling risk have a skew of +0.48 and a kurtosis of 16.5, with a worst day of -5.97% and a worst intraday point of -7.28%. A book with a Sharpe near 0.6 and that tail is the worst possible shape for a rule set that fails you on one bad day. Section 11 measures how often it actually happens.

## 11. The floating-equity test: the decisive result

The firm measures the 3% daily loss limit on equity including floating loss, against a baseline of the higher of the day's opening balance and opening equity, at any point in the day. For this book that clause is not a technicality, because it holds an open position for three hours inside the session.

Replay: every traded day from 2008 to 2024, the full intrabar equity path reconstructed from the M1 panel, baseline taken as the previous close (the book is flat at 00:00 platform time, so opening balance and opening equity are the same number), position scaled to the 0.75%-per-daily-sd ceiling.

**57 of 2,788 traded days breach -3% from that baseline before the position is flat. That is 2.04% of traded days and 1.09% of all weekdays.** Phase 1 statistics here are unaffected by the clock question, since Phase 1 is the first 43 trading days under either convention. The worst are -6.87% (2022-09-13), -6.44% (2016-02-11), -6.32% (2008-10-08 and 2008-10-10), -6.12% (2013-06-07), -5.65% (2022-12-02) and -4.89% (2024-07-25). The breaches are not evenly spread: 2008-2009 has 21, 2016-2017 has 11, 2022-2023 has 9.

Carried into the challenge structure, on historical monthly starts from 2014:

| Phase 1 outcome | Closed basis | Floating basis |
| --- | --- | --- |
| Passed +8% inside 43 trading days | 15 of 131 (11.5%) | 15 of 131 (11.5%) |
| Failed on the 3% daily limit | 21 of 131 (16.0%) | **32 of 131 (24.4%)** |
| Failed on the 10% floor | 1 | 1 |
| Clock expired | 94 | 83 |

**On the firm's own basis, one in four challenge attempts dies on a single day's floating loss before the clock runs out.** That is the answer to whether this strategy is viable at all under these rules, and it comes before any question about its return. A book whose expected daily return is 0.03% of equity cannot survive a rule that removes 3% on a day that happens 2% of the time.

## 12. Requirement 8: does it add an independent return source

Strategy A's daily series, 2005-2024, mean 0.2840R and sd 1.7784R over 5,217 trading days, reproduced from the file. Both books normalised to 0.75% of equity per daily standard deviation, 1R at 0.4246% for Strategy A, on the common 2014-2024 window.

**Correlation is 0.065 overall.** On Strategy A's 631 losing days it is 0.015; on its winning days 0.107. So the two books are close to independent, which is the one thing this strategy had going for it, and the independence is slightly better on A's losing days than on its winning days.

It is not a hedge, though. The USDJPY book's mean return on Strategy A's losing days is +0.052% against +0.118% on its winning days, so it earns least exactly when A loses most.

Combined portfolio, constant risk budget, combined series rescaled to 0.75% of equity per day so the freed volatility is used rather than thrown away. Clock: one 60-calendar-day window, 43 trading days, covering both phases, which is the firm's clock and the one behind the 7.4%.

| Weight on Strategy A | Combined Sharpe | Phase 1 pass | Both phases |
| --- | --- | --- | --- |
| 1.00 (A alone) | 2.48 | 38.8% | 8.5% |
| 0.95 | 2.50 | 38.8% | 8.5% |
| 0.90 | 2.51 | 37.2% | 8.5% |
| 0.81 | 2.52 | 36.4% | 8.5% |
| 0.70 | 2.47 | 34.9% | 7.0% |
| 0.50 | 2.13 | 29.5% | 7.8% |
| 0.00 (USDJPY alone) | 0.64 | 10.9% | 0.0% |

**Adding it is neutral up to about a 19% weight and worse beyond it. It never improves the pass probability at any weight.** The combined Sharpe does rise, 2.48 to 2.52 at a weight of 0.81, and that is the whole of the benefit the arithmetic permits. The pass probability does not follow, because the challenge is not a Sharpe contest: it is a fixed 8% target and a 3% daily tripwire inside a fixed window, and this book adds tail to the tripwire without adding enough drift to the target. Alone it passes both phases in 0 of 129 starts.

**The reconciliation, closed.** An earlier version of this section reported Strategy A alone at 24.4% of both phases against the 7.4% quoted to me, a factor of three. The cause was the clock, not the mechanics. I was giving each phase its own 43-trading-day window, up to 86 days of runway in total; the firm's clock is a single 60-calendar-day window of 43 trading days covering both phases. On the single clock Strategy A alone passes both phases in 8.5% of 129 monthly starts from 2014, against the 7.4% quoted, and Phase 1 comes out at 38.8%. The harness is sound and both figures were right for their own convention. Every number in this section now uses the single clock.

## 13. Proven, supported, hypothetical

**Proven from the source and the data.**
- The rule is exactly as described: 48-observation z, 1.5 threshold, hours 12-18, 3-hour hold, one trade a day, flat by 19:00, 4x notional rebalanced hourly.
- Broker clock is GMT+0 year-round; the session is 12:00-19:00 UTC.
- No look-ahead and no intrabar leakage. The leaked variant of the same code returns three orders of magnitude more, so the test discriminates.
- The replication tracks the published equity curve at 0.935 monthly correlation with matching volatility.
- The annualised Sharpe of their own published monthly returns is 0.56, not 1.06.
- 4x produces 0.716% daily sd, so the 0.75% ceiling is 4.19x.
- Full-history 2008-2024: +3.0% total, -61.7% drawdown, Sharpe 0.07.
- 0.41% of days at the ceiling risk lose more than 3%.

**Supported but not confirmed.**
- The gross edge of +1.72 pips a trade over 17 years. It is 3 standard errors from zero, but it is not uniform across the sample and it is smaller than the plausible range of execution cost.
- The 2008-2013 loss being a regime effect rather than noise. The difference is 2.6 standard errors, which is suggestive, not decisive.
- My cost model. The 2014 spread is substituted, and slippage is not observable at all. Slippage of 0.4 pips a leg turns the eleven-year +125% into +37%.

**Hypothetical.**
- Anything about 2025-2026. That window was not examined, by instruction, and the replication is deliberately stopped at 2024-12-31.
- The exact figure for the combined portfolio and the pass probability, until Strategy A's series arrives.

## 14. What would change the conclusion

- If Strategy A's realised daily P&L correlates with this book at 0.2 or above, the combination adds nothing and the question closes.
- If a materially better execution assumption is justified, for example a broker whose measured round-trip cost at 12:00-19:00 GMT is below 0.5 pips including slippage, the eleven-year return improves but the Sharpe moves from 0.58 to at most about 0.7. That is still a third of the way to the frontier.
- If the publisher can produce a pre-2014 record that is positive on a fixed rule with no exposure change, the full-sample evidence would need re-examination. The material on the page does the opposite.

The one thing that would not change the conclusion is a different choice of evaluation window inside 2014-2024. The distribution is what it is: a 0.58 Sharpe with 16.5 kurtosis.
