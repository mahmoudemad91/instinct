# Candidate pipeline under the two gates, first pass

Prepared 12 December 2026. Nothing here is offered as evidence of an edge. Published results are hypotheses, and none of them is out of sample for us.

## The count gate, applied properly

Effective bets per 60 days = raw bets per 60 days divided by the correlation inflation factor 1 + (N - 1) times the average pairwise correlation, for N instruments.

For our 24 instruments and a rule that trades every instrument every day: raw bets are 24 times 60, which is 1,440. That clears 80 effective bets as long as the average pairwise correlation is below 0.74, because 1,440 divided by (1 + 23 times 0.74) is about 80. At a correlation of 0.5 the effective count is about 200; at 0.6, about 97.

For a rule that trades 10% of weeks on every instrument: raw bets are 24 times 8.6 weeks times 0.10, about 21, and the effective count is about 2. It fails by a factor of forty.

The consequence is sharp and worth stating before any candidate: the count gate admits only rules that trade most instruments on most days. Anything selective, monthly, or event-based is dead on count regardless of its published Sharpe. This single result removes most of the published anomaly record before cost is even discussed.

## The cost gate, applied at the implied stop

Round turn is 5.00 dollars a lot plus the spread. On a standard lot, 5.00 dollars is about 0.5 pip on the dollar pairs and about 0.75 pip on the yen pair at current levels. So round turn is about 1.28 pips on EURUSD, 1.54 on cable and 1.65 on the yen.

The stop at which cost reaches 0.05R is therefore about 26 pips on EURUSD, 31 on cable and 33 on the yen. A rule passes on cost only if its natural stop is wider than that. At a 70 pip stop, cost is 0.018 to 0.022R; at a 120 pip stop, 0.011 to 0.014R.

The shape that clears both gates is therefore narrow and specific: a daily rule on the full instrument set with a stop of at least 30 pips, ideally 60 or more.

---

## Ranked candidates

### 1. Cross-sectional short-horizon reversal across the 24-instrument set

Rule, stated tightly: each day at a fixed time, rank the 24 instruments by their return over the previous 5 trading days; go long the bottom quintile and short the top quintile, equal weight within each leg; rebalance daily; exit each position at the end of the fifth day or at a stop of 2 times ATR(20) from entry, whichever comes first; flat over weekends if the specification is being tested strictly, otherwise hold.

- Count: 24 instruments traded daily, so 1,440 raw bets per 60 days, and 80 or more effective as long as average pairwise correlation is under 0.74. Passes.
- Cost: the stop is 2 ATR(20), roughly 120 to 140 pips on the majors, so round turn is 0.009 to 0.011R. Passes with a wide margin.
- Economic reason: short-horizon reversal is compensation for supplying liquidity to impatient flow, and it should strengthen when volatility and order-flow imbalance are high, which is a testable conditional. The reason predicts that the effect should be weakest in the most liquid, most arbitraged instruments, which is a second testable prediction.
- Replication status: thin and old. The closest published work is the weekend-overreaction paper below and the earlier contrarian studies it cites (Larson and Madura 2001, Parikakis and Syriopoulos 2008, Rentzler and co-authors 2006), none of which uses the 5-day cross-sectional construction above. I have not found a single paper that specifies this exact rule. It is a construction assembled from a documented effect, not a published rule.
- Caveat that must go in the register: portfolio-style rules have no stop in the literature. The 2 ATR stop is our construction, so the cost arithmetic is only as good as that choice.
- The number that would kill it: net annualised return of zero or below across the 24 instruments after the round turn above.

### 2. Medium-term time-series trend on the 24-instrument set

Rule: each day, for each instrument, be long if the close is above its 100-day moving average and short if below, with position size scaled to a constant risk target; stop at 2 ATR(20) from entry; no profit target.

- Count: daily on 24 instruments, passes on the same algebra as above.
- Cost: 2 ATR stop, 0.009 to 0.011R. Passes.
- Economic reason: underreaction to news and the hedging pressure of commercial participants, which is why trend is the most replicated anomaly in existence and why it should decay slowly rather than vanish.
- Replication status: the strongest in the whole sweep. Two centuries of evidence across asset classes, and the 2026 paper on the demise of short-term trend finds the long-horizon version intact while the fast version broke after 2009.
- Caveat: this is the family the programme has already touched on NQ with EMA rules. It may be a parameterisation of something already closed, which under the earlier rule means it does not get a cell without reopening that family. I am listing it because it is the only mechanism in the sweep that passes both gates and has overwhelming replication, not because I think it is new.

### 3. Rejected: weekend gap reversal

Rule as published: define a large weekend gap as the top and bottom 5% quantile of Friday-close-to-Monday-open returns; enter at the Monday open against the gap; exit at the end of one day, three days or one week. Sixteen pairs, January 2002 to May 2014, costs of 0.08% for majors and 0.3% for emerging, out-of-sample test reported.

- Count: at the 5% threshold, 16 pairs times 52 weeks times 0.10 is 83 bets a year, about 14 per 60 days raw, and about 1.4 effective after correlation. At the loosest published threshold of 15% it is about 4 effective. Fails the count gate by a factor of twenty or more.
- Cost: it would pass, since the natural stop is the weekend gap plus the week's range, but count kills it first.
- Evidence status: one paper, one sample, no replication that I found.

---

## How much of the field died, by gate

Count gate, before any evidence discussion:

| Mechanism | Raw bets per 60 days on our set | Effective after correlation | Verdict |
| --- | --- | --- | --- |
| Monthly cross-sectional currency momentum | about 24 per month, 48 per 60 days | about 5 | fails |
| Monthly carry | same | about 5 | fails, and needs interest rates we do not hold |
| Value, five-year PPP | about 24 per month | about 5 | fails, and needs CPI |
| Turn of the month | 24 instruments times 1 per month | about 5 | fails |
| Weekend gap reversal | about 14 to 21 | 1.4 to 4 | fails |
| Pre-FOMC drift | 8 events a year | under 1 | fails, and needs a calendar |
| Fixings, four legs a day | 96 per day | passes count | fails cost and then design |

Cost gate, among those that pass count:

| Mechanism | Implied stop | Round turn in R | Verdict |
| --- | --- | --- | --- |
| Session opening-range breakout | 20 to 35 pips | 0.037 to 0.064 | fails on the tight end, and it is the programme's own family |
| Noise-area breakout | boundary distance, often under 20 pips | above 0.06 | fails |
| Fixings, Tokyo and European legs | 10 to 20 pip window range | 0.06 to 0.13 | fails |
| Daily cross-sectional reversal with 2 ATR stop | 120 to 140 pips | 0.009 to 0.011 | passes |
| Medium-term trend with 2 ATR stop | 120 to 140 pips | 0.009 to 0.011 | passes |

## What this says about the overlap

The overlap between many independent bets and a wide natural stop is nearly empty in the published record, and the reason is structural rather than accidental. A wide stop means the rule is making a claim about a large move, and large moves are rare, so rules built on them trade infrequently. Rules that trade often are making claims about small moves, and small moves are where the spread lives. The only published mechanisms that escape this are the ones that make a claim about a large move but refresh it every day on many instruments, which is exactly what trend following and cross-sectional reversal do.

Everything else in the record is either fast and cost-destroyed, or slow and count-destroyed. If the parent wants a single sentence for the register: the two gates together admit only daily-refresh, wide-stop, many-instrument rules, and the published population of those is small and well known.
