# Preregistration: Ripster clouds with Saty ATR trigger levels, one fixed rule

Written 12 December 2026, before any figure for this family is computed. The decision to run it is the
user's: Telegram message 110346908, "go for it", answering the offer to test exactly the fixed version
described below. Register row T1072 records the decision and its source. Nothing here may change after
the first result is seen; a change is a new prereg and a new family.

## What the sources actually specify, and what they leave open

Ripster EMA Clouds (tradingview.com/script/7LPOiiMN-Ripster-EMA-Clouds/): EMA 34/50 for directional
bias, EMA 5/12 for entry confirmation and exit, on 10-minute bars for day trading. Published exit is a
10-minute close below the 5/12 cloud for longs, mirrored for shorts. The 34/50 cloud or nearby
structure is a stop REFERENCE, not one exact stop.

Saty ATR Levels (tradingview.com/script/Ty6CMBw9-Saty-ATR-Levels/): prior-period close plus and minus
fractions of prior-period ATR, at 0.236, 0.618, 1.0 and 1.618.

Both leave the entry, the stop and the exit under-specified, and the published combination changes
them setup by setup. This prereg pins one version of each and runs it once.

## The rule, declared once

1. BARS. Ten-minute bars built from the M1 panel through `m1_lib_fixed.load(pair, years)`, which returns
   London wall clock. Bars are anchored to the hour, labelled and closed on the left: 00:00, 00:10, ...
   A ten-minute bin is kept only if at least 7 of its 10 minutes are present. Open is the first minute's
   open, close the last minute's close, high and low the extremes.
2. MOVING AVERAGES. EMA 5, 12, 34 and 50 of the ten-minute close, recursion with alpha = 2/(n+1),
   adjust=False, no warm-up discard beyond the first bar.
3. ATR, PINNED. Daily bars are the London calendar day and are kept only with at least 1,000 of 1,440
   minutes. Daily true range TR = max(H-L, |H-Cprev|, |L-Cprev|) on kept days. ATR14 is the SIMPLE mean
   of the last 14 kept daily true ranges, not Wilder, and the value used on any day is the one computed
   on the PREVIOUS kept day, so no part of the trading day enters its own ATR.
4. LEVELS. With PDC = the previous kept day's close and A = that day's ATR14: upper trigger
   U = PDC + 0.236*A, lower trigger L = PDC - 0.236*A.
5. BIAS. Long bias when the ten-minute close is above both EMA34 and EMA50. Short bias when it is below
   both. Mixed means no bias and no entry.
6. ENTRY. Long: on a ten-minute bar whose close is above U while the previous ten-minute bar's close was
   at or below U, with long bias in force on that same bar. Short: mirrored through L with short bias.
   Entry price is the OPEN of the next ten-minute bar. Never the signal bar's close.
7. STOP. One times ATR14 (the value from clause 3) from the entry: entry minus A for a long, entry plus A
   for a short. It does not move; there is no trailing stop and no break-even shift.
8. TIE RULE, PINNED. The stop counts as touched when the bar's low is less than or equal to the stop for a
   long, or the high greater than or equal to the stop for a short, AFTER both are rounded to the
   instrument's price precision: one decimal for gold, three for yen pairs, five for everything else. The
   fill is min(stop, open of the touch bar) for a long and max(stop, open) for a short, so a gap fills at
   the open. This clause exists because the same knife edge cost the daily trend family a trade per
   instrument when the stop landed exactly on a bar low.
9. EXIT. Whichever comes first: the stop is touched (clause 8); or a ten-minute close is below the lower
   of EMA5 and EMA12 for a long, above the higher of the two for a short, in which case the fill is that
   bar's close; or 60 ten-minute bars have elapsed since entry, in which case the fill is that bar's
   close. No target.
10. ONE POSITION PER INSTRUMENT. No stacking. A new entry can start on the first bar after the previous
    trade has exited.
11. R AND COST. R = signed (exit - entry) / risk with risk = |entry - stop|. Cost per instrument from
    `cost_basis_settled.csv`: spread plus commission converted to basis points of price, and for the four
    index CFDs the spread-only 0.80 bp floor because their contract values are not in this workspace.
    cost in R = cost_bp / stop_bp with stop_bp = risk/entry*1e4. GRXEUR has no settled cost because the
    panel carries a confirmed splice, so it is run and reported as a flagged row and counted out.

## Universe, windows, and the bar fixed before running

Thirty-five declared instruments: 29 FX pairs plus NSXUSD, SPXUSD, UKXGBP, GRXEUR, JPXJPY, XAUUSD.
THIRTY-FOUR ARE COUNTED, GRXEUR IS NOT.

Design window 2005-2015, verdict window 2016-2025. Every column header carries its window: n_all,
gross_all, net_design_2005_2015, net_verdict_2016_2025, t_verdict. No column mixes windows and no figure
is quoted without its window.

BAR, cold family, fixed now: TWO of the thirty-four counted instruments must show net_verdict above zero
AND t_verdict above 3.0, and each of those two must also beat all three controls at t above 2.0. An
instrument with fewer than 100 out-of-window trades is excluded from the count and said so in its own row.

Recurrence is declared rather than hoped for: ten-minute bars give a trigger crossing many times a day, so
each instrument is expected to clear several thousand out-of-window trades. If an instrument does not
clear 100, that is a data problem and it is excluded loudly.

## Controls, all three, net of cost, same window

K1 MA ONLY. The bias and the 5/12 exit with no Saty trigger: enter on the first bar after long bias turns
on, same stop, same exit rules.
K2 ATR LEVEL ONLY. The trigger crossing with no EMA bias filter: direction is the direction of the cross,
same stop, same exit rules.
K3 RANDOM ENTRY. One random bar per rule trade, direction drawn at random, same stop distance
distribution, same exit rules, seed 17 and the draw protocol declared on the row so a second build can
reproduce it.

## Overlap with what is already dead, stated before running

T1046 closes the trend family: daily TSMOM across 42 markets, cross-sectional momentum, Donchian 55/20 on
29 pairs, Donchian 20/10, the trend breakout tranche, and the frozen-universe daily trend rule.
T1065 and T1069 close the moving-average family: a session average price plus EMA trend rule, with K1 and
K2 as its own moving-average arms. This family's bias and exit ARE moving averages, so most of it is the
same object as those rows. What is not yet tested anywhere in the ledger is the Saty ATR trigger level as
the entry, and the cloud-as-exit. That is the only genuinely new piece, and it is the only reason this is
a test rather than a re-run.

If this family fails, the moving-average and trend space is closed for good including cloud variants, and
the register should record it as closed rather than as one more dead cell.

## Queue position

After the frozen-universe daily trend family is signed: that family is reconciled and signed first, then
this one starts. No figure from this family is computed before that.
