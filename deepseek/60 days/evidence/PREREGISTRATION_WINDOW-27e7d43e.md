# PRE-REGISTRATION — FX-NARROW-WINDOW-BR-2026-12-17

Registration ID: FX-NARROW-WINDOW-BR-2026-12-17
Author: task agent for Mahmoud Emad
Status at freeze: clock verification done (result below); **no window return has been computed.**

## 0. Order of operations, and the clock gate

The clock was verified **before** this registration was hashed and before any window statistic
existed, as instructed. Method: for every month, take the first Friday (the employment-report day),
find the minute of largest absolute one-minute return inside 08:25–08:40 on the vendor's own stamp
clock, and count how often it lands on 08:30.

| instrument | months | 08:29–08:31 | exactly 08:30 | winter | summer | modal minute |
|---|---|---|---|---|---|---|
| EURUSD | 269 | 66.5% | 53.5% | 64.9% | 67.7% | 08:30 |
| GBPUSD | 264 | 62.9% | 50.0% | 57.8% | 66.5% | 08:30 |

The mode is 08:30 in both seasons, and the winter and summer rates are within three points of each
other. That is what a stamp clock already in New York local time with daylight saving produces. It
also reproduces the earlier run's numbers (70.8% and 68.1%) within the noise of a different
selection rule. **The clock verifies.** The gate is passed and the test proceeds.

## 1. What is run

Exactly four cells. Nothing else.

| cell | instrument | leg | window (ET) |
|---|---|---|---|
| 1 | EURUSD | European short | 03:00 → 09:00 |
| 2 | EURUSD | US long | 11:00 → 15:00 |
| 3 | GBPUSD | European short | 03:00 → 09:00 |
| 4 | GBPUSD | US long | 11:00 → 15:00 |

Entry at the window open, exit at the window close. No target, no stop, no break-even, no trail, no
filter, no position sizing rule. The measurement is the mean return inside the window.

## 2. Time resolution and DST

The vendor's M1 stamps are New York local time including daylight saving — verified in section 0,
and independently in the grid work (only UTC offsets −240 and −300 occur in the files, and the
year files begin and end on the 17:00 New York grid). An ET window is therefore read **directly off
the stamp clock**, and the DST regime is carried by the data itself year by year rather than by a
fixed offset applied to a UTC series. This is the "resolved per year against the real DST regime"
requirement: the conversion is exact by construction, and section 0 is the evidence that the
stamps really are ET.

Minute selection, fixed in advance:
* entry price = the open of the first M1 row at or after the window open, accepted only if it is
  within 3 minutes of it;
* exit price = the close of the last M1 row at or before the window close, accepted only if it is
  within 3 minutes of it;
* a day with either stamp missing is dropped, and the number of dropped days is reported;
* Saturdays and Sundays are dropped (no session).

## 3. Return, cost and R

* Leg return in pips = (exit − entry) × 10,000, sign-flipped for the European short leg.
* R = pips ÷ ATR(14) in pips, taken from the last completed H4 bar of the 17:00 New York grid at or
  before the window open. This is the programme's existing R definition (cost in R = cost ÷ ATR)
  and keeps this test comparable with the rest of the work.
* Cost = 3.5 pips per leg on EURUSD and 4.0 pips per leg on GBPUSD, the round-turn figures from the
  horizon test (1.0/1.5 spread + 1.0 slippage each side + 0.5 commission).
* Composite per day = European short leg + US long leg, cost charged on **both** legs, so 7.0 pips a
  day on EURUSD and 8.0 on GBPUSD. Net composite = gross composite − that cost.
* A composite day exists only when both legs exist on the same date.

## 4. Sample

Full sample 2003-01-01 to 2025-12-31. Out of sample 2017-01-01 to 2025-12-31, matching the
programme's split. Five-year blocks from 2003 for the era series: 2003–2007, 2008–2012, 2013–2017,
2018–2022, 2023–2025 (the last block short).

## 5. The sign test, which is the user's own

The family reopens only if, for **both** instruments and in **both** the full sample and the
out-of-sample window:

* the European short window mean is **negative** (the currency falls through the European morning),
  and
* the US long window mean is **positive** (the currency rises through the US morning).

That is eight conditions, and all eight must hold. A test that holds on one instrument and not the
other, or in the full sample and not out of sample, does not reopen the family. Cost is not part of
the sign test — the sign test is on gross, because the earlier run's failure was a sign inversion,
not a cost problem — but the net composite is reported alongside and a cell whose gross passes and
whose net is negative is reported as passing the sign test and failing the economics.

## 6. Statistics reported

Per cell: mean pips, mean R, standard deviation, t (plain, one sample; windows do not overlap within
a leg so no overlap correction is needed), n, full sample and out of sample. Per instrument: the
composite mean in pips gross and net, its t, and the five-year block series.

## 7. Verdict, three outcomes only

1. **Family reopens** — all eight sign conditions hold.
2. **Family stays closed** — the sign test fails in the same direction as the full-session result,
   i.e. the out-of-sample window means invert or are indistinguishable from zero on both
   instruments.
3. **No answer** — the windows cannot be resolved reliably (missing stamps, clock failure, too few
   days), in which case the count of dropped days and the reason are reported instead of a number.

No fourth outcome and no partial reopening. A result that holds on one instrument is reported as
failing the pre-registered test and the reason is stated.

## 8. What will not be done

No stop, target, break-even, trail, filter, session tweak or sizing rule is added, because adding
an exit rule changes what is being measured. No window is moved. No instrument is added. No other
period is examined. Nothing here changes any verdict from the pullback grid or the anchor
diagnostic.
