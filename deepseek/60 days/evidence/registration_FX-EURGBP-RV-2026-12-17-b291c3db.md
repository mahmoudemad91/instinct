# Registration: FX-EURGBP-RV-2026-12-17 — EURUSD/GBPUSD relative value (spread mean reversion)

Status: PRE-REGISTERED. Frozen before any return, spread statistic, z-score, P&L, t-statistic or
expectancy was computed.
Author: task agent, programme "instinct FX research".
Written for: the 60-day evaluation question (8% in 60 days at 1% risk per trade), on the user's own
instrument set.
Registration id: FX-EURGBP-RV-2026-12-17.

The only computations performed before this freeze were: (a) downloading the 46 annual one-minute
archives and hashing them, (b) parsing them into per-session bars and joining the two pairs minute by
minute, (c) counting rows, sessions and minutes per session, and (d) checking the price levels against
the historical record (EURGBP 0.65-1.00 over the sample, which the panel reproduces). No return, no
z-score, no spread change, no P&L and no test statistic of any kind was computed before this freeze.
That ordering is stated so it can be checked against the freeze hash.

## 1. The hypothesis under test

EURUSD and GBPUSD are two expressions of the dollar against two European currencies. Their ratio is
the EUR/GBP cross, a traded rate with no dollar exposure. The hypothesis is that this cross oscillates
inside a range rather than trending, so an extreme deviation from its own recent mean is followed by
reversion, and because the position is hedged the stop can be small relative to the range, which is
the one mechanism available on this instrument set that could produce a per-trade R large enough to
matter against the 8R-in-60-days requirement.

The prediction is two-sided and symmetric: a rich spread falls, a cheap spread rises. Stated before the
data. The opposite sign is a refutation, not a discovery.

## 2. Data

Source: HistData.com ASCII one-minute bar quotes, annual archives, 46 files, years 2003-2025 for both
pairs (2001-2002 excluded as instructed). Every file was downloaded in this run; sha256 and byte size
for all 46 are in `data_manifest.csv`. 37 of the 46 (2010-2025, both pairs) hash identically to the
copies the programme's earlier work used (`deepseek/data/DATA-MANIFEST.sha256`), which fixes the vendor
and the file form.

Vendor stamp convention, carried as the parent instructed: the stamps are US Eastern **local** time
with daylight saving, despite the vendor's documentation describing a fixed EST stamp. No fixed offset
is applied anywhere. A session is the vendor's own 17:00-to-17:00 New York wall-clock day: the session
date is the calendar date of stamp+7h. Both pairs share the stamp convention, so the minute join is
exact and needs no timezone conversion.

Bar construction: each pair's one-minute bars are inner-joined on the minute stamp. Sessions with fewer
than 600 joined minutes are dropped as data-thin (holidays, partial sessions, vendor holes); the count
dropped per year is reported. Session open = the first joined minute of the session, session close =
the last joined minute of the session. 2023 is known to be missing alternate hours in several months
(296,863 joined minutes against ~371,000 in a normal year); the headline includes 2023 and a separate
arm re-runs the whole strategy on a panel with every 2023 session removed.

Panel size after the filter: 6,026 sessions, 7,825,473 joined minutes, 2003-01-02 to 2025-12-31.

## 3. The spread, and why this construction

S_t = ln(GBPUSD_t) − ln(EURUSD_t) = ln(GBP per EUR), the inverse of the quoted EURGBP rate.

Hedge ratio: fixed at 1.0, i.e. equal USD notional in the two legs. Long S = long GBPUSD and short
EURUSD, one unit of notional each; the dollar exposure cancels exactly and what remains is a sterling
versus euro position.

Why this rather than a regression residual: (i) with equal notionals the hedge is exact and needs no
estimated coefficient, so nothing is fitted and no rolling lookback can leak; (ii) S is a quoted,
traded rate (the reciprocal of EURGBP), not an estimated residual, so the standard Dickey-Fuller
critical values apply to it and no cointegration-step correction is needed; (iii) a regression
residual would make the hedge ratio a fitted parameter whose stability over 23 years would itself need
testing, which is a second study. The cost of this choice is that the hedge ratio is not optimised; it
is the only choice that is both exact and free of estimation.

Diagnostic only, not part of the rule: the OLS slope of ln(GBPUSD) on ln(EURUSD) is reported for the
full sample and for 2017-2025, to show how far the exact 1.0 hedge is from the fitted one. No result
depends on it.

## 4. Premise check, run and reported before the backtest

Stationarity of S, by augmented Dickey-Fuller with a constant, lag length by AIC (max 10), on the full
sample, on 2003-2016 and on 2017-2025 separately. Plus the half-life of the deviation from a 60-session
mean, estimated as an AR(1) on the deviation, in sessions, on the same three windows.

Interpretation fixed in advance: if ADF fails to reject a unit root in the out-of-sample window, the
premise that the spread is stationary is not supported there, and the report says so before any
backtest number, and the verdict cannot be better than "real edge that fails" whatever the P&L shows.
This does not stop the backtest being run, because the strategy trades a rolling window and not the
full-sample mean.

## 5. The rule

Window: 60 sessions (the primary). MA_t and SD_t are the mean and standard deviation of the last 60
session closes of S, ending with session t inclusive. z_t = (S_t − MA_t) / SD_t. A signal requires 60
sessions of history, so the first eligible session is the 61st.

Entry: if |z_t| >= 2.0 at the close of session t, enter at the first joined minute of session t+1 (the
session open), in the direction that bets against the deviation: z_t > 0 (sterling rich) → short S;
z_t < 0 (sterling cheap) → long S.

Stop: 1.0 × SD_t beyond the entry price, in log units. This distance is R: R = SD_t, fixed at entry,
and it is the risk unit for every figure reported. The stop is checked on every joined minute of every
session from the entry minute onward. If the first minute that breaches the stop is worse than the stop
level, the fill is that minute's price (gap rule, conservative).

Target / exit: at a session close where |z| <= 0.5, using that session's own MA and SD. Exits are
evaluated at session closes only; the stop is the only intraday exit. If a session both breaches the
stop intraday and would exit on the target at its close, the stop wins (the position is flat before
the close).

Time stop: the close of the 10th session after the entry session, if neither stop nor target has fired.

One position at a time. A signal arriving while a position is open is skipped and counted. After a
stop-out, no new entry in the same direction until |z| has first fallen below 2.0 (a reset condition,
so a stop-out does not re-enter the same losing position on the next session).

Robustness variant V1, the only one: the window is 20 sessions instead of 60, with the 2.0 threshold,
the same stop distance in R, the same 0.5 exit and the same 10-session time stop. Registered because
frequency is now the binding constraint in this programme and a faster-moving range is the one
variation that tests whether the shortfall is a property of the object or of the slow window. No other
window, threshold, exit level, stop multiple or holding period is tested.

## 6. Cost

Two legs, each paying its own round turn, from the user's measured broker costs: EURUSD 0.7 pips,
GBPUSD 1.0 pips. Charged once per trade as a round turn, converted to log-spread units at the entry
prices:

    cost_log = 0.7e-4 / EURUSD_entry + 1.0e-4 / GBPUSD_entry

which at sample-mean prices is about 1.4e-4, i.e. about 1.4 basis points of notional, or about 1.4
"EURGBP pips" of 0.0001. The naive sum of the two legs' pips (1.7) is also reported for reference;
the difference is the currency conversion of each leg's pip into the cross.

Three cost arms, all reported: zero, measured (the above), and double (1.4 and 2.0 pips). Break-even
cost is reported in pips as the gross mean R converted to pips of the cross, so the cost at which the
family turns negative is explicit.

No slippage term is added beyond the gap rule in the stop, because entries and exits are taken at real
timestamped prices rather than assumed fills; the break-even figure is what states the headroom that
slippage would have to consume. Break-even holding period is reported as cost in R divided by gross R
per session held: the number of sessions of average holding the reversion must produce just to pay the
toll.

## 7. Sample split

In-sample: entries from 2003-01-01 to 2016-12-31.
Out-of-sample: entries from 2017-01-01 to 2025-12-31.
Every figure is reported on both, and on the full sample. A trade belongs to the window its entry
session falls in.

## 8. What is reported, and nothing else

Per arm (primary, V1, and primary-without-2023) and per cost level: trade count, mean gross R, mean net
R, median net R, win rate, one-sided t on net R, mean hold in sessions, trades per 60 calendar days,
net R per 60 days, gross R per 60 days, break-even cost in pips, break-even holding period, mean net R
excluding the top 1 percent of trades, cumulative net R, and maximum drawdown of cumulative net R.
Per year for the primary arm: trade count and mean net R. Calendar-month cluster bootstrap p-value
(10,000 resamples of months with replacement) beside the naive t, because trades cluster in time.

## 9. Failure conditions, stated before the run

The family fails if ANY of the following holds, on the primary arm at measured cost:
1. out-of-sample mean net R is not positive;
2. out-of-sample one-sided t on net R is below 2.82 (the Bonferroni bar for 21 one-sided tests used
   across this programme; 4.53, the programme's count-implied bar, is reported beside it and is the one
   that decides a pass);
3. net R per 60 days is below 8.0, the requirement for the 8%-in-60-days evaluation at 1% risk;
4. the in-sample and out-of-sample means have opposite signs;
5. the mean net R excluding the top 1 percent of trades is not positive, or the 2x cost arm's mean net
   R is not positive.

Verdict, one of three, stated in the first sentence of the report:
- "a real edge that survives his cost and fires often enough": 1-5 all clear and net R per 60 days >= 8;
- "a real edge that fails one of those two": OOS mean net R positive with OOS t >= 2.82, but frequency
  or contribution short;
- "nothing": any of 1-5 fails.

## 10. What this design cannot do, stated now

- A 60-session window on a daily spread gives few signals by construction. If the family produces one
  trade a month it cannot reach 8R in 60 days at any plausible per-trade edge, and that arithmetic is
  reported rather than argued around.
- The 2003-2007 vendor files are thinner than later years (median 1,014-1,133 joined minutes a session
  against ~1,430), so early-sample sessions are sampled less densely; the session close is still a real
  price and the stop scan is on real minutes, but early-sample intrabar precision is lower.
- S has a large slow trend over the full sample (GBP per EUR 1.45 in 2003, 1.03 in 2008, 1.15 now). A
  full-sample ADF on the level is therefore a weak test of the premise, which is why the half-life and
  the subsample tests are reported with it and why the rule uses a rolling window.
- The stop distance is the spread's own 60-session standard deviation, so R is large in pips (roughly
  100-150 pips of the cross) and the cost per trade is tiny in R. That is the mechanism being tested,
  not a hidden subsidy: the position is smaller in notional for the same 1% risk, so the dollar risk per
  trade is the same as any other family in this programme.
- Only one position at a time, no pyramiding, no volatility targeting, no regime filter. Adding any of
  those after seeing a result would be a new registration.
