# Pre-registration: frozen EURUSD reclaim construction across a fixed instrument set

Written 9 Dec 2026 08:10 EET, BEFORE any cell was run. Mandate: main, 9 Dec 2026 08:08.
Screen: ledger T645, all five items plus the shuffle test.

## Mechanism, frozen, nothing changed
Prior session 08:00-16:00 London range (H1, L1). In the next session, the first bar whose high
takes out H1 or whose low takes out L1 is the sweep. If the sweep is above, the trade is SHORT at
the close of the first later bar that closes back inside (L1 < close < H1); if below, LONG at that
close. Stop at the extreme between the sweep and the reclaim, target 1R, otherwise exit at the last
bar before 16:00 London. Sessions with fewer than 400 one-minute bars are skipped, as in the frozen
build. No lookback, no ATR, no filter, no re-fit.

## Decision cell and context cells
DECISION CELL: depth k = 10 bp, exit 1R. That is the cell that survived on EURUSD (T612), named
here before the run so it cannot be chosen afterwards.
CONTEXT ONLY, never used to select: k = 5 and k = 20 at 1R.
Depth k means the sweep must clear the prior extreme by at least k bp: depth_bp > k.

## Instruments, fixed now
PRIMARY (9), complete 2023, liquid, and no EUR leg: GBPUSD, USDJPY, AUDUSD, USDCHF, USDCAD,
NZDUSD, GBPJPY, AUDJPY, CADJPY.
BENCHMARK row, not part of the set: EURUSD, the original instrument.
SECONDARY (4), 2023 EXCLUDED and labelled: EURGBP, EURJPY, GBPJPY, AUDUSD. Two of these
(GBPJPY, AUDUSD) also sit in the primary, so a disagreement isolates the 2023 patch; the other two
carry a EUR leg and are excluded from the primary on distinctness from EURUSD, not on results.
SECONDARY CANNOT PROMOTE OR KILL ANYTHING. It is reported separately and never pooled.

## Data
HistData M1 2005-2025 plus the FXCM 2023 patch (candledata.fxcorporate.com, m1, 53 weekly chunks
per pair), clock offset verified at 0 against HistData by return correlation 0.84-0.92, 362-364k
bars and 303-304 sessions of 2023 for every patched pair. The secondary set drops 2023 entirely.

## Cost
Both fills charged the measured spread at the hour they actually occur, from the owner's
FundingPips EURUSD table, plus 0.6 pips round-turn commission. The table is EURUSD only, so for
every other instrument it is A PROXY and is labelled as one on the cell. No swap or carry is
charged, and for a short-only rule that omission is not neutral: it is named here, before results.

## Pass bar, per instrument
1. median net R > 0 on held out 2016-2025;
2. mean net R with the best 1 percent of trades removed > 0;
3. mean net R > +0.0678R;
4. the cell beats its own zero-edge shuffle: mean above the 95th percentile of 200 date-permuted
   replicates;
5. frequency reported per cell and never gated per cell. The gate is on the BOOK.

## Book assembly, only if at least two instruments pass
One unit per passing instrument, equal weight, no optimisation. Book must show median > 0 and at
least 15 trades per 60 CALENDAR days. Cross-instrument correlation of daily R computed BEFORE
assembly and reported. No pooling of instruments into one cell under any circumstance.

## What will be said if it fails
If no instrument passes, that is the finding: the EURUSD reclaim is an instrument-specific
asymmetry, not a construction. If the book cannot reach 15 per 60 without pooling, that is also
reported plainly rather than by loosening the gate.
