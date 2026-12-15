# The objective, and the arithmetic that follows from it

## 1. The mission as it was set

Pass both phases of a $5,000 FundingPips 2-Step Standard account, inside 60 calendar days, with the probability of breaching the account's loss limits strictly below 10 percent.

The account rules, from the firm's own help page (https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard):

| rule | value |
|---|---|
| account size | $5,000 |
| phase 1 target | +8 percent |
| phase 2 target | +5 percent |
| maximum loss | 10 percent of the starting balance, static |
| daily loss limit | 3 percent or 5 percent depending on the account setting |
| time limit | none imposed by the firm |
| minimum trading days | 3 per phase |

The 60-day clock is not the firm's rule. It is the constraint the programme was asked to work to.

Two bars were applied throughout:

1. A 70 percent pass rate at 60 days.
2. A breach rate under 10 percent.

Both measured on the same simulated trade stream, with any quoted number produced by two independent implementations that had to agree before it was used.

## 2. What the mission implies arithmetically

### The distance to be covered

Phase 1 needs +8 percent, phase 2 needs +5 percent on the balance that phase 1 left. The compounded distance is 1.08 times 1.05, which is 1.134, so 13.4 percent of the starting balance.

### In R

At a quarter of a percent of the balance risked per trade, 13.4 percent is 53.6R of profit inside 60 days. The best measured stream in the programme, the 28-pair relative value cross, delivers 55 trades per 60 days at a mean of +0.170R, which is 9.3R, or 2.3 percent of the balance. The shortfall is a factor of 5.8.

That factor is the most useful number in this document, because it does not depend on any volatility assumption. Whatever the bar is expressed as, the programme needs about six times more of what it has, and it can come from more trades, a bigger edge per trade, or a smaller risk unit per trade.

### In ratio

A 60-day ratio is the mean 60-day return divided by its standard deviation. For the ratio to be worth 13.4 percent, the 60-day standard deviation has to be about 7 percent. With the measured dispersion of the relative value stream, 1.412R per trade, and 55 trades in 60 days, a 7 percent standard deviation means about 0.67 percent of the balance risked per trade. That is 15 consecutive losses from the 10 percent floor.

This is where the working figure of 1.9 comes from: 13.4 divided by 7. It is a rule of thumb that holds the volatility at the level a book of this kind produces. At a lower volatility the required ratio is higher, not lower.

### Annualised

There are 6.08 sixty-day blocks in a year, so a 60-day ratio of 1.9 annualises to 1.9 times the square root of 6.08, which is 4.69. The best measured ratio, 0.506, annualises to 1.25.

### Phase 1 alone

Phase 1 alone needs 8 percent, which at a quarter of a percent per trade is 32R, and on the same method the required 60-day ratio is about 1.1. The programme's working figure for this was 1.25, which assumes a slightly lower volatility than 7 percent. Either way, phase 1 on its own is a materially easier target than both phases, which is why a book that completes phase 1 in the untimed test can still fail the two-phase bar.

## 3. The two bars conflict when the clock is present

This is an empirical finding, not an argument.

| test | pass | breach |
|---|---|---|
| four-cell book, no clock, decade anchor 2016-01-04, 60 start points, 0.25 percent risk | 68.3 percent | 31.7 percent floor breach, median 128 trading days |
| same book, no clock, recent anchor 2021-01-04, 30 start points | 70.0 percent | 23.3 percent floor breach, median 133 trading days |
| same book, 60-day clock, hard truncation at day 60, decade anchor | 3.3 percent | 1.7 percent, with 93.3 percent still open at day 60 |

Read the first two rows against the bars: the pass rate clears 70 percent and the breach rate is three times the 10 percent ceiling. Read the third row: the breach rate clears the ceiling and the pass rate is a twentieth of the bar.

There is no risk setting in between. Raising risk raises the pass rate and the breach rate together; the two bars sit on opposite ends of the same dial. The 60-day clock is what forces the choice, because the only way to complete 13.4 percent in 60 days with an edge of this size is to size up until the floor is reachable.

## 4. Which requirements were whose

Stated by the user, and therefore requirements rather than preferences:

- pass both phases of the FundingPips 2-Step Standard on the $5,000 account;
- inside 60 calendar days ("no I need to pass under 60 days", 13 December 2026);
- breach probability strictly below 10 percent;
- a 70 percent pass rate at 60 days, with every candidate audited more than once by different hands before it is reported: "send me when you find something audit it and report when it can pass more than 70% pass rate in sixty days / audit it and revise more than once" (13 December 2026);
- report only what clears that bar: no increments, no progress reports, no partial results;
- do not change the rules during the audit;
- preserve all previous research, source files, archives, findings and retractions, and do not reuse retracted results;
- do not substitute a modelled cost for a measured one;
- retest any improvement and be sure of it before it is sent;
- remove the Nikkei family.

Added by the coordinating agent as working method, not as requirements:

- the five causes of death used to classify closed families, and the sixth added on 13 December;
- the rule that a family is judged on the median risk distance first, because a risk unit under five basis points means the cost exceeds the risk on the median trade;
- the rule that every quoted mean carries its gross, its cost and its gross minus cost as three separate numbers;
- the rule that the entry clock must enforce the stop rather than exit at the session close.

The 70 percent bar and the double audit are the user's own standard, quoted above. If that standard changes, the gate changes with it and several findings in `03-TESTED.md` become worth reading differently.

## 5. What the mission does not ask for

The programme never tested, and this record does not claim anything about: live execution, slippage on a funded account, the firm's behaviour on payouts, the profit split, or whether any of these strategies would survive being run at size. Those sit outside the question that was asked.
