# Preregistration v2.1: Ripster clouds with Saty ATR trigger levels, one fixed rule

Supersedes v2, `prereg_ripster_saty_v2_12dec.md`, sha256
c3da4dcb2553159d98c58c962efbf7b5b5f916cfd75f60aa01370f32b7808261, which superseded v1,
`prereg_ripster_saty_12dec.md`, sha256 47df3f0ffe84f24e9cbe7979aa985cca69b123dec8dfb95c6aeacb9b74533672.
Both earlier files are kept unchanged beside this one.

What v2.1 changes, all of it about the tie-rule grid and none of it about the rule:
- v2 keyed the grid to a window, with the design grid measured on one year and the verdict grid on
  another. THE GRID IS NOW MEASURED PER INSTRUMENT PER YEAR and each trade is rounded on the grid its
  OWN SIGNAL YEAR carries. Table: `tick_table_by_year.csv`, 703 instrument-years. 227 of those 703
  instrument-years carry a different precision from the 2023 value, so a single grid would have been
  wrong for a third of the sample.
- v2's two-window table carried a `dec_used` column that equals the recent grid on all 35 rows. It is
  DISPLAY ONLY and the engine never reads it. THE ENGINE READS TWO COLUMNS, both from
  `tick_table_by_year.csv`: `year` and `decimals`. Any other column in any tick table is documentation.
- A trade is owned by the window of its SIGNAL date: a signal in late 2015 belongs to the design window
  and is reported there, and its exit bar in 2016 is still rounded on the 2015 grid, because the grid is
  a property of the trade, not of the exit bar.

The decision to run this family is the user's: Telegram 110346908, "go for it". Rows T1072, T1073, T1074
and T1076 record the decision, the pins, the correction and this amendment.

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
   TR = max(H-L, |H-Cprev|, |L-Cprev|) on kept days, and the first kept day has no true range. ATR14 is
   the SIMPLE mean of the last 14 kept daily true ranges, not Wilder, and the value used on a day is the
   one computed on the PREVIOUS kept day.
4. LEVELS. PDC = previous kept day's close, A = that day's ATR14: upper trigger U = PDC + 0.236A, lower
   trigger L = PDC - 0.236A.
5. BIAS. Long above both EMA34 and EMA50, short below both, mixed means no entry.
6. ENTRY. Long: a ten-minute close above U while the previous ten-minute close was at or below U, with
   long bias on the same bar. Short mirrored through L. Fill at the OPEN of the next ten-minute bar.
7. STOP. One ATR14 from entry, fixed. No trailing, no break-even.
8. TIE RULE, GRID MEASURED PER YEAR. The stop counts as touched when the bar's low is at or below the
   stop for a long, or the high at or above it for a short, AFTER both are rounded to the decimals
   measured for that instrument in the trade's own signal year. A gap fills at the open: min(stop, open)
   for a long, max(stop, open) for a short.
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
    commission on 100 ounce units. GRXEUR has no settled cost after the confirmed splice: run, reported
    as a flagged row, COUNTED OUT.

## Universe, windows, bar

Thirty-five declared instruments, THIRTY-FOUR COUNTED, GRXEUR not.

Design window 2005-2015 by signal date, verdict window 2016-2025 by signal date. Every column header
carries its window: n_all, gross_all, net_design_2005_2015, net_verdict_2016_2025, t_verdict.

BAR, fixed: TWO of the thirty-four counted instruments must show net_verdict above zero AND t_verdict
above 3.0, and each of those two must beat all three controls by the statistic below. The register notes
that under lumpy clearing the two-of-34 element is close to redundant once one instrument clears, because
clustered instruments clear together; it is kept because it is the declared bar and because a single
clear cannot be checked for agreement with its cluster without it.

The 100-out-of-window-trade threshold is a DATA CHECK, not a bar element: an instrument under it is
excluded from the count with a stated reason, not counted as a fail.

CHANCE RATE, corrected at T1074: 1 in 1,000 at independence to 1 in 83 at the declared nine clusters;
across the twelve families in the programme, 1.2% to 14.5%. A pass is a candidate for a second look,
never a finding.

## Controls and the statistic

K1 MA ONLY: bias and the 5/12 exit with no Saty trigger, entering on the first bar after bias turns on.
K2 ATR LEVEL ONLY: the trigger crossing with no EMA bias filter, direction from the cross. K3 RANDOM
ENTRY: one random bar per rule trade, direction drawn at random, same stop distance from that bar's own
ATR, same exit rules, seed 17, draws integers(60, n-1) then choice([-1,1]) per trade in order.

THE STATISTIC: per instrument and per control, the unpaired Welch t of the difference between the mean
out-of-window net trade return of the rule and of the control, 2016-2025, net of that instrument's
settled cost. The bar element is that the difference is POSITIVE, in the direction RULE MINUS CONTROL on
net_verdict, and that this Welch t is above 2.0. Instruments equal at reported precision are ties and are
excluded, so rule_ahead + control_ahead + ties = 34.

## Inputs, hashed

m1_lib_fixed.py f675d74c10825beb1f48a50a3d50cd125869ea476d169cb69ac5006d10158fd3
cost_basis_settled.csv 21b91eb10fbecd9615f3e56a860c906ac7da1188ef20fbdf171a98d191eed264
M1 panel: 703 HistData zip files, 2,185.1 MB, rolled up to
ceebb304327bec2c23f3c9e6739190cf57564e6d9f2c7bba3af09d082df27bcd
tick_table_by_year.csv: the per-year grid, 703 rows, hashed on the row that reports the run.

## Overlap with what is already dead

T1046 closes the trend family; T1065 and T1069 close the moving-average family. This family's bias and
exit ARE moving averages, so most of it is the same object. The only piece never tested here is the Saty
ATR level as the entry and the cloud as the exit. IF THIS FAMILY FAILS, THE MOVING-AVERAGE AND TREND
SPACE IS CLOSED FOR GOOD INCLUDING CLOUD VARIANTS.
