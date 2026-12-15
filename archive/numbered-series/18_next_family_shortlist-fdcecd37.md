# What to test next: the reject ledger, the cost filter, and a shortlist of three

8 December 2026, 21:45. Planning only. Nothing here has been specified or run. No candidate was
backtested to produce this document; the two measurements in section 2 are descriptive statistics
on data the programme already holds, and they are labelled as such.

He asked for strategies that are reported to work, filtered before anything gets written. Two
things decide whether a family is worth a spec: what it costs to trade at the time frame it lives
on, and whether anyone has shown it working on data they did not fit it to. Section 1 is what we
have already killed, so nothing gets paid for twice under a new name. Section 2 quantifies the two
filters. Section 3 is the shortlist.

---

## 0. The bar, in one paragraph

The challenge needs 0.312% of equity a day over the 43 business days in 60 calendar days (8% then
5%). Strategy A earns 0.117% a day at the 0.75% ceiling. A second book only helps by adding to the
daily mean, and the mean scales with the combined Sharpe. Measured on A's real daily series at 251
monthly starts, with the second book built to a target Sharpe at correlation zero:

| second book daily Sharpe | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 | A alone |
|---|---|---|---|---|---|---|---|
| 60-day pass probability | 11.2% | 11.6% | 12.0% | 13.1% | 17.5% | 21.5% | 11.6% |

On tonight's basis (244 starts, 60 days) A alone is 7.4%. So a Sharpe 1 book adds roughly nothing,
a Sharpe 2 book adds about 1 point, and only a Sharpe 3 book moves the number in a way anyone would
notice. **No family in this programme's record, and none I can source below, has a plausible daily
Sharpe near 3.** That is the honest answer to "what should we test next", and it is why the
shortlist is three long and every one of them is worth less than a point.

The single most important number in this document is the bootstrap noise on those probabilities:
plus or minus 3 points. The whole spread from the best candidate to the worst is smaller than that.
The ranking below is an ordering by evidence quality and cost, not a measured difference in outcome.

---

## 1. What the programme has already screened and killed

478 trials across 37 registered specs in `trial_ledger.csv`, plus the range-break harness's ~5,700
cumulative trials at Round 26. Call it 6,200. A family that appears below has been paid for once
already.

| family | source or order | best result | why it died |
|---|---|---|---|
| Turtle breakout, 20/10 and 55/20 | Faith 2003, S1/S2 | +0.032R, t 0.29 | no gross edge |
| Turtle Soup, and Plus One | Connors & Raschke 1995, S3/S4 | +0.223R t 1.64; -0.015R | under the bar; the t 5.42 version was a stop-metric artefact from flooring sub-0.25N risk |
| Failed-breakout fade at a daily extreme | S3/S4, harness round 47 | -0.76% under its own reject rule | dead once tiny stops are rejected; round 47 showed the apparent edge is the arithmetic of a widened day against a narrower prior day |
| Two-stage sweep and reclaim | Order 42, candidate 1 | dev +0.015R t 0.175 against a 3.0 bar; val -0.072R; frozen -0.051R | no gross edge at all; cost 0.054-0.059R a trade took the rest. The reversal family is now closed at four levels |
| Session time-of-day flow | Ranaldo 2009, S5/S6 | +0.37bp a leg gross | the gross edge is 15% of the spread |
| COT positioning, both directions | Williams 2005, S7 | mean t -0.39 and +0.31 | dead both ways |
| RSI(2) | Connors & Alvarez 2008, S11 | +8.55bp t 0.85; later Sharpe 0.20 | no edge |
| IBS | Pagonidis 2013, S29 | +5.10bp t 1.79; Sharpe 0.36 | real-looking, under the bar, and financing costs it 0.11 of Sharpe |
| Time-series momentum, 42 markets | Moskowitz et al., S23/S30 | 12m +14.6bp/mo t 0.72; wide panel best Sharpe 0.388, median 0.221 | no edge at this cost |
| Cross-sectional momentum, 42 markets | Asness et al., S15/S31 | +0.03bp/mo t 0.00; panel median Sharpe 0.046 | a random-ranking null gave p 0.45 |
| Currency-level momentum and conditioning | Order 37, S37 | median full-sample Sharpe -0.029; conditioning grid median out-of-sample -0.262 | worse than the pair-level version already dead |
| Carry | Lustig et al., Menkhoff et al., S14b | +14.8bp/mo t 2.06 | survives financing to 0.85%, dies at 1.3% |
| 52-week-high proximity | Orders 32-36, S32-S36 | median Sharpe 0.162, best cell 0.422 | long-only equity beta: correlation 0.93 to plain equal-weight beta, every long/short cell at or below zero |
| CFTC positioning | Order 22, S22 | mean t -0.39 | dead |
| Crypto cells, BTC ETH SOL | Order 26 | best 0.347, and 0.388 without crypto | windows too short, no pre-2013 comparison |
| Harmonic and geometric patterns | never run | ranked fifth of five at round 40b | continuous ratio space, unbounded trial count, no mechanism |
| Correlation spreads | harness round 41 | 91 relationships, 516R drawdown, 0.0% funded | structural: position count and one-event concentration, not horizon |
| Cross-asset intraday lead-lag | never run | round 14 killed index overnight as a feed artefact | index minute data not held |
| Event windows, NFP and FOMC | harness round 41 | NFP fade -0.019R; FOMC fade -0.073R t -2.67, wrong sign | nothing there |
| Weekend gap and session drift | S5/S6, rounds | cable drift net +0.63bp t 1.16 | under the bar |
| Exit and sizing variants of A | Order 40 | V1 +0.073R in the frozen block | no change to the pass probability; closed |

Two things this table is for. First, **a proposal that lands in any of these rows is a repetition,
whatever it is called.** Second, the three families that looked most alive and still died (IBS,
52-week, carry) died on cost or on beta, not on statistics. That is the pattern to expect.

One row is not a kill: **ORB itself.** It is the incumbent. The published evidence for it is real
(Holmberg, Lönnbark & Lundström 2013, crude oil futures, returns significantly above zero and a
success rate above a fair game, though they reconstruct the intraday rule from daily open, high,
low and close rather than from intraday bars, and I did not verify their cost treatment), and we
already own the version that works. The SPX500 version died
tonight at 8.6% cost and no gross edge. Adding ORB instruments is the replication work already in
flight, not a new family.

---

## 2. The two filters, quantified

### 2.1 What the spread costs against a typical stop

Cost is one all-in round turn on the account: **0.62bp on GBPUSD, 0.89bp on GBPJPY.** Those are the
book's own charged cost, back-solved from median cost in R times median range width on the same
trades (0.58bp and 0.89bp implied), and they agree with the measured spreads in the record. They are
therefore what a new family on the same account would actually pay.

The stand-in for a typical stop at a time frame is the median absolute price move over that many
minutes, measured on the 2005-2025 minute panels held here. A stop placed wider than the median
move costs proportionally less.

| horizon | GBPUSD move | cost / R | GBPJPY move | cost / R |
|---|---|---|---|---|
| 5 minutes | 2.0bp | **30.3%** | 2.4bp | **36.7%** |
| 15 minutes | 3.7bp | 17.0% | 4.2bp | 21.2% |
| 30 minutes | 5.3bp | 11.7% | 6.0bp | 14.7% |
| 60 minutes | 7.8bp | 7.9% | 8.9bp | 10.0% |
| 4 hours | 17.3bp | 3.6% | 20.0bp | 4.4% |
| one day's range | 65.8bp | 0.9% | 74.5bp | 1.2% |

This table explains both of tonight's failures without any further work. Candidate B, gold on a
five-minute stop, was 41% and died. Candidate C, the SPX500 opening range, was 8.6% and died. The
table says the same thing in advance: **below 15 minutes, a third of R is gone before the signal
does anything; at an hour, a tenth; at a day, one percent.**

The corollary is the one that matters for choosing a family. A strategy's natural time frame is a
cost decision, and it is not free to change: if the mechanism is a five-minute overshoot, you
cannot rescue it by widening the stop to four hours, because then the stop stops being the risk and
the R is fiction. Lesson 1 in the findings file is exactly this.

### 2.2 The out-of-sample haircut

What a published result is worth before you test it:

| source | finding |
|---|---|
| McLean & Pontiff (2016), *Journal of Finance* | across 97 predictors, returns are **26% lower out of sample** and **58% lower after publication** |
| "When do systematic strategies decay?" (2022), *Quantitative Finance* | published anomalies deliver **about 50%** of in-sample performance outside the sample |
| Hou, Xue & Zhang (2020), *Review of Financial Studies* | of 447 anomaly variables, **65% fail** to replicate once microcaps are removed |
| our own calibration | Moskowitz, Ooi & Pedersen report a Sharpe near 1.0 on 58 futures. Our re-run of the same family on 42 markets at this account's cost: best structure **0.388**, median **0.221**. That is about 40% of published |

So the working rule is: **take the reported Sharpe, halve it, then halve it again if the paper's
own sample was the one that motivated it.** That is the filter he asked for, and it is the one that
kills most of what is on the internet before it costs anything.

Two specific traps. A backtest published by the person selling the course or the signal service is
not evidence. And a paper's out-of-sample period is only out of sample if the authors fixed the
rule before they saw it; a paper that reports a 15-cell grid and then an "out-of-sample" check on
the winner has already told you which cell won.

---

## 3. The shortlist, ranked

Ranked by the chance of moving the 60-day two-phase pass probability above A's 7.4%, which in
practice means ranked by the chance of finding a daily Sharpe near 3 at low correlation to A. All
three are time-disjoint from A, which trades 08:00-16:00 London.

### 1. Market intraday momentum, traded in the last 30 minutes

**The claim.** The return from the previous close to 30 minutes before the close positively
predicts the return over the last 30 minutes. Go with the day so far at 30 minutes to the close,
exit at the close.

**Who reports it, and where.**
- Gao, Han, Li & Zhou (2018), "Market intraday momentum", *Journal of Financial Economics* 129(2),
  394-414, on SPY 1993-2013: https://doi.org/10.1016/j.jfineco.2018.05.009
- Baltussen, Da, Lammers & Martens (2021), "Hedging demand and market intraday momentum", *JFE* 142,
  377-403, on more than 60 futures across equities, bonds, commodities and currencies, 1974-2020,
  with a mechanism (gamma hedging of short-volatility exposure): https://doi.org/10.1016/j.jfineco.2021.04.029
- Li, Sakkas & Urquhart (2022), "Intraday time series momentum: global evidence", *Journal of
  Financial Markets* 57, 100619, on 16 developed markets: https://doi.org/10.1016/j.finmar.2021.100619
- Seeck (2026), "Intraday momentum in spot FX and currency futures", SSRN working paper, on five FX
  CFD pairs and 6J with an in-sample 2012-2018 and out-of-sample 2019-2024 split, and, critically,
  with realistic platform round-trip costs applied:
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7008318

**How strong the evidence actually is.** The strongest stack available for any family here: three
peer-reviewed papers, 46 years, 60-plus markets, and a mechanism that is not pattern recognition.
The one study that applies a retail CFD cost base finds the effect survives on **one instrument out
of six**: USDJPY, out-of-sample Sortino +0.748, while four spot pairs and the 6J future fail their
cost hurdles. That study is a 11-page single-author preprint and has not been refereed. So the
honest reading is: the mechanism is well established, and its survival on this account is not.

**Data needed, and whether we hold it.** Minute bars. Held for GBPUSD and GBPJPY, 2005-2025. USDJPY,
the one instrument the cost study says works, is held only from 2020. Index minute data is not held
in this programme. This is the awkward part: the instrument with the published cost verdict is the
one we have least data for, and the instruments with the most data are the ones the published cost
verdict kills.

**Cost per R at its natural time frame.** A 30-minute stop is 11.7% of R on GBPUSD and 14.7% on
GBPJPY. That is survivable but it is a fifth of the edge gone. This family is only interesting
because the exit is the clock by construction: the thesis is about the last 30 minutes, so the
clock is not fighting the entry the way it did on candidate C.

**Can it be frozen?** Yes, cleanly. One parameter, the 30-minute window, fixed by the papers at 30
minutes. Entry is the sign of the day's return so far. No discretion. Suggested kill criterion, to
be frozen before the run: it must beat a matched random-entry placebo by at least +0.20R and clear
a Bonferroni bar over the cells tested, and it dies outright if measured cost per R exceeds 15%.

**What it is worth.** Standalone Sharpe after cost, 0.5 to 1.0. At correlation near zero to A, the
60-day pass goes from 7.4% to roughly 7.5-8.0%.

### 2. Overnight index drift

**The claim.** The equity premium accrues when the market is closed. The close-to-open return is
strongly positive and the open-to-close return is roughly zero, so hold the index from the cash
close to the next open.

**Who reports it, and where.**
- Cooper, Cliff & Gulen (2008), "Return differences between trading and non-trading hours: like
  night and day", SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1004081 (transaction-level
  US data; the premium over the last decade is solely overnight; holds for individual stocks,
  indexes and index futures; driven by high opening prices that decline in the first hour)
- Cai & Qiu (2009), "International evidence on overnight return anomaly", SSRN:
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1524013 (29 countries, overnight returns
  significantly higher in 23)

**How strong the evidence actually is.** Weaker than it looks. Both papers are 2008-2009 working
papers, neither peer reviewed in the version I read, and I found no replication published after
2010. This is precisely the family most likely to have been arbitraged away in the seventeen years
since, and the filter in 2.2 says to assume half of it is gone before assuming anything.

**Data needed, and whether we hold it.** Daily index bars. Held for 18 indices from 2005. Minute
bars for the first hour are not held, and would be needed for the decay-in-the-first-hour version.

**Cost per R at its natural time frame.** 0.9% at a daily stop. The cheapest family on this list by
a wide margin. But the spread is not the binding cost here, the overnight financing is: the gross
return per unit of notional is around 10% a year and financing is a fixed percentage of notional,
which is the exact shape that killed carry (findings lesson 6). This has to be measured on the
platform before a spec is written, not assumed.

**Can it be frozen?** Yes: long at the cash close, exit at the next open, one trade a day. But it
needs a harder kill criterion than the others, because the programme has already established that a
long-equity overlay is beta rather than signal: Order 36 found the 52-week book correlated 0.93 with
plain equal-weight beta and 0.94 with a random nine-name control. So: it must beat a plain long-only
benchmark and a random-overnight placebo on the same data, and it dies if it does not.

**What it is worth.** Sharpe 0.8 to 1.0 gross, less after financing, and it adds an equity crash
tail to a book whose worst day is already -4.85R. 7.4% to about 7.6%, with a fatter left tail.

### 3. Big-figure barrier rejection

**The claim.** Prices resist round numbers and accelerate away once they are crossed, so a fade at
a big figure has a positive expectancy.

**Who reports it, and where.**
- De Grauwe & Decupere (1992), "Psychological barriers in the foreign exchange market", CEPR
  Discussion Paper 621: https://cepr.org/publications/dp621 (significant in dollar-yen, where rates
  resist 130, 140 and accelerate after crossing; less clear-cut in dollar-mark)
- Mitchell & Haji (2005), "Clustering and psychological barriers in exchange rates", *Journal of
  International Financial Markets, Institutions and Money*:
  https://doi.org/10.1016/j.intfin.2005.03.003
- A 2025 re-examination across regimes and FX intervention, *Journal of Behavioral and Experimental
  Finance*: https://doi.org/10.1016/j.jbef.2025.101020

**How strong the evidence actually is.** The literature establishes that prices cluster at round
numbers. It does not establish a tradable net-of-cost book, and none of these papers reports one.
The strongest result is 34 years old, on a currency pair that no longer exists, in a paper that
found the effect absent in the other pair it tested.

**Data needed, and whether we hold it.** Minute bars on GBPUSD and GBPJPY, held 2005-2025. The
figure grid for both is 0.01, so the levels are 1.20, 1.25, 1.30 and so on. Fully testable.

**Cost per R at its natural time frame.** The effect lives at minutes, so 30-37% of R at five
minutes and 17-21% at fifteen. This is the same wall that killed candidate B, and it is the reason
I rank this third rather than second.

**Can it be frozen?** Yes, and it comes with the cleanest placebo in the whole record: shift the
grid by half a figure and the effect should vanish. If it does not vanish, the result is noise.

**What it is worth.** Unknown magnitude, likely small, and the honest prior is that it dies the way
round 47 died, on the martingale null. 7.4% to 7.4-7.5%.

### The one we cannot test, and why it is worth naming

**The volatility risk premium.** Selling index volatility has the best published risk-adjusted
record of any family on this list, with a diversified global volatility premium factor reported at
a Sharpe of 1.45 (Tilgenkamp, Erasmus thesis, https://thesis.eur.nl/pub/41543/Tilgenkamp.pdf;
and the *Financial Analysts Journal* 2015 asset-allocation study,
https://doi.org/10.2469/faj.v71.n5.4). It is the only published family whose Sharpe approaches the
bar in section 0. **It cannot be traded on this account**, because it needs listed options and the
firm offers CFDs. That is an instrument block, not an evidence problem, and it is the single
clearest thing that would change the answer if the account changed.

---

## 4. Not worth testing, and why

Saying this plainly, because a shortlist that is quietly long is not a filter.

- **Anything in the section 1 table.** A new name on an old family is a repetition.
- **ORB on more instruments as a "new strategy".** It is A. If he wants more breadth on the
  incumbent, that is the replication work already in flight, and it belongs there, not here.
- **Anything whose natural time frame is under 15 minutes on this account.** Section 2.1: a third of
  R is gone before the signal acts. This rules out most of what is published as "intraday".
- **Any family whose only evidence is a vendor equity curve, a forum thread, or a backtest sold
  with the course.** There is no rule text to freeze, so there is no kill criterion, so it cannot
  fail. That is not a candidate.
- **Harmonic and geometric patterns.** Never tested and never should be: the ratio space is
  continuous, so the trial count is unbounded and the correction would swamp any effect.
- **Anything needing bid-ask history, order flow, dealer inventory or volume.** The data does not
  exist in what we hold, and HistData volume is all zeros.

---

## 5. What I would do

Test the intraday momentum family, on USDJPY first, and only because it is the one place where a
peer-reviewed mechanism, a stated mechanism and a published retail-cost verdict all exist. Expect
it to be small and expect the data to be thin: six years of USDJPY against seventeen of the pairs
the cost study kills.

Do not expect any of this to change the number. The pass probability is set by A's own Sharpe and by
the 43-business-day clock, and the levers that actually move it are already on the table and are not
new strategies: the ceiling reading he has not yet chosen between is worth one to three points on
its own, which is more than every candidate here combined, and the replication breadth on A is the
other.

If the goal is a materially better chance of passing, the honest answer is that it does not come
from a new family. It comes from the incumbent, or from a different account.

---

## Sources

All were located on 8 December 2026. Items 1 to 10 were fetched and read at the URL given. Items 11
to 16 were read as search abstracts and bibliographic records, not as full texts; the claims taken
from them are the ones their abstracts state, and no number from them is used in a calculation.

1. Holmberg, Lönnbark & Lundström (2013), "Assessing the profitability of intraday opening range
   breakout strategies", *Finance Research Letters*: http://www.usbe.umu.se/digitalAssets/102/102002_ues845.pdf
2. Gao, Han, Li & Zhou (2018), "Market intraday momentum", *JFE* 129(2):
   https://doi.org/10.1016/j.jfineco.2018.05.009
3. Baltussen, Da, Lammers & Martens (2021), "Hedging demand and market intraday momentum", *JFE* 142:
   https://doi.org/10.1016/j.jfineco.2021.04.029
4. Li, Sakkas & Urquhart (2022), "Intraday time series momentum: global evidence", *JFM* 57:
   https://doi.org/10.1016/j.finmar.2021.100619
5. Seeck (2026), "Intraday momentum in spot FX and currency futures":
   https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7008318
6. Cooper, Cliff & Gulen (2008), "Return differences between trading and non-trading hours":
   https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1004081
7. Cai & Qiu (2009), "International evidence on overnight return anomaly":
   https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1524013
8. De Grauwe & Decupere (1992), "Psychological barriers in the foreign exchange market", CEPR DP621:
   https://cepr.org/publications/dp621
9. Mitchell & Haji (2005), "Clustering and psychological barriers in exchange rates":
   https://doi.org/10.1016/j.intfin.2005.03.003
10. *Journal of Behavioral and Experimental Finance* (2025), psychological barriers across regimes:
    https://doi.org/10.1016/j.jbef.2025.101020
11. McLean & Pontiff (2016), "Does academic research destroy stock return predictability?", *JF*:
    https://onlinelibrary.wiley.com/doi/10.1111/jofi.12365
12. "When do systematic strategies decay?" (2022), *Quantitative Finance*:
    https://www.tandfonline.com/doi/full/10.1080/14697688.2022.2098810
13. Hou, Xue & Zhang (2020), "Replicating anomalies", *RFS*: https://doi.org/10.1093/rfs/hhy131
14. Moskowitz, Ooi & Pedersen (2012), "Time series momentum":
    https://w4.stern.nyu.edu/facdir/lpederse/papers/TimeSeriesMomentum.pdf
15. Tilgenkamp, "The volatility risk premium everywhere", Erasmus thesis:
    https://thesis.eur.nl/pub/41543/Tilgenkamp.pdf
16. *Financial Analysts Journal* 71(5), asset allocation implications of the global volatility
    premium: https://doi.org/10.2469/faj.v71.n5.4
