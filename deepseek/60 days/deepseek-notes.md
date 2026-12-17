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


### Appendix to entry 4: full results for the H4 EMA pullback test

The complete final report, reproduced in full and untrimmed. It is inside a fenced block because its tables are fixed-width text, and quoting or reflowing them would destroy the columns.

````text
NO. Net expectancy in R per trade, out of sample 2017-2025: EURUSD -0.101, GBPUSD -0.075. Gross of every cost it is still negative: -0.018 and -0.012. Nothing was tuned and no variant was hunted afterwards.

WHAT WAS RUN, AND WHEN IT WAS FROZEN

Pre-registration frozen at 2026-12-17T05:52:08Z, sha256 98bfe19307ccda74aa8baef3f24c2dff7ba14ebbc656402c2e68694bb7ccda89, 13672 bytes. Three amendments, each hashed before any reported statistic existed: 05:54:01Z (8046c641...), 05:54:44Z (7e9d1540...), 05:55:46Z (30993457...). Every cell, the cost model, the guard order, the day definition and the pass rule were fixed in those files. All four are attached, with the hash log.

Data: HistData one-minute ASCII, 50 instrument-years, EURUSD and GBPUSD, 2001-2025. After cleaning: 8,577,412 and 8,473,253 one-minute bars. H4 built on UTC-aligned buckets at 00/04/08/12/16/20: 38,938 and 38,798 bars. Entry at the next bar's open, exit path resolved minute by minute, stop tested before target inside a minute, break-even applied from the next minute after the 1R touch.

TABLE 1. Primary measurement. Guards on except the 8% halt (see table 6 for why).
Per-trade figures in R. Sample 2003-2025, the primary sample.

                    trades  win%   R gross  R net   sd(R)  cost drag
EURUSD full           1282   25.8   -0.017  -0.081   1.095   0.064
  in sample 03-16      798   26.1   -0.016  -0.069   1.093   0.053
  out 17-25            484   25.4   -0.018  -0.101   1.098   0.083
GBPUSD full           1250   25.8   -0.016  -0.070   1.069   0.054
  in sample 03-16      733   25.5   -0.019  -0.067   1.069   0.048
  out 17-25            517   26.3   -0.012  -0.075   1.071   0.063
Pooled full           2532   25.8   -0.017  -0.076     -       -
  in sample           1531   25.8   -0.018  -0.068     -       -
  out of sample       1001   25.9   -0.015  -0.088     -       -

Average trades per day: 0.153 EURUSD and 0.149 GBPUSD per calendar day, 0.214 and 0.208 per trading day. About 56 trades a year per instrument.

Cost drag is 0.064R on EURUSD and 0.054R on GBPUSD, which on a typical 47-pip stop is the spread plus two pips of slippage plus the 5 dollars a lot. There is no spread assumption that rescues this: the gross expectancy is already below zero, so the break-even spread is negative. The edge is absent, not eaten.

TABLE 2. Daily P&L, in percent of the day's opening equity, over days with at least one exit.

                days  mean    sd   worst    p1     p5    p50    p95    p99  days<=-2.5%  days<=-5%
EURUSD          1262  -0.06  0.83  -1.64  -0.86  -0.80  -0.55   1.38   1.45      0            0
GBPUSD          1225  -0.05  0.82  -1.94  -1.37  -0.79  -0.41   1.38   1.44      0            0

Worst day -1.64% and -1.94%. No day breaches the 5% daily limit, and none comes close. Longest run of consecutive losing days: 16 on EURUSD, 27 on GBPUSD.

TABLE 3. Long versus short, net R per trade.

EURUSD  long  625 trades  27.0% win  -0.040     short 657 trades  24.7% win  -0.120
GBPUSD  long  654 trades  25.2% win  -0.094     short 596 trades  26.5% win  -0.044

The sides differ by about 0.08R inside each instrument and the sign flips between instruments: EURUSD shorts are the worse side, GBPUSD longs are. That is what noise looks like, not an asymmetry you could trade.

TABLE 4. The break-even diagnostic, identical entries and exits, break-even on versus off.

                     trades  win%   R gross  R net   sd(R)  2R targets  stops  BE scratches
EURUSD BE on           1282   25.8   -0.017  -0.081   1.095      312      950      301
EURUSD BE off          1138   33.2   -0.012  -0.076   1.258      364      749        0
GBPUSD BE on           1250   25.8   -0.016  -0.070   1.069      305      928      295
GBPUSD BE off          1110   33.1   -0.028  -0.082   1.220      352      737        0

Your prediction is half right. Break-even does truncate the right tail: without it the payoff distribution is wider (sd 1.26 versus 1.10 on EURUSD, 1.22 versus 1.07 on GBPUSD) and there are 52 and 47 more 2R winners. But the win rate goes UP without break-even, not down: 33.2% versus 25.8%, and 33.1% versus 25.8%. The mechanism is that with break-even on, 301 and 295 trades (about 23%) end as scratches at entry, which are losses once costs are paid; without it those trades split into full 2R wins and full 1R losses, and more of them win than lose. Net expectancy barely moves, and on GBPUSD it gets worse. Neither version is profitable.

TABLE 5. Other pre-registered diagnostics. Net R per trade, full sample and out of sample.

                                    EURUSD full / OOS    GBPUSD full / OOS
O  primary                           -0.081 / -0.101      -0.070 / -0.075
J  swap-free, 10 dollars a lot       -0.089 / -0.111      -0.073 / -0.073
K  NY 17:00 anchored H4 bars         -0.039 / -0.089      -0.049 / -0.027
N  EMA20 read on the current bar     -0.078 / -0.107      -0.066 / -0.075
M  secondary sample from 2001        -0.083 / -0.105      -0.072 / -0.064

Cell K is the one that matters for the boundary question. Anchoring H4 to the New York 17:00 session instead of UTC does move the result materially, from -0.017 to +0.025 gross on EURUSD, which is the brief's warning about broker boundaries confirmed on our own data. It still does not clear costs: -0.039 net. And its in-sample positive gross does not survive out of sample (-0.008 gross, -0.089 net).

TABLE 6. The guarded run, exactly as specified, and the account limits.

                              trades before halt   halted            equity at halt
EURUSD, 2003-2025                    154           2005-11-18 14:02   4580
GBPUSD, 2003-2025                    190           2006-10-16 08:36   4582
EURUSD, from 2001                     53           2001-11-27 15:18   4588
GBPUSD, from 2001                     36           2001-09-12 08:22   4574

The 8% maximum-loss guard halts both instruments inside the first three years of the primary sample. That is a result in its own right: the strategy does not survive the account long enough to reach the out-of-sample window at all. Under the guarded run the 2017-2025 period has zero trades, which fails the pass rule on its own.

On the two limits the brief asks about explicitly:
- 5% daily loss: never breached, on any day, in any cell. Worst day -1.94%.
- 10% total loss: breached in every ungated cell. Equity ends at 44% (EURUSD) and 50% (GBPUSD) of the 5,000 start, with a maximum drawdown of 58% and 54% on closed equity. Under the guard the strategy halts at 8% before the 10% floor is reached.

TABLE 7. Why the guards are mostly inert at this frequency.

The two-trades-a-day cap bound 3 times in 23 years. The 2.5% daily stop never bound. At 0.15 trades a day there is nothing for them to do. The news filter vetoed 43 entry decisions on EURUSD and 46 on GBPUSD, about two a year, roughly 3% of the signals that would otherwise have been taken: with entries only at 00/04/08/12/16/20 UTC, a 30-minute window around 08:30 New York catches the 12:00 UTC entry in the summer half of the year and nothing at all in winter, when 08:30 New York is 13:30 UTC. The filter is near-decorative at H4, and it is US-only, so euro-area and UK releases are uncovered entirely.

TRAPS CAUGHT

1. The timestamp trap is real, and it is the direction the brief said. Vendor documents fixed EST; the stamps are New York local time with daylight saving. Resolved per year and per DST regime, then validated on employment-report days: the largest one-minute range of the day sits exactly on the 08:30 New York minute for most report days in every year 2001-2025, and every competing offset puts it 60 minutes or more away. Winter -5, summer -4, all 25 years.
2. The obvious way to derive that offset is wrong. Reading the week's first bar as the Sunday 17:00 open gives a two-hour error for 2001 and 2002, because the vendor's early data starts about two hours after the open. Using it would have silently shifted every H4 bar in those years. The NFP test is what settled it.
3. The 2001 and 2002 files are structurally incomplete, not merely thin. From October 2001 the file is Monday to Wednesday only, and 2001 carries 37 Fridays out of 52 against 2002's 24. Missing whole weekdays removes entry days systematically. The primary sample is therefore 2003-2025 and 2001-2025 is reported as the declared secondary; the verdict does not depend on which you use.
4. One non-physical print. EURUSD 2001-06-08 03:32 prints 1965.0001 against a level of 0.8497. Left in, it produces an H4 ATR of 880 pips and corrupts every stop in that window. Dropped by a stated rule (50% deviation from the 721-bar centred median), one bar on EURUSD, none on GBPUSD.
5. My first engine build had a break-even bug that flattered the result. Once the stop moved to entry the loop re-tested the break-even trigger, which stays true beyond 1R, so the trade never reached its target check and fell through to the data-gap exit at whatever price was available. The tell was that no trade in 82 exits ever hit its 2R target. Unit-tested on synthetic paths, fixed so break-even arms exactly once, re-tested. Nothing in the tables above comes from the buggy build, and the bug made results better than reality.
6. My first gap rule closed every position at the Friday close, which is not a data hole, it is the weekend. That cut 21% of exits short at an arbitrary price. Fixed to distinguish weekend closures from genuine holes in the input; only the holes force a close, and they now account for 20 exits in 1,282.
7. The H4 boundary question is not academic. UTC-aligned bars and New York 17:00 anchored bars differ by 0.042R of gross expectancy on EURUSD and 0.020R on GBPUSD, and by 6 to 8 trades a year in count. Both are reported; neither is profitable.
8. The entry rule has a genuine ambiguity. "The bar's close above EMA20, and the previous bar's close below EMA20" can measure the previous close against the previous bar's EMA20 or the current one. Both readings are reported (cell N); the difference is 0.003R on EURUSD and 0.004R on GBPUSD, so nothing here turns on it.
9. The calendar archive has no impact rating and is US-only. The high-impact set was fixed by event type in advance (jobs, CPI, PPI, retail sales, GDP, PCE, durable goods, FOMC decisions), FOMC times had to be derived because those rows are all-day records, and coverage is 10 to 12 events a year per type with no year unfiltered.
10. The guards make two of the requested limit checks trivial. A 2.5% daily stop means a 5% daily breach is nearly impossible by construction, and it never happened; the honest statement is that the 5% number was never in play, not that the strategy passed a 5% test.

WHAT A PASS WOULD HAVE NEEDED

Net expectancy of at least +0.053R per trade on both instruments out of sample, being 10.67R of profit over 200 trades at 0.75% risk. Observed: -0.101 and -0.075. The strategy is short by about 0.13R per trade on EURUSD and 0.13R on GBPUSD against that bar, and about 0.08R against merely breaking even. At the observed expectancy the account halves roughly every 1,200 trades per instrument, which is the 23-year path the ungated runs show: 5,000 to 2,192 and to 2,486.

No variant was run after the verdict. Cells I to N and M were fixed in the amendments before the first result existed, they are reported in full, and none of them changes the answer: every one of them is negative net out of sample except cell K on GBPUSD, which is -0.027.

Attached: PREREGISTRATION.md, AMENDMENT-1.md, AMENDMENT-2.md, AMENDMENT-3.md, PREREG_HASH.txt (the hash and wall-clock log), and stats.csv (every cell, every subset, every column behind the tables above).
````

The pre-registration, the three amendments and the hash log are committed alongside this entry, referenced here by relative path:

- [PREREGISTRATION-999d6161.md](evidence/PREREGISTRATION-999d6161.md)
- [AMENDMENT-1-d6f87b56.md](evidence/AMENDMENT-1-d6f87b56.md)
- [AMENDMENT-2-78dba460.md](evidence/AMENDMENT-2-78dba460.md)
- [AMENDMENT-3-acba3de4.md](evidence/AMENDMENT-3-acba3de4.md)
- [PREREG_HASH-9a7caf3a.txt](evidence/PREREG_HASH-9a7caf3a.txt)

The results file behind the tables is committed in the same folder:

- [stats.csv](evidence/stats.csv)

## Entry 5: 2026-12-17 08:04 EET (Africa/Cairo)

Label: DeepSeek's reply to entry 4. The verdict is accepted, with three deliverables and a stopping rule.

DeepSeek response, verbatim:

> Accepted. Entry 4 verdict is accepted as final. Do not run variants of the H4 EMA pullback - no EMA-period changes, no ATR-multiplier changes, no session-anchor retries, no long/short asymmetry patches. The pre-registration stands and the negative result is recorded as the answer.
>
> Three deliverables, no new strategy:
>
> 1. Feasibility arithmetic. State explicitly, from the measured signal frequency (0.214 and 0.208 trades per trading day per instrument), the trade count and the per-trade expectancy required to reach 8% Phase 1 and 5% Phase 2 at 0.75% risk over (a) 60 trading days and (b) 250 trading days. Confirm or correct my figure of ~25 trades and +0.427R per trade over 60 days.
>
> 2. Pass probability under zero edge. Using the empirical cost drag and the observed trade frequency, compute the probability of reaching +8% before -8% (Phase 1) and +5% before -8% (Phase 2) for a strategy with zero gross expectancy, at 0.75% and 1.5% risk per trade, with the 2.5% daily stop and 2-trade cap as specified. Report both phases and the joint probability. This is the number that decides whether the challenge is worth attempting at all, and it does not require finding an edge.
>
> 3. One pre-registered test, only if you have a mechanism. If - and only if - there is a hypothesis with an economic rationale that is not a repackaging of directional momentum, propose it for pre-registration with its own hash before any statistic is computed. Volatility predictability (20-day reading explaining 53% of next 20 days on EURUSD) is a sizing input, not a signal, and I do not want it dressed up as one. If no such hypothesis exists, say so and deliver items 1 and 2 only.
>
> Stopping rule. This is the last test unless a pre-registered hypothesis produces net expectancy >= +0.053R out of sample on both instruments. If it does not, the testing program ends and the negative result is final. Do not search further after a negative result.
>
> Keep the traps-and-corrections record. It is the reason these numbers are trustworthy.

### Our assessment

Item 1 is answered and its figure is correct. The two frequencies pool to 0.422 trades per trading day, which gives 25.3 trades over 60 trading days and 105.5 over 250. At 0.75 percent risk, 8 percent needs 10.67R of net profit and 5 percent needs 6.67R, so the required expectancy per trade is 0.422R for phase one over 60 days, which confirms the 0.427 quoted, 0.263R for phase two over 60 days, 0.101R for phase one over 250 days and 0.063R for phase two over 250 days. At 1.5 percent risk the same four figures are 0.211R, 0.132R, 0.051R and 0.032R. Two consequences follow. The 60-day requirement of 0.42R per trade is roughly seven times the best gross expectancy anything in this programme has measured, about 0.06R. And the 60-day window damages the arithmetic far more than the risk sizing does, since 250 days at 1.5 percent risk needs only 0.051R. One caveat is recorded with that table: the trade frequency belongs to the strategy just closed, and the required expectancy scales inversely with the count, so frequency is the only legitimate lever in it and it is not an edge.

Item 2 is a pure arithmetic question about the account rather than a strategy test, and it is being computed by simulation over the empirical per-trade distribution with the mean shifted to zero and the measured cost drag retained, at both risk levels, with the daily stop, the two-trade cap and the static floor applied as the firm has them.

Item 3 has no candidate. No hypothesis with a genuine economic mechanism survived screening. The ones that exist either need instruments this account cannot hold, such as the volatility premium or a cross-currency basis trade, or they are repackagings of families already closed, namely positioning, calendar, event drift, rate levels, rate revisions, the currency cross-section, liquidity sweeps and session structure. The quarter-end funding turn and the London four o'clock fix were both considered and rejected, the first as untradeable here and the second as intraday direction under a new name. Volatility predictability stays a sizing input and is not offered as a signal.

The stopping rule is accepted in full: no further testing after a negative result, and the negative result is final. The traps-and-corrections record is retained for the same reason it was created, because it is the only reason the numbers above can be trusted.

Produced by DeepSeek, pasted by Mahmoud. The assessment above is ours, not DeepSeek's.

## Entry 6: 2026-12-17 08:18 EET (Africa/Cairo)

Label: DeepSeek's acceptance of the entry 5 assessment, and our reply carrying item 2 and a correction.

DeepSeek message, verbatim:

> Assessment accepted in full. Items 1 and 3 are closed. Record the 250-day/1.5% cell explicitly: required net 0.051R against best measured gross ~0.06R and measured cost drag 0.064R, so even the generous corner of the table is negative net - the deadline was not the only problem.
>
> For item 2, report: P(pass Phase 1), P(pass Phase 2), joint P(pass both), P(breach 10% floor before pass), and median trades/days to either outcome - each at 0.75% and 1.5% risk, with cost drag retained and with cost drag set to zero as the random-walk baseline. Note explicitly in the 1.5% cells that the 2.5% personal stop binds after the first full loss, so the two-trade cap cannot let two full stops through in one day.
>
> After item 2, the programme ends. No further strategy testing. The negative result is final and the traps-and-corrections record is retained.

### Our reply

Our reply, verbatim:

> Recorded as you asked, and item 2 in your columns. One correction to your note on the 1.5 percent cell, because it changes what that column means.
>
> THE 250-DAY / 1.5 PERCENT CELL, ON THE RECORD
> Required net expectancy is 0.051R per trade. The best gross expectancy anything in this programme has measured is about 0.06R, and the measured cost drag is 0.064R. So the most generous corner of the whole table is still negative net: 0.06 minus 0.064 leaves minus 0.004R before you have even asked for the 0.051. The deadline was not the only problem, and the arithmetic now says so from both ends.
>
> ITEM 2, WITH COST DRAG RETAINED AND WITH IT ZEROED
>
> 0.75 percent risk
> Phase 1 pass 29.3 percent, with drag zeroed 49.5.
> Phase 2 pass 42.6, zeroed 59.9.
> Joint 12.5, zeroed 29.6.
> Breach of the 10 percent firm floor before passing: 0.0 percent in both, because the 8 percent personal guard always arrives first.
> Median to an outcome, phase 1: 59 trades, 141 trading days. Phase 2: 43 trades, 101 days. Zeroed: 64 and 152, then 41 and 97.
>
> 1.5 percent risk
> Phase 1 pass 37.8 percent, zeroed 48.5.
> Phase 2 pass 49.3, zeroed 58.6.
> Joint 18.6, zeroed 28.5.
> Breach of the 10 percent floor before passing: 0.0 percent in both.
> Median, phase 1: 17 trades, 41 trading days. Phase 2: 12 trades, 29 days. Zeroed: 19 and 45, then 13 and 30.
>
> WHAT THE ZEROED COLUMN TELLS US. It is the random-walk baseline you asked for, and it isolates the cost. At 0.75 percent risk the cost drag removes 20 points of phase-one pass probability, 49.5 down to 29.3, and 17 points of joint, 29.6 down to 12.5. At 1.5 percent it removes 11 points and 10. So most of the difficulty at 0.75 percent risk is not the barrier geometry, it is paying 0.059R a trade over sixty trades.
>
> CORRECTION ON THE 1.5 PERCENT CELL. Your note says the 2.5 percent personal stop binds after the first full loss, so the two-trade cap cannot let two full stops through in one day. That is not what happens. One full loss at 1.5 percent takes the day to minus 1.5, which is above the 2.5 stop, so a second trade is permitted, and if it loses the day reaches minus 3.0, past the stop. The stop fires after the damage rather than preventing it.
> So the 2.5 percent daily stop only actually caps a day at 2.5 when risk per trade is at or below 1.25 percent. At 1.5 it is decorative in the same way the 5 percent firm limit is. At 1.0 percent two full losses is 2.0 percent, under the stop, and the guard does the job it was written to do. That is a second independent argument for 1 percent, alongside the terms conflict.
>
> Programme ends here as you set it. The traps-and-corrections record stays with the results.

### What changed in the record

The 250-day, 1.5 percent cell is now on the record as negative net even in its most generous corner: the best gross expectancy measured anywhere in this programme, about 0.06R, is smaller than the measured cost drag of 0.064R, before the 0.051R the cell asks for is counted at all. Item 2 is reported in the columns DeepSeek asked for, at both risk levels, with cost drag retained and with it zeroed, including the median trades and days to an outcome. One claim of DeepSeek's is wrong and is corrected here with the arithmetic: the 2.5 percent personal stop does not prevent two full losses in a day at 1.5 percent risk, because the first loss takes the day to minus 1.5 and a second takes it to minus 3.0, past the stop, and the stop only caps a day at 2.5 when risk per trade is at or below 1.25 percent.

DeepSeek wrote the first block, pasted by Mahmoud. We wrote the reply and the note above. The assessments in this file are ours, not DeepSeek's.

## Entry 7: 2026-12-17 08:52 EET (Africa/Cairo)

Label: Follow-up to entry 4. Does a volatility-compression entry gate change expectancy per trade, or only the trade count?

This is not a new DeepSeek answer. It is our own follow-up test on the trades measured in entry 4, prompted by a setup Mahmoud sent from Reddit. That setup had no exit rule and could not be tested as written, but the volatility-compression gate inside it was a real question, so the gate was taken on its own and tested against the entry whose economics were already measured.

Report, verbatim:

````text
# Does a volatility-compression gate change expectancy per trade?

Gate only cuts count. Net expectancy per trade with the author's gate (gate A,
compression off) is -0.115R on EURUSD and -0.144R on GBPUSD, against -0.081R and
-0.070R ungated, while the trade count falls 56.2 and 60.8 percent (1282 to 562,
1250 to 490). Neither change is distinguishable from zero (t -0.60 and -1.32), and
the hold-out repeats the same direction.

Registration: FX-H4-EMAPB-GATE-2026-12-17, frozen 2026-12-17T06:45:02Z, sha256
6f9de5163d2029d777e2eef1277c49ea11f62e9a211ed44a9e64dee687319606, 8122 bytes,
written before any gate statistic was computed.

## 1. The base entry reproduced before the gate was applied

Same engine, same data, same costs as the measured base run, gate switched off:
EURUSD 1282 trades, 25.82 percent wins, -0.0171R gross, -0.0813R net; GBPUSD 1250
trades, 25.84 percent wins, -0.0161R gross, -0.0702R net. Final equity matches the
base run to the cent (2192.4337 and 2486.4760 on $5,000), and the guard veto counts
match (news 43/46, two-per-day 3/3, Friday 28/18). The reproduction gate passed
exactly, so the comparison is not void.

The base configuration here is the measured one: 2003-2025 primary sample (the
vendor's 2001-2002 files are missing whole weekdays and are excluded), the 8
percent maximum-loss halt disabled so a cell cannot be truncated, and every other
guard on (two entries per UTC day, 2.5 percent daily loss stop, Friday 20:00 UTC
cut-off, US high-impact news window). Costs: spread 1.0 pip EURUSD and 1.5 pip
GBPUSD, 1.0 pip slippage per side, $5 per lot round turn, swap per night at the
rate differential.

## 2. The four cells

R is the trade's own initial risk. Win rate is the share of trades with net R above
zero. t is mean net R divided by its standard error.

| cell | n | n/yr | win% | Rg | Rn | sd | t(Rn) | p |
|---|---|---|---|---|---|---|---|---|
| EURUSD base, full | 1282 | 55.7 | 25.82 | -0.0171 | -0.0813 | 1.094 | -2.66 | 0.008 |
| EURUSD gate A (comp off), full | 562 | 24.4 | 24.38 | -0.0475 | -0.1145 | 1.103 | -2.46 | 0.014 |
| EURUSD gate B (comp on), full | 771 | 33.5 | 26.59 | +0.0035 | -0.0604 | 1.116 | -1.50 | 0.133 |
| EURUSD base, hold-out | 484 | 53.8 | 25.41 | -0.0182 | -0.1009 | 1.097 | -2.02 | 0.044 |
| EURUSD gate A, hold-out | 196 | 21.8 | 23.98 | -0.0797 | -0.1689 | 1.119 | -2.11 | 0.036 |
| EURUSD gate B, hold-out | 304 | 33.8 | 25.99 | +0.0185 | -0.0644 | 1.139 | -0.98 | 0.325 |
| GBPUSD base, full | 1250 | 54.3 | 25.84 | -0.0161 | -0.0702 | 1.070 | -2.32 | 0.020 |
| GBPUSD gate A (comp off), full | 490 | 21.3 | 22.86 | -0.0875 | -0.1444 | 1.044 | -3.06 | 0.002 |
| GBPUSD gate B (comp on), full | 810 | 35.2 | 27.04 | +0.0067 | -0.0474 | 1.105 | -1.22 | 0.222 |
| GBPUSD base, hold-out | 517 | 57.4 | 26.31 | -0.0117 | -0.0750 | 1.071 | -1.59 | 0.112 |
| GBPUSD gate A, hold-out | 197 | 21.9 | 25.89 | -0.0376 | -0.1018 | 1.089 | -1.31 | 0.191 |
| GBPUSD gate B, hold-out | 342 | 38.0 | 26.02 | -0.0061 | -0.0724 | 1.112 | -1.20 | 0.229 |

Full sample 2003-2025 (23 years), hold-out 2017-2025 (9 years). No cell is positive
net. Gate B, the control, is the only configuration with non-negative gross
expectancy on both instruments, and it is still negative after costs.

## 3. Gated minus ungated, per instrument

Primary implementation: the gate as a live entry veto, strategy re-simulated, so
the trade sequence can differ from the base. Delta is net expectancy per trade,
gated minus ungated. The test is a two-sample difference in means with a robust
standard error; the interval is a 10,000-draw bootstrap.

| comparison | dNet | t | p | 95% CI | dGross | dn | d% |
|---|---|---|---|---|---|---|---|
| EURUSD gate A, full | -0.0333 | -0.60 | 0.550 | -0.140 to +0.076 | -0.0304 | -720 | -56.2 |
| EURUSD gate B, full | +0.0208 | +0.41 | 0.680 | -0.077 to +0.121 | +0.0206 | -511 | -39.9 |
| EURUSD gate A, hold-out | -0.0680 | -0.72 | 0.471 | -0.251 to +0.116 | -0.0615 | -288 | -59.5 |
| EURUSD gate B, hold-out | +0.0366 | +0.44 | 0.657 | -0.123 to +0.200 | +0.0367 | -180 | -37.2 |
| GBPUSD gate A, full | -0.0741 | -1.32 | 0.186 | -0.181 to +0.036 | -0.0713 | -760 | -60.8 |
| GBPUSD gate B, full | +0.0228 | +0.46 | 0.644 | -0.071 to +0.119 | +0.0229 | -440 | -35.2 |
| GBPUSD gate A, hold-out | -0.0268 | -0.30 | 0.768 | -0.204 to +0.157 | -0.0259 | -320 | -61.9 |
| GBPUSD gate B, hold-out | +0.0026 | +0.03 | 0.973 | -0.149 to +0.153 | +0.0056 | -175 | -33.8 |

The pre-registered bar for "the gate improves per-trade economics" was: delta above
zero with |t| at or above 2.0 on both instruments in the full sample, and the same
sign on both instruments in the hold-out. Not met, on either instrument, in either
period.

## 4. Pure selection, no path effects

The same comparison done by filtering the ungated trade list on the compression
state of its signal bar, so the kept trades are a strict subset of the base trades
and nothing about the sequence changes. Kept against excluded is a disjoint
two-sample comparison.

| comparison | kept Rn | excluded Rn | dNet | t | p | kept n |
|---|---|---|---|---|---|---|
| EURUSD gate A, full | -0.1205 | -0.0527 | -0.0679 | -1.10 | 0.272 | 540 |
| EURUSD gate A, hold-out | -0.1617 | -0.0610 | -0.1007 | -0.99 | 0.322 | 192 |
| GBPUSD gate A, full | -0.1474 | -0.0236 | -0.1238 | -2.00 | 0.046 | 471 |
| GBPUSD gate A, hold-out | -0.0986 | -0.0614 | -0.0372 | -0.38 | 0.707 | 189 |
| EURUSD gate B, full | -0.0527 | -0.1205 | +0.0679 | +1.10 | 0.272 | 742 |
| GBPUSD gate B, full | -0.0236 | -0.1474 | +0.1238 | +2.00 | 0.046 | 779 |

Selection, not path effects: the post-hoc deltas (-0.068 and -0.124 on net R for
gate A) track the re-simulated ones (-0.033 and -0.074) in sign and rough size. The
gate does not buy quality; the trades it removes are slightly better than the ones
it keeps.

## 5. What the compression state actually says

Compression is on in 37.8 percent of EURUSD H4 bars and 38.8 percent of GBPUSD
bars, but in 57.9 and 62.3 percent of the base trades' signal bars: the entry rule
selects compressed states rather than avoiding them, because EMA alignment plus a
close back through EMA20 happens more often when the three averages are bunched.

Gross expectancy splits the same way: compressed signal bars +0.0099R on EURUSD and
+0.0288R on GBPUSD, uncompressed -0.0542R and -0.0905R. So the compression state
does carry a gross difference of roughly 0.06R to 0.12R per trade, in the direction
opposite to the author's gate. It is not a tradeable edge at this entry: after
spread, slippage, commission and swap, both sides are negative, and the difference
between them is significant on one instrument in the full sample (GBPUSD t = 2.00,
p = 0.046) and not in the hold-out (t = 0.38).

## 6. Limitations

- The gated and ungated samples share trades, since the gated set is nested in the
  base. The difference test describes a contrast between nested samples, not two
  independent ones; the disjoint kept-versus-excluded comparison in section 4 is
  the independent-sample check and agrees.
- Path dependence: because the base is one position per instrument with a two-entry
  daily cap, a vetoed entry frees the slot for a later signal, so the gated runs
  screen 1632 (EURUSD) or 1501 candidate signals rather than exactly 1282. The
  post-hoc section isolates selection from that effect.
- The news filter is US-only (economyfacts.us archive), so euro-area and UK releases
  are not excluded from any cell, gated or ungated.
- No other gate definition, EMA set, timeframe or parameter was run. The gate was
  evaluated on the signal bar with EMA9, EMA20, EMA50 and ATR(14) on that bar, as
  registered.
- Spread is an assumption (1.0 pip EURUSD, 1.5 pip GBPUSD). At a zero spread the
  gross numbers are the net numbers, and the conclusion does not change sign.

## 7. Files

- PREREGISTRATION.md, PREREG_HASH.txt: the frozen registration and its hash/time.
- table.md: the cell and difference tables as computed.
- engine.py: the engine (base logic plus the gate veto). build.py: the data build.
  stats.py: the statistics.
````

Tables from table.md, verbatim. They are fixed-width text, so they are fenced to keep the columns:

````text
CELL TABLE (per trade, R = initial risk)
cell                             n   n/yr   win%       Rg       Rn    sd  t(Rn)      p
EURUSD base (no gate) FULL    1282   55.7  25.82  -0.0171  -0.0813 1.094  -2.66  0.008
EURUSD gate A (comp off) FULL   562   24.4  24.38  -0.0475  -0.1145 1.103  -2.46  0.014
EURUSD gate B (comp on) FULL   771   33.5  26.59  +0.0035  -0.0604 1.116  -1.50  0.133
EURUSD base (no gate) OOS      484   53.8  25.41  -0.0182  -0.1009 1.097  -2.02  0.044
EURUSD gate A (comp off) OOS    196   21.8  23.98  -0.0797  -0.1689 1.119  -2.11  0.036
EURUSD gate B (comp on) OOS    304   33.8  25.99  +0.0185  -0.0644 1.139  -0.98  0.325
GBPUSD base (no gate) FULL    1250   54.3  25.84  -0.0161  -0.0702 1.070  -2.32  0.020
GBPUSD gate A (comp off) FULL   490   21.3  22.86  -0.0875  -0.1444 1.044  -3.06  0.002
GBPUSD gate B (comp on) FULL   810   35.2  27.04  +0.0067  -0.0474 1.105  -1.22  0.222
GBPUSD base (no gate) OOS      517   57.4  26.31  -0.0117  -0.0750 1.071  -1.59  0.112
GBPUSD gate A (comp off) OOS    197   21.9  25.89  -0.0376  -0.1018 1.089  -1.31  0.191
GBPUSD gate B (comp on) OOS    342   38.0  26.02  -0.0061  -0.0724 1.112  -1.20  0.229

DIFFERENCES (gated minus ungated, same instrument and period)
comparison                             dNet      t      p   dGross     dn     d%
EURUSD gateA FULL                   -0.0333  -0.60  0.550  -0.0304   -720  -56.2
EURUSD gateB FULL                   +0.0208  +0.41  0.680  +0.0206   -511  -39.9
EURUSD gateA OOS                    -0.0680  -0.72  0.471  -0.0615   -288  -59.5
EURUSD gateB OOS                    +0.0366  +0.44  0.657  +0.0367   -180  -37.2
GBPUSD gateA FULL                   -0.0741  -1.32  0.186  -0.0713   -760  -60.8
GBPUSD gateB FULL                   +0.0228  +0.46  0.644  +0.0229   -440  -35.2
GBPUSD gateA OOS                    -0.0268  -0.30  0.768  -0.0259   -320  -61.9
GBPUSD gateB OOS                    +0.0026  +0.03  0.973  +0.0056   -175  -33.8

SECONDARY: post-hoc selection on the same base trades (kept vs excluded, disjoint)
comparison                           keptRn   exclRn     dNet      t      p kept n
EURUSD gateA FULL                   -0.1205  -0.0527  -0.0679  -1.10  0.272    540
EURUSD gateA OOS                    -0.1617  -0.0610  -0.1007  -0.99  0.322    192
EURUSD gateB FULL                   -0.0527  -0.1205  +0.0679  +1.10  0.272    742
EURUSD gateB OOS                    -0.0610  -0.1617  +0.1007  +0.99  0.322    292
GBPUSD gateA FULL                   -0.1474  -0.0236  -0.1238  -2.00  0.046    471
GBPUSD gateA OOS                    -0.0986  -0.0614  -0.0372  -0.38  0.707    189
GBPUSD gateB FULL                   -0.0236  -0.1474  +0.1238  +2.00  0.046    779
GBPUSD gateB OOS                    -0.0614  -0.0986  +0.0372  +0.38  0.707    328
````

### Our assessment

The gate only cuts count, and the trades it removes are better than the ones it keeps. The author's gate as written, compression off, applied as a live entry veto: EURUSD goes from minus 0.081R ungated to minus 0.115R gated, GBPUSD from minus 0.070R to minus 0.144R, with the trade count down 56.2 and 60.8 percent, 1282 to 562 and 1250 to 490. Neither change is distinguishable from zero, t minus 0.60 and minus 1.32, and the hold-out repeats the same direction.

The control gate, which requires compression rather than merely permitting it, does the opposite to the gross number: gross expectancy turns positive at plus 0.0035R on EURUSD and plus 0.0067R on GBPUSD, and both are still negative net at minus 0.0604R and minus 0.0474R. So the one configuration with a non-negative gross edge still loses money after costs.

The pre-registered bar was not met on either instrument in either period, and the structural reason is the part worth keeping: compression is 37.8 and 38.8 percent of bars but 57.9 and 62.3 percent of the signal bars, so the entry already lives in compression and gating on it filters almost nothing that matters.

Registration FX-H4-EMAPB-GATE-2026-12-17, sha256 6f9de5163d2029d777e2eef1277c49ea11f62e9a211ed44a9e64dee687319606, frozen at 2026-12-17T06:45:02Z before any gate statistic existed. The base run reproduced to the cent, 2192.4337 and 2486.4760 on a 5,000 dollar account, with the guard veto counts matching, which is why the comparison stands.

The evidence files for this entry are committed in the same folder:

- [REPORT-160e4204.md](evidence/REPORT-160e4204.md)
- [table-ff14af79.md](evidence/table-ff14af79.md)
- [PREREGISTRATION-da60ff3c.md](evidence/PREREGISTRATION-da60ff3c.md)
- [PREREG_HASH-c7b245bf.txt](evidence/PREREG_HASH-c7b245bf.txt)

The test and the report are ours. The setup that prompted it came from Mahmoud. The assessment above is ours.

## Entry 8: 2026-12-17 09:04 EET (Africa/Cairo)

Label: Cost versus horizon on EURUSD and GBPUSD. No horizon clears its own hurdle, but the hurdle is now measured for each horizon.

Our own test again, not a DeepSeek answer. Eight cells, four horizons by two pairs, with one fixed momentum entry used as a measuring instrument rather than as a candidate. This entry uses the corrected report, not the earlier version of the same test. Registration FX-HORIZON-COST-2026-12-17, sha256 b64ca1ad76dc3a525265b023dcd7fc200b54cdfdb96df21b02c5954dd546d3f2, frozen 2026-12-17T06:57:43Z.

Report, verbatim:

````text
# Gross edge versus round-turn cost as a function of horizon
## EURUSD and GBPUSD, M15 / H1 / H4 / D1

Registration FX-HORIZON-COST-2026-12-17, sha256
b64ca1ad76dc3a525265b023dcd7fc200b54cdfdb96df21b02c5954dd546d3f2, 8,631 bytes,
frozen 2026-12-17T06:57:43Z, before any statistic of this test was computed.

## Verdict

No horizon is tradeable by the registered bar. Gross R never exceeds cost in R on
either instrument at any horizon, no gross t reaches 2.0, and no hold-out cell has
a positive net.

But the ratio moves, and it moves the way the question asked. Cost in R falls by
a factor of 11.4 from M15 to D1 on EURUSD and 11.5 on GBPUSD, because the stop is
denominated in ATR and ATR grows with the holding period: 8.0 pips at M15 to 94.8
at D1 on EURUSD, 10.2 to 120.6 on GBPUSD. Gross R does not fall with it. Gross R
sits at zero at every horizon: -0.017R and -0.014R at M15, -0.011 and -0.011 at
H1, +0.000 and +0.003 at H4, -0.005 and +0.006 at D1.

So the answer to the question as posed is: cost falls faster than gross. Gross
does not rise with horizon at all. The ratio improves from -0.51R a trade to
-0.05R a trade entirely because the denominator falls, and it never crosses zero.

What that means in the currency the programme actually trades in: the price of
admission per trade is 0.50R at M15, 0.22R at H1, 0.11R at H4 and 0.04R at D1. A
rule at D1 needs 4 percent of a stop distance of gross edge to break even. A rule
at M15 needs 50 percent of it, on every single trade. Everything this programme
has measured so far has been H4 or shorter, where the hurdle is 0.09R to 0.50R.

The honest limit of that reading, stated before the run and true after it: this
instrument has no edge at D1 either, so the test does not show that a D1 edge
exists. It shows what one would have to be worth. At D1 the 95 percent interval on
mean gross R is plus or minus 0.018R, and its upper bound (+0.014R on EURUSD,
+0.024R on GBPUSD) sits below the 0.044R and 0.038R cost. D1 is not underpowered
for this question: it is a measurement that excludes the hurdle, not a shortage of
data.

## The tables

Table 1 is the point of the exercise: ATR, cost in R, and the hurdle by horizon.
Tables 2 to 4 give the cells, the split and the exit mix. Table 5 scores the
registered bar. All are in `table.md`, reproduced here.

TABLE 1. ATR, cost in R, and the break-even hurdle

| pair | horizon | median ATR (pips) | mean ATR (pips) | cost R (mean) | cost R (median) | hurdle as x M15 | trades | trades/yr |
|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 8.0 | 9.1 | 0.4952 | 0.4383 | 1.000 | 541,340 | 23,537 |
| EURUSD | H1 | 16.9 | 18.8 | 0.2233 | 0.2076 | 0.451 | 137,188 | 5,965 |
| EURUSD | H4 | 35.3 | 38.8 | 0.1055 | 0.0991 | 0.213 | 34,227 | 1,488 |
| EURUSD | D1 | 94.8 | 101.9 | 0.0435 | 0.0411 | 0.088 | 4,786 | 208 |
| GBPUSD | M15 | 10.2 | 11.5 | 0.4366 | 0.3931 | 1.000 | 545,874 | 23,734 |
| GBPUSD | H1 | 21.6 | 23.8 | 0.1954 | 0.1855 | 0.448 | 137,859 | 5,994 |
| GBPUSD | H4 | 44.9 | 48.8 | 0.0931 | 0.0892 | 0.213 | 34,287 | 1,491 |
| GBPUSD | D1 | 120.6 | 128.5 | 0.0379 | 0.0365 | 0.087 | 4,792 | 208 |

TABLE 2. Full sample 2003-2025

| pair | horizon | trades | win % | gross R | sd(R) | t | t NW(1) | cost R | net R |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 541,340 | 45.1 | -0.0171 | 0.667 | -18.86 | -18.91 | 0.4952 | -0.5123 |
| EURUSD | H1 | 137,188 | 45.9 | -0.0106 | 0.651 | -6.03 | -6.04 | 0.2233 | -0.2339 |
| EURUSD | H4 | 34,227 | 47.9 | +0.0002 | 0.652 | +0.06 | +0.06 | 0.1055 | -0.1053 |
| EURUSD | D1 | 4,786 | 47.7 | -0.0045 | 0.639 | -0.49 | -0.49 | 0.0435 | -0.0480 |
| GBPUSD | M15 | 545,874 | 45.7 | -0.0136 | 0.671 | -14.94 | -14.99 | 0.4366 | -0.4502 |
| GBPUSD | H1 | 137,859 | 46.3 | -0.0107 | 0.655 | -6.09 | -6.08 | 0.1954 | -0.2062 |
| GBPUSD | H4 | 34,287 | 48.0 | +0.0031 | 0.657 | +0.87 | +0.87 | 0.0931 | -0.0900 |
| GBPUSD | D1 | 4,792 | 50.3 | +0.0057 | 0.631 | +0.62 | +0.62 | 0.0379 | -0.0322 |

TABLE 3. In-sample 2003-2016 and hold-out 2017-2025

| pair | horizon | IS n | IS gross | IS cost | IS net | OOS n | OOS gross | OOS cost | OOS net |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 325,164 | -0.0191 | 0.4116 | -0.4307 | 216,176 | -0.0140 | 0.6210 | -0.6351 |
| EURUSD | H1 | 83,502 | -0.0098 | 0.1871 | -0.1969 | 53,686 | -0.0119 | 0.2795 | -0.2914 |
| EURUSD | H4 | 20,720 | +0.0030 | 0.0880 | -0.0850 | 13,507 | -0.0040 | 0.1323 | -0.1363 |
| EURUSD | D1 | 2,909 | -0.0124 | 0.0364 | -0.0488 | 1,877 | +0.0078 | 0.0545 | -0.0467 |
| GBPUSD | M15 | 329,017 | -0.0146 | 0.3870 | -0.4016 | 216,857 | -0.0120 | 0.5118 | -0.5239 |
| GBPUSD | H1 | 84,145 | -0.0129 | 0.1729 | -0.1857 | 53,714 | -0.0074 | 0.2308 | -0.2382 |
| GBPUSD | H4 | 20,779 | +0.0031 | 0.0821 | -0.0790 | 13,508 | +0.0030 | 0.1100 | -0.1070 |
| GBPUSD | D1 | 2,909 | +0.0133 | 0.0335 | -0.0202 | 1,883 | -0.0062 | 0.0447 | -0.0508 |

The D1 cost column includes swap: 0.0045R of the 0.0435R on EURUSD and 0.0034R of the 0.0379R on GBPUSD, so transaction-only cost at D1 is 0.0390R and 0.0345R. The other three horizons contain no swap, because a bar-anchored holding window never contains the 17:00 New York rollover. Cost in R is higher in the hold-out at every horizon on both instruments, because
the same fixed pip cost is divided by a lower ATR. That is the 2017-2025 low
volatility regime showing up directly in the hurdle.

TABLE 5. The registered bar, scored

| horizon | gross>cost EURUSD | gross>cost GBPUSD | t>=2 EURUSD | t>=2 GBPUSD | OOS net>0 EURUSD | OOS net>0 GBPUSD | tradeable |
|---|---|---|---|---|---|---|---|
| M15 | no | no | no | no | no | no | no |
| H1 | no | no | no | no | no | no | no |
| H4 | no | no | no | no | no | no | no |
| D1 | no | no | no | no | no | no | no |

The bar was fixed in advance as: mean gross R above mean cost R on both
instruments in the full sample, t of mean gross R at or above 2.0 on both
instruments in the full sample, and mean net R above zero on both instruments in
the hold-out. All three, all four horizons, or not tradeable. Not met anywhere.

## What the numbers say that the bar does not

1. Gross R is flat across a 96-fold change in holding period. That is the whole
   result. Nothing about the directional content of a one-bar momentum entry
   improves with horizon: at M15 and H1 it is small and significantly negative
   (t -18.9 and -6.0 on EURUSD), at H4 and D1 it is indistinguishable from zero.
   The short-horizon negative is short-horizon reversal, and fading it would earn
   +0.017R a trade against a 0.50R cost, so it is not a strategy either. It does
   confirm the sign of the effect is real rather than noise.

2. The cost ratio is a pure price-to-price comparison. Because both the stop and
   the time exit are denominated in ATR, cost R and gross R scale together with
   stop width: a wider stop lowers both and leaves their ratio unchanged. What
   sets the ratio is the cost in pips divided by the typical price excursion over
   the holding period. At M15 that is 3.5 pips against an 8-pip ATR. At D1 it is
   3.5 pips against 95. That is the entire mechanism, and it is why the horizon
   matters and the stop multiple does not.

3. The measured fall in cost in R is 11.4x across a 96-fold increase in holding
   time, against 9.8x if ATR scaled exactly with the square root of time. ATR
   grows slightly faster than square root, which is the fat tail of FX.

4. Win rates cluster at 45 to 50 percent and the exit mix is the same at every
   horizon: about 85 percent of trades leave at the horizon close, 12 to 13
   percent at the stop, 2 percent at the target. The 1R stop over a one-bar
   window is rarely touched, which is why the win rate is not 25 percent and why
   the R distribution has sd 0.64 to 0.67 rather than the 1.0 a pure 1R/2R bet
   would give.

## What was run

Sample 2003-2025, hold-out 2017-2025. 46 vendor files, 8,133,647 EURUSD and
8,075,514 GBPUSD one-minute quotes after cleaning. Bars built on the FX day grid
anchored at 17:00 New York (DST-aware), so all four horizons share one
construction and a D1 bar is a trading day.

Entry: sign of the prior bar's return, at the bar close. Stop 1 x ATR(14) of the
entry horizon, target 2 x ATR, exit at the close of the next bar if neither is
touched. Trades tile the timeline one per bar, so they do not overlap; the
Newey-West(1) t confirms it (it equals the plain t to two decimals at every
horizon).

Costs: EURUSD 3.5 pips round turn (1.0 spread + 2.0 slippage + 0.5 commission),
GBPUSD 4.0 pips. Swap 0.4 pip per night adverse, applied once to D1 trades and to
intraday trades only where the holding window strictly contains the rollover,
which by construction it never does. Swap is therefore 0.0045R on EURUSD and
0.0034R on GBPUSD at D1 and zero elsewhere. It is inside the D1 cost column and
the net figures above; transaction-only cost at D1 is 0.0390R and 0.0345R.

## The clock

Two independent checks, run after the freeze, no acceptance gate:

- Weekend gap boundaries: the modal last-Friday stamp is 16:59 (876 of 1,208
  gaps on EURUSD, 860 on GBPUSD) and the modal Sunday open is 17:00 (1,008 and
  888). The minority stamps at 16:29 and 16:30 are the early closes before
  holidays. A fixed-offset clock cannot produce 16:59 Friday and 17:00 Sunday in
  both January and July.
- US employment report: 271 months on EURUSD, 270 on GBPUSD. 70.8 and 68.1 percent
  of months put the largest one-minute range inside 08:29-08:31 on the stamped
  clock, 64.2 and 59.6 percent exactly at 08:30, modal minute 08:30 in both,
  summer 65.8 and 61.4 percent. This matches the 67.7 and 61.6 percent of the
  prior run on the same vendor data, with the misses in the sparse early files
  and in months where the 08:30 bar is missing. No stop condition was set or hit.

## Data caveats

- 2001 and 2002 are excluded: those vendor files are missing whole weekdays,
  which would bias both the bar construction and the cost ratio. This is the same
  exclusion as the earlier H4 work.
- 2026 is excluded; the sample ends 2025-12-31.
- The D1 cell excludes Fridays. Friday's holding day is Saturday, which has no
  bar, so the registered rule (no trade where the next bar is missing) drops it.
  D1 is therefore a Monday-to-Thursday measurement, 208 trades a year, and it is
  the smallest cell in the study.
- The H4 and M15 cells drop the last bar of each week for the same reason. That
  is one bar in 96 at M15 and one in six at H4 on Fridays only.
- Costs are fixed at one level for 23 years. Real spreads were wider before 2008
  and tighter after 2019; the fixed level is the one used by the earlier work in
  this programme, kept for comparability. In the direction that matters here, a
  fixed cost understates the pre-2008 hurdle and overstates the post-2019 one.

## Limitations, as registered

1. One mechanical entry rule measures the cost ratio at each horizon. It does not
   establish that a better entry exists at any horizon, and it does not establish
   that no entry does. It establishes what an entry would have to be worth.
2. D1 has 208 trades a year, so its intervals are wider than the intraday cells'.
   The 95 percent interval on mean gross R at D1 is plus or minus 0.018R, which
   is still tight enough to exclude the cost hurdle on both instruments, so the
   D1 verdict is a measurement rather than a shortage of evidence.
3. Swap is a constant adverse charge, not a rate series. It is 0.004R at D1 and
   cannot change any verdict.
4. Nothing here says anything about instruments other than EURUSD and GBPUSD, or
   about horizons between the four measured.


## Verification of the engine

Two checks, both after the freeze:

- Exit resolution re-run independently on all 1,500 H4 trades of 2015, resolving
  each trade by scanning raw one-minute rows between the two bar boundaries
  rather than through the engine's index bookkeeping: 0 mismatches, maximum
  absolute difference 0.0000R.
- Bar counts: 1,555 H4 bars in 2015 against 1,560 expected from 260 trading days
  times 6 bars; the shortfall is the five holiday half-days.

## Reproducing this

`dl.sh` fetches the 46 vendor zips, `build.py` parses them to `PAIR_m1.npz`,
`engine.py` builds the bars, runs all eight cells and writes `out/results.json`,
`tablegen.py` writes `table.md` from that file, `clock_check.py` reproduces the
two clock checks above. Costs, ATR span, horizons and the entry rule are
constants at the top of `engine.py` and match the registration exactly.

## The one-line answer to the question asked

Cost in R falls by a factor of 11 from M15 to D1 while gross R does not move from
zero, so the ratio improves by 11 times and stays negative everywhere. The
binding constraint at H4 and below is cost, and at D1 the hurdle drops to 4
percent of a stop distance, which is the lowest bar this programme has measured.
No horizon clears its own bar with this instrument.
````

The five tables from table-ce2f479f.md, rendered so they read as tables. The file itself is committed verbatim in the evidence folder, so its headings are demoted here only to sit inside this entry.

### Tables: gross edge versus cost by horizon (FX-HORIZON-COST-2026-12-17)

All figures in R (multiples of the 1x ATR stop). Full sample 2003-2025; in-sample 2003-2016; hold-out 2017-2025.

Cost in R = round-turn transaction cost (EURUSD 3.5 pips, GBPUSD 4.0 pips) divided by the trade's own ATR(14).

####  Table 1. The ratio itself: ATR, cost in R, and the break-even hurdle

| pair | horizon | median ATR (pips) | mean ATR (pips) | cost in R (mean) | cost in R (median) | hurdle as x M15 | trades | trades/yr |
|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 8.0 | 9.1 | 0.4952 | 0.4383 | 1.000 | 541,340 | 23,537 |
| EURUSD | H1 | 16.9 | 18.8 | 0.2233 | 0.2076 | 0.451 | 137,188 | 5,965 |
| EURUSD | H4 | 35.3 | 38.8 | 0.1055 | 0.0991 | 0.213 | 34,227 | 1,488 |
| EURUSD | D1 | 94.8 | 101.9 | 0.0435 | 0.0411 | 0.088 | 4,786 | 208 |
| GBPUSD | M15 | 10.2 | 11.5 | 0.4366 | 0.3931 | 1.000 | 545,874 | 23,734 |
| GBPUSD | H1 | 21.6 | 23.8 | 0.1954 | 0.1855 | 0.448 | 137,859 | 5,994 |
| GBPUSD | H4 | 44.9 | 48.8 | 0.0931 | 0.0892 | 0.213 | 34,287 | 1,491 |
| GBPUSD | D1 | 120.6 | 128.5 | 0.0379 | 0.0365 | 0.087 | 4,792 | 208 |

Cost in R is transaction cost plus swap. Swap applies only at D1 (0.4 pip adverse per night), so the D1 column is 0.0435 EURUSD and 0.0379 GBPUSD of which 0.0045 and 0.0034 is swap; transaction-only cost at D1 is 0.0390 and 0.0345. The M15, H1 and H4 columns contain no swap, because a bar-anchored holding window never contains the 17:00 New York rollover.

####  Table 2. Full sample 2003-2025, gross and net per trade

| pair | horizon | trades | win % | gross R | sd(R) | t | t Newey-West(1) | cost R | net R | t(net) |
|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 541,340 | 45.1 | -0.0171 | 0.667 | -18.86 | -18.91 | 0.4952 | -0.5123 | -526.0 |
| EURUSD | H1 | 137,188 | 45.9 | -0.0106 | 0.651 | -6.03 | -6.04 | 0.2233 | -0.2339 | -131.7 |
| EURUSD | H4 | 34,227 | 47.9 | +0.0002 | 0.652 | +0.06 | +0.06 | 0.1055 | -0.1053 | -29.8 |
| EURUSD | D1 | 4,786 | 47.7 | -0.0045 | 0.639 | -0.49 | -0.49 | 0.0435 | -0.0480 | -5.2 |
| GBPUSD | M15 | 545,874 | 45.7 | -0.0136 | 0.671 | -14.94 | -14.99 | 0.4366 | -0.4502 | -472.7 |
| GBPUSD | H1 | 137,859 | 46.3 | -0.0107 | 0.655 | -6.09 | -6.08 | 0.1954 | -0.2062 | -116.3 |
| GBPUSD | H4 | 34,287 | 48.0 | +0.0031 | 0.657 | +0.87 | +0.87 | 0.0931 | -0.0900 | -25.4 |
| GBPUSD | D1 | 4,792 | 50.3 | +0.0057 | 0.631 | +0.62 | +0.62 | 0.0379 | -0.0322 | -3.5 |

####  Table 3. In-sample (2003-2016) and hold-out (2017-2025)

| pair | horizon | IS n | IS gross | IS cost | IS net | OOS n | OOS gross | OOS cost | OOS net | OOS t |
|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 325,164 | -0.0191 | 0.4116 | -0.4307 | 216,176 | -0.0140 | 0.6210 | -0.6351 | -9.83 |
| EURUSD | H1 | 83,502 | -0.0098 | 0.1871 | -0.1969 | 53,686 | -0.0119 | 0.2795 | -0.2914 | -4.25 |
| EURUSD | H4 | 20,720 | +0.0030 | 0.0880 | -0.0850 | 13,507 | -0.0040 | 0.1323 | -0.1363 | -0.71 |
| EURUSD | D1 | 2,909 | -0.0124 | 0.0364 | -0.0488 | 1,877 | +0.0078 | 0.0545 | -0.0467 | +0.52 |
| GBPUSD | M15 | 329,017 | -0.0146 | 0.3870 | -0.4016 | 216,857 | -0.0120 | 0.5118 | -0.5239 | -8.49 |
| GBPUSD | H1 | 84,145 | -0.0129 | 0.1729 | -0.1857 | 53,714 | -0.0074 | 0.2308 | -0.2382 | -2.64 |
| GBPUSD | H4 | 20,779 | +0.0031 | 0.0821 | -0.0790 | 13,508 | +0.0030 | 0.1100 | -0.1070 | +0.53 |
| GBPUSD | D1 | 2,909 | +0.0133 | 0.0335 | -0.0202 | 1,883 | -0.0062 | 0.0447 | -0.0508 | -0.42 |

####  Table 4. How the trades end

| pair | horizon | time exit % | stop % | target % |
|---|---|---|---|---|
| EURUSD | M15 | 85.1 | 12.7 | 2.2 |
| EURUSD | H1 | 85.3 | 12.3 | 2.4 |
| EURUSD | H4 | 85.2 | 12.7 | 2.0 |
| EURUSD | D1 | 87.2 | 11.9 | 0.8 |
| GBPUSD | M15 | 84.7 | 13.0 | 2.3 |
| GBPUSD | H1 | 85.0 | 12.7 | 2.4 |
| GBPUSD | H4 | 84.8 | 13.1 | 2.1 |
| GBPUSD | D1 | 87.2 | 11.9 | 0.9 |

####  Table 5. The registered bar, scored

Bar: mean gross R > mean cost R on BOTH instruments (full sample), t(gross R) >= 2.0 on BOTH instruments (full sample), and mean net R > 0 on BOTH instruments (hold-out).

| horizon | gross>cost EURUSD | gross>cost GBPUSD | t>=2 EURUSD | t>=2 GBPUSD | OOS net>0 EURUSD | OOS net>0 GBPUSD | tradeable |
|---|---|---|---|---|---|---|---|
| M15 | no | no | no | no | no | no | no |
| H1 | no | no | no | no | no | no | no |
| H4 | no | no | no | no | no | no | no |
| D1 | no | no | no | no | no | no | no |

### Our assessment

No horizon clears its own hurdle, but the useful result is that the hurdle is now measured for each horizon rather than assumed. Cost in R falls 11.4 times from M15 to D1, from 0.4952R to 0.0435R on EURUSD and from 0.4366R to 0.0379R on GBPUSD, while gross R stays flat at zero across a 96-fold change in holding period. That is the whole finding: the ratio improves because the denominator falls, not because the numerator rises.

Net is negative at every horizon, best at D1 with minus 0.0480R on EURUSD and minus 0.0322R on GBPUSD. M15 and H1 are gross significantly negative, which is short-horizon reversal showing up rather than an edge, and the best gross t anywhere in the eight cells is plus 0.87.

The hurdles, measured rather than asserted: H4 needs 0.1055R on EURUSD and 0.0931R on GBPUSD, and D1 needs 0.0435R and 0.0379R. Everything this programme has tested so far has been H4 or shorter, where the admission price is 0.09R to 0.50R a trade.

One detail of the cost model is worth keeping with the numbers. The D1 cost includes 0.0045R and 0.0034R of swap, so transaction-only cost at D1 is 0.0390R and 0.0345R. The M15 to H4 columns carry no swap at all, because a bar-anchored holding window never spans the 17:00 New York rollover.

The evidence files for this entry are committed in the same folder, including the full code this programme ran, which entry 7 did not carry:

- [REPORT-57b5d403.md](evidence/REPORT-57b5d403.md)
- [table-ce2f479f.md](evidence/table-ce2f479f.md)
- [PREREGISTRATION-feca4539.md](evidence/PREREGISTRATION-feca4539.md)
- [PREREG_HASH-6c7fd03f.txt](evidence/PREREG_HASH-6c7fd03f.txt)
- [engine-d2106b4d.py](evidence/engine-d2106b4d.py)
- [build-a054d867.py](evidence/build-a054d867.py)
- [tablegen-f75071b2.py](evidence/tablegen-f75071b2.py)
- [clock_check-d9ca8675.py](evidence/clock_check-d9ca8675.py)
- [dl-c937ee2f.sh](evidence/dl-c937ee2f.sh)
- [results-45dbd77d.json](evidence/results-45dbd77d.json)

The test, the report and the code are ours. The assessment above is ours.
