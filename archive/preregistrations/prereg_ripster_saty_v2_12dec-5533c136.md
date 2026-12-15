# Preregistration v2: Ripster clouds with Saty ATR trigger levels, one fixed rule

Supersedes v1, `prereg_ripster_saty_12dec.md`, sha256
47df3f0ffe84f24e9cbe7979aa985cca69b123dec8dfb95c6aeacb9b74533672. The v1 file is kept unchanged
beside this one. v1 wrote the tie precision by hand ("one decimal for gold, three for yen pairs, five
for the rest") and had no control statistic; both are now measured and named here.

The decision to run this family is the user's: Telegram message 110346908, "go for it", answering the
offer to test exactly this fixed version. Register row T1072 records the decision and T1073 and T1074
carry the pins and their correction. Nothing here may change after the first figure is seen.

## What the sources specify and what they leave open

Ripster EMA Clouds (tradingview.com/script/7LPOiiMN-Ripster-EMA-Clouds/): EMA 34/50 for bias, EMA 5/12
for entry confirmation and exit, ten-minute bars for day trading, exit on a ten-minute close through the
5/12 cloud. The 34/50 cloud is a stop REFERENCE, not one exact stop.

Saty ATR Levels (tradingview.com/script/Ty6CMBw9-Saty-ATR-Levels/): prior-period close plus and minus
fractions of prior-period ATR at 0.236, 0.618, 1.0 and 1.618.

Both leave entry, stop and exit under-specified, and the published combination changes them setup by
setup. This prereg pins one version of each and runs it once.

## The rule

1. BARS. Ten-minute bars from the M1 panel through `m1_lib_fixed.load`, London wall clock, anchored to
   the hour and closed on the left. A bin is kept only with at least 7 of its 10 minutes present.
2. MOVING AVERAGES. EMA 5, 12, 34, 50 of the ten-minute close, alpha = 2/(n+1), adjust=False.
3. ATR, PINNED. Daily bars are the London calendar day, kept only with at least 1,000 of 1,440 minutes.
   TR = max(H-L, |H-Cprev|, |L-Cprev|) on kept days. ATR14 is the SIMPLE mean of the last 14 kept daily
   true ranges, not Wilder, and the value used on a day is the one computed on the PREVIOUS kept day.
4. LEVELS. PDC = previous kept day's close, A = that day's ATR14: upper trigger U = PDC + 0.236A, lower
   trigger L = PDC - 0.236A.
5. BIAS. Long above both EMA34 and EMA50, short below both, mixed means no entry.
6. ENTRY. Long: a ten-minute close above U while the previous ten-minute close was at or below U, with
   long bias on the same bar. Short mirrored through L. Fill at the OPEN of the next ten-minute bar.
7. STOP. One ATR14 from entry, fixed. No trailing, no break-even.
8. TIE RULE, MEASURED PER WINDOW. The stop counts as touched when the bar's low is at or below the stop
   for a long, or the high at or above it for a short, AFTER both are rounded to the price grid the data
   actually carries in that window. Measured from the minimum positive difference between distinct
   prices, the grid is coarser in the design window on 21 of the 35 instruments: 4 decimals on 10 FX
   pairs against 5 today, 2 decimals on the yen pairs against 3, 2 on the index CFDs and gold against 3,
   1 on UKXGBP and GRXEUR, and integers on JPXJPY. The grid is therefore chosen by the trade's signal
   date: design window uses the 2005-2015 grid, verdict window the 2020-2025 grid. Full table in
   `tick_table_two_windows.csv`. A gap fills at the open: min(stop, open) for a long, max(stop, open)
   for a short.
9. EXIT. Whichever comes first: the stop (clause 8); a ten-minute close below the lower of EMA5 and
   EMA12 for a long, above the higher for a short, filled at that bar's close; or 60 bars since entry,
   filled at that bar's close. No target.
10. INTRA-BAR PRIORITY. When one bar both touches the stop and closes beyond the EMA exit, THE STOP
    WINS. The pessimistic reading, fixed before the first trade is generated.
11. ONE POSITION PER INSTRUMENT. No stacking; a new entry can start on the first bar after the previous
    trade exits.
12. R AND COST. R = signed (exit - entry)/risk, risk = |entry - stop|. cost_R = cost_bp/stop_bp with
    stop_bp = risk/entry*1e4. THE COST SPLIT: the 29 FX pairs carry spread plus commission from the
    settled basis, 5.00 USD per standard lot round turn converted at the instrument price plus the
    spread row or the bp-per-leg table. The four index CFDs carry SPREAD ONLY at the 0.80 bp floor
    because their contract point values are not in this workspace, so every index net figure is an
    upper bound on the true net and that bias runs against the null. XAUUSD carries spread plus
    commission on 100 ounce units. GRXEUR has no settled cost after the confirmed splice: it is run and
    reported as a flagged row and COUNTED OUT.

## Universe, windows, bar

Thirty-five declared instruments, THIRTY-FOUR COUNTED, GRXEUR not.

Design window 2005-2015, verdict window 2016-2025. Every column header carries its window: n_all,
gross_all, net_design_2005_2015, net_verdict_2016_2025, t_verdict. No column mixes windows.

BAR, fixed now: TWO of the thirty-four counted instruments must show net_verdict above zero AND
t_verdict above 3.0, and each of those two must beat all three controls by the statistic in the control
section. The 100-out-of-window-trade threshold is a DATA CHECK, not a bar element: an instrument under
it is excluded from the count with a stated reason, not counted as a fail.

THE BAR'S CHANCE RATE, CORRECTED. One-sided p at t above 3 is 0.00135. At independence two or more of
34 clearing by chance is 0.000993, about 1 in 1,000. But 29 of the 34 share a dollar leg, and
correlation makes clears LUMPIER, not rarer: at the declared nine clusters the chance is 1 - (1-p)^9 =
0.0121, about 1 in 83. The honest range is therefore 1 in 1,000 to 1 in 83, and across the twelve
families in the programme it is 1.2% to 14.5%. A pass is a candidate for a second look, never a finding.

## Controls, named

K1 MA ONLY: bias and the 5/12 exit with no Saty trigger, entering on the first bar after long bias turns
on. K2 ATR LEVEL ONLY: the trigger crossing with no EMA bias filter, direction from the cross. K3 RANDOM
ENTRY: one random bar per rule trade, direction drawn at random, same stop-distance distribution, same
exit rules, seed 17 with the draw protocol declared on the row.

THE STATISTIC, NAMED: per instrument and per control, the unpaired Welch t of the difference between the
mean out-of-window net trade return of the rule and of the control, on 2016-2025, net of that
instrument's settled cost. The bar element is that the difference is POSITIVE, in the direction RULE
MINUS CONTROL on net_verdict, and that this Welch t is above 2.0. It is not a test of the control's own
mean and not a test of the rule's own mean.

TIE ACCOUNTING: instruments where rule and control net_verdict are equal at reported precision are ties
and are excluded, so rule_ahead + control_ahead + ties = 34.

## Inputs, hashed

m1_lib_fixed.py f675d74c10825beb1f48a50a3d50cd125869ea476d169cb69ac5006d10158fd3
cost_basis_settled.csv 21b91eb10fbecd9615f3e56a860c906ac7da1188ef20fbdf171a98d191eed264
M1 panel: manifest of 703 HistData zip files, 2,185.1 MB, name and size and per-file sha256 rolled up to
ceebb304327bec2c23f3c9e6739190cf57564e6d9f2c7bba3af09d082df27bcd

## Overlap with what is already dead

T1046 closes the trend family: daily TSMOM across 42 markets, cross-sectional momentum, Donchian 55/20
and 20/10, the trend breakout tranche, and the frozen-universe daily trend rule. T1065 and T1069 close
the moving-average family. This family's bias and exit ARE moving averages, so most of it is the same
object. The only piece never tested here is the Saty ATR level as the entry and the cloud as the exit.
IF THIS FAMILY FAILS, THE MOVING-AVERAGE AND TREND SPACE IS CLOSED FOR GOOD INCLUDING CLOUD VARIANTS,
and the register records a closure rather than one more dead cell.

## Queue position

After the frozen-universe daily trend family is signed. No figure from this family is computed before
that.
