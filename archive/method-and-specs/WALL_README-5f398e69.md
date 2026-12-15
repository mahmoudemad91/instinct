# wall.py: the minimum viable holding period, as a function

The wall is the shortest holding period whose expected **net** return beats zero once the venue's
spread, commission and carry are charged. Below it, every candidate loses money for arithmetic
reasons, so no amount of searching will find one that works there. Measuring it takes a command, and
the answer decides whether a tape is worth any trials at all.

## Usage

```
python3 wall.py measure --tape TAPE [--date-col C] [--close-col C] [--start D] [--end D] \
    [--spread-points X | --spread-bp X] [--commission-bp X] \
    [--swap-annual X | --swap-points-per-night X] [--side long|short] \
    [--horizons 1,2,3,5,10,21,63,126,252,month] [--json-out FILE]
```

Output: gross, cost, net, t and win rate for every horizon, then the wall.

Three wall lines are printed, because "positive point estimate" and "positive and believable" are
different questions:

- **point estimate**: shortest horizon with net > 0
- **t >= 1**: shortest horizon that is positive and at least one standard error above zero
- **t >= 2**: the conservative one

The first is the definition asked for; the other two are there so nobody quotes a +6bp wall at t 0.71
as if it were a fact.

## Cost model as parameters

Everything is a flag. Two venues, no code change:

```
# index CFD, his broker: 1.00 index point a fill, 7.33% annual long swap
python3 wall.py measure --tape NDX.csv --spread-points 1.00 --swap-annual 7.33

# an FX-style venue: spread in basis points, carry quoted in price points per night
python3 wall.py measure --tape EURUSD.csv --spread-bp 0.6 --swap-points-per-night 0.000012

# adding commission and testing the short side instead
python3 wall.py measure --tape X.csv --spread-bp 1.2 --commission-bp 0.3 --swap-annual -1.9 --side short
```

Horizons are sessions (`5`) or the calendar (`month`, month-end to month-end). Windows never overlap:
an N-session hold steps N sessions, so the pair count and the standard error are honest.

## Calibration

The tool is calibrated against the index table already produced by hand. On NASDAQ-100 daily closes
1994-01-03 to 2025-12-31, 8,056 sessions, at 1.00 index point a fill and 7.33% annual swap:

| horizon | n | gross | cost | net | t | required |
|---|---|---|---|---|---|---|
| 1 session | 8,055 | +6.65 | 14.08 | **-7.43** | **-3.85** | -7.43 at t -3.85 |
| 3 sessions | 2,685 | +19.45 | 19.91 | **-0.46** | -0.09 | -0.46 |
| one month | 383 | +131.24 | 72.26 | **+58.98** | 1.70 | +58.98 |

All three reproduce exactly. If they ever stop matching, the tool is wrong and nothing it says about
another venue should be believed.

The full table on that tape, for reference:

```
 horizon       n     gross    cost       net      t   win%
      1s    8055      6.65   14.08     -7.43  -3.85   49.8
      2s    4027     13.03   17.00     -3.97  -1.09   52.1
      3s    2685     19.45   19.91     -0.46  -0.09   53.7
      5s    1611     31.95   25.76      6.19   0.71   55.2
     10s     805     63.09   40.34     22.75   1.38   57.4
     21s     383    131.38   72.43     58.95   1.73   56.4
     63s     127    407.43  195.07    212.36   1.93   61.4
    126s      63    814.73  378.88    435.85   1.99   65.1
    252s      31   1810.36  746.44   1063.92   1.84   64.5
   month     383    131.24   72.26     58.98   1.70   56.9
```

Read: at this broker, a NASDAQ-100 long held for one session loses 7.4bp by arithmetic, three
sessions is still negative, and the first positive point estimate is five sessions at +6bp, which is
t 0.71 and therefore noise. The first horizon that is positive and at least one standard error clear
is ten sessions. Nothing in the list reaches t 2 until well past a quarter.

## Pre-registration template

`PREREG_TEMPLATE.md` beside this file carries placeholders, and the bar is computed from the trial
count rather than typed:

```
python3 wall.py prereg --trials 6678 --template PREREG_TEMPLATE.md --out REGISTER_new.md
```

That fills {{TRIALS}}, {{BAR}}, {{BONFERRONI_Z}}, {{EXPECTED_MAX}} and {{PER_TRIAL_P}} from the count.
At 6,678 trials it yields a bar of 4.5, from a Bonferroni z of 4.48 against an expected-maximum
approximation of 4.20. A bar carried over from an earlier cell is not a bar.

## Limits, stated

- Long-only. The swap leg follows `--side`, but the window arithmetic and the framing assume long.
- Close-to-close. A tape with no opens gives no intraday entry, so every entry and exit is a close.
- One tape at a time. It does not pool venues, and it should not: the wall is a property of a venue
  and a cost model, not of an idea.

## The wall is a property of the venue, not of the tape

Same tape, same dates, a cheaper venue: 0.6bp a fill and 2.5% annual swap instead of a point a fill
and 7.33%.

```
 horizon       n     gross    cost       net      t   win%
      1s    8055      6.65    2.19      4.46   2.32   53.8
      3s    2685     19.45    4.18     15.27   2.82   56.9
   month     383    131.24   22.05    109.19   3.14   60.1

WALL  point estimate (net > 0)   : 1s  (+4.46bp net, t 2.32, n=8055)
```

The wall disappears. Nothing about the index changed; the broker did. That is the whole argument for
measuring the wall first: the same ideas that are worthless here would be testable there, and no
amount of candidate search on this tape would ever have revealed it.
