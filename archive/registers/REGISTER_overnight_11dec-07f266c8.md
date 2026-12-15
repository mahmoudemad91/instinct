# Register: overnight drift, long the index from the cash close to the next cash open

Frozen 2026-12-11 05:47 EET, BEFORE any overnight number was computed. The hash is the timestamp and
nothing here changes after the first number is seen.

## 0. The rule, exactly

Long one unit of notional at the cash close, exit at the next cash open, every session, flat through
the day. No filter, no signal, no sizing rule, no stop, one position, never carried through a second
night. It is the construction as he pasted it, and it is the only variant that will be run.

This is one family out of four he pasted. The other three are declined, with reasons, in section 7.

## 1. Anchors, on each feed

**Feed A, NDX100 cash index CFD.** The feed's day runs 01:00-23:38 server = 18:00 ET to 16:38 ET, and
09:30 ET is the 16:30 server bar. So:

| Leg | From | To |
|---|---|---|
| Overnight (the trade) | close of the 22:59 server bar = 16:00 ET cash close | open of the next session's 16:30 server bar = 09:30 ET |
| of which: post-close tail | close of the 22:59 bar | close of the session's last available bar (~23:38 server = 16:38 ET) |
| of which: true gap | close of the session's last bar | open of the 16:30 bar |
| Intraday (contrast only) | open of the 16:30 bar | close of the 22:59 bar |

The tail is reported separately because it exists in this feed and not in the ETF file, and it is not
part of what the ETF version of the trade can capture.

**Feed B, QQQ.** Regular hours only, 09:30-15:59. Overnight = close of the prior session's 15:59 bar
to the open of today's 09:30 bar. Intraday = today's 09:30 open to 15:59 close. There is no tail and
no pre-market in this file.

## 2. Cost, itemised, because here the cost decides the answer

**Spread.** Both fills, charged at the measured spread on the fill bar where the column is live
(NDX100, 2023-07-17 onward) and at 100 points, 1.00 index point, before that, exactly as the
registered cost model does elsewhere. On QQQ, which has no spread column, the constant-dollar
transfer of the broker's 1.00 point at $0.02395 per share, the same number used in the QQQ register.

**Swap, and it is the reason this family is worth testing.** From the meta json: `swap_long` -7.33,
`swap_short` -1.33, `swap_mode` 5, which is annual interest on notional. So the long carry is
**7.33% / 365 = 0.02008% of notional per calendar day**, charged for the actual number of calendar
days the position is held: 1 for a weekday night, 3 for Friday to Monday, and the true count for
every holiday (measured from the date difference, not assumed). The short rate, 1.33% / 365 =
0.00364%, is not used because the rule is long-only; it is quoted so the break-even can be read
against both.

**No commission.** The meta json records none. No financing other than swap. No slippage in the
headline; the sweep at 0 to 4 index points per fill is reported beside it, as for the other books.

**QQQ has no swap.** An ETF held in a cash account pays no financing, so the QQQ result is gross and
net-of-spread only, and it is **not the same trade**. It is reported as a cross-check on the shape of
the overnight return, not as a second implementation of the CFD trade. For comparability only, the
figure with the same 7.33% carry deducted is also printed and labelled as inapplicable.

## 3. The three traps, each handled by construction

1. **Weekend and holiday carry.** Swap is charged per calendar day actually held, so Friday to Monday
   pays three days for one night's drift. Reported: all nights, then weekday-only and
   Friday-to-Monday subsets separately, and the mean calendar days per night.
2. **The 16:00 to 16:38 tail.** Reported as its own leg. If the overnight result sits in the tail
   rather than the gap, that is a fact about his feed's post-close session and not something the ETF
   version of the trade can reach, and the write-up will say so in those words.
3. **Beta.** A long-only overnight rule on an index that rose over the sample earns part of its
   return from simply being long. Reported: the overnight leg's cumulative return, the intraday leg's
   cumulative return, the buy-and-hold total return over the same window, and the overnight share of
   the total. If the overnight leg does not earn more per unit of exposure than the intraday leg, the
   "drift" claim is not supported, whatever the total is.

## 4. What is reported

Per feed: nights, mean and median overnight return per night in percent of notional, the same for the
intraday leg, the cost per round trip itemised (spread once at entry plus once at exit, plus swap),
net per night, the t-statistic on the net per-night series (plain and Newey-West lag 5), per-year
tables, day-of-week tables, and the cumulative overnight, intraday and buy-and-hold returns.

**The number that settles it:** the break-even annual swap rate, the rate at which the net per night
is exactly zero, against his actual 7.33% long rate. Computed as
`swap_be = (mean gross per night - mean spread per night) x 365 / mean calendar days per night`.

## 5. The bar, fixed now

1. Mean **net** overnight return per night > 0 with **t >= 3.3**. The programme's pre-stated bar for a
   single candidate cell. The family arrived as one of four pasted families, so the selection penalty
   is four-fold and a Bonferroni-style bar would be about 2.5; 3.3 is stricter, it is the number
   already in the register, and it is used rather than a new lower one.
2. It survives the **true** swap of 7.33%, not a zero-swap fantasy. Break-even swap rate must exceed
   7.33% with margin, and the net figure at 7.33% is the headline.
3. It survives at **2x** the modelled spread.
4. It survives the **beta** test: the overnight leg's cumulative return per unit of exposure exceeds
   the intraday leg's over the same window. Failing this means the rule is buy-and-hold with extra
   costs, whatever its total return.
5. It **replicates on the second feed**: same sign and a mean net per night within 0.02 percentage
   points of the CFD's, on the overlapping years.

## 6. What is forbidden after the fact

No day-of-week filter, no gap-size filter, no volatility or regime filter, no threshold on the swap,
no "only when the prior day fell" variant. Those are the obvious rescues and each is a new parameter
fitted to the answer. The day-of-week and per-year tables are reported descriptively and no subset of
them can become a candidate. If the rule fails, the family is closed on these feeds and that is the
result.

## 7. The other three families, declined before any work

- **IBS mean reversion.** About seven trades a year, under a hundred on either panel. It cannot clear
  any plausible bar and a result would be an anecdote. Not run.
- **Breadth and regime trend.** Needs constituent-level breadth data this programme does not have. Its
  moving-average-only form switches once or twice a year, the same sample problem. Not run.
- **The fourth pasted family** was not specified to me beyond the three above, so nothing is claimed
  about it here.

## 8. What this cannot support

Both panels are a single instrument in a single rising era. A long-only overnight rule is the most
beta-exposed construction in the programme, and a positive number here is the least likely of any
result tonight to mean what it looks like. There is no holdout in either panel. The QQQ version is
not the CFD version, and the CFD version carries a tail the ETF cannot reach.

---
Frozen 2026-12-11 05:47 EET. SHA-256 in `REGISTER_overnight_11dec.sha256`.
