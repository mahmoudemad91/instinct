# Running candidate register

A candidate is a rule extracted precisely enough to code: instrument, timeframe, session, entry, exit, stop, and the tie-break. Videos and threads that yield no codeable rule are counted as coverage, not as candidates.

Bar rises with the count: a survivor at position N must clear a threshold that accounts for N-1 prior candidates.

| # | Date | Candidate | Source | Language | Screen | Reason |
|---|---|---|---|---|---|---|
| C1 | 12 Dec | RSI(14) crossing 50 on EURUSD M5, 30 pip stop, 60 pip target, no session filter | YouTube 2g6wobirTx0 | English | OUT | No economic mechanism; passes cost at 0.043R and passes count, dies on the first screen |
| C2 | 12 Dec | TJR 2026 seven-step liquidity model, NQ, NY session | YouTube om9_ic3-kio / 8PYgFVB0GHE | English | OUT | Negative replication: 5,640 trades over 16 years at -0.16R, lost to synthetic noise 0-10 |
| C3 | 12 Dec | fxalexg Set and Forget, FX, multi-timeframe | YouTube nFIJ0z8_01w | English | OUT | Negative replication: 16 pairs, 10 years, -4% per configuration, 21% win rate against a 42% break-even |
| C4 | 12 Dec | Gatev-Goetzmann-Rouwenhorst distance pairs, US equities | YouTube 4DIVCEopKaU plus three published re-tests | English | OUT | Modern gross 12.0 bp per trade against 15.7 bp costs; sealed out-of-sample net Sharpe -0.28 |
| C5 | 12 Dec | 20-hour Z-score mean reversion, 11 crypto pairs | YouTube krsmxXeSY8k | English | OUT | Premise inverted by its own tester; no stop; universe not ours |

Coverage to date: 38 videos, 14 text sources, about 1,150 comments, 4 published rule sheets in the long-form pass. Candidates 5, survivors 0. Ratio 5:0.

## Slice 1: Arabic-language content (first pass)

Search terms (8, Arabic): استراتيجية تداول فوركس كاملة شروط الدخول والخروج ووقف الخسارة; استراتيجية مربحة فوركس شرح كامل الستوب والهدف; طريقة تداول الذهب استراتيجية كاملة شرح; استراتيجية السكالبينج فريم 5 دقائق شرح كامل; قواعد التداول الخاصة بي استراتيجية كاملة; استراتيجية العرض والطلب شرح كامل فوركس; استراتيجية اختراق جلسة لندن فوركس (returned nothing); استراتيجية تداول مؤشرات نتائج باك تست.

Titles reviewed 60, descriptions and transcripts read 10, codeable rules extracted 1.

| # | Date | Candidate | Source | Language | Screen | Reason |
|---|---|---|---|---|---|---|
| C6 | 12 Dec | Gold US-open mechanical rule: XAUUSD M15, 9:30 New York candle; if the body closes at the candle high, bullish bias from the next candle to 16:00 New York with the stop at the candle low; body close at the low gives the mirror. Claimed 71.35% that the opposite extreme is not visited before 16:00, from the author's own five years of data | YouTube fyNvnnz8iCw (Zein Zaki Trading, published 14 Oct 2026) | Arabic | OUT | US session opening-range family, which is closed; 60 bets per 60 days on one instrument, below 80; the 71.35% is the author's own statistic with no independent replication |

Not candidates, logged as video: 330-test 5-minute scalping (ZYxROeeifpY, 86% claimed, direction read from Asia and London, no stated entry), 91% gold S&D plus Larry Williams (81T1SiTAr5U, sales-driven, discretionary levels), CRT backtest replay (tjV9iqUsBcE, confirmation step discretionary).

Running count after slice 1: candidates 6, survivors 0. Ratio 6:0.

## Slice 2: families the sweep had not named (VWAP, volume profile, order flow, auction, options flow)

Search terms (6): VWAP mean reversion strategy rules backtest results; volume profile trading strategy rules backtest; order flow footprint trading strategy rules backtest; anchored VWAP strategy rules backtest; options flow predict stock returns research paper (returned no relevant long-form content); closing auction imbalance strategy backtest.

Titles reviewed 25, descriptions and transcripts read 7, codeable rules extracted 1.

| # | Date | Candidate | Source | Language | Screen | Reason |
|---|---|---|---|---|---|---|
| C7 | 12 Dec | Four-candle mean reversion: GBPUSD daily, buy at the close after four consecutive red daily candles, sell after four green; five exits tested (stop-and-reverse with a 500-pip fail-safe, close beyond a 20-period MA, first profitable close, time exit of 5 or 10 days, RSI overbought/oversold); sample January 2008 to July 2023 | YouTube qpkCxEUdoMo (The Transparent Trader) | English | OUT | Three to four signals a year on one pair, about 73 per 60 days across all 22 pairs before the correlation haircut, below the 80 minimum; no independent replication; and the author reports that all five exits work, which is what an entry capturing general drift looks like rather than a specific edge |

Family evidence gathered, not candidates because the published tests were negative:

- Swing anchored VWAP (Zeiierman indicator, TradingView Editors' Pick, 16,000 boosts), independently tested on eight markets, 16 runs, 4,385 trades checked against the code: $80,000 became $81,790 over about four years while holding the same markets made $110,705. A 2,000-run coin-flip control showed gold beating 95% of flips, while GBPUSD and the S&P 500 did worse than 95% of flips. The author's own retest variant made it worse ($70,164). Long-only reached $92,142 but most of that was the markets rising. Out-of-sample 2025-2026 long-only +6.9% against 2.0% for both ways, with the three forex pairs still losing. Verdict: not a signal; it works only where trends last for weeks.
- Volume profile, two frameworks boiled into algorithms and tested across Bitcoin, ES and Nasdaq: profit factor 1.24 on the best of them, below the 1.3 to 1.8 range the tester treats as an edge, with the tester's own conclusion that they struggled to find an edge.

Order flow and footprint content returned no codeable rule: it is discretionary reading of a paid platform's data, and the MOC/closing-auction content requires order-imbalance data we do not have.

Running count after slice 2: candidates 7, survivors 0. Ratio 7:0.

## Slice 3: the prop-firm community

Search terms (6): prop firm challenge strategy rules 50k pass 2026; prop firm consistency rule strategy explained; prop firm scalping strategy rules 5 minute; funded account daily drawdown risk rules strategy; prop firm news trading strategy rules; how I passed funded account rules full strategy.

Titles reviewed 22, descriptions and transcripts read 7, codeable rules extracted 0, partial rules 1.

Partial rule, not registered as a candidate: fundedkeys 5-minute pullback (nfJwo5tPSYQ, 15 Oct 2026). Enter when a later candle closes above the high of the "touch candle", stop below the low of the pullback, target 1.5 times the stop, time exit after 14 candles, risk $200 as one tenth of a $2,000 drawdown rather than a percentage of the account. Two reasons it is not a candidate: the "touch" condition that defines the setup is not stated in the readable text, and the video states that every chart, candle, trade and number in it is simulated, so it carries no empirical claim at all.

What the slice found instead, which is a fact about the surface rather than about any rule:

- The content is overwhelmingly about the firm's rules rather than about a market edge: drawdown floors, daily limits, the 50% consistency rule, news-trading bans, flat-time rules. Every one of the seven videos read carries affiliate links to one or more firms, and three state the affiliation openly in the description.
- The entry rules that do appear are the same retail models already screened elsewhere, relabelled for a challenge: a 5-minute pullback, a wick reversal, session direction. Nothing challenge-specific appeared in the way of a signal.
- Where the community adds something real it is in sizing and survival arithmetic, not in edge: risk a fixed dollar fraction of the drawdown rather than a percent of the account, count how many full losses reach the floor, and check the trailing floor before sizing. That is portfolio arithmetic and belongs to the risk layer, not to the candidate list.

Running count after slice 3: candidates 7, survivors 0. Ratio 7:0.

## Count-only failures, flagged separately as ordered

A rule that fails on count alone, while its gross per trade clears the fee and its rule is codable, is a different object from one that fails on gross or codability, because a portfolio can fix count and a single instrument cannot. These are kept here rather than binned.

| Ref | Rule | Gross per trade vs fee | Count | Clean count-only failure? |
|---|---|---|---|---|
| C7 | Four consecutive same-colour daily candles on GBPUSD, enter at the close, five exits tested | Targets in the tens of basis points against a 1.7 bp round turn, so gross clears the fee several times over | 3 to 4 signals a year per pair, about 73 per 60 days across 22 pairs before the correlation haircut | Yes, provided the correlation haircut does not take it below 80, which at these signal frequencies it likely does |
| C6 | Gold US-open M15 candle body-close rule | Stop is the candle range, so tens of basis points against the fee | 60 per 60 days on one instrument, which is exactly the daily-signal ceiling | Not clean: it also duplicates the closed session opening-range family and rests on the author's own statistic |

Tally: 1 clean, 1 caveated, against the four or five the brief says would make the portfolio question worth asking.

## Slice 4: academic FX literature and central bank working papers

Search terms (7): BIS working paper currency value strategy returns out of sample recent; exchange rate predictability out-of-sample recent evidence 2023 2024 survey; FX order flow strategy returns evidence recent; currency skewness crash risk premium replication returns; and three variants on post-publication decay in currency anomalies.

Sources read: Hutchinson et al., IRFA 83 (2022) 102245 (full text); Li, Sarno and Zinna, "Skewness Risk Premia and the Cross-Section of Currency Returns", JFQA 61(4), June 2026, pp. 1565-1603 (abstract and introduction); IMF Working Paper 2024/252 (fetched, not extracted); Jacobs and Müller 2019 (abstract); Djuranovik 2019 thesis (abstract); McLean and Pontiff 2016 (referenced). Two ScienceDirect DOIs returned no content.

| # | Date | Candidate | Source | Language | Screen | Reason |
|---|---|---|---|---|---|---|
| C8 | 12 Dec | Currency skewness risk premium: rank currencies on a model-free skewness measure built from semivariance asymmetry and OTC option data, buy high SRP and sell low SRP | Li, Sarno and Zinna, JFAA 61(4) 2026 | English | BLOCKED, not screened out | The rule is codable in principle but requires the OTC currency option surface (risk reversals and implied vols) that we do not hold and cannot source from retail price data. Access blocker, not a merit failure; it stays open only if option-implied data ever becomes available |

Running count after slice 4: candidates 8, survivors 0. Ratio 8:0. One candidate blocked on data rather than rejected on merit.

## Post-publication decay, recorded as the number the brief asked for

Hutchinson et al. (IRFA 2022) is the direct measurement: replicating carry, cross-sectional momentum, time-series momentum and value, and splitting each sample at the publication of the study showing its returns were not fully explained by risk, the average out-of-sample Sharpe ratio falls from +0.39 to -0.32. Fama-MacBeth regressions show currencies stop responding to interest-rate and real-exchange-rate differentials out of sample. Full detail in post-publication-decay-fx.md.

Counter-evidence, recorded rather than suppressed: Djuranovik (2019) finds no out-of-sample decline in currency anomalies; Jacobs and Müller (2019) find reliable post-publication decline only in the United States across equity anomalies, implying decay is not universal and that where it fails to appear the market probably cannot arbitrage the effect.

## Governing prior (a frame, not a finding)

A documented FX effect is treated as expired at its publication date unless there is a specific reason the mispricing cannot be arbitraged, and the burden sits on the reason.

Evidence: Hutchinson et al. (IRFA 2022), replicating carry, cross-sectional momentum, time-series momentum and value and splitting each sample at the publication of the study showing its returns were not risk compensation: average out-of-sample Sharpe +0.39 before, -0.32 after, with the mechanism shown in Fama-MacBeth regressions where currencies stop responding to interest-rate and real-exchange-rate differentials. Not decay to neutral; decay through zero.

Two counter-results recorded immediately beside it, because they are what make it a frame rather than a rule:

- Djuranovik (2019) finds no out-of-sample decline in currency anomalies.
- Jacobs and Muller (2019), across more than two million anomaly country-months, find reliable post-publication decline only in the United States.

Read together: where decay fails to appear, the market probably cannot arbitrage the effect. That is the question to ask of any candidate from here on, and it is a question about the mechanism rather than about the record.

## Applying the prior to the live cell

The USDJPY opening-range construction is not a published effect. It came out of our own grid on our own data, which is exactly the property the decay literature says a survivor should have, so the register entry carries that as a structural argument alongside the statistical ones.

The caveat that must travel with it: unpublished because nobody found it and unpublished because it is noise look identical from the outside. The forward record is the only thing that separates them, which makes the three-year record the test of which kind of unpublished this is rather than a formality after the finding.

## Slice 5: written sources (books and papers), first pass

Search terms (4): RSI(2) Connors Alvarez short term trading strategies rules backtest results; book published trading system rules with out-of-sample test currency futures CTA; Brent Donnelly art of currency trading rules seasonality codable; algorithmic trading book mean reversion FX rules python backtest published results.

Sources read 4: two independent RSI(2) backtests (ripbacktest.com frozen specification 6 Nov 2026; notesbeforethebell.com 4 Dec 2026), Ernest Chan's Algorithmic Trading chapter 5 on mean reversion in currencies and futures, and the contents of Carver's Advanced Futures Trading Strategies. Codable rules extracted 1.

| # | Date | Candidate | Source | Screen | Reason |
|---|---|---|---|---|---|
| C9 | 12 Dec | RSI(2) pullback: daily closes, buy at the close when the 2-period Wilder RSI is below 10 (or below 5) and the close is above the 200-day average; sell at the first close above the 5-day average; no stop, no target, no time limit; one position at a time | Connors and Alvarez (book rules), tested independently twice | OUT on count only | Codable completely; gross 65.6bp per trade against a 1.7bp round turn, 38 times the fee; positive holdout evidence; dies at 8 trades a year on one instrument, 1.3 per 60 days |

The evidence, because it is the first positive holdout in the whole sweep: ripbacktest froze the rules before computing any RSI value, then ran SPY 1994 to 20 October 2026. 257 trades, 75.9% winners, +0.656% gross and +0.616% net per trade after 0.04% round-trip costs, profit factor 2.91. Period splits: 1994-2005 +0.942% on 92 trades; 2006-2015 +0.304% on 71; holdout 2016 to October 2026 +0.532% on 94 trades at profit factor 2.61. It beat a random-timing control by +0.316% a trade but did not beat the market: invested 10.5% of the time it grew 9.76 times against 29.06 for holding SPY, worst fall -14.8% against -55.2% (ripbacktest; the second, independent test reports its own worst drop of -14.9%, a different number from a different test and not a correction of this one). The second test, independent and a month later, gets 6.5% a year with a -14.9% worst drop while invested 11% of the time, against 1,000 random-timing versions. The same rule passed only 3 of 6 gates on QQQ and the DAX, which is recorded rather than glossed.

Why the count failure is structural here rather than portfolio-fixable: the signal is market-wide. RSI(2) below 10 on an index fires when the index falls, and our six index CFDs fall together, so adding instruments adds correlated copies of the same bet. Single stocks or commodities would fix the count and neither is in the universe.

## Count-only failures, updated

| Ref | Rule | Gross per trade vs fee | Count | Clean? |
|---|---|---|---|---|
| C7 | Four consecutive same-colour daily candles, GBPUSD | Tens of basis points against 1.7bp | 3-4 a year per pair | Clean |
| C9 | RSI(2) pullback, index daily | 65.6bp gross, 38 times the fee | 8 a year on one instrument | Clean on the screen, but the failure is structural because the signal is market-wide |
| C6 | Gold US-open M15 body-close rule | Tens of basis points | 60 per 60 days on one instrument | Not clean: also duplicates the closed opening-range family and rests on the author's own statistic |

Tally: 2 clean, 1 caveated, against the four or five that would make the portfolio question worth asking.

Running count after slice 5: candidates 9, survivors 0, one data-blocked. Ratio 9:0.

## Slice 5b: relative value in FX, the open direction, now closed

The relative-value direction was kept open after the equity pairs result on the argument that its gross comes from a spread rather than a direction. FX-specific modern evidence now closes it.

| # | Date | Candidate | Source | Screen | Reason |
|---|---|---|---|---|---|
| C10 | 12 Dec | G10 currency pairs spread reversion: rolling hedge ratio, z-score trigger, trade the residual spread between USD-quote majors (EURUSD-GBPUSD, EURUSD-AUDUSD, GBPUSD-AUDUSD) at five timeframes | Mahadzva, "Convergence Trades in a Floating World: Pairs Trading and Relative Value Among G10 Currencies", SSRN working paper, written 24 September 2026, posted 20 October 2026 | OUT on evidence | Uniformly, narrowly unprofitable: expectancy -0.0096R to -0.0357R across all six combinations, permutation p-values 0.74 to 1.00, Deflated Sharpe Ratio 0.00 throughout |

Supporting test from the same paper: formal Engle-Granger cointegration on all six pairwise combinations of the four G10 majors at five timeframes, 30 tests, finds essentially a null result, with 4 of 30 nominally significant at 5%, which is what chance produces.

The one economically interesting line, recorded because it is a hypothesis and not a result: the return stream is risk-shaped rather than return-shaped. Maximum drawdown across the six combinations is far below the median 16.4% of the 164 directional combinations in the author's series, so the stream has diversification value even though its standalone Sharpe, Sortino and Calmar are poor. The author flags that and does not test it. Nothing for us to act on, and it is not an edge.

Provenance note: single-author SSRN working paper, not peer reviewed, 12 pages, part of a series. The method is the strong part, walk-forward with permutation p-values and a Deflated Sharpe Ratio, which is exactly the multiplicity control the programme applies. A second FX pairs study, Landi and Lemishko (December 2024), applies walk-forward optimisation to a cointegration-filtered FX pairs strategy; its abstract was not readable in full, so it is recorded as corroborating context rather than as evidence.

Consequence: relative value in FX is closed. The equity version closed on cost (12.0bp gross against 15.7bp), and the FX version closes on expectancy with a Deflated Sharpe of zero. The open-direction note is superseded.

Running count after slice 5b: candidates 10, survivors 0, one data-blocked. Ratio 10:0.

## Structural finding: the correlation ceiling

Recorded so it does not have to be re-derived.

For a market-wide signal measured across a cross-section of instruments, the effective bet count is N_eff = N / (1 + (N-1) rho), and as N grows N_eff tends to 1/rho. The ceiling is set by the correlation and cannot be raised by adding instruments.

Measured instance: RSI(2) below 10 above the 200-day average across 65 large-cap US stocks over ten years, 2,514 trading days, mean pairwise phi of the daily event indicator 0.084. Four numbers, each with its label and its arithmetic:

- 11.3 effective bets per 60 trading days: the formula applied to the events that occur in a 60-day window. 191.6 / (1 + 190.6 x 0.084) = 191.6 / 17.01 = 11.3.
- 10.2 effective instruments: the formula applied to the 65-stock cross-section. 65 / (1 + 64 x 0.084) = 65 / 6.376 = 10.2.
- 11.9 the asymptote, 1 / 0.084. This is what the ceiling sentence is entitled to and it is not a measurement of either of the two above. It is the value the first number converges to as the event count grows.
- 40.9 distinct signal days per 60 trading days, under the same-day convention where one signal day is one market bet.

A hybrid figure of 30.1 that appeared in an earlier version is withdrawn: it applied the instrument-level haircut to event counts, which mixes two haircuts and is not a quantity with a definition.

Reaching 80 effective bets takes either of two conditions, and they are different: for the asymptote to permit 80 at all, rho must be at or below 1/80 = 0.0125; at the measured event rate of 191.6 per 60 trading days, reaching 80 needs rho at or below 0.0073, since 191.6 / (1 + 190.6 x 0.0073) = 80.0. Both are far below the 0.084 measured, which is why the conclusion does not depend on which of the two is quoted.

Scope: this holds for market-wide signals on a cross-section, which is what every candidate in this register has been. It does not claim anything about correlations between different families, which is the open question below. It is the arithmetic reason the 60-day target closed before this sweep began, and the reason 80 independent bets cannot be manufactured by adding instruments to one signal.

## Pre-registration: the cross-family correlation question, failure condition first

The idea: if the closed families' daily returns are near-uncorrelated with each other, a portfolio of weak edges is a different object from any one of them, and diversification comes from strategy type rather than instrument count.

What would make it fail, stated before any measurement:

1. If the measured pairwise correlation between family daily return series is above about 0.3 on average, the arithmetic that killed RSI(2) kills the portfolio too. Four families at 0.3 give N_eff = 4 / (1 + 3 x 0.3) = 4 / 1.9 = 2.1 effective bets against 4 if they were independent. The 1.9 is the denominator, not the answer; the ceiling logic then returns under a different label.
2. If the families share a direction and a session, the correlation is expected to be high, because they are all a bet on the same currency moving in the same window. The prior is that this is the same bet wearing different hats.
3. If the families have very different trade counts, the correlation of daily returns is dominated by the busiest family on the days it trades, so a low average correlation can be an artefact of non-overlapping days rather than genuine diversification. The measurement must therefore be conditioned on days when both families hold a position, not on all days.
4. If the joint count of independent bets per 60 days, after the measured correlation haircut, is below 80, the portfolio does not answer the question it was raised for, and nothing is built.

Nothing is built until these are settled on the existing data, and the test belongs to the search loop rather than to this agent.

## Mechanism note recorded

Short-horizon reversal is compensation for liquidity provision (Nagel, RFS 2012), and FX liquidity is systematic across pairs (Mancini, Ranaldo and Wrampelmeyer, SNB WP 2010-03: about 89% of liquidity betas positive, 78% positive and significant, one latent factor). Implication: an FX reversal family would inherit the correlation ceiling by construction, so RSI(2) on FX pairs is predicted to fail the count gate rather than being worth testing. Detail in mechanism-short-horizon-reversal.md.

## Structural finding: the concurrency arithmetic

80 bets per 60 trading days with an average hold of H days requires 80 x H / 60 = 1.33 x H positions open at once. One day: 1.3 concurrent positions. Three days: 4. Five days: 6.7. Ten days: 13.3. Twenty days: 26.7.

The consequence, in one sentence: a rule holding one position at a time can only clear 80 bets per 60 days if its average hold is under about a day, which is the band where the programme measured about one basis point of edge against a one-to-two basis point round turn. Any mechanism whose information outlasts a session therefore needs many concurrent positions, which makes it a portfolio across instruments rather than a rule, and concurrency is exactly what the correlation ceiling taxes.

Two operational consequences: every multi-day candidate is a harness job rather than a same-day test, since the new engine handles one position at a time; and no multi-day candidate can be judged by a single-instrument backtest at all.

## Screen addition: trigger specificity

Applied to every candidate before any build, and it costs nothing to apply.

Name the candidate's trigger and ask whether the same trigger fires on many instruments simultaneously or on one instrument at a time.

- A trigger keyed to a state variable every instrument shares, such as volatility, trend, interest-rate level, risk appetite or the dollar factor, fires everywhere at once. It is a single bet in disguise and dies on the count gate before it is built.
- A trigger keyed to something that happens to one instrument at a time can hold cross-sectional correlation near zero, which is the only way a multi-day mechanism clears 80 effective bets.

This replaces the previous filter, which asked only whether the horizon was longer than a session. Horizon without trigger specificity is not enough.

## Mechanism recorded for revisiting, not rejected

Anusakumar and Abdullah, Journal of Multinational Financial Management 12(2), 2001: after an extreme one-day currency move, emerging-market currencies reverse and industrial-market currencies continue. This is the only instrument-specific, multi-day trigger found in the literature pass, and it fails on evidence age rather than on structure: the sample ends in 2001, outside our window, and its implied direction for majors and crosses is continuation, the opposite of the mean-reversion intuition most retail rules assume.

Recorded as a mechanism worth revisiting if a modern replication ever appears. That is a different status from a mechanism tested and rejected, and the register keeps the two apart on purpose.
