# Registration: FX-RVX-2026-12-17 — relative-value breadth across 21 currency spreads

Status: PRE-REGISTERED. Frozen before any return, z-score, P&L, trade count, correlation, t-statistic
or portfolio statistic of this test was computed.
Author: task agent, programme "instinct FX research".
Builds directly on FX-EURGBP-RV-2026-12-17 (single spread, EURUSD/GBPUSD), which is already registered,
run and reported. Registration id: FX-RVX-2026-12-17.

What was computed before this freeze, in this order, and nothing else:
(a) downloaded and hashed the 159 annual one-minute archives (manifest in `data_manifest.csv`);
(b) built per-pair session panels and counted sessions and minutes (completeness check);
(c) checked price levels against the historical record (EURGBP 0.647-0.976, USDJPY, AUDUSD etc.);
(d) re-ran the already-registered single-spread rule on EURUSD/GBPUSD as an engine check, which
    reproduced the registered result (147 trades, +0.221R gross, +0.205R net, t 1.97, 1.05 trades per
    60 days, max drawdown 6.5R against the registered 147 / +0.219 / +0.202 / 1.95 / 1.05 / 6.5).
    That result was already known before this registration was written, so it leaks nothing into it.
No cross-spread statistic, no portfolio statistic and no per-spread result other than that
reproduction was computed before this freeze.

## 1. The question

The single registered spread (EURUSD/GBPUSD) produces a per-trade edge at the size the 60-day target
needs — +0.202R net, break-even cost 21.6 pips against a 1.25-pip toll — and fails only on frequency:
1.05-1.13 trades per 60 days against the 27.7 needed for 8R. The ceiling is the object, not the rule:
that spread produces about 212 two-sigma episodes in twenty-three years.

The question this registration tests, stated in advance: does applying the identical rule to many
dollar-neutral spreads raise the portfolio's trade frequency enough that 8R in 60 days becomes
arithmetically reachable, and does the aggregate then clear a deflated significance bar?

Both halves can fail independently. Frequency can rise without the aggregate being significant, and
a portfolio of many weak spreads is a recognised way of manufacturing significance out of noise, so
the deflation has to count the spreads that went in.

## 2. Data

Source: HistData.com ASCII one-minute bar quotes, annual archives, 159 files, 2003-2025 for EURUSD,
GBPUSD, USDJPY, USDCHF, AUDUSD, USDCAD and 2005-2025 for NZDUSD (the vendor's NZDUSD series starts in
2005; no 2003-2004 file exists). Every file downloaded in this run; sha256 and byte size for all 159 in
`data_manifest.csv`. The 46 EURUSD and GBPUSD files are the same vendor and form the prior registration
used, and the engine reproduces that registration's result on them, which fixes the file convention.

Vendor stamps are US Eastern local time with daylight saving. A session is the vendor's 17:00-to-17:00
New York wall-clock day, obtained by shifting every stamp +7h and taking the date part, which places
17:00 at 00:00 in every DST regime without a timezone conversion. Both legs of every spread share the
convention, so the minute alignment needs no conversion and no DST rule.

Bars: minute closes only (the stop scan uses minute prices; highs and lows are not used, matching the
prior registration). A spread's minute value exists where both legs have a bar in that minute. Sessions
with fewer than 600 such joined minutes are dropped as data-thin.

## 3. The universe: 21 spreads, exhaustively defined

Seven currencies with one-minute data at the vendor: EUR, GBP, JPY, CHF, AUD, NZD, CAD. For each,
V_c is the dollar value of one unit of c (EURUSD, GBPUSD, AUDUSD, NZDUSD as quoted; 1/USDJPY,
1/USDCHF, 1/USDCAD inverted). A spread is

    S = ln(V_c1) - ln(V_c2)

which is the c1/c2 cross (units of c2 per unit of c1), traded as one unit of notional in each leg, so
the dollar exposure cancels exactly and the hedge ratio is exactly 1.0 with nothing estimated. This is
the same construction as the registered EURUSD/GBPUSD spread, generalised.

The universe is all 21 pairs of the seven currencies, mechanically, with no selection on returns,
volatility, liquidity or anything else:

  EURGBP EURJPY EURCHF EURAUD EURNZD EURCAD
  GBPJPY GBPCHF GBPAUD GBPNZD GBPCAD
  JPYCHF  JPYAUD  JPYNZD  JPYCAD
  CHFAUD  CHFNZD  CHFJPD*  (CHFCAD)
  AUDNZD  AUDCAD  NZDCAD

(The list above is shorthand; the machine list is every unordered pair of the seven codes and is
reproduced in full in the results file.) Why the full set rather than a chosen subset: choosing
"genuinely diversified" spreads after knowing anything about them is exactly the selection the
deflation would have to undo, and an exhaustive universe cannot be cherry-picked. The cost of that
choice is redundancy, because any triangle of crosses is linearly dependent (EURGBP, EURJPY and GBPJPY
are three expressions of two objects). Redundancy is measured and reported rather than removed by
hand: pairwise correlation of daily spread returns, the number of principal components needed for 90%
of their variance, and the observed versus independent-null distribution of concurrent positions.

No spread is excluded on volatility grounds. Every spread has a finite 60-session standard deviation,
so the stop is always defined; the distribution of stop distance in pips is reported so that any
spread whose stop is impractically wide is visible rather than silently dropped.

## 4. The rule (identical to the registered single-spread rule; nothing re-tuned)

Window: 60 sessions. MA_t and SD_t are the mean and standard deviation (n-1) of the last 60 session
closes of S, ending with session t inclusive. z_t = (S_t - MA_t)/SD_t. First eligible session is the
61st.

Entry: if |z_t| >= 2.0 at the close of session t, enter at the first joined minute of session t+1 (the
session open), betting against the deviation: z_t > 0 -> short S, z_t < 0 -> long S.

Stop: 1.0 x SD_t beyond the entry price, in log units. This distance is R, fixed at entry, and is the
risk unit for every figure. The stop is scanned on every joined minute from the entry minute onward;
if the first breaching minute is worse than the stop level, the fill is that minute's price (gap rule).

Exit: at a session close where |z| <= 0.5, using that session's own MA and SD. Time stop: the close of
the 10th session after the entry session. If a session both breaches the stop and would exit at its
close, the stop wins.

One position per spread at a time; a signal while a spread is open is skipped and counted. After a
stop-out, no new entry in the same direction until |z| has first fallen below 2.0.

Positions across different spreads are independent: each is sized to 1% of the account at its own stop
(1R), exactly as every other family in this programme. Portfolio R is therefore the sum of trade R.

Robustness variant V1, the only one: the same rule with a 20-session window, on every spread, with the
2.0 threshold, the same stop distance in R, the same 0.5 exit and the same 10-session time stop.
Registered because the prior registration registered the same variant and because frequency is the
binding constraint; no other window, threshold, exit, stop multiple or holding period is tested, and
no per-spread tuning is permitted.

## 5. Cost

Each leg pays its own round turn. Measured on the user's broker: EURUSD 0.7 pips, GBPUSD 1.0 pips.
For the other five legs, assumed, because they were not measured:

    USDJPY 0.8, AUDUSD 0.9, USDCHF 1.2, USDCAD 1.2, NZDUSD 1.4  (pips, round turn)

Reasoning, stated in advance: the two measured pairs bracket the range, and the ordering follows the
usual depth ranking of these pairs at retail/ECN brokers (JPY and AUD next after EUR and GBP; CHF, CAD
and NZD widest). These are assumptions, not measurements. The whole book is therefore also reported at
zero cost and at double these costs, so the conclusion cannot rest on them; and break-even cost is
reported per spread in pips of that spread.

Conversion to log units at the entry prices: cost_log = pips * pip_size / quoted_price, per leg, summed
over the two legs. At sample-mean prices this is about 1.3e-4 to 1.6e-4 for most spreads.

## 6. Sample split

In-sample: entries 2003-01-01 to 2016-12-31. Out-of-sample: entries 2017-01-01 to 2025-12-31. A trade
belongs to the window of its entry session. Spreads containing NZD start in 2005; that is stated in
every per-spread line and does not affect the out-of-sample window.

## 7. What is reported

Per spread, at measured cost: trade count, mean gross R, mean net R, median net R, win rate, one-sided
t on net R, mean hold in sessions, trades per 60 days, net R per 60 days, break-even cost in pips,
mean stop distance in pips, cumulative net R, maximum drawdown in R, and the in-sample and
out-of-sample figures separately. Per spread at zero and double cost: mean net R and trades per 60 days.

Portfolio, at each cost level, full sample and split:
- total trades, trades per 60 calendar days, mean net R per trade, sum of net R per 60 calendar days;
- the same with each spread weighted equally rather than each trade (mean over spreads of per-spread
  R per 60 days), so a single high-frequency spread cannot carry the book;
- maximum concurrent positions, mean concurrent positions, the distribution of concurrent positions
  and its comparison with an independent-null simulation that preserves each spread's trade count and
  holding times but randomises entry dates;
- mean pairwise correlation of daily spread returns, and the number of principal components for 90% of
  their variance (effective breadth);
- worst single-day portfolio R and maximum drawdown of cumulative portfolio R, because 21 positions at
  1% each is a concentration question, not only a return question;
- calendar-month cluster bootstrap p-value (10,000 resamples of months with replacement) beside the
  naive pooled t;
- the number of distinct 60-day windows (rolling) in which the book produced at least 8R, as a direct
  statement of how often the mission would have been met.

## 8. Statistics and deflation

Primary statistic: the portfolio's monthly-aggregated mean net R. Each calendar month is one
observation (sum of net R of the trades entered in it); t_month = mean/(sd/sqrt(n_months)). This is the
primary because trades in the same month across spreads are correlated, so a pooled trade t overstates
significance. The pooled trade t is reported beside it and is not the deciding number.

Deflation: 21 spreads were tested with one rule. Bonferroni one-sided 5% for 21 tests gives t = 2.82,
the bar the prior registration used; counting the V1 variant as well (42 statistics) gives 3.04; the
programme's count-implied bar of 4.53 is reported beside both. The portfolio passes the statistical
bar only if its out-of-sample t_month is at least 2.82. Because the universe is exhaustive rather than
selected, 21 is the true count of independent decisions taken, and no further selection correction is
applied — but the effective-breadth measurement is reported so the reader can see how many independent
bets the 21 spreads actually are.

## 9. Failure conditions, stated before the run

On the primary arm at measured cost, the family fails if ANY of:
1. out-of-sample portfolio mean net R is not positive;
2. out-of-sample portfolio t_month is below 2.82;
3. portfolio net R per 60 days is below 8.0 (the 8%-in-60-days requirement at 1% risk);
4. the in-sample and out-of-sample portfolio means have opposite signs;
5. the mean net R excluding the top 1% of trades is not positive, or the double-cost arm's portfolio
   mean net R is not positive.

Verdict, one of three, stated in the first sentence of the report:
- "breadth reaches the arithmetic and survives the deflated bar": 1-5 clear and R per 60 days >= 8;
- "breadth reaches the arithmetic but not the bar": OOS mean positive and R per 60 days >= 8, but
  t_month < 2.82 (or vice versa);
- "nothing": any of 1-5 fails.

## 10. What this design cannot do, stated now

- It cannot establish the underlying single-spread result. That result has an out-of-sample t of 1.77
  and is not established; aggregating many weak spreads does not fix an unproven premise, it makes it
  look stronger. If the aggregate is significant and the underlying is not, the aggregate is a
  selection artefact until shown otherwise.
- Redundant triangles mean 21 spreads are not 21 independent bets. The report measures how many they
  are; it does not assume independence anywhere.
- Daily-bar entry at the session open, with the stop scanned on minute closes, still cannot see
  intra-minute paths; a stop that is breached and recovered inside one minute is invisible.
- The cost assumptions for five of the seven legs are not measured. A doubling arm bounds the damage.
- Concurrent positions sized at 1% each can put several percent at risk at once. That is reported, not
  corrected: correcting it (volatility targeting, portfolio-level risk cap) would be a new registration.
