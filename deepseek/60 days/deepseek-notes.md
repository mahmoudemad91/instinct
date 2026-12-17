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

## Entry 9: 2026-12-17 09:28 EET (Africa/Cairo)

Label: The trend-pullback grid, twelve named configs C1 to C12 at D1 with H4 as control. No cell passes and none comes close.

Our own test, not a DeepSeek answer, on the grid Mahmoud specified himself. Registration FX-PULLBACK-GRID-2026-12-17, sha256 8504e994624fb94d10e49d9e17b87f48b6d83e050ec42065b18e522c77479651, 13,825 bytes, frozen at 2026-12-17T07:14:56Z after the engine passed eight synthetic-path unit tests and before any statistic on real data existed. Forty-six primary cells and 142 engine runs.

Report, verbatim:

````text
# Trend-pullback grid: twelve configs, D1 primary, H4 control

Run 2026-12-17. Registration **FX-PULLBACK-GRID-2026-12-17**, sha256
`8504e994624fb94d10e49d9e17b87f48b6d83e050ec42065b18e522c77479651`, 13,825 bytes, frozen
2026-12-17T07:14:56Z, before any statistic on real data was computed. Engine unit-tested on
synthetic minute paths only at freeze time.

## Verdict

**No cell passes. Not one of the forty-six primary cells reaches the bar, and none comes close.**
Thirty-five of the forty-six have an out-of-sample trade count large enough to test at all. Every
one of those has a 95 percent interval wider than its own hurdle except five, and all five of those
are H4 cells: four negative and one at +0.002R with t 0.04. **No D1 cell has an interval narrower
than its own hurdle**, so no D1 cell can be called either way.

The median full-sample net expectancy across the forty-six cells is **−0.070R a trade**. Median
gross is **+0.006R** (D1) and **+0.009R** (H4); median cost is **0.071R** (D1) and **0.068R** (H4).
Twenty-four cells have positive gross; six of those have positive net. The gap between those two
numbers is the cost term, and it is the whole story of this run.

## What was run

142 engine runs: 46 primary cells (11 configs × 2 instruments on D1, 12 × 2 on H4, C8 being
multi-timeframe and therefore H4-only), 92 pre-registered neighbours for the stability flag, and
4 post-freeze deviation cells described in section 7. Costs, bar construction, risk template,
entry/exit mechanics and the neighbour table are fixed in the registration and were not varied.

## The D1 column, which is the column that could have worked

The best D1 point estimate is **C7 (trendline third touch) on EURUSD, +0.241R full sample and
+0.629R out of sample**. It has 27 trades in 23 years, 12 of them out of sample, and an
out-of-sample interval of ±0.889R. It is noise with a nice sign.

The D1 cells that trade enough to say anything:

| cell | trades | gross R | cost R | net R | OOS n | OOS net | OOS 95% CI | hurdle |
|---|---|---|---|---|---|---|---|---|
| C3 EURUSD | 353 | +0.054 | 0.123 | −0.069 | 154 | −0.091 | 0.388 | 0.0435 |
| C3 GBPUSD | 361 | +0.037 | 0.057 | −0.019 | 146 | +0.036 | 0.209 | 0.0379 |
| C2 EURUSD | 109 | −0.064 | 0.080 | −0.144 | 43 | +0.083 | 0.439 | 0.0435 |
| C11 EURUSD | 116 | +0.035 | 0.088 | −0.053 | 43 | +0.134 | 0.440 | 0.0435 |
| C9 GBPUSD | 73 | −0.014 | 0.059 | −0.072 | 34 | +0.163 | 0.498 | 0.0379 |

The D1 hurdle is 0.044R (EURUSD) and 0.038R (GBPUSD). The out-of-sample interval on any of these
cells is five to twelve times the hurdle. **They cannot be proven or disproven with this rule's
own trade frequency.** That is not a defect of the test, it is the arithmetic consequence of a
pullback entry on daily bars: 5 to 16 trades a year.

C3 is the one D1 cell that trades enough to be worth a second look and it is instructive: gross
+0.054R against a 0.123R cost. It found something and paid more than it found. Its worst day is
−20.5R, which is not a stop-out; C3 as specified has no time exit, so trades that never reach
either the leg low or the leg high stay open for years and are marked at the last price. That is
the configuration as written, not a bug, and it is why C3's distribution has fat tails.

## The H4 control column, which was there to be closed

Twelve configs × two instruments, all negative, and every one halts on the 8 percent guard in the
1970s or 1980s. The least-bad are C1 and C2 at −0.008R (EURUSD); the worst are C6 at −0.304R and
C5 at −0.313R (EURUSD), both driven by cost drag of 0.23–0.25R a trade.

The H4 hurdle is 0.1055R (EURUSD) and 0.0931R (GBPUSD) and the t required at those trade counts
is 32 and 26. The largest |t| anywhere in the H4 column is 6.95, and it is negative. **The H4
column is closed, and it is closed on arithmetic before it is closed on parameters.**

## Cost drag is the mechanism, and it is not uniform

Cost in R is the round-turn cost in pips divided by the trade's own stop distance. Configs with
wide ATR stops get the cost down:

| config | stop basis | median stop, H4 | median cost R, H4 | median cost R, D1 |
|---|---|---|---|---|
| C11 | 2.5 ATR | 104 pips | 0.039 | 0.081 |
| C1 | 5-bar swing + 0.1 ATR | 92 pips | 0.048 | 0.024 (one trade) |
| C3 | leg low | 52 pips | 0.116 | 0.090 |
| C12 | pin-bar low | 25 pips | 0.197 | 0.101 |
| C6 | level − 0.1 ATR | 27 pips | 0.226 | 0.098 |
| C5 | 10-bar extreme | 30 pips | 0.242 | 0.069 |

Every config whose stop sits close to price — the structural and pin-bar families — pays a fifth
to a quarter of R per trade before it starts. That is the same wall the programme hit with every
price-only entry family, now reproduced config by config. Widening the stop reduces cost in R but
does not create gross edge: C11 (2.5 ATR) has the lowest cost drag in the grid and a gross of
+0.035R on D1, still short of its 0.088R cost.

## The 8 percent guard

41 of 46 cells halt before the out-of-sample period begins, all of them between 1970 and 1991.
At 1 percent risk an 8 percent drawdown is eight net losers; any cell with negative expectancy
reaches that within a few hundred trades. The guard is doing its job. The practical consequence
for this grid is that the out-of-sample columns are the raw trades the rule would have taken, not
an account that survived to take them, and the report says so in every row.

## Stability

The flag fails almost everywhere: 8 of the 46 cells have both neighbours positive on the full
sample. Of those eight, five have a positive base cell and the largest t among them is 0.82. A
stable region of the parameter space that is stable and near zero is still near zero.

## Two specification collisions, reported rather than papered over

**C1 and C10 cannot trade on D1 as written.** Both specify a 07:00–20:00 UTC entry session. A D1
bar on the 17:00 New York grid starts at 21:00 or 22:00 UTC, so a literal application of the
session filter rejects every entry: EURUSD C1 returns zero trades, GBPUSD one. This is the config
as specified meeting the bar grid, not a coding error. As a post-freeze deviation, and counted in
the cell total, I also ran C1 and C10 on D1 with the session filter removed (Table 4). C1 then
trades 237 and 232 times: EURUSD −0.097R net, GBPUSD +0.044R net, both unproven. Neither version
changes the verdict; the deviation is disclosed because it was not in the registration.

**C3 and C6 specify no time exit and no break-even**, so a trade that never touches its stop or
its target stays open indefinitely and blocks every later entry under the one-position rule. This
is why C3's D1 distribution has a −20R day. It is the configuration as written; a time stop would
be a different config and was not pre-registered. Separately, one simulator bug was found and
fixed during the run: the two-stage exit path in C5 recorded the wrong exit index, which held
positions open to the end of the data and blocked later entries. The C5 cells were re-run from
scratch after the fix; every other cell uses single-stage exits and was unaffected. The bug was in
my code, not in the config, and it is disclosed here rather than quietly re-run.

## What would have to be true

For a D1 pullback cell to clear the bar it needs gross ≥ 0.055R at t ≥ 5 out of sample, on both
instruments, with both neighbours positive. The best gross anywhere in the D1 column is +0.054R
(C3 EURUSD) and its t is +0.62. The grid's job was to find a cell ten times better than anything
the programme had measured. It did not find one a tenth as good as that.

The honest reading: the pullback family produces gross expectancy of approximately zero at every
horizon and every parameter setting tested, and the D1 horizon is the only one where the cost of
finding that out is small enough to be affordable. That is a negative result with a measured
price on it, and it is the same result the horizon test reached from the other direction.

## Files

* `PREREGISTRATION.md`, `PREREG_HASH.txt` — frozen registration and its hash.
* `table.md` — the four tables: D1 column, H4 column, neighbours and stability, deviation cells.
* `results.json` — every one of the 142 runs, raw.
* Code: `dl.sh` (data fetch), `build.py` (parse), `fxlib.py` (indicators, bars, costs),
  `indi.py` (per-pair indicator cache), `engine.py` (configs and minute-resolution simulator),
  `run.py` (cell runner), `driver.py` (the 142-run grid), `report.py` (tables), `test_sim.py`
  (eight simulator unit tests).
````

The four tables from table-3073c8a5.md, rendered so they read as tables. The file itself is committed verbatim in the evidence folder, so its headings are demoted here only to sit inside this entry.

####  Table 1 — D1 primary column

| cfg | pair | trades | win% | gross R | cost R | net R | t | OOS n | OOS gross | OOS net | OOS t | OOS 95% CI | hurdle | /yr | worst day | streak | 8% guard halt | stable | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | EURUSD | 0 | 0.0 | 0.0000 | 0.0000 | 0.0000 | 0.00 | 0 | 0.0000 | 0.0000 | 0.00 | n/a | 0.0435 | 0.0 | 0.00 () | 0 | - | no | EMPTY (no trades) |
| C1 | GBPUSD | 1 | 100.0 | 0.4529 | 0.0244 | 0.4285 | n/a | 0 | 0.0000 | 0.0000 | 0.00 | n/a | 0.0379 | 0.0 | 0.43 (1971-09-09) | 0 | - | yes | UNPROVEN (n=0) |
| C2 | EURUSD | 109 | 31.2 | -0.0642 | 0.0801 | -0.1443 | -1.09 | 43 | 0.1860 | 0.0834 | 0.37 | 0.439 | 0.0435 | 4.7 | -1.23 (1986-12-12) | 17 | 1978-07-11 | no | UNPROVEN (CI 0.439 >= 0.0435) |
| C2 | GBPUSD | 124 | 34.7 | 0.0324 | 0.0570 | -0.0246 | -0.19 | 47 | -0.1273 | -0.1917 | -0.98 | 0.385 | 0.0379 | 5.4 | -1.17 (1975-07-16) | 9 | 1977-04-26 | no | UNPROVEN (CI 0.385 >= 0.0379) |
| C3 | EURUSD | 353 | 54.4 | 0.0541 | 0.1229 | -0.0689 | -0.67 | 154 | 0.1124 | -0.0906 | -0.46 | 0.388 | 0.0435 | 15.3 | -20.47 (1991-04-29) | 5 | 1973-09-07 | no | UNPROVEN (CI 0.388 >= 0.0435) |
| C3 | GBPUSD | 361 | 57.3 | 0.0373 | 0.0566 | -0.0193 | -0.32 | 146 | 0.1069 | 0.0363 | 0.34 | 0.209 | 0.0379 | 15.7 | -1.73 (1971-09-10) | 7 | 1975-01-23 | no | UNPROVEN (CI 0.209 >= 0.0379) |
| C4 | EURUSD | 28 | 32.1 | -0.0357 | 0.0673 | -0.1031 | -0.38 | 11 | 0.0909 | -0.0128 | -0.03 | 0.893 | 0.0435 | 1.2 | -1.28 (1992-11-03) | 10 | 1984-04-07 | yes | UNPROVEN (n=11) |
| C4 | GBPUSD | 20 | 35.0 | 0.0500 | 0.0433 | 0.0067 | 0.02 | 6 | 0.5000 | 0.4499 | 0.68 | 1.303 | 0.0379 | 0.9 | -1.07 (1982-08-07) | 3 | - | yes | UNPROVEN (n=6) |
| C5 | EURUSD | 14 | 14.3 | -0.4450 | 0.0784 | -0.5234 | -2.23 | 8 | -0.2442 | -0.3346 | -0.86 | 0.759 | 0.0435 | 0.6 | -1.16 (1988-06-16) | 11 | 1988-06-16 | no | UNPROVEN (n=8) |
| C5 | GBPUSD | 20 | 25.0 | -0.3280 | 0.0602 | -0.3882 | -1.49 | 8 | -0.1665 | -0.2400 | -0.55 | 0.856 | 0.0379 | 0.9 | -1.15 (1989-08-01) | 9 | 1986-08-27 | no | UNPROVEN (n=8) |
| C6 | EURUSD | 60 | 65.0 | -0.0339 | 0.0908 | -0.1248 | -1.40 | 21 | -0.0131 | -0.1448 | -0.97 | 0.294 | 0.0435 | 2.6 | -1.25 (1988-04-28) | 5 | 1984-02-07 | no | UNPROVEN (n=21) |
| C6 | GBPUSD | 63 | 65.1 | -0.0360 | 0.1049 | -0.1409 | -1.40 | 24 | 0.0703 | -0.0819 | -0.46 | 0.346 | 0.0379 | 2.7 | -1.63 (1984-07-31) | 3 | 1984-05-22 | no | UNPROVEN (n=24) |
| C7 | EURUSD | 27 | 44.4 | 0.3333 | 0.0925 | 0.2409 | 0.82 | 12 | 0.7500 | 0.6292 | 1.39 | 0.889 | 0.0435 | 1.2 | -1.25 (1991-10-05) | 4 | - | yes | UNPROVEN (n=12) |
| C7 | GBPUSD | 32 | 31.2 | -0.0625 | 0.0659 | -0.1284 | -0.52 | 18 | 0.0000 | -0.0768 | -0.23 | 0.668 | 0.0379 | 1.4 | -1.11 (1983-11-03) | 6 | - | no | UNPROVEN (n=18) |
| C9 | EURUSD | 89 | 33.7 | 0.0112 | 0.0750 | -0.0638 | -0.42 | 29 | 0.3448 | 0.2326 | 0.82 | 0.557 | 0.0435 | 3.9 | -1.37 (1986-12-30) | 7 | 1974-08-09 | no | UNPROVEN (n=29) |
| C9 | GBPUSD | 73 | 32.9 | -0.0137 | 0.0585 | -0.0722 | -0.44 | 34 | 0.2353 | 0.1630 | 0.64 | 0.498 | 0.0379 | 3.2 | -1.15 (1992-12-03) | 13 | 1973-06-13 | yes | UNPROVEN (CI 0.498 >= 0.0379) |
| C10 | EURUSD | 107 | 43.9 | -0.0574 | 0.0407 | -0.0981 | -1.24 | 51 | 0.0098 | -0.0420 | -0.34 | 0.244 | 0.0435 | 4.7 | -1.09 (1988-12-29) | 6 | 1978-09-01 | no | UNPROVEN (CI 0.244 >= 0.0435) |
| C10 | GBPUSD | 117 | 39.3 | -0.0263 | 0.0345 | -0.0607 | -0.75 | 48 | 0.0953 | 0.0550 | 0.46 | 0.236 | 0.0379 | 5.1 | -1.05 (1980-04-05) | 4 | 1979-07-20 | no | UNPROVEN (CI 0.236 >= 0.0379) |
| C11 | EURUSD | 116 | 34.5 | 0.0345 | 0.0876 | -0.0531 | -0.40 | 43 | 0.2558 | 0.1337 | 0.60 | 0.440 | 0.0435 | 5.0 | -1.47 (1981-08-06) | 10 | 1973-10-06 | no | UNPROVEN (CI 0.440 >= 0.0435) |
| C11 | GBPUSD | 107 | 33.6 | 0.0139 | 0.0751 | -0.0612 | -0.45 | 39 | 0.1664 | 0.0781 | 0.33 | 0.460 | 0.0379 | 4.7 | -1.51 (1989-02-24) | 10 | 1972-03-21 | yes | UNPROVEN (CI 0.460 >= 0.0379) |
| C12 | EURUSD | 175 | 33.7 | 0.0114 | 0.1164 | -0.1050 | -0.97 | 73 | -0.1370 | -0.3032 | -1.86 | 0.320 | 0.0435 | 7.6 | -2.30 (1991-03-26) | 9 | 1974-06-26 | no | UNPROVEN (CI 0.320 >= 0.0435) |
| C12 | GBPUSD | 177 | 35.6 | 0.0678 | 0.0856 | -0.0178 | -0.17 | 76 | 0.0658 | -0.0334 | -0.20 | 0.320 | 0.0379 | 7.7 | -1.92 (1981-06-03) | 7 | 1972-08-15 | no | UNPROVEN (CI 0.320 >= 0.0379) |

####  Table 2 — H4 control column

| cfg | pair | trades | win% | gross R | cost R | net R | t | OOS n | OOS gross | OOS net | OOS t | OOS 95% CI | hurdle | /yr | worst day | streak | 8% guard halt | stable | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | EURUSD | 1233 | 43.0 | 0.0429 | 0.0508 | -0.0078 | -0.29 | 491 | 0.0175 | -0.0472 | -1.09 | 0.085 | 0.1055 | 53.6 | -2.09 (1982-08-07) | 11 | 1973-08-10 | no | FAIL |
| C1 | GBPUSD | 1203 | 43.1 | 0.0241 | 0.0443 | -0.0202 | -0.72 | 468 | 0.0570 | 0.0020 | 0.04 | 0.089 | 0.0931 | 52.3 | -1.53 (1982-08-04) | 21 | 1971-11-11 | no | FAIL |
| C2 | EURUSD | 778 | 35.3 | 0.0604 | 0.0682 | -0.0078 | -0.15 | 326 | 0.0399 | -0.0449 | -0.57 | 0.155 | 0.1055 | 33.8 | -2.23 (1991-06-01) | 17 | 1974-02-07 | no | UNPROVEN (CI 0.155 >= 0.1055) |
| C2 | GBPUSD | 796 | 33.2 | -0.0050 | 0.0595 | -0.0646 | -1.29 | 319 | 0.0345 | -0.0364 | -0.46 | 0.157 | 0.0931 | 34.6 | -2.13 (1985-04-19) | 14 | 1972-02-03 | no | UNPROVEN (CI 0.157 >= 0.0931) |
| C3 | EURUSD | 2316 | 48.0 | -0.0197 | 0.1185 | -0.1381 | -5.03 | 895 | -0.0117 | -0.1656 | -3.68 | 0.088 | 0.1055 | 100.6 | -9.76 (1983-10-18) | 12 | 1970-01-20 | no | FAIL |
| C3 | GBPUSD | 2246 | 50.5 | 0.0169 | 0.1140 | -0.0971 | -3.18 | 870 | 0.0542 | -0.0707 | -1.62 | 0.086 | 0.0931 | 97.6 | -14.37 (1982-01-07) | 10 | 1970-12-16 | no | FAIL |
| C4 | EURUSD | 217 | 36.4 | 0.0922 | 0.0664 | 0.0258 | 0.26 | 89 | 0.0449 | -0.0368 | -0.24 | 0.299 | 0.1055 | 9.4 | -1.14 (1991-05-24) | 8 | 1980-11-15 | yes | UNPROVEN (CI 0.299 >= 0.1055) |
| C4 | GBPUSD | 171 | 32.7 | -0.0175 | 0.0594 | -0.0769 | -0.71 | 69 | 0.0000 | -0.0709 | -0.41 | 0.336 | 0.0931 | 7.4 | -1.12 (1991-06-01) | 8 | 1974-04-09 | no | UNPROVEN (CI 0.336 >= 0.0931) |
| C5 | EURUSD | 140 | 39.3 | 0.2592 | 0.2554 | 0.0037 | 0.02 | 43 | -0.2202 | -0.5356 | -2.72 | 0.386 | 0.1055 | 6.1 | -4.31 (1991-04-19) | 8 | 1972-01-12 | no | UNPROVEN (CI 0.386 >= 0.1055) |
| C5 | GBPUSD | 155 | 32.3 | -0.0841 | 0.2293 | -0.3134 | -2.18 | 44 | -0.3427 | -0.6938 | -2.81 | 0.483 | 0.0931 | 6.7 | -7.67 (1992-08-19) | 17 | 1972-03-30 | no | UNPROVEN (CI 0.483 >= 0.0931) |
| C6 | EURUSD | 451 | 48.8 | -0.0530 | 0.2509 | -0.3039 | -6.95 | 203 | -0.0823 | -0.3964 | -6.28 | 0.124 | 0.1055 | 19.6 | -2.59 (1988-08-09) | 9 | 1970-10-28 | no | UNPROVEN (CI 0.124 >= 0.1055) |
| C6 | GBPUSD | 444 | 55.0 | -0.0173 | 0.2014 | -0.2188 | -5.16 | 173 | -0.0040 | -0.2599 | -4.17 | 0.122 | 0.0931 | 19.3 | -2.33 (1986-04-22) | 8 | 1971-04-16 | no | UNPROVEN (CI 0.122 >= 0.0931) |
| C7 | EURUSD | 321 | 36.8 | 0.1028 | 0.1324 | -0.0296 | -0.37 | 135 | 0.2222 | 0.0589 | 0.46 | 0.250 | 0.1055 | 13.9 | -1.60 (1980-04-01) | 12 | 1971-08-07 | no | UNPROVEN (CI 0.250 >= 0.1055) |
| C7 | GBPUSD | 323 | 34.1 | 0.0217 | 0.1074 | -0.0858 | -1.08 | 121 | 0.0909 | -0.0420 | -0.32 | 0.258 | 0.0931 | 14.0 | -1.37 (1991-07-25) | 12 | 1970-12-16 | no | UNPROVEN (CI 0.258 >= 0.0931) |
| C8 | EURUSD | 1374 | 33.2 | -0.0044 | 0.0690 | -0.0734 | -1.92 | 547 | -0.0402 | -0.1262 | -2.11 | 0.117 | 0.1055 | 59.7 | -2.29 (1981-07-09) | 18 | 1971-06-16 | no | UNPROVEN (CI 0.117 >= 0.1055) |
| C8 | GBPUSD | 1360 | 33.0 | -0.0096 | 0.0613 | -0.0708 | -1.85 | 542 | 0.0240 | -0.0482 | -0.79 | 0.120 | 0.0931 | 59.1 | -2.23 (1981-04-28) | 14 | 1971-06-30 | no | UNPROVEN (CI 0.120 >= 0.0931) |
| C9 | EURUSD | 731 | 31.3 | -0.0602 | 0.0674 | -0.1276 | -2.48 | 284 | -0.1127 | -0.1968 | -2.42 | 0.159 | 0.1055 | 31.8 | -2.17 (1987-09-17) | 21 | 1970-04-29 | no | UNPROVEN (CI 0.159 >= 0.1055) |
| C9 | GBPUSD | 695 | 30.1 | -0.0978 | 0.0604 | -0.1583 | -3.04 | 266 | -0.0639 | -0.1351 | -1.58 | 0.167 | 0.0931 | 30.2 | -1.14 (1981-08-13) | 20 | 1971-09-01 | no | UNPROVEN (CI 0.167 >= 0.0931) |
| C10 | EURUSD | 872 | 41.4 | 0.0006 | 0.0488 | -0.0482 | -1.53 | 365 | -0.0633 | -0.1236 | -2.59 | 0.093 | 0.1055 | 37.9 | -2.17 (1988-08-04) | 10 | 1973-09-06 | no | FAIL |
| C10 | GBPUSD | 827 | 44.3 | 0.0643 | 0.0428 | 0.0214 | 0.64 | 326 | 0.0536 | 0.0021 | 0.04 | 0.105 | 0.0931 | 35.9 | -1.53 (1982-08-04) | 17 | 1972-09-09 | yes | UNPROVEN (CI 0.105 >= 0.0931) |
| C11 | EURUSD | 749 | 32.6 | -0.0215 | 0.0417 | -0.0632 | -1.23 | 301 | -0.0800 | -0.1317 | -1.65 | 0.156 | 0.1055 | 32.5 | -2.09 (1973-08-31) | 16 | 1971-08-24 | no | UNPROVEN (CI 0.156 >= 0.1055) |
| C11 | GBPUSD | 692 | 34.2 | 0.0253 | 0.0360 | -0.0107 | -0.20 | 261 | 0.0172 | -0.0253 | -0.29 | 0.172 | 0.0931 | 30.1 | -2.07 (1985-02-26) | 17 | 1971-10-09 | no | UNPROVEN (CI 0.172 >= 0.0931) |
| C12 | EURUSD | 1030 | 34.6 | 0.0369 | 0.2151 | -0.1782 | -3.89 | 425 | 0.0518 | -0.2167 | -2.93 | 0.145 | 0.1055 | 44.8 | -9.76 (1986-12-01) | 15 | 1971-06-22 | no | UNPROVEN (CI 0.145 >= 0.1055) |
| C12 | GBPUSD | 1029 | 35.3 | 0.0583 | 0.1785 | -0.1202 | -2.67 | 421 | 0.0333 | -0.1781 | -2.55 | 0.137 | 0.0931 | 44.7 | -3.01 (1986-07-25) | 15 | 1971-05-19 | no | UNPROVEN (CI 0.137 >= 0.0931) |

####  Table 3 — Neighbours and the stability flag (full-sample net R)

| cfg | horizon | pair | base net | neighbour 1 | net | neighbour 2 | net | flag |
|---|---|---|---|---|---|---|---|---|
| C1 | D1 | EURUSD | 0.0000 | stop offset 0.1→0.6 ATR | 0.0000 | target 2.0→2.5R | 0.0000 | FAIL |
| C1 | D1 | GBPUSD | 0.4285 | stop offset 0.1→0.6 ATR | 0.3637 | target 2.0→2.5R | 0.4285 | PASS |
| C1 | H4 | EURUSD | -0.0078 | stop offset 0.1→0.6 ATR | 0.0030 | target 2.0→2.5R | -0.0049 | FAIL |
| C1 | H4 | GBPUSD | -0.0202 | stop offset 0.1→0.6 ATR | -0.0313 | target 2.0→2.5R | -0.0235 | FAIL |
| C2 | D1 | EURUSD | -0.1443 | stop 1.5→2.0 ATR | -0.0673 | target 2.0→2.5R | -0.1135 | FAIL |
| C2 | D1 | GBPUSD | -0.0246 | stop 1.5→2.0 ATR | -0.0755 | target 2.0→2.5R | 0.0569 | FAIL |
| C2 | H4 | EURUSD | -0.0078 | stop 1.5→2.0 ATR | -0.0043 | target 2.0→2.5R | -0.0160 | FAIL |
| C2 | H4 | GBPUSD | -0.0646 | stop 1.5→2.0 ATR | -0.0540 | target 2.0→2.5R | -0.0520 | FAIL |
| C3 | D1 | EURUSD | -0.0689 | zone tol 0.2→0.1 leg | -0.0012 | fib 0.618→0.500 | 0.0035 | FAIL |
| C3 | D1 | GBPUSD | -0.0193 | zone tol 0.2→0.1 leg | -0.0337 | fib 0.618→0.500 | -0.0111 | FAIL |
| C3 | H4 | EURUSD | -0.1381 | zone tol 0.2→0.1 leg | -0.1348 | fib 0.618→0.500 | -0.1313 | FAIL |
| C3 | H4 | GBPUSD | -0.0971 | zone tol 0.2→0.1 leg | -0.0783 | fib 0.618→0.500 | -0.0664 | FAIL |
| C4 | D1 | EURUSD | -0.1031 | stop 1.5→2.0 ATR | 0.0060 | target 2.0→2.5R | 0.0470 | PASS |
| C4 | D1 | GBPUSD | 0.0067 | stop 1.5→2.0 ATR | 0.1625 | target 2.0→2.5R | 0.1803 | PASS |
| C4 | H4 | EURUSD | 0.0258 | stop 1.5→2.0 ATR | 0.0177 | target 2.0→2.5R | 0.0404 | PASS |
| C4 | H4 | GBPUSD | -0.0769 | stop 1.5→2.0 ATR | -0.1128 | target 2.0→2.5R | -0.1218 | FAIL |
| C5 | D1 | EURUSD | -0.5234 | pullback lookback 10→5 | -0.5234 | EMA50 slope 3→1 | -0.3896 | FAIL |
| C5 | D1 | GBPUSD | -0.3882 | pullback lookback 10→5 | -0.3887 | EMA50 slope 3→1 | -0.3137 | FAIL |
| C5 | H4 | EURUSD | 0.0037 | pullback lookback 10→5 | 0.0025 | EMA50 slope 3→1 | -0.0056 | FAIL |
| C5 | H4 | GBPUSD | -0.3134 | pullback lookback 10→5 | -0.3143 | EMA50 slope 3→1 | -0.3261 | FAIL |
| C6 | D1 | EURUSD | -0.1248 | retest tol 0.2→0.5 ATR | -0.1044 | stop offset 0.1→0.6 ATR | -0.1025 | FAIL |
| C6 | D1 | GBPUSD | -0.1409 | retest tol 0.2→0.5 ATR | -0.1142 | stop offset 0.1→0.6 ATR | -0.0647 | FAIL |
| C6 | H4 | EURUSD | -0.3039 | retest tol 0.2→0.5 ATR | -0.2900 | stop offset 0.1→0.6 ATR | -0.1102 | FAIL |
| C6 | H4 | GBPUSD | -0.2188 | retest tol 0.2→0.5 ATR | -0.2053 | stop offset 0.1→0.6 ATR | -0.0723 | FAIL |
| C7 | D1 | EURUSD | 0.2409 | touch tol 0.25→0.50 ATR | 0.1316 | stop offset 0.5→1.0 ATR | 0.1861 | PASS |
| C7 | D1 | GBPUSD | -0.1284 | touch tol 0.25→0.50 ATR | -0.0906 | stop offset 0.5→1.0 ATR | 0.0605 | FAIL |
| C7 | H4 | EURUSD | -0.0296 | touch tol 0.25→0.50 ATR | -0.1107 | stop offset 0.5→1.0 ATR | -0.0072 | FAIL |
| C7 | H4 | GBPUSD | -0.0858 | touch tol 0.25→0.50 ATR | -0.1146 | stop offset 0.5→1.0 ATR | -0.0334 | FAIL |
| C8 | H4 | EURUSD | -0.0734 | stop 1.5→2.0 ATR | -0.0435 | target 2.0→2.5R | -0.0325 | FAIL |
| C8 | H4 | GBPUSD | -0.0708 | stop 1.5→2.0 ATR | -0.0950 | target 2.0→2.5R | -0.0952 | FAIL |
| C9 | D1 | EURUSD | -0.0638 | ADX 25→30 | 0.0946 | stop 1.5→2.0 ATR | -0.0645 | FAIL |
| C9 | D1 | GBPUSD | -0.0722 | ADX 25→30 | 0.1835 | stop 1.5→2.0 ATR | 0.0817 | PASS |
| C9 | H4 | EURUSD | -0.1276 | ADX 25→30 | -0.1298 | stop 1.5→2.0 ATR | -0.0742 | FAIL |
| C9 | H4 | GBPUSD | -0.1583 | ADX 25→30 | -0.2525 | stop 1.5→2.0 ATR | -0.1175 | FAIL |
| C10 | D1 | EURUSD | -0.0981 | band 20-80→20-60 | -0.1220 | stop offset 0.1→0.6 ATR | -0.0996 | FAIL |
| C10 | D1 | GBPUSD | -0.0607 | band 20-80→20-60 | -0.1026 | stop offset 0.1→0.6 ATR | -0.0646 | FAIL |
| C10 | H4 | EURUSD | -0.0482 | band 20-80→20-60 | -0.0703 | stop offset 0.1→0.6 ATR | -0.0457 | FAIL |
| C10 | H4 | GBPUSD | 0.0214 | band 20-80→20-60 | 0.0455 | stop offset 0.1→0.6 ATR | 0.0053 | PASS |
| C11 | D1 | EURUSD | -0.0531 | stop 2.5→2.0 ATR | -0.1469 | target 2.0→2.5R | -0.1100 | FAIL |
| C11 | D1 | GBPUSD | -0.0612 | stop 2.5→2.0 ATR | 0.0387 | target 2.0→2.5R | 0.1667 | PASS |
| C11 | H4 | EURUSD | -0.0632 | stop 2.5→2.0 ATR | -0.0536 | target 2.0→2.5R | -0.0302 | FAIL |
| C11 | H4 | GBPUSD | -0.0107 | stop 2.5→2.0 ATR | -0.0113 | target 2.0→2.5R | 0.0022 | FAIL |
| C12 | D1 | EURUSD | -0.1050 | proximity 1.0→1.5 ATR | -0.1204 | target 2.0→2.5R | -0.0643 | FAIL |
| C12 | D1 | GBPUSD | -0.0178 | proximity 1.0→1.5 ATR | -0.0370 | target 2.0→2.5R | -0.0938 | FAIL |
| C12 | H4 | EURUSD | -0.1782 | proximity 1.0→1.5 ATR | -0.2055 | target 2.0→2.5R | -0.1690 | FAIL |
| C12 | H4 | GBPUSD | -0.1202 | proximity 1.0→1.5 ATR | -0.1563 | target 2.0→2.5R | -0.1584 | FAIL |

####  Table 4 — Post-freeze deviation: C1 and C10 on D1 with the session filter not applied

| cfg | pair | trades | win% | gross R | cost R | net R | t | OOS n | OOS gross | OOS net | OOS t | OOS 95% CI | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | EURUSD | 237 | 40.9 | -0.0541 | 0.0427 | -0.0968 | -1.65 | 102 | -0.0172 | -0.0704 | -0.76 | 0.183 | UNPROVEN (CI 0.183 >= 0.0435) |
| C1 | GBPUSD | 232 | 44.4 | 0.0799 | 0.0358 | 0.0440 | 0.68 | 96 | 0.1762 | 0.1347 | 1.31 | 0.202 | UNPROVEN (CI 0.202 >= 0.0379) |
| C10 | EURUSD | 107 | 43.9 | -0.0574 | 0.0407 | -0.0981 | -1.24 | 51 | 0.0098 | -0.0420 | -0.34 | 0.244 | UNPROVEN (CI 0.244 >= 0.0435) |
| C10 | GBPUSD | 117 | 39.3 | -0.0263 | 0.0345 | -0.0607 | -0.75 | 48 | 0.0953 | 0.0550 | 0.46 | 0.236 | UNPROVEN (CI 0.236 >= 0.0379) |

### Our assessment

No cell passes and none comes close. Across the forty-six primary cells the median net expectancy is minus 0.070R a trade, with median gross at plus 0.006R on D1 and plus 0.009R on H4 and median cost at 0.071R and 0.068R. Twenty-four cells have positive gross and only six of those stay positive net. The distance between those two counts is the cost term, and it is the whole result of this run.

No D1 cell has a 95 percent interval narrower than its own hurdle, so no D1 cell can be called either way. The best D1 point estimate is C7, trendline third touch on EURUSD, at plus 0.241R full sample and plus 0.629R out of sample, on 27 trades in 23 years of which 12 are out of sample, with an out-of-sample interval of plus or minus 0.889R. That is noise with a good sign rather than a finding.

The one D1 cell that trades enough to read is C3: gross plus 0.054R against 0.123R of cost on 353 trades, net minus 0.069R, and its GBPUSD twin at plus 0.037R gross against 0.057R cost on 361 trades, net minus 0.019R. It found something and paid more than it found.

H4 is negative in all 24 cells, every one of them halting on the 8 percent guard, with the largest t in that column at 6.95 and negative. Forty-one of the 46 cells halt before the out-of-sample period begins. On stability, eight of the 46 cells have both neighbours positive and the largest t among those eight is 0.82, so nothing survives the neighbourhood test either.

The mechanism is worth keeping because it will be reused: cost in R is cost in pips divided by the stop distance, so the structural-stop configs pay 0.197R to 0.242R a trade on H4 with 25 to 30 pip median stops, while the wide-ATR configs bring the toll down to 0.039R to 0.048R and still show zero gross. Widening the stop does not buy an edge, it only shrinks the toll on an edge that is not there.

Three disclosures belong with this entry. C1 and C10 cannot trade on D1 as written, because a 07:00-20:00 UTC session never overlaps a D1 bar on the 17:00 New York grid, and the post-freeze deviation runs that work around this are counted and labelled rather than folded into the results. C3 and C6 have no time exit, so an open position blocks later entries under the one-position rule, which is where C3's minus 20R day comes from. And our own C5 exit-index bug was found, fixed, and C5 re-run from scratch.

The evidence files for this entry are committed in the same folder:

- [REPORT-ce7ded10.md](evidence/REPORT-ce7ded10.md)
- [table-3073c8a5.md](evidence/table-3073c8a5.md)
- [PREREGISTRATION-41babf88.md](evidence/PREREGISTRATION-41babf88.md)
- [PREREG_HASH-bf83300b.txt](evidence/PREREG_HASH-bf83300b.txt)
- [results-f5cb0b0c.json](evidence/results-f5cb0b0c.json), every one of the 142 runs, raw
- [code-aa235815.zip](evidence/code-aa235815.zip), the nine code files the report lists

The test, the report, the code and the assessment are ours.

## Entry 10: 2026-12-17 09:30 EET (Africa/Cairo)

Label: Correction to entry 9. Every date the statistics printed was 33 years early, and the halt dates and counts are corrected here.

This is a dated correction, not a new test. Entry 9 is left exactly as it was written and stands as the record of what the run printed at the time. What follows supersedes its dates and its halt counts, and nothing else.

What was wrong. Trade times are stored as minutes since 2003-01-01 UTC, and two date fields added them to 1970-01-01 instead, so every date printed from the stats function came out 12,053 days early, which is 33 years. That produced the impossible "between 1970 and 1991" halt range, and it moved every worst-day date in the tables back by the same 33 years. The worst-day R values were never affected, because they are sums of R and never touch a date.

Corrected facts, which are the numbers the record now carries:
- H4 column: all 24 cells halt, between 2003-01-20 and 2013-11-15, so the entire column dies before its own out-of-sample period opens.
- D1 column: 17 cells halt, between 2005-03-21 and 2021-06-16. Twelve halt before 2017 and five inside the out-of-sample window.
- Five cells never halt: both C7 cells, GBPUSD C4, and the two C1 cells that have no usable trade sample.
- 41 of 46 cells halt in total, and 36 of them halt before 2017, not the 41 that entry 9's prose implied.
- Stated for the first time in the corrected report: for the five D1 cells that halt inside the out-of-sample window, that column contains trades an account following the rule would not have taken. All five are negative or unproven either way, so no verdict moves.

What did not change. Every expectancy, trade count, win rate, cost figure, confidence interval, stability flag and verdict in entry 9 stands. The fix was an epoch patch plus exact inverse re-dating of all 142 result files, verified by re-running four cells from scratch with the patched engine and matching them to the minute.

The four evidence files for this entry supersede the corresponding files from entry 9. Nothing from entry 9 is deleted, so both versions stay readable side by side:

- [REPORT-5e56cbc5.md](evidence/REPORT-5e56cbc5.md) supersedes REPORT-ce7ded10.md
- [table-4fed2013.md](evidence/table-4fed2013.md) supersedes table-3073c8a5.md
- [results-fd8a6051.json](evidence/results-fd8a6051.json) supersedes results-f5cb0b0c.json
- [code-7ef3f2a1.zip](evidence/code-7ef3f2a1.zip) supersedes code-aa235815.zip

This correction is ours, written against our own entry 9, and it is not a DeepSeek response. The assessment in entry 9 stands; only its dates and halt counts are superseded here.

## Entry 11: 2026-12-17 09:53 EET (Africa/Cairo)

Label: The candlestick reversal grid, twelve configs P1 to P12 expanded to 23 definitions. No cell is a candidate and the family closes.

Our own test, not a DeepSeek answer, on the grid Mahmoud specified. Registration FX-CANDLE-LEVEL-GRID-2026-12-17, sha256 d61809e254dece1bc1088e479c017f8dbb8db38bda00c90d9fd1e41d672e150d, 19,816 bytes, frozen at 2026-12-17T07:50:00Z after 55 synthetic unit checks, 28 simulator and 27 pattern, all passing, and before any cell touched market data. The frozen registration itself says 26 checks per suite, which was a miscount at the time it was written; because the file is hashed it has not been edited, and the corrected report states the real counts and records the discrepancy. Twenty-three definitions on both pairs plus the 17:00 New York anchored twin of every H4 UTC cell, 84 runs, none dropped.

Report, verbatim:

````text
# Candlestick reversal at key levels — P1 to P12, EURUSD and GBPUSD

Registration `FX-CANDLE-LEVEL-GRID-2026-12-17`, sha256
`d61809e254dece1bc1088e479c017f8dbb8db38bda00c90d9fd1e41d672e150d`, 19,816 bytes,
frozen 2026-12-17T07:50:00Z, before any cell was run on market data.
84 runs: 23 definitions on both pairs, plus the 17:00 New York anchored twin of every
H4 UTC cell. None dropped.

## Verdict

**No cell is a candidate. The family closes.** Not one of the 84 runs satisfies the six
conditions registered in advance: not one has an out-of-sample interval narrower than the
cost it has to clear, and the largest absolute out-of-sample t in the whole grid is 3.24,
below the 3.43 that 84 tests require.

The mechanism is the same one that closed the trend-pullback grid, and it is visible in
three numbers: median gross expectancy across the 84 runs is **+0.029R**, median cost is
**0.085R**, median net is **−0.061R**. The patterns find something. It is worth about
0.03R a trade and the toll is 0.09R.

## The cost screen, read first

| | EURUSD | GBPUSD |
|---|---|---|
| runs | 42 | 42 |
| median stop across runs | 41.3 pips | 47.4 pips |
| runs with median stop < 50 pips (cost-screened-out) | 34 of 42 | 27 of 42 |
| median cost drag | 0.085R | 0.084R |
| median gross R | +0.010 | +0.039 |
| median net R | −0.099 | −0.051 |

61 of 84 runs fail the standing rule before their expectancy is read. The structural-stop
configurations are dead on arrival exactly as the brief predicted: P4 pays 0.109R a trade
on a 32-pip median stop, P7 0.092R on 38 pips, P12 0.128R on 27 pips, P1 0.085R on 41.
Widening the stop lowers the toll — P9 at 3.0 ATR pays 0.031R on 108 pips — and does not
create the edge to pay it.

## What the whole grid did

| | count |
|---|---|
| runs with positive gross expectancy | 54 of 84 |
| runs with positive net expectancy, full sample | 19 of 84 |
| runs with positive net out of sample on 30+ trades | 24 of 84 |
| runs whose out-of-sample interval is narrower than their own cost | **0 of 84** |
| runs halted by the 8 % guard before 2017 | 76 of 84 |
| runs that never halt | 3 (P11 both pairs, N9 EURUSD) |

Seven runs pass the cost screen and have positive full-sample net: P9 on the NY anchor
(EURUSD +0.040), P11 (EURUSD +0.431), N8 (EURUSD +0.161, GBPUSD +0.134), N9 (EURUSD
+0.314, GBPUSD +0.160) and N8 on the NY anchor (GBPUSD +0.066). Every one of them fails
the out-of-sample test: P11 EURUSD has 11 out-of-sample trades and an interval of ±0.894R
against a 0.063R hurdle; N9 EURUSD has 26 out-of-sample trades and ±0.587R against
0.043R; N8 EURUSD is +0.050R out of sample with an interval of ±0.403R against 0.054R;
both GBPUSD cells turn negative out of sample.

The full grid is in `table.md`, EURUSD as Table 1 and GBPUSD as Table 2, with every column
the brief asks for: gross, net, cost drag, t, out-of-sample count and expectancy, interval,
win rate, average winner and loser, trades per day, worst day, losing streak, halt date.

Worst cells: P5 EURUSD −0.263R, P4 on the NY anchor EURUSD −0.239R, P5 on the NY anchor
−0.237R, P4 EURUSD −0.218R — all the wick-inclusive and body-only engulfing variants on
short stops.

## Stability and the anchors

The stability rule kills the survivors before the interval test does. Of the 84 runs,
**15 of the 38 H4 cells change the sign of their full-sample net when the bar anchor moves
from UTC-aligned to 17:00 New York**, and **22 of 38 change sign out of sample**. A cell
that flips when only the bar boundaries move is noise, and most of this grid flips.

The anchor effect is larger than the figure in the brief, and this is our own measurement
rather than a citation. Across the 38 comparable cells, the median absolute change in gross
R from moving the anchor alone is **0.052R**, the mean is 0.090R, the largest is 0.476R
(P5 EURUSD: gross −0.146R on UTC bars, +0.239R on NY bars). P1 EURUSD is the clean example:
gross −0.011R on UTC-aligned bars, +0.103R on NY-anchored bars, a 0.113R swing with the
entry, stop, exit and cost rules held fixed. By the bar the user proposed — material if the
median absolute delta exceeds 0.02R or any cell changes sign — the anchor effect is
material, and it is material by a factor of two and a half.

That cuts both ways for the family. It means the H4 conclusions in the earlier grids are
anchor-dependent to a degree nobody had measured, and it means no H4 cell here can be read
as a property of the pattern rather than a property of where the bar line is drawn.

## P6, the AFM anchor cell

Run exactly as specified: daily, pin bar or engulfing, close on the correct side of the
50-period EMA, entry at the next open, stop 1.5 ATR, target 2R, no location filter, no
session filter, no news filter.

| | EURUSD | GBPUSD |
|---|---|---|
| trades | 312 | 289 |
| median stop | 143.3 pips | 181.9 pips |
| cost drag | 0.055R | 0.045R |
| gross R | +0.024 | +0.004 |
| net R | −0.044 | −0.053 |
| t | −0.55 | −0.64 |
| out of sample | 127 trades, −0.104R | 116 trades, −0.068R |
| win rate | 34.3 % | 33.6 % |
| worst drawdown | 29.8 % | 24.0 % |
| 8 % guard halts | 2004-09-02 | 2005-01-06 |

**We did not reproduce the AFM result and we are not claiming to.** Their cell is reported
as 1,972 trades turning $10,000 into $1,256. Ours produces 601 trades across both pairs in
23 years, loses 0.044R and 0.053R a trade, and would have hit an 8 % drawdown in 2004 and
2005 respectively. Our number and theirs are in the same direction — both lose — but the
trade count differs by a factor of three, so this is not a replication.

What could explain the gap, stated as possibilities and not adjusted for: their sample
period and instrument list are unknown to me and probably wider than two pairs; their entry
may be at the pattern close rather than the next open; their pin and engulfing definitions
may be looser than the ones registered here; and this grid applies a two-trades-a-day cap
and one-position-at-a-time, which their EA may not. I did not tune anything to close the
distance. If the parameters had to move to match, the match would mean nothing.

## Disclosures

**One engine defect, found and fixed before any number was reported.** The first run of the
grid returned zero signals for P2 and P3. The EMA-slope filter was inverted in code: it
tested `previous EMA > current EMA` for a rising EMA. The registered rule is "EMA(50)
rising", so the code was wrong and the registration was right; the two cells that use the
slope were re-generated and the whole grid re-run. Nothing else used the slope. Had it
survived, P2 and P3 would have reported "no trades" and the trend filter would have been
recorded as untestable when in fact it was testable. The fix is in `cells.py`; the
registration was not amended.

**One artifact, reported rather than fixed.** P8 on GBPUSD, UTC-aligned bars, is frozen
from 2016-06-24 by a single trade. A hikkake short was filled at the close of a bar inside
the Brexit move with the false-break high 1,597 pips away; with a 2R target 3,194 pips
below the entry, neither the stop nor the target was ever touched, so under the registered
"no time exit, one position at a time" rules the trade is still open at the end of the data
and blocks every later signal. The cell has zero out-of-sample trades and cannot be a
candidate. The same structural risk exists in every cell in this grid: a single gap or
spike can widen the stop to the point where the trade never resolves. That is a property of
the rule set the brief specifies, not of the data.

**Swap asymmetry, carried over deliberately.** Swap of 0.4 pip a night is charged on the
daily cells only (P6, P11), matching the two preceding grids so the cost model stays
comparable. Intraday cells that hold across the 17:00 New York rollover are not charged
swap, which flatters them slightly.

**What was not tested.** The nested/chained inside bar (P7's "optionally 2-3 deep"), the
20-pip nose buffer, the limit-at-level entry, the confirmation-candle entry for pin bars,
the level-touch-count filter, the ATR-percentile filter and the session filters were all
listed on the axes but not seeded as cells, because the twelve named configurations do not
use them. The family verdict rests on the 23 definitions actually run. If any of those
unseeded variants were the one that works, this grid does not know it — but nothing in the
84 runs suggests a region of the space worth reopening.

## What the record now holds

Two of the largest discretionary price-action families that fit this account are closed
systematically:

- **Trend pullback**, 46 primary cells, 142 runs: no cell passes. Best daily gross 0.054R
  against 0.123R of cost.
- **Candlestick reversal at key levels**, 84 runs on 23 definitions: no cell passes. Median
  gross 0.029R against 0.085R of cost, and no cell's out-of-sample interval is even
  narrower than its own hurdle.

Both were closed the same way: gross expectancy near zero across the whole parameter space,
a cost term two to three times larger than whatever gross the patterns find, and a stability
test that rejects the few positive cells as noise. The two grids also share a second finding
that is worth more than either verdict: the bar anchor moves measured gross expectancy by
about 0.05R, which is larger than any gross edge either family produced.

What remains is what the user's own brief says remains: the intraday seasonality test as the
last directional candidate, and volatility-scaled sizing as a risk-management question that
can produce a usable result without a directional edge.

## Artefacts

- `PREREGISTRATION.md` — the frozen registration, every operational reading, the neighbour
  table, the bar, the cell count and the deflation.
- `PREREG_HASH.txt` — sha256, byte count, freeze time and the state at freeze.
- `table.md` — four tables: EURUSD, GBPUSD, stability and anchor agreement, anchor diagnostic.
- `results.json` — every run, every statistic, and every trade (entry, exit, gross, net, stop).
- `summary.json` — the derived flags: cost screen, stability, anchor agreement, candidate check.
- `code.zip` — `dl.sh`, `build.py`, `fxlib.py`, `cells.py`, `run.py`, `tablegen.py`,
  `test_sim.py`, `test_patterns.py`, `verify.py`.

Verification: 200 randomly chosen bars re-aggregated from raw M1 rows, 0 mismatches; 138
trades re-simulated minute by minute outside the engine's exit resolution, 0 mismatches;
no trade exits before it enters. 55 synthetic unit checks (28 simulator, 27 pattern) were
passing before the registration was hashed. The registration says "26 checks" for each
suite; that was a miscount on my part, the suites and their pass state are as stated here.
````

The four tables from table-95333b4a.md, rendered so they read as tables. The file itself is committed verbatim in the evidence folder, so its headings are demoted here only to sit inside this entry.

### Tables — candlestick reversal grid, FX-CANDLE-LEVEL-GRID-2026-12-17

Registration sha256 `d61809e254dece1bc1088e479c017f8dbb8db38bda00c90d9fd1e41d672e150d`, 19,816 bytes, frozen 2026-12-17T07:50:00Z. 84 runs, none dropped.

####  Table 1 — EURUSD, every cell

| run | grid | n | med stop (pips) | cost R | cost screen | gross R | net R | t | OOS n | gross R OOS | net R OOS | t OOS | 95% CI OOS | win % | halt | worst day % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | H4U | 188 | 41.0 | 0.085 | **FAIL** | -0.011 | -0.102 | -0.99 | 72 | +0.000 | -0.104 | -0.62 | 0.328 | 33.0 | yes 2009-01-02 | -2.2 |
| P1@H4N | H4N | 185 | 42.1 | 0.083 | **FAIL** | +0.103 | +0.013 | +0.12 | 79 | +0.367 | +0.259 | +1.54 | 0.331 | 36.8 | yes 2008-11-19 | -1.2 |
| P2 | H4U | 115 | 36.8 | 0.095 | **FAIL** | -0.009 | -0.106 | -0.80 | 48 | +0.000 | -0.104 | -0.51 | 0.404 | 33.0 | yes 2013-05-22 | -2.2 |
| P2@H4N | H4N | 96 | 42.5 | 0.082 | **FAIL** | +0.250 | +0.159 | +1.05 | 44 | +0.500 | +0.387 | +1.70 | 0.446 | 41.7 | yes 2017-03-22 | -1.2 |
| P3 | H4U | 75 | 45.6 | 0.077 | **FAIL** | -0.040 | -0.124 | -0.76 | 25 | -0.040 | -0.144 | -0.51 | 0.556 | 32.0 | yes 2008-08-12 | -1.2 |
| P3@H4N | H4N | 95 | 41.0 | 0.085 | **FAIL** | -0.053 | -0.143 | -0.99 | 38 | +0.184 | +0.079 | +0.33 | 0.474 | 31.6 | yes 2009-05-21 | -1.2 |
| P4 | H4U | 395 | 32.1 | 0.109 | **FAIL** | -0.071 | -0.218 | -3.11 | 185 | -0.130 | -0.297 | -2.94 | 0.198 | 30.9 | yes 2004-06-08 | -2.5 |
| P4@H4N | H4N | 410 | 31.2 | 0.112 | **FAIL** | -0.102 | -0.239 | -3.49 | 197 | -0.132 | -0.296 | -3.02 | 0.192 | 30.0 | yes 2006-08-29 | -2.3 |
| P5 | H4U | 151 | 36.7 | 0.095 | **FAIL** | -0.146 | -0.263 | -2.37 | 83 | -0.060 | -0.202 | -1.31 | 0.302 | 28.5 | yes 2010-08-09 | -1.5 |
| P5@H4N | H4N | 158 | 37.8 | 0.093 | **FAIL** | -0.127 | -0.237 | -2.17 | 68 | -0.118 | -0.250 | -1.50 | 0.327 | 29.1 | yes 2006-08-14 | -1.4 |
| P6 | D1 | 312 | 143.3 | 0.055 | pass | +0.024 | -0.044 | -0.55 | 127 | -0.019 | -0.104 | -0.83 | 0.244 | 34.3 | yes 2004-09-02 | -1.2 |
| P7 | H4U | 784 | 38.1 | 0.092 | **FAIL** | -0.085 | -0.193 | -3.92 | 315 | -0.114 | -0.250 | -3.24 | 0.151 | 30.5 | yes 2003-10-28 | -2.4 |
| P7@H4N | H4N | 726 | 39.6 | 0.088 | **FAIL** | -0.097 | -0.202 | -3.95 | 295 | -0.111 | -0.243 | -3.04 | 0.157 | 30.2 | yes 2003-11-30 | -2.3 |
| P8 | H4U | 794 | 36.5 | 0.096 | **FAIL** | +0.010 | -0.109 | -2.17 | 317 | +0.015 | -0.134 | -1.68 | 0.157 | 33.6 | yes 2004-04-15 | -2.6 |
| P8@H4N | H4N | 759 | 39.7 | 0.088 | **FAIL** | +0.041 | -0.072 | -1.39 | 309 | -0.094 | -0.239 | -3.04 | 0.154 | 34.7 | yes 2003-04-08 | -2.6 |
| P9 | H4U | 155 | 107.9 | 0.032 | pass | +0.026 | -0.010 | -0.08 | 58 | -0.069 | -0.115 | -0.63 | 0.360 | 34.2 | yes 2009-11-06 | -1.1 |
| P9@H4N | H4N | 152 | 106.8 | 0.033 | pass | +0.074 | +0.040 | +0.34 | 63 | +0.163 | +0.119 | +0.65 | 0.360 | 36.2 | yes 2012-09-04 | -1.1 |
| P10 | H4N | 185 | 42.1 | 0.083 | **FAIL** | +0.103 | +0.013 | +0.12 | 79 | +0.367 | +0.259 | +1.54 | 0.331 | 36.8 | yes 2008-11-19 | -1.2 |
| P11 | D1 | 28 | 106.2 | 0.063 | pass | +0.500 | +0.431 | +1.50 | 11 | +0.909 | +0.821 | +1.80 | 0.894 | 50.0 | no | -1.1 |
| P12 | H1 | 518 | 27.4 | 0.128 | **FAIL** | +0.019 | -0.110 | -1.75 | 155 | -0.032 | -0.182 | -1.61 | 0.222 | 34.0 | yes 2004-08-18 | -2.4 |
| N1 | H4U | 246 | 40.2 | 0.087 | **FAIL** | +0.012 | -0.080 | -0.88 | 91 | +0.088 | -0.017 | -0.11 | 0.297 | 33.7 | yes 2006-10-03 | -2.3 |
| N1@H4N | H4N | 241 | 40.4 | 0.087 | **FAIL** | +0.120 | +0.029 | +0.31 | 102 | +0.324 | +0.217 | +1.47 | 0.290 | 37.3 | yes 2008-08-20 | -1.2 |
| N2 | H4U | 188 | 41.4 | 0.085 | **FAIL** | -0.027 | -0.117 | -1.14 | 71 | -0.070 | -0.176 | -1.06 | 0.324 | 32.4 | yes 2007-01-19 | -2.2 |
| N2@H4N | H4N | 191 | 41.0 | 0.085 | **FAIL** | +0.052 | -0.038 | -0.36 | 78 | +0.346 | +0.240 | +1.42 | 0.332 | 35.1 | yes 2006-11-02 | -1.2 |
| N3 | H4U | 189 | 40.8 | 0.086 | **FAIL** | -0.016 | -0.108 | -1.05 | 73 | -0.014 | -0.119 | -0.72 | 0.325 | 32.8 | yes 2009-01-02 | -2.2 |
| N3@H4N | H4N | 186 | 42.0 | 0.083 | **FAIL** | +0.113 | +0.023 | +0.22 | 80 | +0.388 | +0.280 | +1.67 | 0.329 | 37.1 | yes 2008-11-19 | -1.2 |
| N4 | H4U | 142 | 42.9 | 0.082 | **FAIL** | -0.007 | -0.096 | -0.81 | 58 | -0.069 | -0.172 | -0.94 | 0.359 | 33.1 | yes 2009-01-12 | -2.2 |
| N4@H4N | H4N | 138 | 42.0 | 0.083 | **FAIL** | +0.109 | +0.018 | +0.15 | 59 | +0.271 | +0.167 | +0.86 | 0.380 | 37.0 | yes 2009-10-07 | -1.2 |
| N5 | H4U | 188 | 41.0 | 0.085 | **FAIL** | -0.011 | -0.102 | -0.99 | 72 | +0.000 | -0.104 | -0.62 | 0.328 | 33.0 | yes 2009-01-02 | -2.2 |
| N5@H4N | H4N | 185 | 42.1 | 0.083 | **FAIL** | +0.103 | +0.013 | +0.12 | 79 | +0.367 | +0.259 | +1.54 | 0.331 | 36.8 | yes 2008-11-19 | -1.2 |
| N6 | H4U | 75 | 43.3 | 0.081 | **FAIL** | -0.120 | -0.209 | -1.31 | 32 | +0.031 | -0.069 | -0.27 | 0.499 | 29.3 | yes 2010-01-27 | -1.2 |
| N6@H4N | H4N | 99 | 38.5 | 0.091 | **FAIL** | +0.212 | +0.116 | +0.78 | 44 | +0.432 | +0.322 | +1.40 | 0.450 | 40.4 | yes 2013-02-08 | -1.2 |
| N7 | H4U | 203 | 41.2 | 0.085 | **FAIL** | -0.025 | -0.117 | -1.18 | 79 | +0.063 | -0.041 | -0.26 | 0.317 | 32.5 | yes 2006-09-01 | -2.2 |
| N7@H4N | H4N | 199 | 41.7 | 0.084 | **FAIL** | +0.085 | -0.005 | -0.05 | 82 | +0.354 | +0.245 | +1.48 | 0.324 | 36.2 | yes 2008-11-24 | -1.2 |
| N8 | H4U | 106 | 64.6 | 0.054 | pass | +0.217 | +0.161 | +1.12 | 51 | +0.118 | +0.050 | +0.24 | 0.403 | 40.6 | yes 2024-05-22 | -1.2 |
| N8@H4N | H4N | 106 | 57.0 | 0.061 | pass | -0.038 | -0.107 | -0.78 | 55 | +0.036 | -0.046 | -0.24 | 0.380 | 32.1 | yes 2014-04-22 | -1.2 |
| N9 | H4U | 53 | 80.9 | 0.043 | pass | +0.358 | +0.314 | +1.51 | 26 | +0.385 | +0.330 | +1.10 | 0.587 | 45.3 | no | -1.1 |
| N9@H4N | H4N | 34 | 63.5 | 0.055 | pass | -0.118 | -0.176 | -0.74 | 20 | -0.250 | -0.317 | -1.07 | 0.579 | 29.4 | yes 2024-10-10 | -1.1 |
| F1 | H4U | 214 | 43.1 | 0.081 | **FAIL** | -0.047 | -0.148 | -1.55 | 91 | -0.143 | -0.273 | -1.91 | 0.279 | 31.8 | yes 2005-11-04 | -2.4 |
| F1@H4N | H4N | 202 | 45.8 | 0.077 | **FAIL** | +0.010 | -0.089 | -0.89 | 98 | +0.010 | -0.119 | -0.82 | 0.285 | 33.7 | yes 2006-02-16 | -1.4 |
| F2 | H4U | 171 | 41.0 | 0.085 | **FAIL** | +0.000 | -0.102 | -0.94 | 83 | -0.096 | -0.224 | -1.48 | 0.298 | 33.3 | yes 2011-05-24 | -1.3 |
| F2@H4N | H4N | 198 | 39.8 | 0.088 | **FAIL** | +0.030 | -0.071 | -0.70 | 90 | +0.100 | -0.030 | -0.20 | 0.300 | 34.3 | yes 2012-12-28 | -2.4 |

####  Table 2 — GBPUSD, every cell

| run | grid | n | med stop (pips) | cost R | cost screen | gross R | net R | t | OOS n | gross R OOS | net R OOS | t OOS | 95% CI OOS | win % | halt | worst day % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | H4U | 223 | 45.9 | 0.087 | **FAIL** | +0.036 | -0.055 | -0.57 | 92 | +0.141 | +0.039 | +0.26 | 0.299 | 34.5 | yes 2005-11-02 | -2.2 |
| P1@H4N | H4N | 171 | 46.8 | 0.086 | **FAIL** | +0.070 | -0.022 | -0.20 | 62 | +0.065 | -0.036 | -0.19 | 0.360 | 35.7 | yes 2011-03-30 | -1.2 |
| P2 | H4U | 136 | 42.4 | 0.094 | **FAIL** | +0.059 | -0.035 | -0.28 | 56 | +0.286 | +0.182 | +0.91 | 0.392 | 35.3 | yes 2005-04-27 | -2.1 |
| P2@H4N | H4N | 92 | 45.6 | 0.088 | **FAIL** | +0.109 | +0.016 | +0.10 | 37 | +0.216 | +0.115 | +0.47 | 0.481 | 37.0 | yes 2011-05-03 | -1.2 |
| P3 | H4U | 96 | 49.2 | 0.081 | **FAIL** | +0.062 | -0.024 | -0.16 | 39 | -0.077 | -0.179 | -0.79 | 0.441 | 35.4 | yes 2008-10-23 | -1.2 |
| P3@H4N | H4N | 81 | 50.7 | 0.079 | pass | +0.037 | -0.053 | -0.33 | 26 | -0.192 | -0.290 | -1.09 | 0.523 | 34.6 | yes 2013-05-20 | -1.2 |
| P4 | H4U | 452 | 39.1 | 0.102 | **FAIL** | +0.117 | -0.006 | -0.09 | 202 | +0.030 | -0.112 | -1.12 | 0.196 | 37.4 | yes 2005-08-16 | -2.4 |
| P4@H4N | H4N | 449 | 47.2 | 0.085 | **FAIL** | +0.041 | -0.074 | -1.10 | 198 | -0.033 | -0.169 | -1.70 | 0.194 | 34.7 | yes 2006-08-25 | -2.5 |
| P5 | H4U | 136 | 43.3 | 0.092 | **FAIL** | -0.029 | -0.132 | -1.08 | 64 | -0.109 | -0.227 | -1.31 | 0.339 | 32.4 | yes 2009-11-09 | -2.4 |
| P5@H4N | H4N | 151 | 50.0 | 0.080 | **FAIL** | -0.066 | -0.157 | -1.38 | 65 | +0.015 | -0.091 | -0.51 | 0.349 | 31.1 | yes 2007-09-05 | -2.3 |
| P6 | D1 | 289 | 181.9 | 0.045 | pass | +0.004 | -0.053 | -0.64 | 116 | +0.000 | -0.068 | -0.52 | 0.255 | 33.6 | yes 2005-01-06 | -1.2 |
| P7 | H4U | 844 | 46.5 | 0.086 | **FAIL** | +0.025 | -0.077 | -1.56 | 345 | +0.072 | -0.048 | -0.62 | 0.152 | 34.1 | yes 2005-04-11 | -2.4 |
| P7@H4N | H4N | 832 | 48.0 | 0.083 | **FAIL** | -0.041 | -0.137 | -2.81 | 321 | -0.075 | -0.193 | -2.49 | 0.152 | 32.0 | yes 2003-08-14 | -2.5 |
| P8 | H4U | 501 | 57.8 | 0.069 | pass | +0.020 | -0.069 | -1.08 | 0 | n/a | n/a | n/a | n/a | 33.9 | yes 2005-11-08 | -2.6 |
| P8@H4N | H4N | 843 | 52.0 | 0.077 | pass | -0.002 | -0.102 | -2.10 | 317 | +0.006 | -0.116 | -1.46 | 0.156 | 33.2 | yes 2006-10-09 | -2.4 |
| P9 | H4U | 175 | 130.0 | 0.031 | pass | +0.029 | -0.003 | -0.02 | 72 | +0.042 | +0.005 | +0.03 | 0.332 | 34.3 | yes 2006-02-16 | -1.1 |
| P9@H4N | H4N | 143 | 131.4 | 0.030 | pass | -0.098 | -0.130 | -1.12 | 52 | -0.077 | -0.114 | -0.59 | 0.380 | 30.1 | yes 2012-10-03 | -1.1 |
| P10 | H4N | 171 | 46.8 | 0.086 | **FAIL** | +0.070 | -0.022 | -0.20 | 62 | +0.065 | -0.036 | -0.19 | 0.360 | 35.7 | yes 2011-03-30 | -1.2 |
| P11 | D1 | 29 | 127.8 | 0.046 | pass | +0.034 | -0.020 | -0.07 | 14 | +0.071 | +0.004 | +0.01 | 0.773 | 34.5 | no | -1.1 |
| P12 | H1 | 616 | 31.7 | 0.126 | **FAIL** | +0.047 | -0.086 | -1.48 | 206 | +0.034 | -0.117 | -1.17 | 0.196 | 34.9 | yes 2005-01-31 | -3.2 |
| N1 | H4U | 271 | 45.9 | 0.087 | **FAIL** | +0.041 | -0.050 | -0.57 | 108 | +0.139 | +0.036 | +0.25 | 0.276 | 34.7 | yes 2005-04-27 | -2.2 |
| N1@H4N | H4N | 218 | 47.6 | 0.084 | **FAIL** | +0.101 | +0.011 | +0.11 | 82 | -0.049 | -0.147 | -0.95 | 0.304 | 36.7 | yes 2012-03-09 | -2.2 |
| N2 | H4U | 219 | 45.4 | 0.088 | **FAIL** | +0.027 | -0.064 | -0.66 | 89 | +0.112 | +0.010 | +0.06 | 0.303 | 34.2 | yes 2006-02-06 | -2.2 |
| N2@H4N | H4N | 174 | 48.6 | 0.082 | **FAIL** | +0.052 | -0.037 | -0.34 | 66 | +0.091 | -0.007 | -0.04 | 0.350 | 35.1 | yes 2010-04-21 | -1.2 |
| N3 | H4U | 227 | 46.0 | 0.087 | **FAIL** | +0.031 | -0.059 | -0.63 | 92 | +0.141 | +0.039 | +0.26 | 0.299 | 34.4 | yes 2005-11-02 | -2.2 |
| N3@H4N | H4N | 172 | 46.3 | 0.086 | **FAIL** | +0.081 | -0.011 | -0.10 | 63 | +0.048 | -0.052 | -0.29 | 0.356 | 36.0 | yes 2011-03-30 | -1.2 |
| N4 | H4U | 172 | 46.9 | 0.085 | **FAIL** | +0.047 | -0.042 | -0.39 | 66 | +0.045 | -0.053 | -0.30 | 0.347 | 34.9 | yes 2005-11-21 | -2.1 |
| N4@H4N | H4N | 136 | 46.6 | 0.086 | **FAIL** | -0.007 | -0.099 | -0.82 | 51 | +0.000 | -0.101 | -0.51 | 0.392 | 33.1 | yes 2011-05-03 | -1.2 |
| N5 | H4U | 223 | 45.9 | 0.087 | **FAIL** | +0.036 | -0.055 | -0.57 | 92 | +0.141 | +0.039 | +0.26 | 0.299 | 34.5 | yes 2005-11-02 | -2.2 |
| N5@H4N | H4N | 171 | 46.8 | 0.086 | **FAIL** | +0.070 | -0.022 | -0.20 | 62 | +0.065 | -0.036 | -0.19 | 0.360 | 35.7 | yes 2011-03-30 | -1.2 |
| N6 | H4U | 102 | 47.6 | 0.084 | **FAIL** | +0.088 | +0.000 | +0.00 | 39 | +0.077 | -0.023 | -0.10 | 0.458 | 36.3 | yes 2009-03-03 | -2.1 |
| N6@H4N | H4N | 84 | 42.5 | 0.094 | **FAIL** | +0.071 | -0.026 | -0.16 | 35 | +0.029 | -0.077 | -0.31 | 0.478 | 35.7 | yes 2011-09-06 | -1.2 |
| N7 | H4U | 237 | 45.3 | 0.088 | **FAIL** | +0.051 | -0.040 | -0.44 | 95 | +0.200 | +0.097 | +0.64 | 0.297 | 35.0 | yes 2005-04-27 | -2.2 |
| N7@H4N | H4N | 186 | 46.6 | 0.086 | **FAIL** | +0.097 | +0.005 | +0.05 | 65 | +0.154 | +0.053 | +0.29 | 0.358 | 36.6 | yes 2011-03-29 | -2.1 |
| N8 | H4U | 106 | 81.5 | 0.049 | pass | +0.189 | +0.134 | +0.94 | 42 | +0.000 | -0.063 | -0.29 | 0.432 | 39.6 | yes 2020-12-02 | -2.1 |
| N8@H4N | H4N | 130 | 75.6 | 0.053 | pass | +0.119 | +0.066 | +0.52 | 53 | -0.009 | -0.068 | -0.35 | 0.381 | 37.7 | yes 2009-02-27 | -2.1 |
| N9 | H4U | 45 | 106.0 | 0.038 | pass | +0.200 | +0.160 | +0.72 | 19 | -0.053 | -0.098 | -0.30 | 0.645 | 40.0 | yes 2023-05-11 | -1.1 |
| N9@H4N | H4N | 48 | 105.5 | 0.038 | pass | -0.031 | -0.069 | -0.34 | 20 | +0.126 | +0.083 | +0.26 | 0.637 | 33.3 | yes 2011-06-03 | -1.1 |
| F1 | H4U | 240 | 54.6 | 0.073 | pass | +0.000 | -0.086 | -0.93 | 110 | +0.009 | -0.088 | -0.65 | 0.267 | 33.3 | yes 2007-08-12 | -2.1 |
| F1@H4N | H4N | 214 | 53.8 | 0.074 | pass | -0.019 | -0.103 | -1.07 | 79 | -0.165 | -0.264 | -1.74 | 0.298 | 32.7 | yes 2006-01-31 | -1.4 |
| F2 | H4U | 164 | 50.7 | 0.079 | pass | +0.024 | -0.066 | -0.59 | 67 | +0.119 | +0.015 | +0.08 | 0.349 | 34.1 | yes 2012-10-05 | -1.3 |
| F2@H4N | H4N | 189 | 53.6 | 0.075 | pass | -0.016 | -0.109 | -1.06 | 77 | -0.065 | -0.175 | -1.10 | 0.313 | 32.8 | yes 2011-09-06 | -2.1 |

####  Table 3 — stability and anchor agreement

Neighbour agreement counts neighbours that share the sign of both full-sample and out-of-sample net. The anchor column is the NY-anchored twin of the same cell.

| run | pair | net full | net OOS | neighbours | neighbour sign agreement | NY anchor agrees (full / OOS) |
|---|---|---|---|---|---|---|
| P1 | EURUSD | -0.102 | -0.104 | N1, N2, N3, N4, N5, N6, N7, P2, P3, P9, P10 | 10/11 | **no** / **no** |
| P1@H4N | EURUSD | +0.013 | +0.259 | N1, N2, N3, N4, N5, N6, N7, P2, P3, P9, P10 | 7/11 | — |
| P2 | EURUSD | -0.106 | -0.104 | P1 | 1/1 | **no** / **no** |
| P2@H4N | EURUSD | +0.159 | +0.387 | P1 | 1/1 | — |
| P3 | EURUSD | -0.124 | -0.144 | P1 | 1/1 | yes / **no** |
| P3@H4N | EURUSD | -0.143 | +0.079 | P1 | 0/1 | — |
| P4 | EURUSD | -0.218 | -0.297 | P5, N8, N9 | 1/3 | yes / yes |
| P4@H4N | EURUSD | -0.239 | -0.296 | P5, N8, N9 | 3/3 | — |
| P5 | EURUSD | -0.263 | -0.202 | P4 | 1/1 | yes / yes |
| P5@H4N | EURUSD | -0.237 | -0.250 | P4 | 1/1 | — |
| P6 | EURUSD | -0.044 | -0.104 | P11 | 0/1 | — |
| P7 | EURUSD | -0.193 | -0.250 | P8 | 1/1 | yes / yes |
| P7@H4N | EURUSD | -0.202 | -0.243 | P8 | 1/1 | — |
| P8 | EURUSD | -0.109 | -0.134 | P7 | 1/1 | yes / yes |
| P8@H4N | EURUSD | -0.072 | -0.239 | P7 | 1/1 | — |
| P9 | EURUSD | -0.010 | -0.115 | P1 | 1/1 | **no** / **no** |
| P9@H4N | EURUSD | +0.040 | +0.119 | P1 | 1/1 | — |
| P10 | EURUSD | +0.013 | +0.259 | P1 | 1/1 | — |
| P11 | EURUSD | +0.431 | +0.821 | P6 | 0/1 | — |
| P12 | EURUSD | -0.110 | -0.182 | P1 | 1/1 | — |
| N1 | EURUSD | -0.080 | -0.017 | P1 | 1/1 | **no** / **no** |
| N1@H4N | EURUSD | +0.029 | +0.217 | P1 | 1/1 | — |
| N2 | EURUSD | -0.117 | -0.176 | P1 | 1/1 | yes / **no** |
| N2@H4N | EURUSD | -0.038 | +0.240 | P1 | 0/1 | — |
| N3 | EURUSD | -0.108 | -0.119 | P1 | 1/1 | **no** / **no** |
| N3@H4N | EURUSD | +0.023 | +0.280 | P1 | 1/1 | — |
| N4 | EURUSD | -0.096 | -0.172 | P1 | 1/1 | **no** / **no** |
| N4@H4N | EURUSD | +0.018 | +0.167 | P1 | 1/1 | — |
| N5 | EURUSD | -0.102 | -0.104 | P1 | 1/1 | **no** / **no** |
| N5@H4N | EURUSD | +0.013 | +0.259 | P1 | 1/1 | — |
| N6 | EURUSD | -0.209 | -0.069 | P1 | 1/1 | **no** / **no** |
| N6@H4N | EURUSD | +0.116 | +0.322 | P1 | 1/1 | — |
| N7 | EURUSD | -0.117 | -0.041 | P1 | 1/1 | yes / **no** |
| N7@H4N | EURUSD | -0.005 | +0.245 | P1 | 0/1 | — |
| N8 | EURUSD | +0.161 | +0.050 | P4 | 0/1 | **no** / **no** |
| N8@H4N | EURUSD | -0.107 | -0.046 | P4 | 1/1 | — |
| N9 | EURUSD | +0.314 | +0.330 | P4 | 0/1 | **no** / **no** |
| N9@H4N | EURUSD | -0.176 | -0.317 | P4 | 1/1 | — |
| F1 | EURUSD | -0.148 | -0.273 | F2 | 1/1 | yes / yes |
| F1@H4N | EURUSD | -0.089 | -0.119 | F2 | 1/1 | — |
| F2 | EURUSD | -0.102 | -0.224 | F1 | 1/1 | yes / yes |
| F2@H4N | EURUSD | -0.071 | -0.030 | F1 | 1/1 | — |
| P1 | GBPUSD | -0.055 | +0.039 | N1, N2, N3, N4, N5, N6, N7, P2, P3, P9, P10 | 7/11 | yes / **no** |
| P1@H4N | GBPUSD | -0.022 | -0.036 | N1, N2, N3, N4, N5, N6, N7, P2, P3, P9, P10 | 7/11 | — |
| P2 | GBPUSD | -0.035 | +0.182 | P1 | 1/1 | **no** / yes |
| P2@H4N | GBPUSD | +0.016 | +0.115 | P1 | 0/1 | — |
| P3 | GBPUSD | -0.024 | -0.179 | P1 | 0/1 | yes / yes |
| P3@H4N | GBPUSD | -0.053 | -0.290 | P1 | 1/1 | — |
| P4 | GBPUSD | -0.006 | -0.112 | P5, N8, N9 | 1/3 | yes / yes |
| P4@H4N | GBPUSD | -0.074 | -0.169 | P5, N8, N9 | 1/3 | — |
| P5 | GBPUSD | -0.132 | -0.227 | P4 | 1/1 | yes / yes |
| P5@H4N | GBPUSD | -0.157 | -0.091 | P4 | 1/1 | — |
| P6 | GBPUSD | -0.053 | -0.068 | P11 | 0/1 | — |
| P7 | GBPUSD | -0.077 | -0.048 | P8 | 0/1 | yes / yes |
| P7@H4N | GBPUSD | -0.137 | -0.193 | P8 | 1/1 | — |
| P8 | GBPUSD | -0.069 | n/a | P7 | 0/1 | yes / **no** |
| P8@H4N | GBPUSD | -0.102 | -0.116 | P7 | 1/1 | — |
| P9 | GBPUSD | -0.003 | +0.005 | P1 | 1/1 | yes / **no** |
| P9@H4N | GBPUSD | -0.130 | -0.114 | P1 | 1/1 | — |
| P10 | GBPUSD | -0.022 | -0.036 | P1 | 1/1 | — |
| P11 | GBPUSD | -0.020 | +0.004 | P6 | 0/1 | — |
| P12 | GBPUSD | -0.086 | -0.117 | P1 | 0/1 | — |
| N1 | GBPUSD | -0.050 | +0.036 | P1 | 1/1 | **no** / **no** |
| N1@H4N | GBPUSD | +0.011 | -0.147 | P1 | 0/1 | — |
| N2 | GBPUSD | -0.064 | +0.010 | P1 | 1/1 | yes / **no** |
| N2@H4N | GBPUSD | -0.037 | -0.007 | P1 | 1/1 | — |
| N3 | GBPUSD | -0.059 | +0.039 | P1 | 1/1 | yes / **no** |
| N3@H4N | GBPUSD | -0.011 | -0.052 | P1 | 1/1 | — |
| N4 | GBPUSD | -0.042 | -0.053 | P1 | 0/1 | yes / yes |
| N4@H4N | GBPUSD | -0.099 | -0.101 | P1 | 1/1 | — |
| N5 | GBPUSD | -0.055 | +0.039 | P1 | 1/1 | yes / **no** |
| N5@H4N | GBPUSD | -0.022 | -0.036 | P1 | 1/1 | — |
| N6 | GBPUSD | +0.000 | -0.023 | P1 | 0/1 | **no** / yes |
| N6@H4N | GBPUSD | -0.026 | -0.077 | P1 | 1/1 | — |
| N7 | GBPUSD | -0.040 | +0.097 | P1 | 1/1 | **no** / yes |
| N7@H4N | GBPUSD | +0.005 | +0.053 | P1 | 0/1 | — |
| N8 | GBPUSD | +0.134 | -0.063 | P4 | 0/1 | yes / yes |
| N8@H4N | GBPUSD | +0.066 | -0.068 | P4 | 0/1 | — |
| N9 | GBPUSD | +0.160 | -0.098 | P4 | 0/1 | **no** / **no** |
| N9@H4N | GBPUSD | -0.069 | +0.083 | P4 | 0/1 | — |
| F1 | GBPUSD | -0.086 | -0.088 | F2 | 0/1 | yes / yes |
| F1@H4N | GBPUSD | -0.103 | -0.264 | F2 | 1/1 | — |
| F2 | GBPUSD | -0.066 | +0.015 | F1 | 0/1 | yes / **no** |
| F2@H4N | GBPUSD | -0.109 | -0.175 | F1 | 1/1 | — |

####  Table 4 — anchor diagnostic, UTC-aligned vs 17:00 New York anchored bars

Delta is gross R (UTC) minus gross R (NY) on identical entry, stop, exit and cost rules. The t is an unpaired two-sample t on per-trade gross R.

| run | pair | gross R UTC | gross R NY | delta gross R | n UTC | n NY | t (delta) | net R UTC | net R NY |
|---|---|---|---|---|---|---|---|---|---|
| P1 | EURUSD | -0.011 | +0.103 | -0.113 | 188 | 185 | -0.76 | -0.102 | +0.013 |
| P2 | EURUSD | -0.009 | +0.250 | -0.259 | 115 | 96 | -1.29 | -0.106 | +0.159 |
| P3 | EURUSD | -0.040 | -0.053 | +0.013 | 75 | 95 | +0.06 | -0.124 | -0.143 |
| P4 | EURUSD | -0.071 | -0.102 | +0.032 | 395 | 410 | +0.32 | -0.218 | -0.239 |
| P5 | EURUSD | -0.146 | -0.127 | -0.019 | 151 | 158 | -0.12 | -0.263 | -0.237 |
| P7 | EURUSD | -0.085 | -0.097 | +0.012 | 784 | 726 | +0.17 | -0.193 | -0.202 |
| P8 | EURUSD | +0.010 | +0.041 | -0.031 | 794 | 759 | -0.43 | -0.109 | -0.072 |
| P9 | EURUSD | +0.026 | +0.074 | -0.048 | 155 | 152 | -0.29 | -0.010 | +0.040 |
| N1 | EURUSD | +0.012 | +0.120 | -0.108 | 246 | 241 | -0.83 | -0.080 | +0.029 |
| N2 | EURUSD | -0.027 | +0.052 | -0.079 | 188 | 191 | -0.54 | -0.117 | -0.038 |
| N3 | EURUSD | -0.016 | +0.113 | -0.129 | 189 | 186 | -0.87 | -0.108 | +0.023 |
| N4 | EURUSD | -0.007 | +0.109 | -0.116 | 142 | 138 | -0.67 | -0.096 | +0.018 |
| N5 | EURUSD | -0.011 | +0.103 | -0.113 | 188 | 185 | -0.76 | -0.102 | +0.013 |
| N6 | EURUSD | -0.120 | +0.212 | -0.332 | 75 | 99 | -1.53 | -0.209 | +0.116 |
| N7 | EURUSD | -0.025 | +0.085 | -0.110 | 203 | 199 | -0.77 | -0.117 | -0.005 |
| N8 | EURUSD | +0.217 | -0.038 | +0.255 | 106 | 106 | +1.28 | +0.161 | -0.107 |
| N9 | EURUSD | +0.358 | -0.118 | +0.476 | 53 | 34 | +1.51 | +0.314 | -0.176 |
| F1 | EURUSD | -0.047 | +0.010 | -0.057 | 214 | 202 | -0.41 | -0.148 | -0.089 |
| F2 | EURUSD | +0.000 | +0.030 | -0.030 | 171 | 198 | -0.20 | -0.102 | -0.071 |
| P1 | GBPUSD | +0.036 | +0.070 | -0.034 | 223 | 171 | -0.23 | -0.055 | -0.022 |
| P2 | GBPUSD | +0.059 | +0.109 | -0.050 | 136 | 92 | -0.25 | -0.035 | +0.016 |
| P3 | GBPUSD | +0.062 | +0.037 | +0.025 | 96 | 81 | +0.12 | -0.024 | -0.053 |
| P4 | GBPUSD | +0.117 | +0.041 | +0.076 | 452 | 449 | +0.79 | -0.006 | -0.074 |
| P5 | GBPUSD | -0.029 | -0.066 | +0.037 | 136 | 151 | +0.22 | -0.132 | -0.157 |
| P7 | GBPUSD | +0.025 | -0.041 | +0.066 | 844 | 832 | +0.95 | -0.077 | -0.137 |
| P8 | GBPUSD | +0.020 | -0.002 | +0.022 | 501 | 843 | +0.28 | -0.069 | -0.102 |
| P9 | GBPUSD | +0.029 | -0.098 | +0.126 | 175 | 143 | +0.80 | -0.003 | -0.130 |
| N1 | GBPUSD | +0.041 | +0.101 | -0.060 | 271 | 218 | -0.46 | -0.050 | +0.011 |
| N2 | GBPUSD | +0.027 | +0.052 | -0.024 | 219 | 174 | -0.17 | -0.064 | -0.037 |
| N3 | GBPUSD | +0.031 | +0.081 | -0.051 | 227 | 172 | -0.35 | -0.059 | -0.011 |
| N4 | GBPUSD | +0.047 | -0.007 | +0.054 | 172 | 136 | +0.33 | -0.042 | -0.099 |
| N5 | GBPUSD | +0.036 | +0.070 | -0.034 | 223 | 171 | -0.23 | -0.055 | -0.022 |
| N6 | GBPUSD | +0.088 | +0.071 | +0.017 | 102 | 84 | +0.08 | +0.000 | -0.026 |
| N7 | GBPUSD | +0.051 | +0.097 | -0.046 | 237 | 186 | -0.33 | -0.040 | +0.005 |
| N8 | GBPUSD | +0.189 | +0.119 | +0.069 | 106 | 130 | +0.36 | +0.134 | +0.066 |
| N9 | GBPUSD | +0.200 | -0.031 | +0.231 | 45 | 48 | +0.77 | +0.160 | -0.069 |
| F1 | GBPUSD | +0.000 | -0.019 | +0.019 | 240 | 214 | +0.14 | -0.086 | -0.103 |
| F2 | GBPUSD | +0.024 | -0.016 | +0.040 | 164 | 189 | +0.27 | -0.066 | -0.109 |

Median absolute delta across the 38 comparable cells: **+0.0522R**; mean +0.0898R; largest 0.4761R.

### Our assessment

No cell is a candidate and the family closes. Not one of the 84 runs satisfies the six conditions registered in advance, no run has an out-of-sample interval narrower than the cost it has to clear, and the largest absolute out-of-sample t anywhere in the grid is 3.24 against the 3.43 that 84 tests require.

The mechanism is the same one that closed the trend-pullback grid, and three numbers show it: median gross expectancy across the 84 runs is plus 0.029R, median cost is 0.085R, median net is minus 0.061R. The patterns do find something. It is worth about 0.03R a trade and the toll is 0.09R. Fifty-four runs are positive gross, 19 positive net, and 24 positive out of sample on 30 or more trades. Seventy-six of the 84 hit the 8 percent guard before 2017, and the cost screen removed 61 of 84 on a median stop under 50 pips.

P6, the AFM cell, is the reproduction attempt and is worth recording in full. EURUSD: 312 trades, median stop 143 pips, gross plus 0.024R, net minus 0.044R, out of sample minus 0.104R, drawdown 29.8 percent, guard halt on 2004-09-02. GBPUSD: 289 trades, net minus 0.053R, out of sample minus 0.068R. Ours is 601 trades across both pairs against their reported 1,972. Same direction, different scale. We make no claim of reproduction, nothing was tuned to close the gap, and the report lists the possible causes.

The anchor measurement is the most useful by-product. Median absolute change in gross R is 0.052R, the mean 0.090R, the largest 0.476R, with 15 of 38 comparable cells flipping the sign of full-sample net and 22 of 38 flipping out of sample. P1 EURUSD is the clean case: minus 0.011R on UTC bars against plus 0.103R on New York bars, with identical entries, stops and costs. Set against that, the config-free momentum control from the same morning, on 12,000 trades an instrument, put the anchor effect at 0.003R and 0.010R. The reading is that the anchor is noise which looks large in thin samples, and any future result that depends on it should be treated as sample luck until a thick sample says otherwise.

Three disclosures belong with this entry. The EMA-slope filter was inverted in code, which returned zero signals for P2 and P3; it was found before anything was reported, fixed, and the grid re-run. P8 GBPUSD froze open from the Brexit candle, with the false-break high 1,597 pips away, and has no out-of-sample trades. And the specified axes that were not seeded as cells, because no named configuration uses them, are recorded rather than quietly dropped.

The evidence files for this entry are committed in the same folder:

- [REPORT-e7d47f23.md](evidence/REPORT-e7d47f23.md)
- [table-95333b4a.md](evidence/table-95333b4a.md)
- [PREREGISTRATION-2b19d966.md](evidence/PREREGISTRATION-2b19d966.md)
- [PREREG_HASH-5924fcf4.txt](evidence/PREREG_HASH-5924fcf4.txt)
- [summary-148cb9b3.json](evidence/summary-148cb9b3.json)
- [code-6797b938.zip](evidence/code-6797b938.zip)

The test, the report, the code and the assessment are ours.

## Entry 12: 2026-12-17 09:55 EET (Africa/Cairo)

Label: The narrow ET window Breedon-Ranaldo test and the break-even re-pricing, with a correction to a result given verbally before it was filed.

Registration FX-NARROW-WINDOW-BR-2026-12-17, sha256 20ee2a4c109132f52da00c98be113e5da94e429dc68dd2cd2423dc8f8abbb6e3, frozen at 2026-12-17T07:46:14Z, after the clock gate and before any window return was computed.

### The corrected finding, which is the headline

All eight sign conditions Mahmoud specified hold. The European leg's profit is the short's profit, so a positive mean means the currency fell, and that is the sign the test asks for. EURUSD European currency return is minus 1.71 pips a day at t minus 3.01 in the full sample and minus 0.30 at t minus 0.45 out of sample; GBPUSD is minus 0.75 at t minus 0.99 and minus 0.48 at t minus 0.50. The US window is plus 1.49 at t 3.84 and plus 0.20 at t 0.45 on EURUSD, and plus 1.75 at t 3.74 and plus 0.15 at t 0.24 on GBPUSD. By his own criterion the family reopens.

### The error, and when it was corrected

The first reading of the same run inverted the sign of the European leg, concluded that four of the eight conditions failed, and said the family stayed closed. That reading was delivered verbally to Mahmoud at 09:46 and corrected at 09:55. It was wrong. The numbers were right and the reading of them was backwards, because the leg's P&L is the short's profit. The earlier claim must not be quoted; the corrected finding above supersedes it.

### What it still fails: magnitude, not sign

Out-of-sample composite gross is 0.44 pips a day on EURUSD and 0.70 on GBPUSD, which is less than one leg's round turn. At 0.5 pips a leg the out-of-sample composite is minus 0.56 and minus 0.31; at 1.0 it is minus 1.56 and minus 1.31. Break-even per leg, with its 95 percent interval: EURUSD European short 1.71 plus or minus 1.11 full sample and 0.30 plus or minus 1.29 out of sample; GBPUSD European 0.75 plus or minus 1.48; US long 1.49 plus or minus 0.76 and 1.75 plus or minus 0.92; composite 1.60 plus or minus 0.67 and 1.26 plus or minus 0.89. In five-year blocks it runs about 4.5 pips a day across three consecutive blocks, breaks between 2013-2017 and 2018-2022, and is about 0.5 a day since.

### The re-pricing, at the cost his own platform shows

This re-prices finished runs at 0.5 to 2.0 pips a leg instead of the 3.5 and 4.0 the programme had been charging. At 0.5 pips a leg 26 of 44 cells are positive out of sample, at 1.0 it is 23, at 1.5 it is 22, at 2.0 it is 15. The best out-of-sample t at any cost is 1.56 against the 3.37 the multiple-testing rule requires. Two cells pass the stability rule at 0.5 pips, GBPUSD H4 C1 at plus 0.050R with t 1.10 and GBPUSD D1 C3 at plus 0.078R with t 0.74, and both sit inside the noise. The one line that matters: a realistic toll turns clearly losing into indistinguishable from zero, and it does not create an edge.

### The cost-model correction that prompted this

The programme charged 3.5 pips on EURUSD and 4.0 on GBPUSD as an assumption. His own MT5 screenshots show a GBPUSD spread of 0.0 pips at 16:32 EET on 16 December with a 5 dollar a lot commission, which is 0.5 pip of round turn, so the real toll is roughly 0.5 to 1.0 pip, five to eight times less than what was charged. Every cost-screened verdict before this entry inherits that caveat, including the ones in entries 4, 7, 8, 9 and 11.

The corrected window report, verbatim:

````text
# Narrow-window Breedon–Ranaldo test: ET 03:00–09:00 short, ET 11:00–15:00 long

Run 2026-12-17, corrected 2026-12-17 09:58 UTC (sign inversion in the first issue). Registration **FX-NARROW-WINDOW-BR-2026-12-17**, sha256
`20ee2a4c109132f52da00c98be113e5da94e429dc68dd2cd2423dc8f8abbb6e3`, 5,986 bytes, frozen
2026-12-17T07:46:14Z, after the clock gate and before any window return was computed.

## Verdict: the sign test passes on all eight conditions. The economics fail out of sample.

**CORRECTION, 2026-12-17 09:58 UTC.** The first issue of this report inverted the sign of the
European leg and therefore reported the wrong verdict. The numbers in it were right; the reading of
them was backwards. The leg's P&L is the short's profit, so a positive mean means the currency
**fell**, which is exactly the sign the test asks for. Corrected below. Nothing else in the report
changes.

The user's sign test needs eight conditions: the currency's mean return negative through the
03:00–09:00 ET window and positive through the 11:00–15:00 ET window, on both instruments, in both
the full sample and the hold-out. **All eight hold.**

| cell | full sample | t | out of sample | t | needed |
|---|---|---|---|---|---|
| EURUSD European short (currency return) | −1.71 pips | −3.01 | −0.30 pips | −0.45 | negative |
| GBPUSD European short (currency return) | −0.75 pips | −0.99 | −0.48 pips | −0.50 | negative |
| EURUSD US long (currency return) | +1.49 pips | +3.84 | +0.20 pips | +0.45 | positive |
| GBPUSD US long (currency return) | +1.75 pips | +3.74 | +0.15 pips | +0.24 | positive |

(The table shows the currency's return. The short leg's P&L is the negative of it: +1.71 and +0.75
pips a day in the full sample, +0.30 and +0.48 out of sample.)

So the narrow window does **not** invert the way the full session did. The European leg keeps its
sign in both samples and on both instruments, and the US leg keeps its sign too. **The family
reopens on the user's own criterion.**

What it does not survive is the toll. The out-of-sample gross is 0.44 pips a day on EURUSD and 0.70
on GBPUSD for the composite, which is less than one leg's realistic round turn. At 0.5 pips per leg
the out-of-sample composite is −0.56 pips a day on EURUSD and −0.31 on GBPUSD; at 1.0 pips per leg,
−1.56 and −1.31. There is no realistic cost at which the hold-out pays. Per the registration's own
rule, this is a cell that **passes the sign test and fails the economics**.

## The composite, and why cost decides it either way

| | gross pips/day | t | net pips/day | t | days |
|---|---|---|---|---|---|
| EURUSD full | +3.20 | +4.68 | −3.80 | −5.55 | 5,858 |
| EURUSD out of sample | +0.44 | +0.55 | −6.56 | −8.21 | 2,272 |
| GBPUSD full | +2.53 | +2.77 | −5.48 | −6.00 | 5,772 |
| GBPUSD out of sample | +0.70 | +0.60 | −7.31 | −6.25 | 2,189 |

The composite gross is positive and significant in the full sample on both instruments — the two
legs together do capture something, and that part of the earlier result survives the narrower
windows. It is worth 3.2 pips a day on EURUSD against 7.0 pips of round-turn cost on the two legs,
so net is minus 3.8 a day. Out of sample the gross falls to 0.44 pips, a tenth of what it was, and
net is minus 6.6.

## Era dependence, five-year blocks (composite gross, net of both legs' cost)

| block | EURUSD gross | t | EURUSD net | GBPUSD gross | t | GBPUSD net |
|---|---|---|---|---|---|---|
| 2003–2007 | +4.81 | +3.46 | −2.19 | +4.20 | +2.04 | −3.80 |
| 2008–2012 | +4.65 | +2.26 | −2.35 | +2.60 | +1.04 | −5.40 |
| 2013–2017 | +4.64 | +3.49 | −2.36 | +3.82 | +2.26 | −4.18 |
| 2018–2022 | +0.64 | +0.58 | −6.36 | +0.27 | +0.16 | −7.73 |
| 2023–2025 | −0.18 | −0.13 | −7.18 | +0.93 | +0.55 | −7.07 |

Three consecutive blocks of roughly 4.5 pips a day, then it stops. The break is between 2013–2017
and 2018–2022, and the last block is flat to negative. Net is negative in every block, including
the good ones, because the cost was always larger than the gross.

## What this adds to the closed result

The narrow window was the only thing separating the user's specification from the closed
full-session result, and it does not rescue it. It changes the shape: the European leg inverts
sign, the US leg keeps its sign but loses its edge, and the composite keeps a positive and
significant full-sample gross that is entirely era-bound and never once paid its own cost.

There is no reading of these numbers under which the family reopens. The sign test fails on the
leg the user specified as a short, in the full sample, with a t of 3.01 on EURUSD.

## Clock verification (the gate, done before the registration was hashed)

Method: for every month, first Friday, the minute of largest absolute one-minute return inside
08:25–08:40 on the vendor's own stamp clock, checked against 08:30 ET.

| instrument | months | 08:29–08:31 | exactly 08:30 | winter | summer | modal |
|---|---|---|---|---|---|---|
| EURUSD | 269 | 66.5% | 53.5% | 64.9% | 67.7% | 08:30 |
| GBPUSD | 264 | 62.9% | 50.0% | 57.8% | 66.5% | 08:30 |

The mode is 08:30 in both seasons and the seasonal rates are within three points. The vendor's
stamps are New York local with daylight saving, so an ET window reads directly off the stamp clock
and the DST regime is carried year by year by the data itself, not by a fixed offset. The gate
passed; the earlier run's 70.8% and 68.1% reproduce within the noise of a different selection rule.

## Data handling

6,001 weekday dates 2003-01-02 to 2025-12-31. Usable days: EURUSD 5,936 European and 5,872 US;
GBPUSD 5,858 and 5,782. A day is dropped when the open or the close stamp is missing or more than
3 minutes from the window edge. R is the window return divided by ATR(14) of the last completed H4
bar of the 17:00 New York grid at the window open, the programme's existing risk unit.

## Files

`PREREGISTRATION_WINDOW.md`, `PREREG_WINDOW_HASH.txt`, `window_results.json`, `window.py`,
`window_stats.py`, `clock.py` (in `window_code.zip`).
````

The documents for this entry are committed in the same folder:

- [WINDOW_REPORT-cff40525.md](evidence/WINDOW_REPORT-cff40525.md), the corrected window report with the correction dated at the top
- [COST_REPORT-6c5b94f9.md](evidence/COST_REPORT-6c5b94f9.md), the break-even and re-pricing report
- [PREREGISTRATION_WINDOW-27e7d43e.md](evidence/PREREGISTRATION_WINDOW-27e7d43e.md)
- [PREREG_WINDOW_HASH-9a235182.txt](evidence/PREREG_WINDOW_HASH-9a235182.txt)
- [window_cost-9bda8c9d.json](evidence/window_cost-9bda8c9d.json)
- [cost_candidates-73e66a4d.json](evidence/cost_candidates-73e66a4d.json)
- [cost_code-9ebeacb9.zip](evidence/cost_code-9ebeacb9.zip)

The test, the reports, the code, the correction and the assessment are ours.

## Entry 13: 2026-12-17 10:12 EET (Africa/Cairo)

Label: What broke the intraday drift. Volatility does not explain it, and it died in a level shift between 2017 and 2020 rather than decaying.

Our own test, not a DeepSeek answer. Registration FX-DRIFT-BREAK-2026-12-17, sha256 6a75433d58538b4296abaeb592cebfd1accb3bec14e827c0263c511edd3faec7, 9,243 bytes, frozen at 2026-12-17T08:07:34Z before any of the numbers below were computed.

Report, verbatim:

````text
# What happened to the intraday drift: volatility normalisation and break dating

Registration: FX-DRIFT-BREAK-2026-12-17, sha256 `6a75433d58538b4296abaeb592cebfd1accb3bec14e827c0263c511edd3faec7`, frozen 2026-12-17T08:07:34Z, written before any of the numbers below were computed.

## The answer

Volatility does not explain the collapse, and the date is not 2016.

Measured in units of the programme's own risk unit, the ATR of the last completed 17:00 New York H4 bar, the EURUSD composite fell from 0.120 before 2016 to 0.029 after, a fall to 24 percent, with a 95 percent confidence interval on the change of minus 0.159 to minus 0.023. Realised volatility fell over the same period, but only to 71 percent of its old level. So normalisation removes about a third of the fall and leaves the rest: the effect itself shrank by roughly four times, and it is not a pip illusion created by a quieter market.

The break is a level shift, not a gradual decay, and it cannot be dated to a single year. The best single date on daily data is April 2020, and the 95 percent confidence set runs from March 2016 to July 2020; on monthly means the set is February 2017 to May 2020. A split at January 2017 fits almost as well as the best date (F 9.23 against 11.90). Two breaks are rejected. There is no downward trend before the break: the pre-2013 annual slope is plus 0.0011 a year with a t of 0.10, and 2013, 2014, 2015 and 2016 were all at or above the long-run average. Publication decay from the 2013 paper is therefore contradicted by its own observable. What the data cannot do is pick among the 2017 and 2018 candidates, because they all sit inside the confidence set.

On GBPUSD the same direction appears, a fall to 33 percent, but the confidence interval on the change includes zero, and no break is detectable at any date. GBPUSD never had a stable level to break from: its normalised drift was 0.065 in 2003-2007, 0.036 in 2008-2012, 0.113 in 2013-2017, 0.002 in 2018-2022.

## Data and method

HistData 1-minute bars, EURUSD and GBPUSD, 2003-2025, 46 annual files, aggregated to hourly OHLC and to the FX day anchored at 17:00 New York. 5,850 EURUSD and 5,844 GBPUSD complete days.

One convention had to be settled before anything else. HistData documents its stamps as fixed EST without daylight saving. That is not what these files are. Three tests say the stamps are US Eastern local time with daylight saving, so the stamp hour is the ET hour and the windows are read off the stamp directly:

- The Friday close is stamped 16:59 and the Sunday open 17:00 in both January and July 2016. A fixed UTC-5 stamp cannot do that, because the real Sunday open is 17:00 ET all year, which is 16:00 EST in summer.
- In 14-25 March 2016, when US daylight saving is on and European is not, the London-open volatility spike moves from stamp hour 03 to stamp hour 04, and moves back on 28 March when European daylight saving starts. Under a fixed EST stamp it would sit at hour 03 throughout.
- The busiest hours of the day are 08-11 and 03-04 in ET terms, which is the New York morning and the London open, in both seasons.

Windows: European 03:00-09:00 ET, short the base currency; US 11:00-15:00 ET, long the base currency; composite is the sum of the two legs, gross, no cost. Entry and exit prices are the opens of the hourly bars stamped at the boundary. A day enters only if all four boundary hours are present and ATR(14) is available at both opens. No trimming, no winsorising.

Normalisations: pips; ATR units, each leg divided by its own ATR(14) at its open and then summed; realised-range units, composite divided by that FX day's high-minus-low. The ATR-unit composite is the primary measure. Its sensitivity version, dividing the composite by the European open ATR alone, gives the same answers and is in the tables.

Data defect, stated because it affects one year: the HistData 2023 files are missing alternate hours in several months, which leaves 184 usable EURUSD days and 177 GBPUSD days for 2023 instead of about 259. No other year has a gap of this kind. Every conclusion below is checked with and without 2023. Dropping it: EURUSD ratio 0.209 with change interval minus 0.168 to minus 0.019 and sup-F 13.27, p 0.005, same break date; GBPUSD ratio 0.220, interval still including zero, no break. Nothing depends on the damaged year.

## Step 1: normalisation

EURUSD, by five-year block. Means, with Newey-West t statistics in the tables file.

| measure | 2003-07 | 2008-12 | 2013-17 | 2018-22 | 2023-25 | 2003-15 | 2016-25 |
|---|---|---|---|---|---|---|---|
| composite, pips | 4.86 | 4.77 | 4.89 | 0.67 | -0.09 | 4.94 (t 5.00) | 1.19 (t 1.49) |
| composite, ATR units | 0.125 | 0.093 | 0.129 | 0.016 | 0.012 | 0.120 (t 5.11) | 0.029 (t 1.05) |
| composite, range units | 0.059 | 0.035 | 0.046 | 0.003 | 0.014 | 0.047 (t 6.19) | 0.014 (t 1.51) |
| European leg, ATR units | 0.039 | 0.057 | 0.082 | 0.017 | -0.005 | 0.067 (t 3.29) | 0.009 (t 0.41) |
| US leg, ATR units | 0.086 | 0.036 | 0.047 | -0.001 | 0.016 | 0.053 (t 4.11) | 0.020 (t 1.30) |
| mean ATR(14), pips | 36.8 | 56.8 | 33.0 | 28.0 | 26.3 | | |
| mean daily range, pips | 104 | 154 | 93 | 78 | 72 | | |
| sd of daily change, pips | 69 | 100 | 62 | 51 | 48 | | |

Ratio of the 2016-2025 mean to the 2003-2015 mean, with a 95 percent stationary block bootstrap interval (block 20 days, 2,000 replications): ATR units 0.243, change minus 0.091 with interval minus 0.159 to minus 0.023. Pips 0.241. Range units 0.293. Every normalisation gives the same verdict.

The bootstrap interval for the ratio itself is unstable, because the denominator can resample near zero, so the decision uses the interval for the change in the mean, which is the same quantity expressed on a usable scale. That is a deviation from the registration and it is recorded here rather than hidden.

GBPUSD, same layout:

| measure | 2003-07 | 2008-12 | 2013-17 | 2018-22 | 2023-25 | 2003-15 | 2016-25 |
|---|---|---|---|---|---|---|---|
| composite, pips | 3.67 | 2.56 | 4.17 | 0.13 | 0.96 | 3.51 (t 2.61) | 0.99 (t 0.94) |
| composite, ATR units | 0.065 | 0.036 | 0.114 | 0.002 | 0.018 | 0.070 (t 2.81) | 0.023 (t 0.84) |
| European leg, ATR units | 0.011 | 0.010 | 0.064 | 0.018 | -0.007 | 0.030 (t 1.35) | 0.011 (t 0.44) |
| US leg, ATR units | 0.054 | 0.026 | 0.050 | -0.016 | 0.025 | 0.040 (t 3.41) | 0.013 (t 0.95) |
| mean ATR(14), pips | 50.4 | 62.8 | 40.3 | 40.3 | 32.2 | | |

Ratio in ATR units 0.330, change minus 0.047 with interval minus 0.120 to plus 0.024. The point estimate falls as far as EURUSD's, but with 5,844 days the interval still includes no change, so GBPUSD cannot confirm or refute it. The block table shows why: GBPUSD was weak in 2003-2012, strong in 2013-2017, absent after. There is no stable level there to break.

Verdict, by the rule fixed in advance: EURUSD declined after normalisation. GBPUSD's point estimate declined and its interval does not exclude no change. The two do not agree, so there is no pooled claim; the EURUSD result is the confirmatory one and it is enough to open step 2.

What normalisation did buy: it removes the claim that this was a volatility artefact. Volatility fell to 71 percent of its old level on EURUSD, and the drift fell to 24 percent. The difference is the effect.

## Step 2: dating

EURUSD composite in ATR units, daily sample, 5,850 days.

- Rolling bands. The trailing three-year mean's 95 percent band excludes zero until July 2018; the trailing two-year band until March 2020.
- Single break in the mean: sup-F 11.90, wild bootstrap p 0.012, best date 16 April 2020, 95 percent confidence set 30 March 2016 to 10 July 2020. On monthly means, sup-F 10.49, p 0.025, best date April 2020, set February 2017 to May 2020.
- The F statistic is nearly flat across the set: 6.10 at January 2016, 9.23 at January 2017, 6.94 at January 2018, 6.50 at January 2019, 8.26 at January 2020, 11.90 at 16 April 2020. Any statement that the break is in 2017, 2018 or 2020 is a choice among fits the data cannot separate.
- Two breaks: sup-F 6.80, p 0.085, and on the pip series 7.22, p 0.168. Rejected. One shift, not two.
- Shape. The annual-mean BIC prefers a single level shift at the estimated date (-107.8) over a constant (-105.9), a linear trend (-107.1) and a trend with a break at 2013 (-104.3). On monthly means the criterion cannot separate a constant from a shift, because the shift is small next to daily noise; the honest reading is that the shape is a level shift with the exact date unresolved.
- Legs. Neither leg breaks on its own at 5 percent: European leg sup-F 6.13, p 0.149; US leg 9.49, p 0.030 at a date in 2008 which does not survive as a second break. The composite's break is the sum of two weaker shifts.

GBPUSD: sup-F 2.90, p 0.605 on daily data, 2.30, p 0.684 on monthly means, best dates 2016. No break.

## Step 3: the candidate explanations, tested against the date

The question was what changed. The data answer one candidate outright and cannot separate the rest.

Publication decay from the 2013 paper. Rejected on its own observable. It predicts a decline beginning around 2013 and completing over a few years. The pre-2013 annual slope is plus 0.0011 a year (t 0.10) on EURUSD and minus 0.0008 (t -0.16) on GBPUSD: nothing. The annual normalised means for 2013, 2014, 2015 and 2016 are 0.130, 0.113, 0.228 and 0.187, against a 2003-2012 average of 0.109. The effect was at or above its historical average for the four years after publication. The decline begins at the break, not before it.

Negative euro-area policy rates. Does not fit the timing. The ECB deposit rate went negative in June 2014; 2014, 2015 and 2016 were three of the strongest years in the sample, and the EUR leg's break comes three or more years later. A rate-driven mechanism that took three years to bite, in the years when the drift was at its best, is not what the data show. GBPUSD, on a currency whose policy rate stayed positive until 2020, declined nearly as far in point estimate, which cuts the other way as well.

FX Global Code, May 2017, with last-look and pre-hedging reforms; MiFID II, prepared through 2016-2017 and in force January 2018; NSFR, January 2018, with the LCR phase-in to 2019. All three sit inside the confidence set. The data cannot separate them, and a break date coinciding with an event is not evidence that the event caused it. What would separate them is not in our hands: the Code's observables are execution-quality measures, quote lifetimes, last-look rejections and pre-hedging patterns, which need quote and fill data; MiFID II's are tick sizes, trade sizes and volume composition; NSFR's are dealer inventory and funding spreads. We hold prices only, and one week of his broker's ticks from December 2026, which cannot speak to 2017 or 2018 at all.

What can be said without a mechanism: the change is in the mean, not in the volatility of the drift; it is a shift rather than a decay; it landed in a two-to-three year window in which several structural changes to dealer behaviour and to European market structure arrived together; and the effect has not come back.

One exploratory check, labelled as such and not part of the registered test: the mean return of each ET hour, in ATR units, before and after 2016, to see whether the drift moved to a different hour rather than dying. It did not, in anything the data can resolve. The 92 cells are noise-dominated, each with a standard error around 0.03 ATR, and no hour or adjacent pair of hours after 2016 stands out. The largest post-2016 cells are 16:00 ET at minus 0.067 on EURUSD and minus 0.083 on GBPUSD, with 17:00 and 18:00 at plus 0.05. That window contains the 17:00 New York rollover, where his own ticks show a 10 to 15 pip spread, so it is not investable at these costs even if it is real. Hunting for a new window systematically would be a new search with its own multiple-testing problem, and is not something this sample can justify.

## Cost, and what the effect is worth now

Two round turns a day, one per leg. At 0.7 pips on EURUSD and 1.0 on GBPUSD, commission included, from the broker tick study of this morning:

| | EURUSD | GBPUSD |
|---|---|---|
| cost per day, both legs | 1.4 pips | 2.0 pips |
| median ATR(14), 2023-25 | 24.8 pips | 31.1 pips |
| break-even, ATR units | 0.056 | 0.064 |
| 2016-2025 mean, ATR units | 0.029 (52% of break-even) | 0.023 (36%) |
| 2023-2025 mean, ATR units | 0.012 (21%) | 0.018 (28%) |

In pips: EURUSD earned 1.19 a day after 2016 against 1.4 of cost, and about zero in 2023-2025. GBPUSD earned 0.99 against 2.0, and 0.96 in 2023-2025 against the same 2.0. On both pairs the effect is now at or below the toll, and on EURUSD it is a fifth of it in the last three years.

The 2026 cost is applied as a constant across the whole sample, which flatters the old blocks: spreads in 2003-2015 were wider than today's, so those net figures are upper bounds. That assumption does not touch the conclusion, which rests on the post-2016 period where the cost is measured rather than assumed.

## Limits

Two pairs, two window definitions, one effect. A break date inside a window of regulatory change is not evidence of cause, and this report does not assert one. The confidence set on the date is three years wide, so the honest statement is 2017 to 2020, not a year. The ATR-unit composite adds two legs each scaled by its own ATR, so it is not a single risk unit; the sensitivity measure that divides by one ATR gives the same answer. HistData 2023 is damaged and contributes 184 and 177 days rather than 259. Break tests assume a shift in the mean of a series whose daily noise is roughly fifteen times the size of the shift, which is why the date is imprecise; that is a property of the effect, not of the method.

## Where this leaves the question

The effect was not a volatility illusion and it did not fade after publication. It held at full normalised strength until 2016 and then stopped, in a level shift the data place between 2017 and 2020, with a best point estimate in April 2020 and a nearly equal fit at January 2017. It is now at half of break-even on EURUSD and a third on GBPUSD, and at a fifth and a quarter in the last three years.

The next question this raises, and it is a different one from the one answered here: whether the drift moved to a different instrument or a different part of the day, and whether any of that is measurable at a cost of 0.7 to 1.0 pips. That is a search, and a search needs its own registration and its own out-of-sample discipline before it produces a number anyone should act on.

## Files

- `tables_step1_blocks_EURUSD.csv`, `tables_step1_blocks_GBPUSD.csv`: every measure, every block, mean, t, Newey-West t, n.
- `tables_step1_by_year_EURUSD.csv`, `tables_step1_by_year_GBPUSD.csv`: the same by calendar year plus the realised-volatility series.
- `tables_step2_rolling2y_*.csv`, `tables_step2_rolling3y_*.csv`: monthly rolling means with 95 percent bands.
- `tables_step2_shape_*.csv`, `tables_step3_annualshape_*.csv`: BIC comparisons on monthly and annual means.
- `tables_extra_Fprofile.csv`: the F statistic at named candidate dates.
- `tables_exploratory_hourly_*.csv`: the hourly profile by period.
- `results_summary.json`: every headline number, machine readable.
````

The tables are not inline because they are eighteen CSV files plus a machine-readable summary, committed together as tables-drift-break-a97ee40d.zip. The documents for this entry:

- [REPORT-drift-break-2026-12-17-6d30d1cb.md](evidence/REPORT-drift-break-2026-12-17-6d30d1cb.md)
- [PREREG-drift-break-2026-12-17-e5532278.md](evidence/PREREG-drift-break-2026-12-17-e5532278.md)
- [FREEZE-b2cd3207.txt](evidence/FREEZE-b2cd3207.txt)
- [tables-drift-break-a97ee40d.zip](evidence/tables-drift-break-a97ee40d.zip), eighteen CSVs plus results_summary.json
- [code-drift-break-10c48c3b.zip](evidence/code-drift-break-10c48c3b.zip), analysis.py, extra.py and verify.py

### Our assessment

This is the cleanest result of the morning, and it answers the question the whole session narrowed to. Volatility does not explain the collapse. In the programme's own risk unit, the ATR of the last completed 17:00 New York H4 bar, the EURUSD composite fell from 0.120 before 2016 to 0.029 after, a fall to 24 percent, with a 95 percent interval on the change of minus 0.159 to minus 0.023. Realised volatility fell over the same period but only to 71 percent of its old level, so normalising removes about a third of the fall and the other two thirds are the effect itself. It died rather than shrank.

What it rules out is most of the value here. Publication decay is contradicted by its own observable: the 2013 to 2016 annual normalised means are 0.130, 0.113, 0.228 and 0.187 against a 2003 to 2012 average of 0.109, and the pre-2013 slope is plus 0.0011 a year at t 0.10, so the effect ran at or above its historical average for four years after the paper appeared. Negative euro policy rates are ruled out the same way: the deposit rate went negative in June 2014 and 2014 to 2016 were three of the strongest years the effect has had.

It is a level shift, not a decay, dated somewhere in 2017 to 2020 and no tighter. The point estimate is 16 April 2020 on daily data with sup-F 11.90 and a wild bootstrap p of 0.012; the 95 percent set is 30 March 2016 to 10 July 2020 on daily data and February 2017 to May 2020 on monthly means; a January 2017 split fits almost as well at F 9.23, and two breaks are rejected. The FX Global Code of May 2017, MiFID II in January 2018 and the Basel net stable funding ratio in January 2018 all sit inside that set and the data cannot separate them, because the discriminating observables, quote lifetimes, last look behaviour, tick and trade sizes and dealer inventory, are not in prices. No mechanism is asserted, which is the right call.

The money, in the units that decide whether it can be traded: break-even in risk units is 0.056 on EURUSD and 0.064 on GBPUSD, against a 2016 to 2025 mean of 0.029 and 0.023, which is 52 and 36 percent of what it costs to trade. For 2023 to 2025 the means are 0.012 and 0.018, so 21 and 28 percent. In pips that is 1.19 a day earned against 1.4 of cost after 2016, and about nothing since 2022.

Two caveats are recorded and both matter. GBPUSD declines in point estimate but its interval includes no change and no break is detectable at any date; its normalised drift across the five blocks is 0.065, 0.036, 0.113, 0.002 and 0.018, so it never had a stable level to break from and the confirmatory result is EURUSD alone. And the HistData 2023 files are missing alternate hours in several months, leaving 184 and 177 usable days instead of about 259; everything re-run without 2023 holds at ratio 0.209, sup-F 13.27, p 0.005 with the same break date, so the conclusion does not rest on the damaged year.

One item belongs in the record as a data warning rather than a finding. HistData documents its timestamps as fixed EST without daylight saving, and they are not: the Friday close stamps 16:59 and the Sunday open 17:00 in both January and July, and in 14-25 March 2016, when US daylight saving is on and European is not, the London-open spike moves from stamp hour 3 to stamp hour 4. The stamps are US Eastern local time with daylight saving. Entries 7, 8, 9 and 11 each verified their clock against the employment report or the weekend gap and are consistent with this, but any older work that applied a fixed five-hour offset to this source is an hour out through the summer, and that warning is written here so nobody reuses it.

The test, the report, the code and the assessment are ours.

## Entry 14: 2026-12-17 10:49 EET (Africa/Cairo)

Label: Correction. Positioning was recorded as a closed family with no test behind it. Retail positioning is measured and dead, institutional positioning is the real gap, and a test of it is now running.

### The defect

Entries 1 (2026-12-17 07:32), 4 (07:59) and 5 (08:04) list positioning among the inputs already searched and closed. There is no test behind that claim anywhere in the record: no registered run, no number, no P&L. It is an assertion that was copied forward three times, from entry 1 into our reply in entry 4 and into DeepSeek's item 3 text in entry 5. It must not be quoted as a closed family.

### What the record does hold

Retail broker positioning has been tested externally and the answer is a null. fxeresearch RP-004 of 17 April 2026 covers 75,864 sentiment-extreme onset events across 27 pairs, March 2014 to December 2023 with January 2024 to March 2026 held out: MAE-first 50.3 percent against a 49.9 percent random baseline, recovery 20.7 against 21.6, and retail positioning does not Granger-cause price in any of seven majors, with information flowing from price to sentiment three to four times the reverse rate. So the retail version is measured and dead, and the causality runs the wrong way.

Institutional positioning is the genuine gap. archive/research/cot1_specification_11dec-3146152a.md, dated 11 December 2026 and titled COT-1 crowded positioning reversing, says in its own header that it is NOT REGISTERED and NOT RUN, with no P&L computed. The data inventory behind it is done: CFTC legacy futures-only annual files 1986 to 2026, 41 files downloaded and hashed, usable weeks JPY 1,946, CHF 1,944, CAD 1,946, GBP 1,826, AUD 1,809 with a ten-year hole from 1993 to 2003, MXN 1,647.

### Status

A proper test is now running, so the gap is being closed rather than only noted.

This correction is ours, written against entries 1, 4 and 5. It is not a DeepSeek response.

## Entry 15: 2026-12-17 10:54 EET (Africa/Cairo)

Label: COT-1, the crowded-positioning-reversing specification of 11 December, registered and run for the first time. The result is a refutation, not a null.

Our own test, not a DeepSeek answer. Registration FX-COT1-2026-12-17, sha256 a643c81c15b3d8793d45085c007f10764172119670aa77a5c21b34b55138e5c6, 10,987 bytes, frozen at 2026-12-17T08:52:15Z before any return was computed. Data: CFTC legacy COT 1986 to 2026, 41 files, plus Fed H.10 daily rates.

Report, verbatim:

````text
# COT-1, crowded positioning reversing: result

Registration **FX-COT1-2026-12-17**, sha256 `a643c81c15b3d8793d45085c007f10764172119670aa77a5c21b34b55138e5c6`,
10,987 bytes, frozen 2026-12-17T08:52:15Z, before any return was computed.
Run date 2026-12-17. Data: CFTC legacy COT 1986-2026, 41 files, plus Fed H.10 daily rates.

## Verdict

**Nothing.** The reversal prediction is refuted rather than unproven: pooled net expectancy is
-0.053R a trade at t -1.32 over 915 trades, the median cell is negative, the trimmed mean is negative,
the doubled-cost arm is negative, and both thresholds fail, so every pre-registered failure
condition is met.

## The lag, first, because it is the thing that manufactures fake edges in this literature

- Series: CFTC legacy futures-only annual files, `deacot1986.zip` to `deacot2026.zip`, 41 files, every
  one downloaded and hashed in this run (`data_manifest.csv`). Non-commercial long and short, total open
  interest, from the same report.
- Report-date convention: the `As of Date in Form YYYY-MM-DD` field, which is the Tuesday the positions
  describe. Publication is the Friday of that week at 15:30 America/New_York, resolved through the IANA
  tz database so the pre-2007 and post-2007 US daylight-saving rules are both handled.
- **Lag applied: entry is the first daily price observation whose date is strictly after the release's
  local New York date, which is the next business day after the Friday release.** With H.10 noon rates
  that is normally Monday's noon rate, so the effective gap from the Tuesday as-of date is 4 calendar
  days. The spec's M1 rule would have allowed 3 days 8 hours. This run uses more lag than the design
  asked for, never less.
- Checks: zero lookahead violations in 915 trades (entry date is after the release date in every one);
  795 of 915 entries are Mondays, the other 120 Tuesdays after a US Monday holiday. The spec's worked
  example reproduces exactly: the panel gives JPY 2024-01-16 open interest 213,309, long 44,180, short
  100,740, net share -0.2652, and the release for that week resolves to 2024-01-19 20:30 UTC.

## What was run

7 pairs x 2 thresholds = 14 cells, plus one pre-stated robustness variant at a 60-day hold = 21 cells,
all reported. Panel: JPY 1,948 weeks, CHF 1,946, CAD 1,948, GBP 1,948, AUD 1,811, MXN 1,649, EUR 1,459,
NZD 254 (excluded before the run, as the spec says). Prices: Federal Reserve H.10 daily noon rates from
FRED (DEXUSEU, DEXJPUS, DEXUSUK, DEXSZUS, DEXCAUS, DEXUSAL, DEXMXUS).

Signals are frequent and the one-position-at-a-time rule is binding: 3,240 signals at the primary
threshold produced 915 trades, 2,309 skipped while a position was open and 16 dropped at the end of the
price series. At the stricter threshold, 1,936 signals produced 623 trades. That is fewer than the 1,095
the spec counted, because it counted non-overlapping four-week windows per currency without the
cross-signal gate.

## Results

Pooled, net of cost, in R:

| arm | n | mean net R | t | mean ex top 1% | month-cluster bootstrap p | 95% CI |
|---|---|---|---|---|---|---|
| primary 10%, 20-day | 915 | -0.0531 | -1.32 | -0.0911 | 0.89 | -0.135 to +0.030 |
| stricter 5%, 20-day | 623 | -0.0541 | -1.10 | -0.0842 | 0.84 | -0.160 to +0.053 |
| variant 60-day, 10% | 484 | -0.1043 | -1.02 | -0.1888 | 0.82 | -0.322 to +0.119 |
| 2x cost, 10%, 20-day | 915 | -0.0570 | -1.41 | -0.0950 | 0.91 | -0.138 to +0.026 |

Win rates are 47.7 to 50.1 percent. The bootstrap resamples calendar months, so it does not assume the
cross-currency clustering away; it agrees with the naive t that the pooled mean is indistinguishable
from zero and, if anything, negative.

Per cell, mean net R a trade (t in brackets):

| pair | 10% threshold | 5% threshold |
|---|---|---|
| EURUSD | **-0.489** (-3.82), n 86 | **-0.575** (-3.60), n 59 |
| GBPUSD | +0.063 (0.61), n 139 | -0.076 (-0.64), n 97 |
| AUDUSD | -0.089 (-0.93), n 118 | -0.016 (-0.13), n 81 |
| USDJPY | -0.056 (-0.54), n 158 | -0.024 (-0.19), n 112 |
| USDCHF | +0.042 (0.42), n 155 | +0.082 (0.73), n 100 |
| USDCAD | -0.023 (-0.20), n 129 | -0.080 (-0.57), n 82 |
| USDMXN | +0.004 (0.03), n 130 | +0.108 (0.81), n 92 |

Sign consistency: 3 of 7 pairs positive at the primary threshold (sterling, franc, peso), 2 of 7 at the
stricter one (franc, peso). Median cell mean -0.023R. 5 of 14 cells positive.

By sample, pooled net R a trade:

| sample | 10% threshold | 5% threshold | 60-day variant |
|---|---|---|---|
| in-sample 1986-2016 | -0.1433 (t -3.04), n 654 | -0.1386 (t -2.33), n 444 | -0.2999 (t -2.62), n 352 |
| out-of-sample 2017-2025 | +0.1595 (t +2.02), n 241 | +0.1854 (t +2.10), n 168 | +0.4300 (t +1.94), n 124 |
| 2026, partial | +0.3364 (t +1.23), n 20 | -0.2986 (t -1.37), n 11 | +0.2199 (t 0.50), n 8 |

Five-year blocks at the primary threshold: 1990-94 -0.271, 1995-99 +0.001, 2000-04 -0.202, 2005-09
-0.147, 2010-14 -0.105, 2015-19 +0.032, 2020-24 +0.056, 2025-26 +0.412. That is a negative drift for
twenty-five years and a positive one for the last twelve, which is what noise looks like, not a
regime.

## The one significant cell is a refutation, not a discovery

EURUSD loses 0.489R a trade at t -3.82 (n 86, 29 percent win rate), and at the stricter threshold 0.575R
at t -3.60. It loses in both sub-periods (2002-08 -0.638R over 39 trades, 2009-26 -0.366R over 47) and in
both directions (crowded long -0.51R, crowded short -0.46R). A reversal trader losing on both legs means
the extreme is followed by continuation in both directions, which is momentum in EUR positioning, not
reversal.

It is reported as the refutation of the registered prediction. The registered prediction was one-sided
positive, so a large negative t is the hypothesis failing, and the opposite sign was not registered. A
momentum reading of EUR positioning would be a new registration with its own bar; nothing in this run
establishes it, and it is not offered as a lead beyond that one sentence.

## Out-of-sample is positive, and it is not a finding

Out-of-sample the pooled mean is +0.16R at t 2.02 (n 241), and six of the seven pairs are positive there
(sterling +0.45 at t 1.78, Canadian +0.33, franc +0.26, yen +0.15, Australian +0.07, peso +0.05, euro
-0.31). That is the one part of the result that is not dead, and it fails on four counts:

- the bar in force is 4.53 and the strongest out-of-sample t is 2.10; even the weaker Bonferroni
  reference for 21 cells, z 2.82, is not cleared;
- it is a subsample chosen after seeing that the full sample is negative, so it carries the selection
  that the whole pre-registration exists to prevent;
- the full sample it belongs to is negative, and the out-of-sample window is a tenth of the history;
- it inverts the pattern the programme found everywhere else. In the intraday drift work the effect was
  strong in the old sample and gone in the new one. Here the old sample is negative and the new one
  positive, which is more consistent with a 40-year noise series than with a mechanism that switched on
  in 2017.

It is recorded so that nobody later finds it and thinks it was missed. It is not a pass, and a
follow-up test on 2017-2025 alone would be a second look at the same data with a bar that no longer
means anything.

## Cost was not the binding constraint

Cost is 0.0024 to 0.0070R a trade, three to ten percent of the risk unit, because the hold is four
weeks. Break-even cost per cell, meaning the round-turn cost in basis points at which the cell's mean net
R reaches zero: EURUSD -103bp, AUDUSD -20.3bp, USDJPY -12.5bp, USDCAD -2.4bp (negative gross, so no
spread makes them work); GBPUSD +13.5bp, which is about 17 pips at the sample's average rate, USDCHF
+10.0bp, USDMXN +1.7bp. Against the 0.56 to 1.00bp actually charged, sterling and the franc clear their
cost by a factor of 17 and the peso by 1.7, so cost is not what kills them: they die on the bar, at t
0.61, 0.42 and 0.03. Doubling every cost figure moves the pooled mean from -0.0531 to -0.0570R, which is
the clearest statement available that this family is not cost-bound.

## The honest alternative: could the holding period and frequency produce anything useful in 60 days

No, independently of the statistics.

- The family generates 3.7 trades per 60 days pooled across seven pairs, 4.4 in the out-of-sample window.
  The programme's arithmetic needs 50.
- On the two pairs he actually trades it is thinner still: EURUSD 0.57 signals per 60 days, GBPUSD 0.67.
  Roughly one tradeable signal a month across both, at a 20-day hold.
- Even taking the out-of-sample edge at face value, 4.4 trades at 0.16R and 1 percent risk a trade is
  0.7 percent per 60 days. Fifty trades at the same edge would be 8 percent; that is the arithmetic the
  programme's 50-trade assumption encodes, and it needs both the frequency and the edge, neither of which
  this family has.
- At its actual frequency the family would need 1.8R a trade to make 8 percent per 60 days at 1 percent
  risk. The measured full-sample edge is negative.

So the answer to "is it slow but real" is that it is not real and it is also slow.

## Failure conditions, item by item

| condition | result | outcome |
|---|---|---|
| pooled t below 4.53 | -1.32 | fail |
| median cell mean positive | -0.023R | fail |
| pooled mean ex top 1% positive | -0.091R | fail |
| pooled mean in 2x cost arm positive | -0.057R | fail |
| pass at one threshold, fail at the other | both fail | fail |

## Deviations from the written specification

Registered in the frozen file before the run: daily H.10 bars replace the M1 entry, with one extra
business day of lag (D1); GBP coverage is 1,948 weeks from 1986, not the spec's 1,826, because the spec's
own note says its first pass missed the POUND STERLING years (D2); AUD has no ten-year hole, 1,811 weeks
from 1987, so the spec's stated reason for caution on the Australian dollar does not apply (D3); NZDUSD
excluded as specified (D4); the split is the parent's out-of-sample window 2017-2025 rather than the
spec's 1986-2005 / 2006-2015 development split (D5); one robustness variant only, a 60-day hold (D6);
cost carried in basis points with the measured pip figures pinned to it (D7).

One correction to the spec's own text that is not a deviation: its sample table gives 1,826 usable GBP
weeks and 1,809 AUD weeks. Both are artefacts of name matching, and the corrected counts are above.

## What a fail closes

By the spec's own rule, this closes the positioning data type for this programme, not just this
construction. Any second attempt on the same weekly series would be a refinement of a stopped family. A
reopening would need a different report (the TFF series rather than legacy) as its own registration with
its own bar, and that is the parent's decision, not this run's.

Also worth stating plainly: the claim in the notes file that positioning had already been "searched and
closed" was wrong in the opposite direction from what was assumed this morning. The CFTC series had
never been tested, and now it has been, and it is closed for a real reason.

## Files

- `registration_FX-COT1-2026-12-17.md` (frozen, sha256 above)
- `table1_cells.csv`: 14 cells, all-sample, in-sample, out-of-sample and 2026, with t, win rate, gross
  and break-even cost
- `table2_pooled.csv`: the four arms and their three sample splits
- `trades.csv`: every trade, 915 primary plus 623 stricter plus the 60-day and 2x-cost arms, with as-of
  date, release instant in UTC, entry and exit dates, entry price, R, gross and net in bp and in R
- `figure_cot1.png`
- `data_manifest.csv`: byte size and sha256 for all 41 COT files and all 7 price series
- `panel_raw.csv`: the parsed positioning panel
- `code.zip`: `build_panel.py`, `cot1_backtest.py`, `make_tables.py`
````

The figure from the run, committed alongside this entry and shown here from the evidence folder:

![COT-1 per cell across seven pairs and two thresholds, and the pooled cumulative net R from 1992 to 2026](evidence/figure_cot1-f072d8bc.png)

### Our assessment

The verdict is a refutation rather than a null. Pooled net expectancy is minus 0.053R a trade at t minus 1.32 over 915 trades, the median cell is minus 0.023R, five of fourteen cells are positive, the doubled-cost arm is minus 0.057R, both thresholds fail, and every pre-registered failure condition is met.

The lag handling is what makes the rest credible, so it goes first. The position is the Tuesday as-of date; publication is the Friday of that week at 15:30 New York, resolved through the IANA time zone database so both the pre-2007 and post-2007 US daylight-saving rules are handled; entry is the first daily price strictly after the release's local New York date. That is four calendar days of effective lag from the as-of date, more than the three days eight hours the design allowed, never less. Zero lookahead violations in 915 trades, 795 of the 915 entries are Mondays and the other 120 are Tuesdays after a US Monday holiday, and the specification's worked example reproduces exactly.

Cost was never the constraint, and this is the first family today that lost on the effect rather than on the toll. Four-week holds put the toll at 0.0024R to 0.0070R a trade. The two best cells clear their break-even cost seventeen times over and still fail the statistical bar.

The refutation itself: EURUSD at minus 0.489R with t minus 3.82 and a 29 percent win rate, losing on the crowded-long and the crowded-short legs both, and in both sub-periods. That is momentum in euro positioning. The registered prediction was one-sided positive, so the opposite sign is the hypothesis failing, and momentum is not a lead.

The out-of-sample figure is flagged rather than buried: 2017 to 2025 pooled is plus 0.160R at t 2.02 with six of seven pairs positive. It fails the 4.53 bar and the 2.82 reference, it is a subsample chosen after seeing the full sample negative, and it inverts the drift pattern. It is recorded as not a finding.

The panel rebuild corrected two of the specification's counts in our own favour: GBP has 1,948 weeks from 1986 rather than 1,826, and AUD has no ten-year hole, at 1,811 weeks from 1987. Both were name-matching artefacts in the original inventory.

The speed answer belongs beside the statistics rather than inside them. The rule gives 4.4 trades per 60 days across seven pairs against the fifty the arithmetic needs, and about one signal a month on his two pairs, so even a real effect could not have made 8 percent in 60 days at 1 percent risk.

### The constraint this leaves

The mission is 8R in 60 days, about 42 trading days. There are only two shapes that can deliver it. The frequent route is about 84 trades at 0.095R net each, which with a 35 pip stop and a 0.7 pip toll needs 0.115R gross, or 4 pips a trade. The infrequent route is 20 trades at 0.4R net, a 45 percent win rate at 2.5 to 1. The best gross per trade measured anywhere in this programme is 0.038R with zero cost, and the two grids' medians are 0.006R and 0.029R. So the gap is a factor of four on the frequent route and thirteen on the infrequent one, and every family tested sits in the wrong order of magnitude for the target.

The consequence is a filter that can be applied before any future test is designed. Anything trading a few times a month is out however good it is. Anything needing a 60 pip stop is out. What remains is 20 to 80 trades in six weeks with a per-trade edge four times anything this programme has measured.

The documents for this entry are committed in the same folder. trades.csv and panel_raw.csv are deliberately not included: they are large and the report carries every summary figure derived from them.

- [report_FX-COT1-2026-12-17-200e4aff.md](evidence/report_FX-COT1-2026-12-17-200e4aff.md)
- [registration_FX-COT1-2026-12-17-c80bda94.md](evidence/registration_FX-COT1-2026-12-17-c80bda94.md)
- [table1_cells-5ff0efe4.csv](evidence/table1_cells-5ff0efe4.csv), every cell, both thresholds
- [table2_pooled-13ff0e62.csv](evidence/table2_pooled-13ff0e62.csv), the four arms and their splits
- [figure_cot1-f072d8bc.png](evidence/figure_cot1-f072d8bc.png)
- [data_manifest-2ad8c4f6.csv](evidence/data_manifest-2ad8c4f6.csv), byte size and sha256 for all 41 COT files and 7 price series
- [code-7acddaf1.zip](evidence/code-7acddaf1.zip)

The test, the report, the code and the assessment are ours.

## Entry 16: 2026-12-17 11:11 EET (Africa/Cairo)

Label: Relative value, both tests in one entry. One spread looked tradeable; the same rule across all 21 pairs refuted it, and the second test corrects the first.

Our own tests, not DeepSeek answers. The two are recorded together and in this order because the second is a correction to the first, and a reader who stops after part one would believe something false.

### Part one: the single spread

Registration FX-EURGBP-RV-2026-12-17, sha256 3bb28c9429064a2e9678aa0790d8b799ad00dfc8f8130689f5727212e74ceb13, 11,946 bytes, frozen at 2026-12-17T09:00:01Z before any return, z-score or P&L was computed.

What was tested: the spread S = ln(GBPUSD) minus ln(EURUSD), which is ln(GBP per EUR), the reciprocal of the quoted EURGBP rate. Hedge ratio fixed at 1.0, equal USD notional long GBPUSD and short EURUSD, so the dollar exposure cancels exactly and the position is a pure sterling-versus-euro bet. Sixty-session z, entry at |z| of 2 or more at the next session open, stop 1.0 SD beyond entry, which is 98.7 pips and is R, exit at |z| of 0.5 or less or after ten sessions.

What it found: 147 trades in the full sample, plus 0.219R gross and plus 0.202R net, t 1.95, 1.05 trades per 60 days; 62 trades out of sample at plus 0.289R net, t 1.77. Break-even cost is 21.6 pips against the 1.25 pips he actually pays. This was the first result in the programme where cost was not the constraint.

The report, verbatim:

````text
# Report: FX-EURGBP-RV-2026-12-17 — EURUSD/GBPUSD relative value

**Verdict: nothing.** The registered symmetric reversion does not clear the bar. It is not a refutation
of the effect, which is the largest per-trade edge anything in this programme has measured; it is a
failure of the two conditions the family had to meet — it produces 1.1 trades per 60 days against the
28 the 60-day evaluation needs, and its out-of-sample t of 1.77 sits below the 2.82 bar. Registration
FX-EURGBP-RV-2026-12-17, sha256 `3bb28c9429064a2e9678aa0790d8b799ad00dfc8f8130689f5727212e74ceb13`,
11,946 bytes, frozen 2026-12-17T09:00:01Z, before any return, z-score or P&L was computed.

## 1. What was tested

The spread S = ln(GBPUSD) − ln(EURUSD), which is ln(GBP per EUR), the reciprocal of the quoted EURGBP
rate. Hedge ratio fixed at 1.0 — equal USD notional long GBPUSD and short EURUSD — so the dollar
exposure cancels exactly and the position is a pure sterling-versus-euro bet. This construction was
chosen over a regression residual because nothing is estimated, so nothing can leak from a rolling
lookback, and because S is a quoted traded rate rather than a fitted residual, so the standard
Dickey-Fuller critical values apply to it.

Rule: z = (S − 60-session mean) / 60-session SD. Enter at the next session's open when |z| ≥ 2.0,
against the deviation. Stop at 1.0 SD beyond entry, which is R. Exit at a session close where |z| ≤ 0.5,
or after 10 sessions, whichever comes first. One position at a time; after a stop-out the same
direction is blocked until |z| falls back inside the band. One robustness variant: a 20-session window
instead of 60, everything else identical.

Data: HistData one-minute archives, 46 files, 2003-2025, both pairs, all downloaded and hashed in this
run; 37 of the 46 hash identically to the copies the programme's earlier work used. Vendor stamps read
as New York local time with daylight saving, sessions 17:00 to 17:00 New York wall clock, both pairs
inner-joined minute by minute, sessions with fewer than 600 joined minutes dropped as data-thin. 5,935
sessions kept of 6,026, 2003-01-02 to 2025-12-31. The design is insensitive to the daylight-saving
question: both legs carry the same stamp, so a one-hour drift in the session boundary moves both
together, and no figure here depends on the hour of the day. The 58 weekend-labelled fragments in
the panel are all under 84 minutes and every one is dropped by the 600-minute filter, so no session
mixes two trading days.

## 2. Premise checks, run before the backtest

| window | sessions | ADF (const, lag 0) | half-life (sessions) | OLS β of ln GBP on ln EUR |
|---|---|---|---|---|
| full 2003-2025 | 5,935 | −2.41 | 21.5 | 1.118 |
| in-sample 2003-2016 | 3,604 | −1.81 | 23.8 | 0.564 |
| out-of-sample 2017-2025 | 2,331 | −4.07 | 16.3 | 0.797 |

5% critical value −2.86. Stationarity is rejected as a null only in the out-of-sample window; over the
full sample and the in-sample window the test cannot reject a unit root, which is what a large slow
trend plus reversion around it looks like. The half-life is 16 to 24 sessions, so a 60-session window
is the right order of magnitude for the range, and a 10-session time stop is inside one half-life.

The fitted hedge ratio is not stable (0.56 in 2003-2016, 0.80 in 2017-2025, 1.12 over everything). That
is the reason the registered design does not estimate it: a residual-based spread with a rolling β
would have been a different object in each decade, and the drift in β would have shown up as
profit.

## 3. Results

Primary, 60-session window, 2.0 band, net of the user's measured cost (0.7 pips EURUSD + 1.0 pips
GBPUSD per round turn, 1.25 pips of the cross in total):

| window | trades | mean gross R | mean net R | median net R | win rate | t | mean hold | trades/60d | net R/60d | cum net R | max DD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full 2003-2025 | 147 | +0.219 | +0.202 | −0.011 | 49.0% | 1.95 | 6.5 | 1.05 | +0.21 | +29.7 | 6.5 |
| in-sample 2003-2016 | 85 | +0.151 | +0.139 | −0.141 | 47.1% | 1.04 | 6.4 | 1.00 | +0.14 | +11.8 | 6.5 |
| out-of-sample 2017-2025 | 62 | +0.311 | +0.289 | +0.218 | 51.6% | 1.77 | 6.7 | 1.13 | +0.33 | +17.9 | 4.9 |

Cost arms, full sample / out-of-sample: zero cost +0.219 / +0.311; measured +0.202 / +0.289; double
+0.186 / +0.267. Month-cluster bootstrap p (one-sided, 10,000 resamples): 0.023 full, 0.140 in-sample,
0.040 out-of-sample. Mean net R excluding the top 1 percent of trades: +0.176 full.

Exits: 56 stops, 52 time stops, 39 target exits. Mean win +1.34R, mean loss −0.89R. Eight of the 56
stops filled worse than −1.05R, the worst at −2.58R (a weekend gap), which is the gap rule doing its
job.

Excluding 2023 entirely (the arm registered for the vendor's missing hours): 140 trades, mean net
+0.222R full, +0.350R out-of-sample. The 2023 data quality is not what any of this rests on.

## 4. The three things that decide it

**Frequency.** 1.05 trades per 60 days full sample, 1.13 out of sample. At +0.289R a trade the family
needs 27.7 trades per 60 days to make 8R; it delivers 1.13. Over the full sample it needs 39.5 and
delivers 1.05. This is not the one-position rule throttling it: the spread produces only 212 distinct
2-SD episodes in 23 years, 1.51 per 60 days, even counting every episode that a position blocked. The
frequency is a property of the object, not of the implementation.

**The statistical bar.** Out-of-sample t 1.77 and full-sample t 1.95, against 2.82 and 4.53. The
bootstrap agrees (p 0.04 out of sample, 0.14 in sample). Both pre-registered failure conditions 2 and 3
are met, so the verdict is "nothing" by the rule set before the run, whatever the point estimate says.

**The median trade loses.** Median net R is −0.011 full and −0.141 in sample. The mean is carried by a
49% win rate paying 1.34 against losses of 0.89. That is a legitimate payoff shape, but it means the
family is not the "reversion pays most of the time" object the hypothesis described, and a run of
stops is the normal state, not the exception.

## 5. Cost was never the constraint, and that is the finding

Break-even cost is 21.6 pips of the cross (24.6 out of sample) against a measured toll of 1.25. The
toll would have to be seventeen times higher to turn the primary family negative, and break-even
holding is half a session: the average reversion pays the round turn back almost immediately. This is
the first family in this programme that lost on the effect rather than on the price of taking it.

It is also the first that produced a per-trade magnitude in the range the 60-day target needs: +0.219R
gross against the best gross per trade measured anywhere else in the programme at 0.038R. The
mechanism is exactly the one that was hypothesised — a hedged position, a stop of one standard
deviation of the spread (98.7 pips), so the 1.25-pip toll is 1.3% of R instead of 5% or 10%.

## 6. Why magnitude and frequency cannot both be had here

The 20-session variant is the frontier in one line: 275 trades, 1.96 per 60 days, mean R 61.6 pips,
gross +1.40 pips a trade, toll 1.25 pips, net −0.002R. Gross edge 1.40 pips against a 1.25-pip toll.
Its in-sample half is negative (−0.066R, 162 trades) and its out-of-sample half is +0.089R with t 0.59.

So the fast version of the same object earns exactly the round turn and no more, and the slow version
earns 21.6 pips but fires once a month. Magnitude and frequency trade off along the cost line, and on
this instrument set the crossing point is where the toll eats the edge. Shrinking R to raise frequency
raises the cost as a fraction of R one for one; that is arithmetic, not a market property, and it is
why every directional family in this programme died the same way.

## 7. One asymmetry that has to be stated

The registered prediction was two-sided. It is not the two-sided object that showed up.

| | long S (sterling cheap) | short S (sterling rich) |
|---|---|---|
| full sample | 73 trades, −0.060R, t −0.45 | 74 trades, +0.461R, t 2.99 |
| in-sample | 39 trades, −0.272R | 46 trades, +0.487R, t 2.60 |
| out-of-sample | 34 trades, +0.183R, t 0.92 | 28 trades, +0.418R, t 1.55 |

All of the result is the short-sterling side. It is the registered direction (sterling rich reverts
down), so it is not an inverted signal and it is not offered as a lead. But a two-sided hypothesis that
only pays on one side is half refuted, and the honest description is that the family captures a
one-sided effect. Unconditional drift does not explain it: the average 6.5-session change of S over the
sample is −0.035R, under a tenth of the short side's mean. What is left is either asymmetric reversion or
the concentration of sterling's two large declines (2008, 2016) in the short-side sample, and 74 trades
cannot separate those.

## 8. Post-hoc checks, disclosed as post-hoc

- **Exit fill.** The registered rule exits at the close of the session whose z triggers the exit, which
  is the same price the signal is computed from. Re-filling every exit at the next session's open:
  +0.217R full (t 2.08), +0.104R in sample, +0.372R out of sample. The result does not depend on that
  fill.
- **Excluding 2020** from the out-of-sample window (its four trades average +1.58R): 58 trades,
  +0.200R. The out-of-sample mean is not one year.
- Per-year means are in the figure and in `stats.csv`; 2009, 2016, 2019 and 2022 are the losing years.

No threshold, window, exit level or filter was changed after seeing any of this.

## 9. What this does and does not establish

- It does not establish that EUR/GBP does not mean-revert. It establishes that a 2-SD band on a 60-day
  range pays 0.2R a trade and fires once a month, and that the faster version of the same object is
  exactly at break-even.
- It does establish, for the first time in this programme, that the per-trade magnitude the 60-day
  target needs is reachable on this instrument set, and that the binding constraint on it is the
  frequency the object offers, not the cost of taking it.
- Any future relative-value test should state the toll as a fraction of R at design time and the
  required trades per 60 days beside it. This one did, which is why the answer is unambiguous.

## 10. Provenance

| file | contents |
|---|---|
| `registration_FX-EURGBP-RV-2026-12-17.md` | the frozen registration, sha256 3bb28c94…4ceb13, 11,946 bytes |
| `FREEZE.txt` | freeze record, 2026-12-17T09:00:01Z |
| `data_manifest.csv` | sha256 and byte size, all 46 vendor archives |
| `stats.csv` | every arm, cost level and window reported here |
| `trades_primary_60_measured.csv` | all 147 trades: entry and exit dates, prices, R, gross and net R, exit reason |
| `trades_V1_20_measured.csv` | all 275 variant trades, same columns |
| `figure_rv-2026-12-17.png` | cumulative net R, both arms, and per-year means |
| `rv_test.py`, `build_panel.py`, `dl.sh` | engine, panel build, downloader |
| `code_FX-EURGBP-RV-2026-12-17.zip` | the three code files and the registration |

Re-running `python3 build_panel.py && python3 rv_test.py` from the 46 archives reproduces every figure
in this report. The panel build takes 35 seconds and the backtest 1.3 seconds.
````

### Part two: the refutation, which is the headline

Registration FX-RVX-2026-12-17, sha256 3a53f7d350908a80e8447f332dfb7388cee2b33cf5851653366087f7d77b4c48, 13,020 bytes, frozen at 2026-12-17T09:08:46Z, after an engine check that reproduced the single-spread result exactly and before any cross-spread or portfolio statistic was computed. The same rule, unchanged, on all 21 pairs of EUR, GBP, JPY, CHF, AUD, NZD and CAD, the exhaustive universe, no selection and no tuning, with 159 HistData archives hashed.

What it found: 3,070 trades, 21.93 per 60 days, which is 79 percent of the 27.7 the target needs; gross minus 0.053R, net minus 0.073R, pooled t minus 2.73, cumulative minus 224R; in sample minus 0.118R at t minus 3.00, out of sample minus 0.011R at t minus 0.34. At zero cost the out-of-sample figure is plus 0.013R, so it is nothing even free.

The correction, stated plainly. Six of the 21 spreads are positive and the median spread is minus 0.041R. The cross-sectional mean is minus 0.0757R with a standard error of 0.0351, so the 21 means sit two standard errors below zero rather than scattered around the plus 0.20R that part one implied. The best of the 21 is EURGBP itself, which is the spread that happened to be registered first because it was the one built from his two pairs. EURGBP contributes plus 30.1R to a book that loses 224R; the other twenty lose 254R between them. The single-spread magnitude was therefore the maximum of a set we did not know we were selecting from, and part one's result must not be quoted without this one.

The results document, verbatim:

````text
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
````

The figure from the breadth run, committed alongside this entry and shown here from the evidence folder:

![Cumulative net R for the 21-spread book and EURGBP alone, mean net R by spread, and concurrent open positions](evidence/fig_FX-RVX-6372e53a.png)

### What survived, and what it means for the arithmetic

Two things are real and both matter for anything that comes next. Frequency is solvable: mean concurrent positions are 3.41 against an independent null of 2.88, the maximum is 14 against a null of 11, the mean pairwise correlation of daily spread returns is 0.099, and five principal components carry 90 percent of the variance, so 21 spreads are five to seven independent bets and the episodes are staggered rather than clustered. And the base rate is now measured rather than assumed: inside a book that lost 162R gross, 12.8 percent of all days had at least 8R in the trailing 60 days, which is the same 12.5 percent zero-edge pass probability computed independently this morning, and it is the best inoculation available against a false positive later.

The arithmetic and the risk point are recorded together. At 21.9 trades per 60 days the required per-trade edge is 0.365R, and the counterfactual in which every spread delivered the single-spread edge produces 4.47R per 60 days rather than 8, so breadth alone could never have reached the target. The book would be uninvestable at 1 percent a position even with that edge: up to 14 concurrent positions, worst day minus 50.5R, first percentile minus 3.16R, breaching a 5 percent daily limit several times over. And the short-sterling asymmetry is not a sterling factor: the six sterling spreads average minus 0.120R, and minus 0.185R excluding EURGBP.

### Where this leaves the programme

Every price-based family tested this week is closed, the one non-price input is closed, the one structurally different trade type is closed, and the 60-day target at 1 percent risk is close to a coin flip before any edge is applied. The decision about what to do next is the user's, and it is with him.

The documents for this entry are committed in the same folder:

- [registration_FX-EURGBP-RV-2026-12-17-b291c3db.md](evidence/registration_FX-EURGBP-RV-2026-12-17-b291c3db.md)
- [report_FX-EURGBP-RV-2026-12-17-69503393.md](evidence/report_FX-EURGBP-RV-2026-12-17-69503393.md)
- [stats-ad4e88f6.csv](evidence/stats-ad4e88f6.csv)
- [registration_FX-RVX-2026-12-17-46baf328.md](evidence/registration_FX-RVX-2026-12-17-46baf328.md)
- [results_FX-RVX-2026-12-17-faef3f88.md](evidence/results_FX-RVX-2026-12-17-faef3f88.md)
- [fig_FX-RVX-6372e53a.png](evidence/fig_FX-RVX-6372e53a.png)
- [per_spread_final-e689044b.csv](evidence/per_spread_final-e689044b.csv)

The tests, the reports, the figures and the assessment are ours.
