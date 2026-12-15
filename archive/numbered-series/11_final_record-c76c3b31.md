# The programme: consolidated final research record

8 December 2026. This document closes the research programme on the FundingPips 2-Step
Standard challenge. It covers all forty-two orders and stands on its own: it defines
everything it uses, so a reader who has not followed the work can start here.

**Nothing in this document authorises live trading or a change to risk settings.**

**Corrections after the independent audit, 8 December 2026.** Four figures are corrected here
and in place below. The pass probability at the ceiling is 7.4% (95% interval 4.0 to 11.1) over
244 monthly starts on 2005-2025, against 8.5% from the second harness on its own 2014-2024
starts; the 11.6% quoted in earlier reports came from a single floor spanning both phases,
which the firm's rules do not support, and it is superseded. The filtered book's worst day is
-4.023R on 15 July 2014, not -5.625R on 5 August 2014, which belongs to the unfiltered book. The
start count is 244 monthly starts on 2005-2025, not 251. No experiment result, no gate and no
conclusion in this record changes.

**Added 8 December 2026: the fill convention.** The book's exit fills at the stop, or at the
crossing bar's open when the market gapped through it, whichever is worse, and the entry follows
the same rule at the range extreme. That gap component is already inside every number here. What
the book does not model is slippage inside the minute on the 98.9% of exits where the bar does
not open beyond the stop, and that is now measured. Section 2 carries the distribution and the
repricing. The planning number for the challenge is about 7% with a floor of 5%, not the single
figure 7.4%, and every figure in this record that rests on the pass probability inherits that
range.

---

## 0. How to read the numbers

**R** is one unit of risk: the distance from the entry to the stop. A trade that ends at
its stop is -1R before costs; the results here are in R and are net of the owner's real
cost, which is $5 per lot round turn (0.39bp commission) plus the measured spread, 0.62bp
all in on GBPUSD and 0.89bp on GBPJPY. A 2005 trade and a 2025 trade are costed the same
way, so the early years are if anything undercharged.

**Sharpe** is daily net R summed over trading days and annualised by sqrt(252), unless a
figure is labelled "per trade" or "report convention". The book is marked to market on the
day's close, not on a single realised path.

**The four periods.** Development 2005-2014, validation 2015-2019, frozen evaluation
2020-2024, independent confirmation 2025. Development is where rules are chosen. Validation
is selection-informed wherever a selection rule touched it. The frozen block is a holdout
that no selection rule touched. 2025 is the only blind year in the record.

**The ledger.** Every rule tested by this programme is in `trial_ledger.csv`, 430 rows,
wins and losses together, with the parameter choices and the period. Component studies are
marked "component study, not a new rule" so they are counted but not confused with new
books. `ledger_results.csv` holds the 533 scored cells behind those rules.

---

## 1. Strategy A: what it is and what it does

**The rule.** The London opening-range breakout on GBPUSD and GBPJPY. The opening range is
08:00 to 09:00 Europe/London. When price trades through the high of that range the book
goes long, and when it trades through the low it goes short; the entry is a stop order at
the range extreme. The stop sits at the opposite extreme, so 1R is the width of the range.
The trade is closed at 16:00 London or at the stop, whichever comes first. One trade per
pair per day, at most two positions at once.

**The filter.** The book only trades when the prior day was wide relative to its own
recent volatility: prior day's high minus low, divided by the prior 20-day average true
range, above 0.9074. That boundary is the 60th percentile of the 2005-2014 distribution,
frozen before any evaluation, and it keeps the top two of five regimes. The prior day's
bar closes before the London range opens, so the filter is known at the moment of the
decision.

**What it earns.**

| book | sample | trades | net R per trade | daily Sharpe |
|---|---|---|---|---|
| unfiltered | 2005-2025 | 10,824 on 5,478 days | +0.0608 (658.2R total) | 0.73 (t 3.40) |
| filtered | 2005-2025 | 3,596 | +0.412 | 2.47 |
| filtered | 2015-2024 | 1,519 | +0.499 | 4.09 report convention, 2.58 on a business-day calendar |

The filtered book trades 165 times a year on the 5,478-day calendar that produced every
probability in this record, 152 on the 2015-2024 sample. Its daily mean is 0.270R and its
daily standard deviation is 1.737R. Its worst day in twenty-one years is -4.023R on 15 July
2014, 2.3 of its own daily sigma, and both trades that day sat in the Extreme prior-range
bucket. The -5.625R day on 5 August 2014 belongs to the unfiltered book: both trades that day
were below the filter, so the filtered book did not trade. That thinness is unusual and it is the reason this book can
be run at a size that other books cannot: a book whose worst day is 9 or 14 sigma (IBS,
RSI2) cannot be sized at all inside a 3% daily rule.

**Where the edge sits.** Not across all days. The book's expectancy by prior-day range
regime, with boundaries frozen from 2005-2014, is monotone in the fit period, in validation
and in the untouched scoring period:

| regime | fit mean R | validation | scoring | out of sample t |
|---|---|---|---|---|
| Very low | -0.215 | -0.221 | -0.201 | -6.26 |
| Low | -0.145 | -0.089 | -0.195 | -3.60 |
| Normal | -0.045 | +0.156 | -0.031 | +1.23 |
| High | +0.183 | +0.369 | +0.485 | +6.87 |
| Extreme | +0.511 | +0.624 | +0.560 | +6.71 |

The two high regimes are 29.4% of trades and 218% of the net profit. The two low regimes
are 51.3% of trades and -136% of it. Excluding the High bucket alone takes the 2015-2024
total from +347R to -20R. It is not a direction effect: in the high buckets the long side
earns +0.40R and +0.46R and the short side +0.46R and +0.70R, with long share 44-49% in
every bucket.

**What it gives back.** After the peak of a trade the book surrenders 1.21R to 1.38R in
every era, and that figure has not changed in twenty years. November and December have
deteriorated: +0.034R, +0.067R, -0.170R and -0.298R per trade across the four periods.
The filter's slope on prior-day range is +1.24R per unit from April to September and +0.01R
from October to March; the filter is worth 0.12R in winter and 1.11R in summer. Breakouts
in winter still extend and then retrace through the entry. This is a property of the
strategy, not a defect that an exit rule repaired: the exit study (Order 40) tested a
partial exit at 2R, a trail, and a 60-minute time exit against a frozen design. The partial
exit improved expectancy in all three fitted periods (+0.117R development, +0.088R
validation, +0.073R frozen) and then delivered +0.005R in 2025 (t 0.11), and it moved the
60-day pass probability by nothing (11.6% to 11.6% under the older phase convention, where
the level is superseded but the change is what the gate measured). The trail and the time exit were negative in
every period measured on 2005-2024. The 2025 clause that stood here is struck: the 2025 trade
record was never saved, and the year has since been rebuilt separately (`15_curve_v2_and_2025_audit.md`). Dropping November and December raised expectancy and changed
nothing about the challenge metric, and it would have cost money in 2005-2019. No exit
variant was adopted.

**In one sentence.** A is one bet, taken about 165 times a year, that a London morning
continues the way it starts when the previous day was wide; it pays 0.39R per trade net
over twenty-one years, its profit is concentrated in the widest days, and the widest days
are also where the risk sits.

---

## 2. What the challenge arithmetic actually is

**The terms.** FundingPips 2-Step Standard, as read on the firm's own rules page and in its
own worked example on 8 December 2026:

- Phase 1 needs +8% of the purchased size. Phase 2 needs +5%. Phase 2 arrives as a new
  account with new login details, and the firm's worked example computes its target on the
  full purchased size, not on a balance that already contains Phase 1's profit.
- The maximum loss is a static floor at 10% of the starting account size, measured from
  that account's start, never moving, and it includes floating losses.
- The daily loss limit in this configuration is 3% of the day's starting equity. The firm's
  standard is 5%; 3% is the owner's own setting.
- The firm imposes no time limit. The 45-day and 60-day windows in this record are the
  owner's own goals, and 60 calendar days is 43 business days.

So the problem is 8% against a 10% floor, then 5% against a fresh 10% floor. It is not 13%
against one floor. That correction was made mid-programme and it did not move the target:
the two legs need 13.4% in total, which over 43 business days is 0.312% of equity per day.

**The size.** At the risk ceiling this programme settled on, 0.75% of equity per daily
standard deviation, one R of the filtered book is 0.4245% of equity and the book earns
0.118% of equity per day. The requirement is 0.312%. That is 2.65x the book's average day on
the full sample and 2.56x on the 2015-2024 sample. This ratio is the whole challenge
problem.

**What that produces.** 244 monthly start dates, 2005-2025, each with a full 179-trading-day
runway so every horizon uses the same starts; both phases, 3% daily rule, static -10%, 43
business days, Phase 2 as a fresh account with its own floor:

| size | pass within 60 days | notes |
|---|---|---|
| 0.50% per sd | 1.6% | |
| 0.75% per sd | 7.4%, 95% CI 4.0-11.1% | median 33.5 days when it passes |
| 0.75% per sd | 92.6% still open at day 60 | 0.0% daily-rule breaches, 0.0% static breaches |

Every interval in this record is a 95% bootstrap over start years: the unit is the calendar year
of the start date, resampled with replacement 10,000 times, seed 7. Earlier versions of this table
carried 4.1 to 10.7 for the 60-day row, from a run of that bootstrap whose configuration was not
recorded; that bound is not reproducible and is replaced, while every point estimate in the table
reproduces exactly under the stated method.

Two independent harnesses now agree on this number. The second harness, on its own 2014-2024
monthly starts, gets 8.5% passing both phases and 38.8% passing Phase 1 in a single
43-trading-day window; this harness gets 7.4% and 36.1% on 2005-2025. Its earlier 24.4% was a
two-clock number, and when it gave each phase its own 43-day window it got 30.2%, which is the
same convention read the same way as this harness's 26.2% under that reading. So the
defensible statement is that this book passes about 7 to 8 per cent of 60-day windows at the
ceiling, that the gap between the two builds was a clock convention rather than a defect in
either, and that the 60-day window in this record covers both phases in sequence. The 11.6%
quoted in earlier reports came from a single floor spanning both phases, which the firm's
rules do not support, and it is superseded.

**The fill convention, and what stop slippage does to 7.4%.** The exit fills at the stop, or at
the crossing bar's open when the market gapped through it, whichever is worse, and the entry
follows the same rule at the range extreme. That is verified rather than assumed. In the live
trade list behind the 2015-2024 book, 31 of 2,770 stop exits, 1.12%, book worse than -1.000R
gross, and all 31 equal the worse of the stop and the crossing bar's open to within 0.0000R. In
a replay of 2005-2014, all 54 gap-through stop exits sit on the at-the-open fill, mean residual
0.055R, which is the cost, and none sits on the at-stop fill. An earlier version of this section
said a stop books at the stop price with no slippage. That was wrong: it described the entry's
gap behaviour and not the exit's, and the sentence is deleted rather than amended.

**The gap component is therefore already inside the 7.4%, not outside it.** It is worth 0.0034R
per stop exit across those 2,770, about 0.0016R per traded day, roughly 0.3% of the edge, on
1.12% of exits, with the overshoot among those 31 running to a median of 0.107R, a mean of
0.307R and a maximum of 2.269R. What the book does not model is the remainder inside the minute
on the other 98.9% of exits, where the bar does not open beyond the stop and the fill is booked
at the stop price whatever the bar did afterwards. That remainder is what the repricing below
measures, and it is the only thing it measures.

Measuring it on the minute panel across the filtered book's 1,729 stop exits, 46.2% of all
trades, the crossing bar runs past the stop by a median of 0.062R, a p90 of 0.349R, a p99 of
2.163R, a maximum of 4.831R and a mean of 0.168R, with 3.2% of exits past a full R. On 2015
onward alone, 782 exits: median 0.065R, p90 0.374R, p99 2.501R, maximum 3.800R, mean 0.194R.
The second harness reproduces that distribution and finds 1,692 stop exits against these
1,729, a residue of 2.1%.

Repricing every stop exit by those amounts and rerunning the 244 starts, with the cap
recomputed from each scenario's own daily standard deviation because a book with worse fills
needs smaller size to hold 0.75% per standard deviation:

| stop fill | daily mean | daily sd | 1R, % of equity | edge per traded day | pass both |
|---|---|---|---|---|---|
| as built: stop, or the bar's open when worse | 0.2778R | 1.7666R | 0.4245 | 0.582R | **7.4%** |
| gap charged a second time (see below) | 0.2762R | 1.7695R | 0.4238 | 0.579R | **7.4%** |
| median 0.062R | 0.2581R | 1.7821R | 0.4208 | 0.541R | **7.4%** |
| mean 0.168R | 0.2247R | 1.8097R | 0.4144 | 0.471R | **5.7%** |
| p90 0.349R | 0.1677R | 1.8605R | 0.4031 | 0.352R | **4.5%** |
| every exit at its own measured excursion | 0.2247R | 1.8294R | 0.4100 | 0.471R | **5.3%** |
| average of median, p90 and p99, 0.858R | 0.0070R | 2.0259R | 0.3702 | 0.015R | **2.0%** |

The excursion is the worst price in the crossing minute, so it is an upper bound on the fill and
not a fill. The second row is not a bound at all: charging the bar-open gap is charging the
book's own convention a second time, on the 1.1% of exits that gap, which is why it moves
nothing. It stays in the table because a double-charged row that changes no rounded figure is
worth showing rather than hiding. The second harness closed the range from the other side by
measuring the fill at the close of the crossing minute: on 736 stop exits since 2015 that fill
averages 0.076R better than the stop, and only 41.6% of exits close worse. So the book's
convention is defensible rather than optimistic, the excursion is the pessimistic bound, and the
planning answer is a range of 5.3 to 7.4 with the mean charge, 5.7%, as the best single point in
it. At that charge the per-trade cost is 0.078R, or 0.111R per traded day, 19% of the 0.580R
edge, and the daily tripwire starts killing 2.5% of attempts where today it never binds.

**2025 was built without the convention on the first pass, and has been corrected.** The rebuild
from the minute panel booked all 247 of the year's stop exits at exactly -1.0000R, without the
bar-open gap, so 2025 was the only year of the book on a different exit rule. Rebuilt with it,
one of the 247 changes, by -0.0054R on 15 July 2025, and the filtered year moves from +0.2815R
to +0.2814R per trade, a change of 0.00004R a trade, and from +40.5335R to +40.5282R in total,
which is +40.5R either way. The daily standard deviation stays 1.7666R, one R stays 0.4245% of equity, the
60-day pass probability stays 7.4% and the 2005-2024 figure stays 6.9%, so nothing outside this
paragraph changes. The corrected trade file is `orb_trades_2025_gapfix.csv`.

**What would settle it.** A distribution of realised stop fills in R from the forward record,
which replaces both bounds with a measurement. Tick data does not exist for 2005-2024 and cannot
supply it. The forward record should carry the frozen book's at-stop gross beside its own at-fill
gross on every row, so the two records can be differenced row by row rather than compared as
totals.

The binding constraint is the clock, not the risk rules. At 0.75% per sd the daily limit is
four sigma away, and the book's worst day in 5,478 is 2.3 sigma, which is 1.71% of equity.
Nothing in twenty-one years kills an attempt at that size. What kills attempts is that the
window closes first.

The contrast that makes the arithmetic concrete: with no time limit at all, at 0.30% per sd,
the same book passes 96.4% of attempts with 3.6% static-floor deaths and a median 764 days.
The book passes eventually. It does not pass in sixty days at a size the ceiling permits. In
the same replay harness at the full 0.75% ceiling with no time limit, all 250 starts pass
within 504 business days at a median of 111.

**The cost of an attempt.** Live checkout on 8 December: $5,000 costs $39 (0.78% of size),
$10,000 costs $72 (0.72%). Expected attempts to a first funded account run 2.5 to 4.7
depending on configuration, so fees are two to five times one fee. Fees are not the
constraint either. What moves by a factor of three is calendar time: 18.6 months to 73.2
months to a first funded account depending on how large the book is run. Fast failure that
can be re-bought is cheaper in time than an attempt that neither passes nor fails for three
years.

**The one risk-management result worth keeping.** The static floor means the room below you
grows as you get ahead. Sizing daily risk in proportion to the remaining distance to the
floor, raised to an exponent, was tested on the book's real 5,478-day series at a fixed 10%
death budget:

| policy | 1R as % of equity | pass within 60 days | death | median days | final equity p1 / p50 / p99 |
|---|---|---|---|---|---|
| constant size | 1.07% | 13.5% | 9.6% | 43 | 86.5 / 99.4 / 114.0 |
| buffer^0.40 | 1.43% | 22.2% | 10.0% | 36 | 89.9 / 97.5 / 128.4 |
| buffer^0.50 | 1.59% | 24.6% | 10.4% | 34 | 90.0 / 96.6 / 136.9 |
| buffer^0.75 | 2.07% | 25.9% | 10.2% | 26 | 90.0 / 94.4 / 155.7 |

The exponent is a plateau, not a spike, and the size cap never binds. It is a barbell: the
worst 1% of outcomes improves (86.5 to 90.0), the median ends slightly lower (99.4 to
96.6), and the right tail extends. Calibrated on 2005-2014 and scored on 2015-2025 without
re-fitting, constant sizing passes 16.6% and buffer^0.50 passes 25.1% at a slightly lower
death rate.

The caveat that decides its status, stated plainly: every number in that table was solved
to a 10% death budget without the 0.75% ceiling. On this book one R of 1.07% is 2.7% of
equity per sigma and one R of 1.59% is 4.1%, against a ceiling that permits 0.75%. Even the
out-of-sample 0.608% figure is 1.55% per sigma. Under the ceiling both policies clip, the
buffer rule cannot reach the sizes in that table, and its advantage has not been measured
inside the ceiling. That is why it is preserved as a candidate and not adopted.

---

## 3. What was tested and killed, and why

Forty-two orders, 430 ledger rows, 533 scored cells, plus the range-break harness's
cumulative 5,700-trial sweep in the earlier record. The correction bar for a new family in
this record is |t| around 4.3: a max-|t| bootstrap over an 18-cell family gives 4.31 and a
Bonferroni correction gives 2.99. No family measured anywhere in the programme has cleared
4.30.

| family | best result | why it failed |
|---|---|---|
| Turtle breakout (20/10, 55/20) | +0.032R, t 0.29 | no gross edge |
| Turtle Soup | +0.223R, t 1.64 | under the bar; the t 5.42 version was a stop-metric artifact |
| Turtle Soup Plus One | -0.015R | no edge |
| Ranaldo intraday flow | +0.37bp per leg gross | 15% of the 0.72bp spread it must pay |
| CFTC positioning | t -0.39 and +0.31 | dead in both directions |
| RSI(2) | +8.55bp, t 0.85 | no edge; net negative after 2013 at his cost |
| IBS | +5.10bp, t 1.79; Sharpe 0.36 | real-looking, under the bar, and its worst day is 9.7 sigma, so it cannot be sized |
| Time-series momentum, 12m | +14.6bp/mo, t 0.72 | no edge; 230% notional makes financing fatal |
| Time-series trend, 42 markets | best 0.388 in sample | median out-of-sample Sharpe 0.018, six of ten cells negative |
| Cross-sectional momentum, 35 markets | +0.03bp/mo, t 0.00 | random-ranking null at the 55th percentile |
| Cross-sectional momentum, 42 markets | median Sharpe 0.046 | range -0.215 to +0.301, no cell survives correction |
| Carry, 8 currencies | +14.8bp/mo, t 2.06 | survives financing to 0.85%, dies at 1.3%; at the 1.5% planning case the edge is 0.20 with a standard error of 2.0 |
| 52-week-high proximity | median Sharpe 0.162 | the joint gain is long equity beta: a random nine-name control reproduces it (491 days against 495) |
| Currency-level momentum | median full-sample Sharpe -0.029 | conditioning grid median out-of-sample -0.262, 2 of 30 cells positive |
| Crypto, BTC/ETH/SOL | best 0.320 on 55 months | three names, top three months are 136-162% of the net |
| Intraday grid, 588 cells | median out-of-sample net -0.081R | 15.3% of cells positive, and the median cell is +0.004R gross, so there is no edge before costs either |
| Opening-range families, 45 cells | USDJPY M15 Sharpe 1.92 in sample | t 4.84 against a 4.2 bar, 38% of it payoff geometry, and no pre-2020 data to test it |
| Reversion as portfolio components | IBS and RSI2 | closes 0% of the 13.6x gap and needs 3.5x longer per unit of challenge risk |
| Candidate 1, London-extreme sweep and reclaim | every gate failed | see section 4 |
| Exit and sizing variants of A | partial exit +0.073R frozen | pass probability unchanged under either phase convention, and no exit variant adopted |

Three lessons did more killing than any single test, and they recur:

1. **R is only a risk unit when the stop is a real risk unit.** Trades with a stop closer
   than about 0.25 of average range must be rejected, not floored. Flooring keeps the
   sub-1R losses and divides the winners by a real risk unit, which manufactures payoff: it
   printed t 5.42 on Turtle Soup where the honest number is 1.64.
2. **Financing is charged on notional, so it punishes books whose return per unit of
   notional is low.** Carry earns 1.75% a year on notional and loses 0.18 of Sharpe to a
   0.85% markup. A low-volatility universe needs more notional per unit of risk, which is
   why the wide-panel trend books died: 2.07x notional on FX against 1.30x on equities.
3. **Decompose anything above t 2 before believing it.** The four-currency carry sort's
   t 2.31 was 98% one bilateral position held 44 months. The USDJPY breakout's 1.92 was
   38% payoff geometry. The 52-week overlay's improvement was equity beta wearing a signal's
   name.

---

## 4. The five results that decide the second-strategy question

Candidate 1 was the only mechanism in the coverage audit that was both untested and
structurally independent of A: a London extreme is swept, then reclaimed on a minute close,
traded in the New York overlap on the same two pairs. It was pre-registered as 18 cells (two
pairs, three sweep depths, three exit rules), selected on development expectancy, and judged
against seven gates fixed before the first run. The user authorised the run and no other.
The run was complete before his nine reporting items arrived, and nothing in the
specification changed.

### 4.1 The 57% cost-filter exclusion, and filtered against unfiltered

The rule excluded any setup whose stop was so tight that the round turn exceeded 8% of R.
That excluded 5,307 of 9,306 events, 57.0% of them: GBPUSD 60.5%, 45.0% and 22.2% at the
three sweep depths, GBPJPY 76.8%, 65.0% and 44.2%. On the cross at the shallowest depth,
three quarters of the setups produce a stop too tight to trade. Reporting both arms was a
condition of the test, and the two arms agree:

| period | filtered net R | n | t | unfiltered net R | n | t |
|---|---|---|---|---|---|---|
| development 2005-2014 | -0.065 | 6,267 | -3.61 | -0.100 | 13,812 | -7.03 |
| validation 2015-2019 | -0.051 | 3,189 | -2.01 | -0.046 | 6,924 | -2.16 |
| frozen 2020-2024 | -0.092 | 2,136 | -2.84 | -0.124 | 5,826 | -5.45 |
| independent 2025 | -0.284 | 402 | -4.49 | -0.123 | 1,353 | -2.61 |

Gross of the 8% rule the family is worse everywhere. The exclusion is doing real work and it
rescues nothing. The sharpest illustration: the selected cell is +0.015R filtered in
development and -0.063R unfiltered on 985 trades. The only positive number in the family
exists because the cost rule deleted the expensive half of its own trades.

### 4.2 The negative independent 2025 result

The selected cell, GBPUSD at the shallowest sweep with the time exit, was positive in
development (+0.015R on 400 trades), negative in validation (-0.072R on 218), negative in
the frozen block (-0.051R on 174), and -0.423R on the 29 trades it took in 2025, from
2 January to 5 December, 15 short and 14 long, 24.1% winners. Pooled across all 18 cells,
2025 was -0.284R on 402 trades. 2025 is the only blind year in the record: every threshold
in the grid was chosen by a project that had already seen 2005-2024. A blind year that comes
back negative on the cell that was selected is the strongest negative evidence available
here.

### 4.3 The unchanged portfolio pass probability

At the 0.75% ceiling, paired year-block bootstrap, 500 resamples, both books on the same
years. These levels were computed under the older single-floor phase convention, which is the
convention the test was pre-registered under; the level is superseded by section 2, but the
change is what the gate measured, and the change is zero:

| combination | weights | pass within 60 days | change | 95% CI |
|---|---|---|---|---|
| A alone | 1.000 / 0 | 11.6% | | |
| Sharpe-proportional (the frozen rule) | 1.064 / -0.064 | 11.6% | +0.0 | [0.0, 0.0] |
| equal weight | 0.500 / 0.500 | 10.0% | -1.6 | [-5.6, +2.0], P(change>0) 0.15 |
| candidate alone | 0 / 1.000 | 2.4% | | |

The degenerate interval on the frozen rule is not rounding. The candidate's daily Sharpe is
-0.14 against A's 2.29, so the variance-minimising weight on it is negative; the "optimal"
combination is A with a 6% hedge and it produces the identical pass outcome in every start
month and every resample. It trades on 275 of 5,478 days.

### 4.4 The negative optimal portfolio weight

The bar for a second book was measured before the test and it has not moved: at the 0.75%
ceiling, an uncorrelated second book needs a daily Sharpe near 3 to lift the baseline into the high
teens (measured on the older phase convention: Sharpe 0.5 gives 11.2%, 1.0 gives 11.6%, 2.0 gives 13.1%, 3.0 gives 17.5%). Every
family this programme has measured lands between 0.06 and 0.9 on that scale. A candidate
with a negative Sharpe does not add diversification in any useful sense: it adds variance,
and the optimiser correctly refuses it. Correlation was not the problem. The candidate had
the independence it was built for (full-sample correlation -0.005, +0.047 on A's losing
days, +0.020 on A's worst decile, both books losing on 3.4% of days against 2.5% under
independence) and it was negative on its own account.

### 4.5 The failed chained-shuffle null, and why the matched-R placebo replaced it

The pre-registered null was a chained-shuffle: keep each day's sequence of minute returns in
shape, shuffle their order, and re-run the rule. It returned a mean of +1.336R (sd 0.335,
97.5th percentile +1.952R) against an observed +0.017R. That is not a null, it is a broken
comparison, and the reason is structural. Chaining preserves the day's total move, so the
exit price stays the real close while the shuffle collapses the range that sets R. The null's
trades therefore earn a large multiple of a shrunken R, and the payoff is measured in R, so
the two sides are not in the same units. A rule whose R is set by the path being randomised
cannot be tested this way. (An earlier rule in the record escaped the same problem only
because its R was an exogenous prior-day range.)

The replacement was a matched-R placebo: 500 books of random entry minutes, same direction,
same stop distance in price, same exit, same costs. It returned a mean of -0.190R with a 95%
range of [-0.288, -0.093], and the real development result of +0.017R sits at its 100th
percentile. Read correctly, that says the entry timing was worth about +0.21R against a
random minute, which is a statement about the trigger, not about the book. The book failed
on the gates, not on the placebo: development expectancy +0.015R against a bar of t 3.0
(actual 0.175), validation -0.072R, frozen -0.051R, and a portfolio that did not move.

Multiple testing, for completeness: the best of the 18 development t-statistics was 0.175
against a Bonferroni bar of 2.99 and a max-|t| bootstrap bar of 4.31, and 3 of 18 cells were
positive against 9 expected by chance.

---

## 5. What remains open

**Candidate 2: big-figure barrier rejection.** Untested. It is neither validated nor
rejected, and it was deliberately not pursued. The specification exists (a level effect on a
fixed, pre-specified round-number grid in price rather than in time, traded in the same
16:00-21:00 window, with a placebo grid as the control, on GBPUSD and GBPJPY). It was ranked
second in the coverage audit because its prior is unknown but plausibly small. It has not
been run, and nothing in this record says anything about whether it works.

**Buffer sizing.** Preserved as a separate risk-management candidate, subject to the 0.75%
ceiling, not adopted. What is established: the mechanism is real on the book's own history,
the exponent is a plateau from 0.25 to 0.75 rather than a fitted peak, the death rate does
not rise, and the advantage grows as the book gets weaker (1.7x at the measured Sharpe,
2.1x at 0.50, 2.7x at zero, 3.5x at -0.3). What is not established: any of that inside the
0.75% ceiling, because every run was solved to a 10% death budget at sizes the ceiling
forbids. It is a rule about how to size a book that already has an edge, and the edge it was
measured on is A's unfiltered series, not the filtered book the challenge work trades.

**Blocked by the data, not by the search.** Spread-conditional execution (the price history
is bid-only, so there is no spread series to condition on), order flow and volume (the
minute data's volume column is all zeros), any instrument other than GBPUSD and GBPJPY at
intraday frequency, and 2026 (the source serves the page but the download token stays empty
until the year is issued).

**Closed.** Candidate 1 is closed. The intraday reversal family is closed with it: its
other members, the first-touch fades of the session extreme, gross -0.03R to -0.10R and the
cable range fades at -0.11R to -0.13R (t -4.3 and -6.9), were already negative. No rejected
family was reopened, and no variation was generated to find a positive result.

---

## 6. Limits of this record

**The 2023 gap.** 2023 is 55.4% complete for both pairs, with partial sessions from about
1 July. That removes 114 GBPUSD and 110 GBPJPY trade days from the frozen block. The removal
is not neutral: on GBPJPY the kept days average +0.246R and the dropped days -0.247R, so
the frozen block carries a selection bias in that year. Re-running the frozen block without
2023 gives +0.482R against +0.477R with it, and no conclusion in this record depends on 2023.

**One blind year.** 2025 is the only independent evaluation in the record, and it is a
single year: 221 trades for A, 29 for candidate 1. A zero in 2025 is "not confirmed", not
"disproved", and a positive is one year of evidence.

**The pass-probability level is agreed between harnesses but it is a level, not a point.** Two
builds on the same trade list now give 7.4% (this one, 244 monthly starts on 2005-2025) and
8.5% (the second harness, its own 2014-2024 starts), both inside a single 43-trading-day
window; the earlier 9.6% and the 24.4% that prompted the reconciliation were convention
artefacts, one in the phase floor and one in the clock. The level falls to 5.3 to 5.7% once
stop fills are charged at their measured mean, so the planning range is 5 to 7.4. It also
moves about a point for every 2% change in the estimated daily sd the ceiling is applied to,
because that estimate sets the size.

**No 2026.** The source has not issued the year, so nothing here covers the most recent
twelve months.

**Bid-only data.** HistData carries bid prices only. Every cost in this record is a constant
per pair, measured once, and there is no way to test a strategy that conditions on the
spread, no true executable-price test, and no microstructure work at all. The stop-fill study
in section 2 is the closest this record comes to an executable-price test, and it is a bound
from the minute bar rather than a fill.

**Thresholds informed by the same data.** The exit study's 2R, 1.5R/1.0R and 0.5R/60-minute
levels were fixed before their runs but were informed by the same data the project had
already seen, so the frozen block is not blind. The prior-day-range boundary, the sweep
depths, the regime quintiles and the 588-cell grid were all chosen with knowledge of earlier
results. 2025 is the only blind evidence in the record, and it is one year.

**My own errors, recorded rather than tidied away.** A stop-metric artifact printed t 5.42
on Turtle Soup where the honest number is 1.64. A vol-scaling multiplier was wrong by a
factor of 252 in a saved series (Sharpe, t and every joint result are scale-invariant, so
nothing downstream moved). An early pass simulation started the balance at zero and was
discarded and re-run. The candidate 1 null was unusable for the structural reason in 4.5.
And a sign transcription error in a fix-reversal study was corrected the same hour it was
reported, with the conclusion unchanged.

**A is not a published system.** It was built inside this project from the project's own
data, so it never faced the four-condition bar that published systems had to clear. Its
evidence is the regime decomposition across three periods, the frozen-block exit study, and
one blind year. It is the only book in the record with a daily Sharpe above 1, and it is
still a single mechanism on two correlated pairs: both pairs traded on 98.4% of days and the
two legs correlate 0.314, so the book is 1.5 effective bets, not 2.

---

## 7. Conclusion

The search for a second strategy is closed. The constraint was never a shortage of ideas: it
is that the 60-day window demands 2.6 to 2.7 times the average daily return of the only book
that works, at a risk ceiling that cannot be raised, and that a second book would have to
bring a daily Sharpe near 3 at low correlation to change that number. Nothing measured in
this programme comes close. The one improvement found is a sizing rule, and the ceiling
clips it.

No second strategy has demonstrated sufficient evidence to improve the FundingPips challenge
outcome.

Strategy A is the only surviving trading strategy. The buffer-sizing method is preserved as
a separate risk-management candidate, subject to the 0.75% risk ceiling, not adopted.

Candidate 2, big-figure barrier rejection, remains untested. It is neither validated nor
rejected.

Nothing in this document authorises live trading or a change to risk settings.
