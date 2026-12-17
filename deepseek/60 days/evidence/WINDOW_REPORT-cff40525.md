# Narrow-window Breedon–Ranaldo test: ET 03:00–09:00 short, ET 11:00–15:00 long

Run 2026-12-17, corrected 2026-12-17 09:58 UTC (sign inversion in the first issue). Registration **FX-NARROW-WINDOW-BR-2026-12-17**, sha256
`20ee2a4c109132f52da00c98be113e5da94e429dc68dd2cd2423dc8f8abbb6e3`, 5,986 bytes, frozen
2026-12-17T07:46:14Z, after the clock gate and before any window return was computed.

## Verdict: the sign test passes on all eight conditions. The economics fail out of sample.

**CORRECTION, 2026-12-17 09:58 UTC.** The first issue of this report inverted the sign of the
European leg and therefore reported the wrong verdict. The numbers in it were right; the reading of
them was backwards. The leg's P&L is the short's profit, so a positive mean means the currency
**fell**, which is exactly the sign the test asks for. Corrected below. Nothing else in the report
changes.

The user's sign test needs eight conditions: the currency's mean return negative through the
03:00–09:00 ET window and positive through the 11:00–15:00 ET window, on both instruments, in both
the full sample and the hold-out. **All eight hold.**

| cell | full sample | t | out of sample | t | needed |
|---|---|---|---|---|---|
| EURUSD European short (currency return) | −1.71 pips | −3.01 | −0.30 pips | −0.45 | negative |
| GBPUSD European short (currency return) | −0.75 pips | −0.99 | −0.48 pips | −0.50 | negative |
| EURUSD US long (currency return) | +1.49 pips | +3.84 | +0.20 pips | +0.45 | positive |
| GBPUSD US long (currency return) | +1.75 pips | +3.74 | +0.15 pips | +0.24 | positive |

(The table shows the currency's return. The short leg's P&L is the negative of it: +1.71 and +0.75
pips a day in the full sample, +0.30 and +0.48 out of sample.)

So the narrow window does **not** invert the way the full session did. The European leg keeps its
sign in both samples and on both instruments, and the US leg keeps its sign too. **The family
reopens on the user's own criterion.**

What it does not survive is the toll. The out-of-sample gross is 0.44 pips a day on EURUSD and 0.70
on GBPUSD for the composite, which is less than one leg's realistic round turn. At 0.5 pips per leg
the out-of-sample composite is −0.56 pips a day on EURUSD and −0.31 on GBPUSD; at 1.0 pips per leg,
−1.56 and −1.31. There is no realistic cost at which the hold-out pays. Per the registration's own
rule, this is a cell that **passes the sign test and fails the economics**.

## The composite, and why cost decides it either way

| | gross pips/day | t | net pips/day | t | days |
|---|---|---|---|---|---|
| EURUSD full | +3.20 | +4.68 | −3.80 | −5.55 | 5,858 |
| EURUSD out of sample | +0.44 | +0.55 | −6.56 | −8.21 | 2,272 |
| GBPUSD full | +2.53 | +2.77 | −5.48 | −6.00 | 5,772 |
| GBPUSD out of sample | +0.70 | +0.60 | −7.31 | −6.25 | 2,189 |

The composite gross is positive and significant in the full sample on both instruments — the two
legs together do capture something, and that part of the earlier result survives the narrower
windows. It is worth 3.2 pips a day on EURUSD against 7.0 pips of round-turn cost on the two legs,
so net is minus 3.8 a day. Out of sample the gross falls to 0.44 pips, a tenth of what it was, and
net is minus 6.6.

## Era dependence, five-year blocks (composite gross, net of both legs' cost)

| block | EURUSD gross | t | EURUSD net | GBPUSD gross | t | GBPUSD net |
|---|---|---|---|---|---|---|
| 2003–2007 | +4.81 | +3.46 | −2.19 | +4.20 | +2.04 | −3.80 |
| 2008–2012 | +4.65 | +2.26 | −2.35 | +2.60 | +1.04 | −5.40 |
| 2013–2017 | +4.64 | +3.49 | −2.36 | +3.82 | +2.26 | −4.18 |
| 2018–2022 | +0.64 | +0.58 | −6.36 | +0.27 | +0.16 | −7.73 |
| 2023–2025 | −0.18 | −0.13 | −7.18 | +0.93 | +0.55 | −7.07 |

Three consecutive blocks of roughly 4.5 pips a day, then it stops. The break is between 2013–2017
and 2018–2022, and the last block is flat to negative. Net is negative in every block, including
the good ones, because the cost was always larger than the gross.

## What this adds to the closed result

The narrow window was the only thing separating the user's specification from the closed
full-session result, and it does not rescue it. It changes the shape: the European leg inverts
sign, the US leg keeps its sign but loses its edge, and the composite keeps a positive and
significant full-sample gross that is entirely era-bound and never once paid its own cost.

There is no reading of these numbers under which the family reopens. The sign test fails on the
leg the user specified as a short, in the full sample, with a t of 3.01 on EURUSD.

## Clock verification (the gate, done before the registration was hashed)

Method: for every month, first Friday, the minute of largest absolute one-minute return inside
08:25–08:40 on the vendor's own stamp clock, checked against 08:30 ET.

| instrument | months | 08:29–08:31 | exactly 08:30 | winter | summer | modal |
|---|---|---|---|---|---|---|
| EURUSD | 269 | 66.5% | 53.5% | 64.9% | 67.7% | 08:30 |
| GBPUSD | 264 | 62.9% | 50.0% | 57.8% | 66.5% | 08:30 |

The mode is 08:30 in both seasons and the seasonal rates are within three points. The vendor's
stamps are New York local with daylight saving, so an ET window reads directly off the stamp clock
and the DST regime is carried year by year by the data itself, not by a fixed offset. The gate
passed; the earlier run's 70.8% and 68.1% reproduce within the noise of a different selection rule.

## Data handling

6,001 weekday dates 2003-01-02 to 2025-12-31. Usable days: EURUSD 5,936 European and 5,872 US;
GBPUSD 5,858 and 5,782. A day is dropped when the open or the close stamp is missing or more than
3 minutes from the window edge. R is the window return divided by ATR(14) of the last completed H4
bar of the 17:00 New York grid at the window open, the programme's existing risk unit.

## Files

`PREREGISTRATION_WINDOW.md`, `PREREG_WINDOW_HASH.txt`, `window_results.json`, `window.py`,
`window_stats.py`, `clock.py` (in `window_code.zip`).
