# Clean-family re-sweep, pre-registration v1

STEP 3 GATE: NOT MET. There is no result in this document. It is the design, fixed before any run:
family list, cell count, bar, and the first two family specifications. Nothing has been evaluated.

## 1. Families

Seven, all kept. Two were narrowed, and the narrowing is stated here so it can be checked.

| id | family | what is mechanical about it |
|---|---|---|
| F1 | Candlestick patterns | pattern arithmetic on completed bars, four patterns, both directions |
| F2 | Support and resistance | prior day and week extremes, swing pivots with a lookahead guard, a tolerance band |
| F3 | Structure, BOS and CHoCH | swing sequence, break of last confirmed swing, counter-break as change of character |
| F4 | Order blocks and liquidity (ICT) | last opposing candle before a displacement leg; wick sweep of a prior swing closing back inside |
| F5 | Chart geometry: flags, triangles, wedges, channels | two fitted lines through confirmed pivots, stated touch tolerance, convergence rule |
| F6 | Opening-range breakout | the 90 minute opening range, break of either edge, both directions |
| F7 | Failed-breakout reversal | break of a prior extreme, close back inside within k bars, entry the other way |

Dropped from F4 and F5 because they cannot be written down without a judgement at the moment of the
trade: narrative killzone selection, judas-swing identification, mitigation narrative, hand-drawn
trendlines, naming a pattern by eye. F5 keeps only formal line fits. Whatever is written here is what
gets tested; a version in anyone's head is not a candidate.

## 2. Cell count, declared before any look

7 families x 5 instruments x 2 entries x 2 exits x 2 densities = **280 cells**.
Instruments: EURUSD, GBPUSD, USDJPY, XAUUSD, NSXUSD. Each cell runs on one instrument only; no pooled
cell, no portfolio cell. The thirteen fetched instruments are kept for the transfer check, not for cells.

Configurations actually evaluated, which is the number the bar has to answer to:
140 sparse cells x 27 = 3,780 and 140 dense cells x 343 = 48,020, **51,800 configurations**.

Three free parameters per cell, same three shapes in every family:
- X1 arm (ATR stop, ATR target): stop multiple a, target multiple b, family threshold theta.
- X2 arm (structural stop, ATR-scaled target): buffer c in ATR beyond the structural level, target
  multiple b, family threshold theta.
Sparse grid three values per parameter, dense grid seven. Exit grids are common to all families and are
listed in section 5; the family-specific parameter and its grid are in the family specification.

## 3. The bar

Method reproduced from the prior pooled bar and validated against both numbers already in the record.
Two-sided Bonferroni at alpha 0.05 over N tests: bar(N) = Phi^-1(1 - 0.025/N).
N = 1,643 gives 4.170 (record: 4.17). N = 324 gives 3.784 (record: 3.79). Same function, same answer.

| N | what it counts | bar |
|---|---|---|
| 280 | cells in this sweep | 3.748 |
| 40 | cells in one family across five instruments | 3.227 |
| 51,800 | configurations, if a best-in-grid figure is quoted | 4.899 |
| 1,923 | cells pooled with the prior 1,643 | 4.206 |

THE RULE THIS SETS, and it is the one that decides what can be called a result:
- A CELL IS JUDGED ON ITS MEDIAN CONFIGURATION across its grid, not its best. No selection, so the
  search really is 280 cells and the bar is 3.748. A cell also reports the share of its grid with
  positive net R.
- ANY BEST-IN-GRID FIGURE is quoted with the 4.899 bar and is not the basis of a pass. It is reported
  so the parent can see the ceiling of a family, labelled as a ceiling.
- A cell that clears 3.748 but not 4.899 is reported as a cell-level pass with its best-in-grid ceiling
  stated as unconfirmed. No cell is called an edge without clearing 4.899 and transferring.

## 4. Engine rules common to all families (the part that fixes step 2)

Timeframe: H4 bars resampled from HistData M1, except F6 and F7 which are session-anchored and run on
M30. ATR is Wilder ATR(14) on the cell's own timeframe, computed from bars up to and including bar t.
A strategy signal is evaluated on the CLOSE of a completed bar t. The engine enters at the OPEN of bar
t+1. No rule reads bar t+1 to decide anything about bar t.
Exits are engine-owned. On each bar after entry the engine checks the stop and the target against that
bar's high and low. If a single bar touches both, the STOP is taken. This is deliberate and it is
conservative in the direction that matters: it cannot manufacture a winner.
Gaps: if the next bar opens beyond the stop, the fill is at the open, not at the stop. Same for target.
Costs: 1.06bp round turn per trade, applied to notional at entry, expressed in R by dividing by the
initial stop distance in price. Spread by London hour from the FundingPips measurements is carried as a
separate sensitivity run, not inside the headline cell.
One position at a time per cell. A new signal while a position is open is ignored, not queued.
Warm-up: 300 bars minimum before the first eligible signal. Reported per instrument per year so a
boundary loss of trades is visible rather than assumed away.

## 5. Exit arms and grids (common to all families)

X1, ATR stop and ATR target: stop distance = a x ATR at entry, target distance = b x ATR at entry.
X2, structural stop and ATR target: stop at the pattern's invalidation level, displaced by c x ATR
beyond it, target distance = b x ATR from entry. The invalidation level is named in each family spec.
Both arms use ATR. The comparison being tested is two ways of using it, not one arm with and one without.

Sparse grid, three values: a = {1.0, 1.5, 2.0}, b = {1.0, 2.0, 3.0}, c = {0.0, 0.25, 0.5}.
Dense grid, seven values: a = {0.75,1.0,1.25,1.5,2.0,2.5,3.0}, b = {0.75,1.0,1.5,2.0,3.0,4.0,5.0},
c = {0.0,0.1,0.25,0.4,0.5,0.75,1.0}. Sparse 27 points per cell, dense 343.

## 6. F1, candlestick patterns

Four patterns, each defined on completed bars. Body = |close - open|. Range = high - low.
Upper wick = high - max(open,close). Lower wick = min(open,close) - low.

- C1 engulfing, bullish: close(t) > open(t), close(t-1) < open(t-1), body(t) > body(t-1),
  close(t) >= high(t-1), open(t) <= close(t-1). Bearish is the exact mirror.
- C2 rejection: lower wick(t) >= 2 x body(t) and close(t) in the top third of range(t), direction long;
  upper wick(t) >= 2 x body(t) and close(t) in the bottom third, direction short.
- C3 inside-bar break: high(t-1) < high(t-2) and low(t-1) > low(t-2); signal is a close(t) outside the
  range of t-1, in that direction.
- C4 three-bar thrust: three consecutive closes in one direction and body(t) > body(t-1) > body(t-2);
  direction with the sequence.

Parameter theta = minimum body or wick size in ATR. C1 and C3 require body >= theta x ATR; C2 requires
the wick >= (2 + theta) x ATR; C4 requires body(t) >= theta x ATR.
Sparse theta = {0.5, 1.0, 1.5}. Dense theta = {0.25,0.5,0.75,1.0,1.25,1.5,2.0}.
Invalidation level for X2: C1 and C4 the opposite extreme of the pattern cluster; C2 the wick extreme of
the pattern bar; C3 the opposite side of the inside bar.

Entry definitions:
- E1 strict: the pattern, plus location. The pattern bar must sit within theta x ATR of the nearest
  confirmed swing extreme in the direction of the trade, where a swing is a pivot with 2 bars either
  side that is the extreme of those 5 bars.
- E2 loose: the pattern alone, anywhere.

## 7. F2, support and resistance levels

Levels are built only from information available before bar t. Four level types, all mechanical:
- L1 prior day high and low, from the completed session in the instrument's London-day convention.
- L2 prior week high and low.
- L3 swing pivots: a pivot high is a bar whose high exceeds the highs of the 2 bars either side. A pivot
  is only usable from 2 bars after it (the confirmation lag is part of the rule, not an implementation
  detail). The level is the pivot price, kept until the next pivot of the same kind replaces it.
- L4 round numbers: the nearest 100 pip / 10 USD / 250 point grid level, grid chosen per instrument so
  that spacing is 0.5 to 1.0 x daily ATR.

Touch: bar t comes within theta x ATR of a level (high >= level - theta*ATR for a level below, low <=
level + theta*ATR for a level above).
Signal:
- E1 strict, rejection: bar t touches the level and closes back on the origin side by at least theta x
  ATR. Direction is away from the level.
- E2 loose, break: bar t closes beyond the level by at least theta x ATR. Direction is with the break.
Same level set in both, so the cell isolates rejection versus break as the entry idea.
Parameter theta = touch band and clearance, in ATR. Sparse {0.1, 0.25, 0.5}; dense
{0.05,0.1,0.15,0.25,0.35,0.5,0.75}.
Invalidation for X2: the level itself. Stop sits c x ATR beyond it, on the far side from entry.

## 8. Compute and data status, stated now rather than at delivery

Compute: one CPU, 1 GB. H4 cells run on about 25,000 bars per instrument and are cheap. 51,800
configurations at H4 is the plan of record; F6 and F7 at M30 are the expensive pair and will be run
first at sparse density to size the job before the dense grid is committed.
Data: I do not have the fetched panel. My workspace is empty; the fetched files sit in another agent's.
I have verified I can pull HistData directly (EURUSD 2010, 2.6 MB, correct file) and will fetch the five
instruments 2010-2026 myself, 80 files, with a delay between requests. If the existing panel can be
handed over instead, its session convention is preferable and I will use it.
