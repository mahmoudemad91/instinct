# DeepSeek notes

Responses from DeepSeek, pasted by Mahmoud, appended in the order they arrive. Each entry records the response as it was given, then our own assessment underneath. Entries are never edited, merged or deleted.

## Entry 1: 2026-12-17 07:32 EET (Africa/Cairo)

Label: Swing framework for the FundingPips 2 Step Standard inside a 60 day window

DeepSeek response, verbatim:

> The single best approach for the FundingPips 2 Step Standard is a swing-trading framework on H4/D1 timeframes, using a trend-following or price-action entry, with risk capped at roughly 1% per trade. This is not a theoretical preference; it has the strongest evidence among the strategy styles tested against FundingPips' specific rule set.
>
> Why this is the best fit
>
> Data from proppasscheck.com compared strategy styles on FundingPips 2 Step Standard using a sample with a built-in edge. The pass rates were:
>
> | Strategy style | Pass chance on 2 Step Standard | Pass and get paid |
> | --- | --- | --- |
> | Swing trading | 89% | 87% |
> | Trend following | 80% | 74% |
> | Mean reversion | 72% | 67% |
> | Breakout | 69% | 61% |
> | Scalping | 57% | 47% |
>
> Swing trading ranks highest for both passing the challenge and reaching a first payout. Trend following is the second-best fit. Breakout and scalping are materially worse fits for this rule set. The sample swing trader took about three trades every two weeks, won 44.4% of trades, and made 2R per winner, an average of 0.33R profit per trade. That slow, patient profile is exactly what a 5% daily loss limit rewards: few decisions, low clustered risk, and no need to force daily action.
>
> The specific setup to use
>
> The entry technique matters less than the risk settings, but the cleanest entry for this framework is H4/D1 price action at a key level within a clear trend.
>
> Timeframe: H4 and D1 only. Ignore lower timeframes; they generate too many signals and increase the chance of clustered losses that breach the daily limit.
>
> Entry logic:
> 1. Determine direction from the H4/D1 market structure: higher highs/higher lows for longs, lower highs/lower lows for shorts.
> 2. Wait for price to pull back to a key level: a prior swing high/low, a role-reversal level, or a moving-average zone.
> 3. Enter after a confirmation candle: a pin bar, bullish/bearish engulfing, or inside-bar break at that level. Enter after the break of the signal candle's "nose," not before.
>
> Stop and target:
> - Stop: below the signal candle low or structural swing low for longs; above the signal candle high or swing high for shorts.
> - Target: at least 1:2 risk-to-reward, ideally 1:3. Take 50% off at TP1 and move the stop to breakeven on the remainder.
>
> The risk template that makes it work
>
> The FundingPips risk formula for this model is: daily limit divided by (2 times maximum trades per day). With a 5% daily limit and a maximum of 2 trades per day, the ceiling is 1.25% per trade. The data above shows the best risk per trade for the swing sample on this account is 1%, and for trend following it is 0.75%.
>
> Practical template: risk per trade 0.75% to 1%; maximum trades per day 2; personal daily loss stop 2.5%, half the firm limit; minimum reward-to-risk 1:2; open exposure cap no more than 2% to 2.5% total risk at any moment.
>
> Floating losses count toward the daily limit, and the limit is measured from the higher of your opening balance or opening equity. Two correlated positions at 1% risk each are 2% of open exposure, still inside your personal stop, but close enough that a third position would be dangerous.
>
> The 60-day plan
>
> The challenge has no time limit, and the minimum is 3 trading days per phase. The 60-day window is your choice, not FundingPips' requirement. Do not let the calendar create pressure to increase size.
>
> Phase 1, 8% target: aim for 0.3% to 0.5% average gain per trading day, not 5%. With 0.75% risk and 1:2 RR, a winning trade adds 1.5%. Roughly 6 net winning trades complete Phase 1. The swing sample data shows a typical pass took 106 trading days, not 60. If your setups are slow to appear, that is normal for this style. Forcing trades to fit a 60-day window is the behavior that breaches accounts.
>
> Phase 2, 5% target: Phase 2 is a fresh account with a lower target. With the same risk settings, 3 to 4 net winning trades at 1.5% each complete the phase. Keep the same risk per trade. Do not lower risk so much that the target becomes unreachable, and do not raise it because the target is "only 5%".
>
> The one rule that matters most
>
> If you hit your personal daily stop of 2.5%, close the platform and return the next day.
>
> FundingPips' own breach analysis identifies increasing size after a loss and trading more often to reach the target sooner as top failure patterns. The data on strategy styles shows that swing trading's advantage is not a higher win rate, it is fewer decisions and lower exposure per day. Protecting that advantage through a hard daily stop is more important than any entry signal.
>
> Bottom line: use a swing/trend hybrid on H4/D1, risk 0.75% to 1% per trade, cap at 2 trades per day, and aim for 0.3% to 0.5% average daily gain over the 60 days. That is the version of these strategies with the strongest statistical support for surviving the 5% daily loss limit long enough to reach 8% and 5%.

### Our assessment

The risk framework holds up. It agrees with the FundingPips terms we verified independently: the 5 percent daily loss limit is measured from the higher of opening balance or opening equity, the target is 8 percent in phase one and 5 percent in phase two, neither phase has a time limit, each phase needs a minimum of three trading days, and floating losses count toward the daily limit. Capping risk at 0.75 to 1 percent per trade, with a maximum of two trades a day and a personal daily stop at 2.5 percent, is arithmetically consistent with a 5 percent breach rule and with the 1.5 percent per trade ceiling Mahmoud set for himself. The point that the 60 day window is his choice rather than a firm requirement matches what the firm's own pages showed us.

The pass-rate table does not hold up as evidence, and it is recorded here as a third-party claim, not as a finding. It is attributed to proppasscheck.com and described as measured on a sample with a built-in edge, which is not a sample of real traders. The figures, 89 percent for swing, 80 percent for trend following, 72 percent for mean reversion, 69 percent for breakout and 57 percent for scalping, say how often a strategy style passes when it already has an edge, not how often a trader does. No methodology, sample size or date is given. The ordering is worth keeping as a hypothesis. The percentages are unusable.

The number worth keeping is the 106 trading days for a typical pass in the swing sample, because it states directly that an 8 percent target at this risk size takes far longer than 60 days. That is consistent with our own arithmetic: 8 percent on a 5,000 dollar account at 1.5 percent risk is 400 dollars gross and 240 dollars after the profit split, and needs roughly 208 pips a year of directional edge on EURUSD or GBPUSD, which this programme has not found. The instruction not to let the calendar create pressure to increase size is the correct reading of that.

One conflict, recorded plainly. This framework presumes a directional entry with an edge, roughly 0.33R per trade at a 44.4 percent win rate and 2R winners. Our own testing on Mahmoud's two instruments, at every horizon from one minute to six months across price, positioning, calendar, events, rate levels, rate expectations and the cross-section of other currencies, found no directional edge that survives costs and a corrected significance bar. The money management in this response is sound. The expectancy it assumes is unverified for these instruments.

What does hold up as verified on our side is volatility predictability: a twenty-day volatility reading explains 53 percent of the next twenty days on EURUSD and 35 percent on GBPUSD. That is what justifies sizing and stop placement rather than direction, and it is the part of the plan that can be made concrete.

Produced by DeepSeek. The assessment above is ours, not DeepSeek's.
