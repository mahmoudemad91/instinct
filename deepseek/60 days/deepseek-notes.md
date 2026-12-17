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

## Entry 2: 2026-12-17 07:45 EET (Africa/Cairo)

Correction to entry 1's attribution: the swing-trading response recorded in entry 1 was written by Mahmoud himself, not generated by DeepSeek. Entry 1 stands unchanged as a record of what he sent. This note supersedes the author line that closes entry 1.

Label: Builder feedback on the "Monday long, 30 pip SL and TP" setup in proppasscheck.com

Response, verbatim:

> Built "Monday long, 30 pip SL and TP". Check the rules below, then run a preview.
>
> - Long only on EURUSD daily bars, entering at the Monday bar close with a market order.
> - Restricting trading to Monday (days [1]) gives at most one entry per week.
> - Stop and target are both 300 points (30 pips), with a 4-bar maximum hold. Break-even, trailing, partial and news filter are off.
> - Risk is 1% of balance per trade.
> - Guards set for the FundingPips 2 Step challenge: daily loss 5% and phase one target 8%.
> - The overall loss limit is left at the 10% value already in the builder. Please check it against FundingPips' rules before relying on it.
>
> Not in the builder, so left out:
> - One entry per week maximum: the builder has no weekly trade cap, so the Monday-only day filter is used instead.
> - Phase two 5% target: the builder has one profit target guard, so it is set to the phase one 8%. Change it when you reach phase two.
> - I could not verify the FundingPips 2 Step Standard rules, so the overall loss figure is not confirmed to that firm's limit.

### Our assessment

The 10 percent overall limit is correct. The firm's own 2 Step Standard help article and its site page both give phase one at 8 percent, phase two at 5 percent, a daily loss of 3 or 5 percent depending on which was purchased, and a 10 percent maximum loss that is static and carries unchanged from evaluation into the Master account, with a minimum of three trading days in each phase. So the figure the builder already held needed no change, and the 8 percent phase one target it applied is right.

One setting decides whether any preview is meaningful: the maximum loss type must be static, not trailing. The firm's floor does not rise with profit, and our own simulation assumed a static floor per phase, so a trailing setting would produce a different and worse number for a reason that has nothing to do with whether the engine is correct.

The builder's structural limits are recorded because they shape any comparison. It holds one profit target, so phase two has to be run separately. It has no weekly trade cap, though the Monday-only filter is equivalent here. Most importantly it has no spread, slippage, swap or commission model beyond a single commission-per-lot field, so a preview on this tool cannot show the cost drag that decides whether a marginal strategy lives or dies.

Our independent figure for exactly the setup described, on 1,326 weeks of EURUSD from 2001 to 2025 with a 1.8 pip round trip: win rate 48.87 percent, average gross minus 0.56 pips a trade, time exits on 1.2 percent of trades, phase one pass 16.7 percent, phase two 52 percent conditional, joint 8.7 percent. The first-tick-of-week variant instead of the Monday close gives 50.1 percent and a 37.6 percent joint rate, but that rests on a second-half artefact, with its half-sample split running from 0.6 percent to 66.8 percent, so it describes the past rather than forecasting.

Context on the third-party pass-rate table this began from: that site's own methodology states the samples are eleven made-up traders, every one but the martingale given a real edge, never breaking their rules, with no spreads, commissions, swaps or slippage and every winner and loser the same size. Its FundingPips pages say the figure describes how the rules treat the style, not the reader's own odds. So the table measures rule fit and cannot estimate a real trader's chance of passing.

Produced by the proppasscheck.com strategy builder, pasted by Mahmoud. The assessment above is ours, not the builder's.

## Entry 3: 2026-12-17 07:46 EET (Africa/Cairo)

Label: Implementation brief for an H4 EMA pullback on EURUSD and GBPUSD inside the FundingPips 2 Step Standard risk template

DeepSeek response, verbatim:

> Task: Implement and validate the FundingPips 2 Step Standard strategy described below in this repo. Do not optimize it to fit the 60-day window.
>
> Account rules (constraints, hard):
> - Firm: FundingPips 2 Step Standard.
> - Phase 1 target: 8%. Phase 2 target: 5%.
> - Daily loss limit: 5%, measured from the higher of opening balance or opening equity, floating losses included.
> - Max loss: 10% static.
> - No time limit. Minimum 3 trading days per phase.
>
> Strategy spec:
> - Instruments: EURUSD and GBPUSD.
> - Timeframe: H4 only. Signal evaluated on bar close; entry at next bar open.
> - Indicators: EMA(20, close), EMA(50, close), ATR(14).
> - Long entry: EMA20 > EMA50, and close > EMA20, and previous bar close < EMA20.
> - Short entry: EMA20 < EMA50, and close < EMA20, and previous bar close > EMA20.
> - Stop loss: 1.5 x ATR(14).
> - Take profit: 2R (2 x stop distance).
> - Break-even: move stop to entry once trade reaches 1R.
> - One position per instrument at a time. No pyramiding.
>
> Risk and guards:
> - Risk per trade: 0.75% of equity.
> - Max trades per day: 2.
> - Personal daily loss stop: 2.5% - stop opening new trades for the day when reached.
> - Max loss guard: 8% - halt strategy.
> - No new trades after Friday 20:00 UTC.
> - News filter: no new entries 30 minutes before or after high-impact events.
>
> Epistemic status (important):
> - The risk template above is the invariant. It is derived from the account arithmetic and should not be changed.
> - The directional entry rules are unverified. Prior testing in this repo found no directional edge surviving costs and corrected significance on these instruments. Do not assume positive expectancy. Do not tune EMA periods, ATR multiplier, or R target to make the backtest hit the targets - that is overfitting.
>
> Deliverables:
> 1. Backtest with realistic spread, commission, and slippage. Report: trade count, win rate, expectancy in R, average trades per day, distribution of daily P&L, and whether any simulated day breaches 5% daily loss or 10% total loss.
> 2. Walk-forward or out-of-sample validation, not in-sample optimization.
> 3. A clear verdict: if expectancy after costs is <= 0, say so and do not ship. Do not present a positive backtest as evidence of an edge without out-of-sample confirmation.
> 4. If the spec is ambiguous or the repo lacks data/costs for these instruments, stop and ask before implementing.

### Our assessment

The risk template holds up, and the epistemic section is the strongest part of the document. It states that the directional rules are unverified, that prior work in the repository found no directional edge surviving costs and a corrected significance bar, that the backtest must not be tuned to hit the targets, and that a positive in-sample result is not evidence without out-of-sample confirmation. That framing is correct, and it is unusual to find it written into a brief at all.

The account constraints are right as verified against the firm's own pages: phase one 8 percent, phase two 5 percent, daily loss measured from the higher of opening balance or opening equity with floating losses included, a 10 percent static maximum loss, no time limit, and a minimum of three trading days per phase. The personal 8 percent halt sitting inside the firm's 10 percent floor leaves a 2 percent buffer, which is sensible.

One arithmetic observation worth recording before any result is read. At 0.75 percent equity risk with a maximum of two trades a day, the 5 percent daily loss limit cannot be breached: it would take seven consecutive full-size losers inside one day. So the daily guard is inert at this risk size, and any daily P&L table will show zero breaches for a structural reason rather than because the strategy is safe. The binding constraints are the 8 percent personal halt and the firm's 10 percent floor.

One mechanical feature to note rather than change. A 2R target combined with a break-even stop at 1R truncates the right tail: every winner that first reaches 1R and then retraces is stopped at zero, so the realised payoff distribution is narrower than 2R suggests while the loss distribution is unchanged. That is a legitimate design choice and has to be tested exactly as written, not adjusted, but it is the single feature most likely to explain a poor expectancy if one appears.

The entry rules are genuinely untested by our prior work. What has been closed on these instruments is moving-average trend following on daily bars, Donchian breakout, opening range breakout, liquidity sweeps, hour-of-day direction, event drift, calendar structure, rate levels, rate revisions and cross-sectional currency information. An H4 EMA pullback with an ATR stop and a break-even rule is a different specification, and this brief is the first thing to arrive that is testable rather than asserted.

Data and costs are available, so the brief's fourth condition, to stop and ask if the repository lacks them, is not triggered: we hold one-minute EURUSD and GBPUSD history from 2001, a news calendar, and verified spread, commission and swap figures for the account.

Produced by DeepSeek, pasted by Mahmoud. The assessment above is ours, not DeepSeek's.

## Entry 4: 2026-12-17 07:59 EET (Africa/Cairo)

Label: Our reply to the entry 3 brief. Verdict: no net expectancy on either instrument, with the evidence behind it.

This entry is not a DeepSeek response. It is our own reply, written for Mahmoud to paste back to DeepSeek.

Our reply, verbatim:

> VERDICT: NO. Net expectancy out of sample, 2017 to 2025, is minus 0.101R per trade on EURUSD and minus 0.075R on GBPUSD, against the plus 0.053R the account arithmetic needs. Gross of every cost it is still negative at minus 0.018 and minus 0.012, so the break-even spread is below zero. The edge is absent, not eaten by costs.
>
> Executed exactly as specified, no tuning, pre-registered and hashed before any statistic was computed. Pooled 2,532 trades over 2003 to 2025, win rate 25.8 percent, gross minus 0.017R, net minus 0.076R.
>
> Three things to carry into the next brief.
>
> 1. The risk template halts itself. Under the 8 percent maximum-loss guard the strategy stops EURUSD on 18 November 2005 after 154 trades and GBPUSD on 16 October 2006 after 190, so it never reaches the out-of-sample window. Ungated, a 5,000 account ends at 2,192 and 2,486 with drawdowns of 58 and 54 percent. A guard that fires in year two is telling you the entry rules have negative expectancy, not that the guard needs loosening.
>
> 2. The daily guard is inert at this risk size. At 0.75 percent risk the worst day was minus 1.94 percent, the 2.5 percent daily stop never bound, the 5 percent firm limit was never in play, and the two-trades-a-day cap bound three times in twenty-three years. The daily-P&L deliverable cannot distinguish a safe strategy from a losing one here.
>
> 3. The break-even rule costs you. It does not change expectancy much, but it converts about 23 percent of trades into scratches at entry, which are losses after costs, and it narrows the payoff distribution from a standard deviation of 1.26R to 1.10R. Without it the win rate is 33.2 percent instead of 25.8.
>
> The epistemic section was the most useful part of the brief, and it is why this took one clean pass instead of a week of tuning. Keep writing them that way. The problem is the directional premise: on these two instruments, at every horizon from one minute to six months, across price, positioning, calendar, events, rate levels, rate expectations and cross-sectional currency information, we have found no directional edge that survives costs and a corrected significance bar. If you want a next brief that is not a repackaging, the only reproducible thing we hold is that volatility is predictable, with a twenty-day reading explaining 53 percent of the next twenty days on EURUSD, and that is a sizing and risk-management input rather than a signal.

### What it rests on

Pre-registration was frozen at 2026-12-17T05:52:08Z with sha256 98bfe19307ccda74aa8baef3f24c2dff7ba14ebbc656402c2e68694bb7ccda89, plus three amendments, each hashed before any reported statistic existed. The data is one-minute EURUSD and GBPUSD history from 2001 to 2025, 8,577,412 and 8,473,253 bars after cleaning, built into four-hour bars at 00, 04, 08, 12, 16 and 20 UTC, with entry at the next bar's open and the exit path resolved minute by minute.

Full-sample figures: EURUSD 1,282 trades, 25.8 percent wins, minus 0.017R gross and minus 0.081R net, cost drag 0.064R. GBPUSD 1,250 trades, 25.8 percent, minus 0.016R gross and minus 0.070R net, cost drag 0.054R. Out of sample the same cells give minus 0.101R and minus 0.075R.

Daily profit and loss: worst day minus 1.64 percent on EURUSD and minus 1.94 on GBPUSD, no day within reach of the 5 percent limit, longest run of consecutive losing days 16 on EURUSD and 27 on GBPUSD.

Long against short: EURUSD longs minus 0.040R and shorts minus 0.120R, GBPUSD longs minus 0.094R and shorts minus 0.044R. The sign flips between instruments, which is what noise looks like rather than a tradable asymmetry.

Diagnostics were fixed before the run: a swap-free commission variant, a New York 17:00 anchored bar build, the alternative reading of the entry rule, and the 2001-2025 secondary sample. None is positive net out of sample except the New York anchored build on GBPUSD at minus 0.027R, and that build's in-sample gross gain of plus 0.025R on EURUSD does not survive out of sample.

Two trades were re-derived end to end through a separate implementation and matched the engine exactly: trade 300, a short EURUSD on 2008-05-06, and trade 700, a long EURUSD on 2015-02-18, both exiting at the stop. That rules out the class of error where the engine quietly disagrees with the stated rules.

Traps caught and corrected, kept in the record because they are why the numbers can be trusted: the vendor's documented fixed-EST timestamp is wrong and the stamps are New York local time, resolved per year and validated on employment-report days; the obvious way of deriving that offset from the week's first bar is wrong by two hours in 2001 and 2002; the 2001 and 2002 files are structurally incomplete, with whole weekdays missing from October 2001; one non-physical EURUSD print at 1965.0001 on 2001-06-08 had to be removed or every stop in that window was corrupted; a first engine build had a break-even bug that flattered results, caught because no trade in 82 exits ever reached its target; and a first gap rule closed positions at the Friday close, treating the weekend as a data hole and cutting 21 percent of exits short.

Written by us, for Mahmoud to paste back to DeepSeek. The evidence section is our own record.
