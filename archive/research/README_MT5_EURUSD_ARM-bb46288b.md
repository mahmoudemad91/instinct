# The EURUSD arm of the three-arm book, for the MT5 Strategy Tester

One expert file, one EURUSD chart, two legs. Leg A fades a 10-day extreme on daily bars. Leg B sells a
sweep above the prior session high that closes back inside the range. They are separate constructions on
the same instrument; the arm's R for a day is their sum. The frozen specification is
`SPEC_eurusd_arm_EA.md`; this file is how to run it and what to expect.

## Files

| File | What it is |
|---|---|
| `EURUSD_Arm_Book.mq5` | the expert, both legs |
| `EURUSD_Arm.set` | inputs: 1.00% risk per trade, both legs on, European clock |
| `SPEC_eurusd_arm_EA.md` | every parameter, the cost, and the three divergences |

## Loading it

1. MT5: File > Open Data Folder > `MQL5\Experts`. Copy `EURUSD_Arm_Book.mq5` in.
2. F4 opens MetaEditor, F7 compiles. It should say 0 errors, 0 warnings. **I could not compile it**: there
   is no MetaEditor where I built it, so the first compile is yours. Send me the line if it complains.
3. Put `EURUSD_Arm.set` in `MQL5\Presets`, or load it from the tester's Inputs tab.
4. After loading, check two fields: `InpServerDSTRule` reads `Europe` and `InpRiskPercent` reads 1.00.

## Running it

- Expert `EURUSD_Arm_Book`, symbol **EURUSD**, period **M1**, dates **2005.01.01 to 2025.12.31**.
- Model: *Every tick* or *Every tick based on real ticks*. The EA works off completed one-minute bars, so
  a model that skips minutes will skip decisions.
- **A hedging account is required.** The fade leg holds up to five positions at once, and the two legs can
  be in the market on the same day. On a netting account those positions merge and the trade list stops
  matching. The EA says so in the journal at start-up if the account is netting.
- Deposit: any figure, but use the same one if you compare runs. Sizing follows the balance; R does not.

## What the output should look like

Over the full 21 years: **1,145 fade trades and 678 reclaim trades**, 1,823 in total on 1,727 dates.
A run that comes back with a few hundred, or with two entries on the same day from the same leg, is not
this system. The reclaim leg is always a **sell**: every trade in it is short, because the depth filter
keeps upside sweeps only. A long reclaim trade means the filter is wrong.

## Five dates to hand-check

| Date | Leg | Side | Exit | Net R | Entry | Risk, bp |
|---|---|---|---|---|---|---|
| 2017-03-27 | fadeL10 | long | target | +0.9949 | 1.08645 | 118.0 |
| 2017-04-18 | fadeL10 | long | stop | -1.0056 | 1.07293 | 105.5 |
| 2017-01-17 | fadeL10 | long | time | -0.3359 | 1.0697 | 186.0 |
| 2018-02-14 | reclaimK10 | short | target | +0.9540 | 1.23709 | 14.8 |
| 2017-02-23 | reclaimK10 | short | stop | -1.0324 | 1.05464 | 17.9 |

The date is the London daily bar that closed beyond the level (fade), or the session in which the sweep
reclaimed (reclaim). Entry is that bar's close. Net R is the model's, after the 0.55 bp cost; your tester
will read a little worse because it fills on the next tick.

## Four places this EA cannot equal the model

1. **Entry timing.** The model books the signal bar's close. The EA acts on the next tick, which for the
   fade leg is the first bar of the next London day. For Monday to Thursday signals that is the same
   price, mean difference 0.0002R. **For Friday signals it is not**: the market closes at about 22:00
   London on Friday, so the EA enters at the Sunday open. That is 231 of the fade trades, mean -0.0110R,
   mean absolute difference 0.0791R. It is not a bug, it is the cost of trading a daily close with a tick
   engine, and anyone implementing this rule hits it.
2. **Same-bar stop versus target on the fade leg.** The model resolves stop-first when one daily bar
   touches both. The EA uses real stop and target orders, so the tester's ticks decide. Measured over
   2005-2025 at one-minute resolution: **zero** bars touch both levels, so this divergence has no
   instances here. It stays in the list because it would appear on a broker whose data gaps a bar.
3. **The sweep bar's both-extremes tie-break** (`high - H1 >= L1 - low`) cannot be decided at the first
   touch. The EA takes whichever side the bar broke first and, where it breaks both, the side its close
   leaves it on. Zero instances in this data at one-minute resolution.
4. **2023 uses a different vendor.** The model replaces the thin HistData 2023 file with 53 FXCM weekly
   files. I have them and the splice is reproduced, so 2023 is verified too, but a tester running on your
   broker's own 2023 data will see that year's trades decided by your broker's bars rather than FXCM's.

## What it writes

Nothing. No file I/O anywhere in the source: no `FileOpen`, `FileWrite`, `FileFlush`, no CSV, no
per-trade log, no terminal globals. The tester's report and deals list are the only output. `Print()`
runs only when `InpVerbose` is true and stops after 200 lines.

## Trading outside the tester

`InpAllowLiveTrading` is false. With it false the EA refuses to run outside the Strategy Tester.

## Sizing

Each leg risks `InpRiskPercent` of balance per trade against its own stop distance: 2 ATR for the fade
leg, entry to sweep extreme for the reclaim leg. Lots are rounded down to the lot step and clamped to the
broker's minimum and maximum; a size that rounds to zero skips the trade rather than rounding up.

## Not proven yet

I have not run this in MetaTrader. What is checked is the logic: a separate Python mirror of this EA's
rules, run over the same 2005-2025 one-minute bars, against the model's own per-trade file.

- Trade count and dates: 1,145 fade and 678 reclaim, every date matched.
- Direction: 1,145 of 1,145 and 678 of 678.
- Exit type: 1,145 of 1,145 and 676 of 678. The two that differ are 2005-09-29, where the model exits at
  the session close and my bars touch the target first, and 2011-06-28, where the model takes the target
  and my bars stop out. Both are one-bar differences in the old data, not rule differences.
- Entry, stop, target and exit price: every trade within 1e-6 of the model's own file.
- Per-trade edge, net of cost: fade +0.0301R against the model's +0.0281R, reclaim +0.1120R against
  +0.1142R, pooled +0.0606R against +0.0601R. The small differences are the next-tick entry, measured at
  a mean of -0.5 basis points of price.

The compile and the first tester run are yours, and I would rather have the first discrepancy than a
summary.
