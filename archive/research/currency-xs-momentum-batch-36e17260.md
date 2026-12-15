# Cross-sectional momentum in currencies: specifications, and the case that it is dead

Prepared 11 December 2026. All sources read on 11 December 2026. Reported numbers are the authors' own and are recorded, not adopted.

## Verdict first

Cost is not what kills this family. The gross edge is gone. The original specification reported 6 to 10% a year for one-month holding periods over 1976 to 2010. The replication that runs the same rules out of sample over 2010 to 2020 reports a cross-sectional momentum Sharpe ratio of -0.68 and mean returns between -3.51% and +1.74% a year across the four predictor families, with none statistically significant. Across 252 parameterisations, in-sample Sharpe 0.39 becomes out-of-sample -0.32, and 35 of 50 monthly momentum comparisons flip from a positive to a negative Sharpe ratio.

One thing worth flagging for the programme: this family passes the two-number cost filter easily and is still dead. The filter measures cost against risk, and here cost is about 0.1 to 1% of the monthly risk unit. What it cannot see is that the gross edge was never large relative to the risk carried, so a small cost still eats 30 to 50% of the return. The filter is necessary and not sufficient.

---

## 1. The original specification

Menkhoff, Sarno, Schmeling and Schrimpf, "Currency Momentum Strategies", Journal of Financial Economics 106(3), 2012. Working version: BIS Working Paper 366, December 2011, https://www.bis.org/publications/working-paper-366-currency-momentum-strategies.pdf . Publisher: https://doi.org/10.1016/j.jfineco.2012.06.009

Construction, verbatim: "At the end of each month, we form six portfolios based on lagged returns over the previous f = 1, 3, 6, 9, 12 months... The one sixth of all available currencies in a given month which have the lowest lagged returns are allocated to the first portfolio (denoted Low), the next sixth is allocated to portfolio 2, and so on, and the one sixth of all currencies with the highest lagged returns are allocated to the sixth portfolio (denoted High)."

Dollar-neutrality, verbatim: "An important feature of these long-short portfolios is that they are dollar-neutral, since the dollar component cancels out when taking the difference between (any) two portfolios."

- Universe: up to 48 currencies against the USD, developed and emerging, with a 16-currency core from 1976. Sample January 1976 to January 2010. 9,403 currency-month observations against a theoretical maximum of 19,584.
- Sorting variable: lagged excess return (which includes the interest differential), with a spot-only version reported separately.
- Result, verbatim: "momentum strategies yield substantial (and statistically highly significant) excess returns of about 6 - 10% for short holding periods of one month and their profits slowly fade out when increasing the holding period."
- Transaction cost treatment: bid and ask quotes for spot and forward are available for the whole period, and net returns are computed by charging the spread on entry, exit, and the forward leg each month while the spot leg is charged only on entry and exit.
- Cost finding, verbatim: "Adjusting returns for bid-ask spreads lowers the profitability of momentum strategies significantly since momentum portfolios are skewed towards currencies with high transaction costs. However, transaction costs are unable to completely account for currency momentum returns."

A second, independent construction from a different paper, useful as a cross-check on the choices that are otherwise arbitrary:

Asness, Moskowitz and Pedersen, "Value and Momentum Everywhere", Journal of Finance 68(3), 2013. https://w4.stern.nyu.edu/facdir/lpederse/papers/ValMomEverywhere.pdf

- Ten currencies, January 1979 to July 2011, minimum 7 available at any time.
- Signal, verbatim: "the return over the past 12 months skipping the most recent month", and on that choice: "While excluding the most recent month of returns is not necessary for some of the other asset classes we consider... Momentum returns for these asset classes are in fact stronger when we don't skip the most recent month, hence our results are conservative."
- Portfolios: sort into three equal groups, P1 to P3, equal weighted for non-equity asset classes, plus a rank-weighted zero-investment factor portfolio.

So the construction choices that a specification has to fix are: universe, ranking variable, number of buckets, lookback, skip month, holding period, weighting, and dollar-neutrality. Both papers fix all of them, and they differ from each other, which is why the parameterisation matters.

---

## 2. The counter-evidence, which is the important part

Hutchinson, Kyziropoulos, O'Brien, O'Reilly and Sharma, "Are carry, momentum and value still there in currencies?", International Review of Financial Analysis 83 (2022) 102245. Open access: https://pureadmin.qub.ac.uk/ws/portalfiles/portal/359418115/1_s2.0_S1057521922002058_main.pdf . DOI: https://doi.org/10.1016/j.irfa.2022.102245

- Design: replicate the core specifications of carry (Koijen et al. 2018), cross-sectional momentum (Menkhoff et al. 2012), time-series momentum (Moskowitz et al. 2012) and value (Asness et al. 2013) on the G11 currencies and then on 24 peripheral currencies, and split each strategy's own sample at the end of the period used by the paper that documented it.
- Core momentum portfolio, verbatim: "The core MOM portfolio is equal weighted with a three-month formation period and one-month holding period." In-sample for momentum: January 1980 to January 2010; out-of-sample runs to April 2020.
- Headline, verbatim: "investment performance disappears subsequent to published evidence showing portfolio returns are not fully explained by risk. Replicating these studies, we show that the average out-of-sample Sharpe ratio decreases from +0.39 to -0.32."
- Momentum specifically, out of sample: Sharpe ratio -0.68, and "none of the core strategy portfolios has statistically significant returns and three (CAR, MOM and TSM) exhibit negative returns, after controlling for transaction costs."
- Across all 252 parameterisations: in-sample average return 2.03% a year with Sharpe 0.39 and alpha 2.09%; out-of-sample -1.13% a year with Sharpe -0.32 and alpha -1.00%.
- The parameter sweep included weekly and daily rebalancing, lookbacks from 1 to 12 periods, and every formation and holding combination. Verbatim: "Of the fifty comparisons, only three perform (marginally) better in the out-of-sample period. Strikingly, thirty-five move from a positive to negative Sharpe ratio in the out-of-sample period."
- The mechanism they identify, verbatim: "There is no serial correlation during the recent period, consistent with investors arbitraging away momentum profits." Their interpretation is mispricing that publication removed.

Corroboration that I did not read in full: a 2025 Aalto University thesis is titled "Momentary loss: The disappearance of cross-sectional currency momentum" (https://aaltodoc.aalto.fi/bitstreams/fe508e30-6b54-407f-ab08-e6ca2bc668a2/download , the file did not load for me), and Hutchinson et al. cite Ranaldo and Somogyi (2021) for weak carry and momentum performance from 2013 to 2019.

---

## 3. Cross-sectional versus time-series momentum

They are different constructions and the literature is explicit about the difference.

- Time-series momentum, per Moskowitz, Ooi and Pedersen (2012), is a timing rule on each instrument: the signal is the sign of that instrument's own past return, and the position is that instrument long or short.
- Cross-sectional momentum, per Menkhoff et al. (2012), is a relative rule: rank the universe, go long the top bucket and short the bottom bucket, and the market or dollar factor cancels.

The evidence on whether they are different mechanisms points the other way from the constructions being different.

- Menkhoff et al. compare them directly: the aggregate equal-weighted portfolio of individual-currency time-series strategies is less profitable than the cross-sectional strategy, with the cross-sectional one having "a much higher average excess return (almost twice as high) and Sharpe Ratio". They also report that cross-sectional momentum is "not highly correlated with returns of benchmark technical trading rules", and that it is not explained by carry.
- Hutchinson et al. regress the average cross-sectional momentum portfolio on the average time-series momentum portfolio: the time-series beta is positive and highly significant with an R2 of 30%, and they conclude that the two "share time series return predictability as their underlying source of returns".

So the parent's instinct is right that they must not be conflated in construction, and the evidence says they should not be treated as independent bets either: they share a common source, and in the out-of-sample period both died together.

---

## 4. Costs and turnover

- Cost as a share of the return, from the authors themselves (Menkhoff et al., CEPR/VoxEU summary of the same paper, https://cepr.org/voxeu/columns/limits-currency-momentum-trading): "transaction costs account for about 30%-50% of momentum returns." Two reasons given: shorter-term strategies are more profitable but turn over more, and "the profitability of momentum trading relies on the inclusion of emerging market currencies with higher transaction costs."
- Cost function used in the replication (Hurst, Ooi and Pedersen 2017, applied by Hutchinson et al.): one-way cost of 0.18% until 1992, 0.06% from 1993 to 2002, and 0.03% thereafter.
- Turnover structure: with a one-month holding period and monthly rebalancing, each instrument turns over at most once a month. There is no published turnover figure in the papers I read, so I am giving the structural bound rather than a number I cannot source.

### The two numbers required

| Number | Month-end of a monthly rule | Note |
| --- | --- | --- |
| Trades per instrument per day | about 0.05 (one round trip per 21 trading days at most; less when a currency stays in the same bucket) | weekly variants about 0.2, daily about 1 |
| Spread as a fraction of the risk unit | about 0.13% using a 0.44 pip EURUSD spread against a 3% monthly currency move; about 1% using the 3bp one-way cost assumption above | there is no stop in any of these constructions, so the risk unit is the monthly volatility of the position, not a stop distance |

Both numbers pass the filter comfortably. The family is not cost-limited. It is edge-limited.

---

## 5. Is there an economic reason to persist

This is where the family fails, and it fails in an informative way.

The persistence story in the original paper is limits to arbitrage, not a risk premium: returns are high in currencies with high idiosyncratic volatility, high in countries with high country risk, and the strategy suffers multi-year drawdowns that a manager cannot survive. Verbatim from the authors' summary: "returns to momentum trading in currencies that have high idiosyncratic volatility are about twice as high than in currencies with low idiosyncratic volatility"; and the high country-risk subsample "allows about twice as high excess returns."

That is a coherent story with a testable cross-sectional prediction, and it is the only part of this family that would be worth a cell: momentum in high-idiosyncratic-volatility currencies, not momentum on the majors. But it has three problems for us. First, the prediction lives in the segment of the currency universe where our data is thinnest, since it requires emerging currencies, which is also where the spreads are largest and where the 30 to 50% cost share comes from. Second, the replication tested the peripheral currencies separately and reports that the results there are "qualitatively identical", meaning the out-of-sample disappearance holds in the high-cost, high-risk segment too. Third, the competing explanation, that this was mispricing which publication removed, predicted exactly what happened, and the serial correlation that the mechanism requires is absent in the recent period.

So the ranking by reason to persist is: no reason found that survives the out-of-sample evidence. The limits-to-arbitrage story explains why it persisted while it did, not why it should persist now.

---

## 6. What I would do with it

Nothing, on the evidence read here. The one defensible variant is the conditional that the original paper's mechanism implies, momentum restricted to high-idiosyncratic-volatility currencies, and the replication already reports that segment dying too.

If the parent wants one cell anyway, the informative version is a break test rather than a search: pre-2010 the cross-sectional spread is positive and significant, post-2010 it is not, with the same construction frozen. That is a two-line result and it is already in the published record, so it would be reproducing someone else's negative rather than adding a fact.
