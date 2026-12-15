# Vol ladder: vol targeting against a constant-leverage control

Overlay: m_t = min(1, target / realised 20-day vol ending t-1). Never above 1x.
Control: the raw series scaled by a constant so its realised vol matches the
overlaid series exactly.

Walk: every start day, real historical returns, 3% daily rule, static 10% floor,
barriers +8/-10 in phase 1. Deaths are split into those caused by the daily rule
and those caused by the static floor.

## Equal-weight long panel, 2003-2026 (raw vol 13.19%, worst day -9.32%)

| config | vol | worst day | P1 | deaths: daily | deaths: static | joint A | joint B | median mo | open |
|---|---|---|---|---|---|---|---|---|---|
| as-is 1x | 13.19% | -9.32% | 59.4% | 20.8% | 17.8% | 43.2% | 46.4% | 7.1 | 2.0% |
| VT 9% | 9.07% | -3.92% | 65.9% | 7.3% | 23.8% | 52.3% | 56.1% | 9.0 | 3.0% |
| const 9.1% | 9.07% | -6.41% | 67.6% | 13.0% | 15.0% | 55.6% | 60.4% | 12.8 | 4.5% |
| VT 6% | 6.66% | -2.62% | 71.3% | 0.0% | 24.2% | 59.1% | 67.5% | 16.1 | 4.5% |
| const 6.7% | 6.66% | -4.71% | 76.0% | 9.1% | 9.6% | 64.5% | 68.7% | 20.8 | 5.3% |
| VT 4% | 4.53% | -1.75% | 81.0% | 0.0% | 12.3% | 66.1% | 73.6% | 29.3 | 6.8% |
| const 4.5% | 4.53% | -3.20% | 72.9% | 12.0% | 8.2% | 49.2% | 53.8% | 38.6 | 6.8% |

## Carry, 1999-2026 (raw vol 5.25%, worst day -3.62%)

| config | vol | worst day | P1 | deaths: daily | deaths: static | joint A | joint B | median mo | open |
|---|---|---|---|---|---|---|---|---|---|
| as-is 1x | 5.25% | -3.62% | 87.1% | 7.6% | 0.5% | 75.7% | 76.7% | 55.2 | 4.9% |
| VT 9% | 4.97% | -2.69% | 87.7% | 0.0% | 7.5% | 76.3% | 81.2% | 55.9 | 4.8% |
| const 5.0% | 4.97% | -3.43% | 86.3% | 8.2% | 0.3% | 75.2% | 75.5% | 58.0 | 5.3% |
| VT 6% | 4.63% | -2.69% | 91.1% | 0.0% | 3.9% | 79.6% | 84.3% | 59.2 | 5.0% |
| const 4.6% | 4.63% | -3.19% | 85.0% | 7.3% | 1.7% | 74.6% | 75.0% | 60.2 | 6.0% |
| VT 4% | 3.94% | -2.69% | 94.4% | 0.0% | 0.3% | 86.7% | 87.3% | 72.5 | 5.3% |
| const 3.9% | 3.94% | -2.72% | 83.3% | 0.0% | 8.9% | 73.5% | 77.6% | 66.9 | 7.8% |

## Sharpe by era, with and without the overlay

| book | config | 2003-2014 | 2015-2026 | pooled |
|---|---|---|---|---|
| panel | as-is 1x | +0.47 | +0.68 | +0.58 |
| panel | VT 9% | +0.65 | +0.63 | +0.64 |
| panel | VT 6% | +0.63 | +0.67 | +0.65 |
| panel | VT 4% | +0.60 | +0.72 | +0.66 |
| carry | as-is 1x | +0.23 | +0.49 | +0.35 |
| carry | VT 8% | +0.29 | +0.46 | +0.38 |
| carry | VT 6% | +0.27 | +0.44 | +0.36 |
| carry | VT 4% | +0.36 | +0.46 | +0.41 |

## What this says

1. De-leveraging does raise the daily-death rate, mildly and non-monotonically.
   Panel: 20.8% at 13% vol, 13.0% at 9.1%, 9.1% at 6.7%, then back up to 12.0%
   at 4.5%. The mechanism your other agent describes is real here: at 4.5% the
   static floor almost stops killing paths (8.2%), so more paths live long
   enough to meet a fat day.

2. Vol targeting kills the daily deaths outright, and the constant control
   cannot. Panel: 0.0% at both the 6% and 4% targets against 9.1% and 12.0% for
   the matched constant books. Carry: 0.0% at every target against 7 to 8% for
   the controls. Worst day on the panel goes from -9.32% to -1.75%.

3. But on pass probability the overlay does not win everywhere. On the panel it
   loses to the constant control at 9% (52.3 against 55.6) and at 6% (59.1
   against 64.5), and wins only at 4%, where the control collapses to 49.2%.
   On carry it wins at every target.

4. Carry at 8-9% vol is not the optimum, and it is not even reachable under a
   1x cap, because carry's natural vol is 5.25%: a 9% target leaves the
   multiplier at 0.99 and the book unchanged. Forcing 9% by constant leverage is
   1.71x, which the earlier ladder puts at P1 70.2% and joint 49.0-62.7% with a
   10.5-month median. Higher vol is strictly worse for carry, not better. The
   43-to-55-month wait is the price of the 76 to 87%, and it is the best trade
   on the table.

5. No post-2015 decay on either of these books. Panel 0.47 to 0.68, carry 0.23
   to 0.49. The decay your other agent sees is in the 6m trend family, not in
   the regime.

6. The overlay roughly doubles the panel's median time (7.1 to 16.1 months at
   the 6% target) and barely moves carry's (55.2 to 59.2).
