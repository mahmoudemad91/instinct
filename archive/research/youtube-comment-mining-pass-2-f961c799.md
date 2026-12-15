# YouTube mining, pass 2: rule sheets in descriptions, comments for replication

Session: 12 Dec 2026, 06:57-07:03 EET. Cloud browser config-a, single tab, human pacing. No challenge, captcha or sign-in prompt. Read-only: no likes, replies, subscriptions or saves. Bounded to one pass as instructed.

## What was done differently

Comments were not mined for rules. Ten video descriptions were read for published rule sheets (via page text, which is cheaper than the browser), and the browser was used on ten threads only to look for two things: independent reports of having run a rule, and disagreement between two people running the same rule.

## Coverage

Descriptions read (10): v4qwe618tuw, CWfcVTu5t5g, dJ2JV8pnLOc, 2g6wobirTx0, 13mafeDZxGU, ByuHWRnz1uM, lv7izE6QmYc, 3asZj04R7M4, jgzVD3lW0uY, j0TIC-XfwA8.

Comment threads read (10, 231 comments, header counts shown where readable):

| Video | Topic | Header count | Read |
|---|---|---|---|
| 2g6wobirTx0 | EA safety limits, EURUSD M5 RSI demo robot | 0 | 0 |
| ByuHWRnz1uM | Gold Momentum EA, 87% drawdown | 0 | 0 |
| 13mafeDZxGU | 5K funded challenge, week 5 every trade | 2 | 2 |
| j0TIC-XfwA8 | Smart Gold Scalper 6.5 months | 1 | 1 |
| v4qwe618tuw | Lewis Kelly 5-rule SMC, backtested | 402 | 100 |
| CWfcVTu5t5g | Scalping entry/exit, live backtest | 10 | 6 |
| lv7izE6QmYc | SHOGUN USDJPY H4 backtest | unreadable | 0 |
| c-N73Ui4Be4 | Prop firms, "until I learned this strategy" | 31 | 7 |
| EOtyn3m22kA | 5K prop challenge passed + withdrawal | 82 | 35 |
| j-nSSaBLLPo | How to trade prop firms the right way | 455 | 80 |

Two vendor-EA videos with heavy view counts have zero comments at all (header confirms "0 Comments"), so the empty threads are not a load failure.

## The one complete mechanical rule found in this source class

2g6wobirTx0 (TradecianAlgo, "How to Stop Your EA Blowing the Account", published 2026-11-25) demonstrates its safety-limit tooling with a deliberately bare robot, stated in the description and in the video:

- Instrument: EURUSD
- Timeframe: M5
- Session: none, runs continuously
- Entry: buy when RSI is above 50, sell when RSI is below 50
- Stop: 30 pips
- Exit: take profit 60 pips, or the stop
- Size: 0.1 lot on a 10,000 demo account
- Sample shown: 14 October to 13 November, 1-minute OHLC, nine hundred trades in the month

That is a complete six-field specification. It is the only one in 1,300+ comments and 26 videos across both passes.

Gate arithmetic on it:

- Gate 1 (bets). No session filter, so signals fire around the clock. Completed trades in the author's own month: about 900, which is 900 decision points and far above the 80 minimum. Effective bets after correlation: one position at a time on one pair is a single directional bet, so the raw count is the effective count here. Gate 1 passes.
- Gate 2 (cost at a 30-pip stop). R per lot = 30 pips x $10 = $300 on EURUSD. Round turn = $5 commission + 0.78 pip spread x $10 = $12.80, which is 0.043R. Passes, narrowly. On cable the same 30-pip stop gives $5 + $10.40 = $15.40, or 0.051R, which fails by a hair. On the yen pair, 30 pips is about $200 per lot and the round turn is $5 + 0.90 pip x $6.67 = $11.00, or 0.055R, which fails.
- First screen (who is on the other side, and are they still there). Nothing. RSI above 50 on a five-minute chart is a momentum tilt with no stated reason the other side is systematically wrong, and the author presents the robot as a teaching vehicle for safety limits, not as an edge. It dies here, not on either gate.

The point worth keeping: both quantitative gates can be cleared by a rule with no economic reason at all. The gates filter cost and count, not sense.

## Negative replication

- ORB family, independent backtest, negative: "I backtested all those strats as well and none of them came back positive for me on NQ or ES" (@jimwokeup, UFjajYgJBHg, pass 1). This is the only comment in either pass where someone states they reproduced a published rule set and got nothing.
- ORB family, crowding explanation from a practitioner who tried it: retail flow into the pattern is itself the reason recent years look good, which makes the recent sample the worst guide (@cylogwag, same video).
- Frequency ceiling stated plainly: "This works every time it happens. It just doesn't happen very often." (@Bigdog1949-n5x, same video). A rule whose own advocates concede the opportunity is rare cannot reach 80 bets in 60 days.
- Prop-firm discipline rules, negative replication of the discipline rather than the rule: multiple independent reports of blowing accounts by breaking the stated risk limits, not by the rule failing. Three PA accounts blown in one month (@aFriCan_Boi), a 1.5M funded account nearly lost on a +$700 morning (@robertagyemankusi1167), a funded account blown on the one day the rules were not followed (@toomasula4181), 50-70 trades a day then blown accounts (@scottg8706), all in j-nSSaBLLPo. Every one of these attributes the loss to rule-breaking, which means the comments cannot tell you whether the rule works, only that the people who followed it stayed alive longer.
- SMC rules: the only substantive comment asks for the exit rule that cuts a loser before the full stop (@getgoingwithdeepak, v4qwe618tuw). That is the discretionary gap in the specification, named by a viewer rather than by us.

## Disagreement between two runners

Unchanged from pass 1 and still the most useful line in either pass: Moondog thread, same EA, same day, one broker stopped out while another took a trailing profit (VT vs Vantage), and a separate commenter puts slippage as the binding constraint above a $100k account on a $2 stop. Recorded separately in execution-variance-constraint.md.

## Verdict

This source class is empty for us. Across two passes: 26 videos, roughly 900 comments, 10 published rule sheets. One complete mechanical specification, which has no economic reason to persist. Zero candidates that reach the ranking stage. The comment sections are good for exactly one thing, which is negative replication and broker variance, and both of those are constraints on other work rather than sources of rules.
