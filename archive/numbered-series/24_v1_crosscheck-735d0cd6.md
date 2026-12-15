# V1 (50% partial at 2R) through the programme's pass chain, independent check

Run 9 December 2026, 00:11, on my own rebuild, not the loop agent's. Purpose: confirm the ranking
before any figure reaches the user.

## What I built

Corrected clock throughout (raw HistData stamps localised as America/New_York, converted to
Europe/London; no constant added). Both pairs, 2005-2025, 08:00-16:00 London sessions with at least
400 one-minute bars, 60-minute opening range, entry at the range extreme or the bar open when worse,
stop at the opposite extreme. Cost 0.62bp GBPUSD / 0.89bp GBPJPY charged as `cost_R = cost_bp /
risk_in_bp`.

- **V0**: stop when touched, else the 16:00 London bar.
- **V1**: 50% banked at exactly +2R, remainder to the stop or the 16:00 London bar. The 2R target is
  checked from the bar **after** the entry bar, so V1 is not credited a target touched inside the
  entry minute. Within any bar the stop is resolved first. Cost is identical to V0: the partial adds
  a fill but the notional traded is still two units, so the spread paid is the same.

Rebuild: **10,578 trades**. V0 net +0.0869R, V1 net +0.2475R, paired +0.1606R. The loop agent's
rebuild gives 10,190 trades, +0.0849R and +0.2043R. The two agree closely on V0 and differ by about
0.04R on V1; the ranking below does not depend on that difference.

Filtered to the programme's book (`prior_R > 0.9074`, merged from the stored column): **3,640 trades**.
V0 +0.4495R, V1 +0.5081R, paired **+0.0587R**, day-clustered t **5.08** over 2,556 days.

Note what the filter does to the partial's value: +0.1606R per trade unfiltered, **+0.0587R on the
book the programme actually trades**. The filter removes most of the gain.

Daily standard deviation on the filtered book: V0 1.6465R, V1 **1.2130R**. So at the 0.75%/sd ceiling
V1 may size up from 0.4555% to 0.6183% per R.

## The ranking, on the user's objective (both phases inside 60 calendar days = one 43-business-day clock)

244 monthly starts, one total clock, firm's phase structure.

### At each book's own ceiling

| horizon | V0 | V1 |
|---|---|---|
| 60 d | **12.7% [8.2, 17.6]** | **24.2% [17.4, 31.3]** |
| 90 d | 27.9% | 46.3% |
| 120 d | 39.3% | 61.1% |
| 180 d | 61.1% | 82.0% |
| 250 d | 78.7% | 95.1% |

At 60 days: V0 P1 38.1%, P2|P1 33.3%, timeout 86.1%, median 36 bd, worst day -1.04%, deepest
drawdown -5.59%. V1: P1 54.1%, P2|P1 44.7%, timeout 74.6%, median 33 bd, worst day -0.79%, deepest
drawdown -3.37%.

**V1 is ahead, roughly double, and the path is better on both measures. Direction confirmed.**

### At fixed risk, both at V0's 0.4555% of equity

| horizon | V0 | V1 |
|---|---|---|
| 60 d | **12.7%** | **8.6% [4.5, 13.1]** |
| 90 d | 27.9% | 29.5% |
| 120 d | 39.3% | 47.5% |
| 180 d | 61.1% | 70.5% |
| 250 d | 78.7% | 89.3% |

At 60 days: V0 P1 38.1%, P2|P1 33.3%. V1 P1 39.3%, **P2|P1 21.9%**. Worst day -0.58% against
-1.04%, deepest drawdown -2.49% against -5.59%.

**At fixed risk the 60-day ranking reverses.** V1 reaches the phase-1 target slightly more often
(39.3% against 38.1%) but converts to a pass far less often, because its phase-1 completion is slower
and the single 43-day clock leaves less room for phase 2. The mechanism is the fat tail: V0's largest
day is +15.7R against V1's +9.8R, so V0 finishes phase 1 in bursts and keeps time for phase 2.

The deficit is specific to 60 days. By 90 days V1 leads (29.5% against 27.9%) and it leads at every
longer horizon.

## Why the loop agent's numbers differ: it is using the wrong clock

Its V0 comes out at 26.59% against my 12.7%. Running the same two books on **one clock per phase, 43
business days each** (86 business days total), the convention the user ruled out:

| | V0 | V1 |
|---|---|---|
| own ceiling | 27.0% | 43.4% |
| fixed risk at 0.4555% | 27.0% | 28.7% |

27.0% is the loop agent's 26.59% to within a rebuild difference. **So its pass simulation is running
each phase on its own 43-day clock, not both phases inside the single 60-calendar-day window the
objective specifies.** That is what makes V1 look strong at fixed risk: with 86 business days the
smoother book has time to finish both phases.

Even on its own per-phase basis, the fixed-risk advantage is +1.7 points (28.7% against 27.0%), not
the +17.5 points it reported.

## What I would tell him

- The partial is real: on the filtered book it adds +0.0587R a trade at day-clustered t 5.08, and it
  lowers the daily standard deviation from 1.6465R to 1.2130R, which allows 36% more size at the same
  ceiling.
- At each book's own ceiling that combination roughly doubles the 60-day pass probability, 12.7% to
  24.2%, and improves the path: worst day -0.79% against -1.04%, deepest drawdown -3.37% against
  -5.59%.
- **At a fixed risk per trade it does not.** 8.6% against 12.7% at 60 days, because the partial banks
  the tail that gets phase 1 finished quickly, and the single clock then runs out before phase 2.
- The filter, not the partial, is where most of the edge sits: the partial is worth +0.1606R a trade
  before the filter and +0.0587R after it.

The honest sentence is that the partial improves the book and improves the path, and whether it
improves the 60-day probability depends entirely on whether the lower volatility is spent on more
size. At the ceiling it is, and it helps; held at the incumbent's size it is not, and it hurts.
