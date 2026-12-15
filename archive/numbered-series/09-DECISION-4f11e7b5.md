# Should you pay the challenge fee

## 1. The answer

Yes, on one condition, and the condition is not about the market.

A floor-aware sizing rule run on the four surviving cells passes both phases on 57 of 60 paths with 3 breaches, at 0.55 percent risk per trade. Median time to pass is about four months, ninetieth percentile about two years. Constant risk at the same 0.55 percent passes 29 and breaches 31. Same cells, same trades, same costs. The only difference is that the sizing rule cuts the position as the account approaches the loss floor, and that single change is worth more than every strategy improvement found in two days.

The condition: the account has to be able to take the size the rule asks for. At 0.55 percent of a $5,000 account the first position is $27.50 of risk. If the minimum lot on the instrument is 0.10 rather than 0.01, the smallest position the platform will let you place is ten times that, the rule cannot be run at the bottom of its range, and the 57 of 60 does not survive. Check the minimum lot before you pay, not after.

The exact counts depend on how steeply the rule cuts size near the floor. On the same book, a linear cut gives 45 of 60 with 15 breaches, a squared cut gives 60 of 60 with none, and constant risk gives 30 of 60 with 30. Every floor-aware version beats constant risk by a wide margin, and the direction of the answer does not depend on which one you pick.

## 2. Why it works

The targets and the floor are not symmetric, and that asymmetry does the work.

Phase one needs 8 percent against a 10 percent floor. Phase two needs 5 percent on a fresh account with its own 10 percent floor. For a book with no edge at all, the chance of reaching the nearer barrier first is 500/900, and then 500/750 on the fresh account. Multiply them: 0.556 times 0.667 is 0.370. A fair coin game passes both phases 37 times in 100, and the rest do not lose the account, they just fail to finish.

The floor-aware rule turns the paths that would have breached into paths that stall: as equity falls toward the floor, the position shrinks, so the account stops falling fast enough to breach and waits instead. With the measured drift, 37 in 100 becomes 95 in 100, because the waiting is no longer wasted. The rule does not create the edge. It buys the time for the edge to work, and it costs almost nothing because the paths it slows down were going to fail anyway.

That is the whole mechanism, and it is the reason the deadline mattered so much. With a sixty-day clock the waiting was fatal and the arithmetic was unwinnable. Without one, waiting is free.

## 3. The edge, and what it is made of

Four cells survived the cost and fill audit. Their net expectancy per trade, after the measured spread at the risk distance each mechanism implies:

| cell | net R per trade | trades | t |
|---|---|---|---|
| Nasdaq opening range, trailed | +0.2140 | 2,374 | 3.80 |
| Gold A2 Asian range, trailed | +0.0795 | 3,153 | 2.38 |
| Gold B1 prior-session breakout, trailed | +0.0384 | 3,012 | 2.45 |
| Gold A3 New York range, trailed | +0.0334 | 2,951 | 1.02 |

Pooled: +0.0847R per trade over 11,490 trades. One of the four is not significant on its own (gold A3, t 1.02), and the three gold cells are one idea in three variants at correlations of 0.28 to 0.52, so the honest count is two independent ideas, not four.

Three facts about the edge that matter more than its size.

**The tail is not predictable at entry.** The best of 22 entry states identifies a 1.42 percent tail rate against a 0.99 percent base rate, p 0.377. Nothing you can see before the trade tells you which one is coming.

**The tail is not clustered.** 59 episodes, median gap 74 days. It is a steady rate rather than a season, which is why a long horizon helps and a short one does not.

**Part of the gold edge is a denominator effect.** 37 of the 86 gold tails sit in the bottom decile of stop distance, meaning the large R is partly a small risk unit rather than a large move. Those trades would be worth less in cash than they look in R. The Nasdaq cell does not have this problem to the same degree.

The consequence is stated plainly: the book's ratio of 0.498 is real on the measured data, and it is carried by roughly one percent of the trades. Remove that one percent and the same book at the same risk passes 6.5 percent of the time and breaches 93.5. You are not buying a smooth edge. You are buying a long series of small losses punctuated by rare large wins, and the sizing rule is what lets you survive the series.

## 4. What it costs

Time, mostly. Median four months to pass both phases, ninetieth percentile about two years, and a stalled path can sit for ten years without passing or breaching. That is the real cost: not a blow-up, a decade of nothing.

The fee, if it stalls. A stall is not a breach, and the account stays alive under the rules, but the fee is spent and the time is gone.

At 0.55 percent risk on a $5,000 account, one trade risks $27.50. To pass phase one the account needs $400 of profit and to pass phase two another $250, and the book's measured drift delivers that in months rather than days.

## 5. What would make this wrong

**The drift not persisting.** Every number above is a statement about the past fifteen years repeating. The four cells produced +0.0847R a trade across 11,490 trades; if the next 1,000 trades produce zero, the answer changes from 95 in 100 to the fair-game 37 in 100, and the sizing rule does nothing except delay the failure.

**The minimum lot.** If the smallest position is 0.10 lots on the instruments the book trades, every size is multiplied by ten, the floor-aware rule cannot operate below its top end, and the breach rate returns to the constant-risk figure. This is a platform fact, checkable in a minute, and it reverses the conclusion.

**A single trade larger than the floor.** At 0.55 percent risk the account can absorb 18.2 risk units before the floor is hit (10 percent divided by 0.55). The worst single trade in 11,490 is 3.46R, so the observed maximum is a fifth of the distance. A gap through a stop, an exchange halt, or a broker error could exceed it. The bad print already found in this data, a +331R row on an 83 basis point risk unit, is the same failure in the opposite direction, and it took a dedicated scan to find.

**The firm's judgement.** The rules include discretionary conduct clauses, listed in section 7. A strategy that trades the same setup repeatedly across correlated instruments, at a size the firm considers disproportionate, is the kind of pattern those clauses are written for.

## 6. Retraction register

Every claim made during the two days and then corrected. Each is listed with what was wrong and what replaced it, because a document that hides its own errors is worth less than one that shows them.

| claim | what was wrong | replaced by |
|---|---|---|
| 91.3 percent pass | it was one cell's number, presented as the book's | the book at 0.55 percent risk with floor-aware sizing, 57 of 60, and the four-cell book ratio 0.498 |
| Expiry week at +0.0051R | quoted from a pooled file of three events when only one of the three is the family | expiry week alone, +0.0215R over 10,171 trades, t 2.30, and +0.0104R outside its top one percent |
| The ceiling grid | it was gross of cost and was presented as net | the net figures in section 3, which are the same families after spread |
| The tail as a bet on 24 events | it was described as a one-off draw when it is a steady rate | 59 episodes, median gap 74 days, which is why time helps |
| The driftless case stalling to nothing | it was described as a dead end when it passes 37 times in 100 | 500/900 times 500/750 is 0.370, the fair-game pass rate in section 2 |
| Month-end at +0.1418R | the file carried a corrupt row, GRXEUR 2023-11-30, +331.05R on an 82.6 basis point risk unit, introduced by a gap-check script | the row removed: 2,609 trades, +0.0150R, t 0.80, which is noise and is why month-end is not in the book |
| Thresholds of 0.73 and 0.534 | both were wrong | 0.70 is the correct threshold |
| The account-size conclusion | it was reached before anyone checked the minimum lot, which reversed it | section 5, where the minimum lot is the second condition |
| 41.5 percent pass and 7.7 percent breach | that was the probability of touching the phase-one target, not of passing both phases; the simulator advanced to the target and stopped | 23.3 percent two-phase at 0.76 percent risk on the same cell, and the whole record restated two-phase |
| The mixture-model pass rates | the model rebuilt each distribution from its mean, standard deviation and win rate, which normalises the tail | the empirical figures in this document, which keep the tail |
| The coarse risk grid | 0.10 point steps understated four rules by five to six points each | 0.01 point steps throughout |
| No sizing policy beats constant risk | escalate when behind is one block ahead, which is inside noise | no policy is distinguishable from constant risk on a sixty-day clock; with the clock removed, floor-aware sizing is not close |

## 7. The rules that govern the answer

All sourced tonight, and all of them change the arithmetic.

**No time limit on either phase.** Terms 8(c)(i)(3): "2-Step Standard Model: 8% of the initial account size with no time limit." Terms 8(c)(ii)(1): "2-Step Standard Model: 5% of the initial account size with no time limit." Source: https://fundingpips.com/terms-and-conditions/, section 8(c).

**Maximum loss 10 percent**, equity or balance, against the starting balance at any time. **Daily loss limit 3 or 5 percent**, measured from the higher of the opening balance or the opening equity. **Inactivity 30 days**: the account is breached if no completed trades are made within 30 consecutive days. **Minimum trading days: 3 per phase**, and none when the 3 percent daily loss add-on is selected. Source: https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard.

**One percent on a single trade idea** is a Master-account rule, not an evaluation rule: the Striking System applies when the closed and floating loss on one trade idea reaches 1 percent of the Master account size, and profit from a warned trade idea is deducted. It does not bind during the evaluation, but it binds the account you are trying to reach.

**Conduct clauses, Terms 9(b).** Prohibited practices include gap trading, high-frequency trading, latency arbitrage, hedging, long-short arbitrage, tick scalping, server execution exploits, churning, copy trading and third-party account management, plus discretionary categories: excessive risk-taking, gambling behaviour, overtrading, poor money management, and reverse trading, with "risking the full daily loss on one trade" named as a sign of it. Section 9(d) gives the firm the right to determine at its own discretion whether any practice falls inside those categories. Source: https://fundingpips.com/terms-and-conditions/, sections 9(a) to 9(d) and Appendix B.

Two of those deserve a sentence each. The book trades an opening range breakout on index CFDs with a trailing stop, which is not on the prohibited list, but it trades the same setup repeatedly across correlated instruments, and the excessive-risk and overtrading clauses are judged by the firm rather than by the list. And the floor-aware rule, which is the thing that makes the numbers work, is precisely a rule that sizes up when the account is healthy and down when it is not; that is sound risk management, and it is also the pattern a firm looks at when it asks whether an account is being run to pass rather than to trade.

The document stops here because the decision does not need anything else. The edge is real, the sizing rule converts it into 45 to 60 passes out of 60 depending on how steeply it cuts, against 30 for constant risk, the cost is months rather than dollars, and the two things that can still break it are the minimum lot and the drift not persisting.
