# The time constraint, and what intraday data the replication needs

**Provenance.** Reissued 8 December 2026, 20:30 EET. The first version of this document carried a
pass-by-day curve built on a superseded book. That section is gone: the curve now lives in
`15_curve_v2_and_2025_audit.md` and this document does not restate a single number from it. The
coverage audit in section 2 is updated for the minute pull, which has since been done. The bid/ask
section and the session mapping are unchanged in substance. Section 5's decision list has one item
struck and one added.

8 December 2026. Items 1 and 2 of the approved work. Item 1 is finished and reported in the curve
document. Item 2 is a coverage audit: **the experiment is not defined and nothing has been run.**
It needs a decision from him on the indices and on the confirmation period before a
preregistration can be written.

---

## 1. Where the curve is

The pass-by-day curve is in `15_curve_v2_and_2025_audit.md`, which carries all twenty intervals on
the current book, and the completion-time distribution is in section 4 of that document. The
numbers that stood in the first version of this one are superseded: 7.8%, 25.4%, 36.5%, 57.8% and
79.5% were the pre-rebuild curve on the series with 2025 zero-filled, and the current rows are
7.4%, 23.8%, 36.5%, 59.0% and 81.6%. The paragraph that explained why 7.8% appeared here against
7.6% in the final record has been deleted, because the 2025 rebuild removed the reason for the
gap: there is now one number, not two.

Nothing else in this document depends on that section.

---

## 2. Data coverage for the five named instruments

What is in the environment now, checked file by file. The three crosses were pulled after the
first version of this document, which said they were absent.

| instrument | minute bars held | window | years served | rows | spread | daily history for the filter |
|---|---|---|---|---|---|---|
| EURUSD | yes, HistData M1 | 2005-01-03 to 2025-12-31 | 21 of 21 | 7,489,230 | bid only | yes, same source and convention as the incumbents |
| EURGBP | yes, HistData M1 | 2005-01-03 to 2025-12-31 | 21 of 21 | 7,205,692 | bid only | yes, same source and convention as the incumbents |
| GBPCHF | yes, HistData M1 | 2005-01-03 to 2025-12-31 | 21 of 21 | 7,663,981 | bid only | yes, same source and convention as the incumbents |
| UK100 | **none** | - | - | - | - | FTSE 100 daily only |
| GER40 | **none** | - | - | - | - | DAX daily only |
| GBPUSD (incumbent) | yes, HistData M1 | 2005-2025 | 21 of 21 | 3.85M | bid only | yes, Yahoo daily |
| GBPJPY (incumbent) | yes, HistData M1 | 2005-2025 | 21 of 21 | 3.88M | bid only | yes, Yahoo daily |

**What the pull was.** Three symbols times twenty-one yearly HistData archives, the same route and
the same format that produced the incumbent book. Coverage audit at `data/coverage_hist.csv`, one
row per pair-year: zero bars with a bad OHLC relationship, every one of the 21 years served for
every pair, and 1,200 duplicate timestamps in 22.4 million bars (0.005%). The duplicates are
byte-identical repeats of the 19:00-19:59 hour on the autumn clock-change date, 60 per pair-year in
20 of the 63 pair-years, so they cannot move a high, a low or a close, and they sit outside the
London window in any case.

**Bars per day, checked the way the 2023 defect was found.** Median bars per day is 1,364 for
EURUSD, 1,308 for EURGBP and 1,412 for GBPCHF against 1,440 minutes in a day, so the files are
near-complete. Days holding fewer than 400 bars are 6.2%, 7.4% and 5.8% of the calendar, and they
are holidays and half days, not truncation: no year in any of the three has a median below 450
bars. That is the check that caught 114 days of 240 bars in the 2023 GBPUSD panel, and it is clean
here.

**The daily series the filter needs is available on the incumbents' own convention.** `prior_R` is
a prior-day range over a prior-day ATR20, computed on Yahoo daily FX bars, 00:00-24:00 UTC. Rather
than aggregate the minute files to days, which would put the Sunday-evening session on a different
date and change the definition, the filter for the three crosses will be built from the same Yahoo
daily source as the incumbent book. Verified on 8 December 2026 against the Yahoo chart API:
EURGBP=X and GBPCHF=X both return daily bars from 3 January 2005, with first trade dates of 1999
and 2003 respectively, so the window is covered with room to spare. This removes the normalisation
question from the preregistration for the filter, and it means the frozen filter definition
transfers to the new instruments without a convention change.

**The indices remain the gap.** UK100 and GER40 have daily closes and no intraday at all. The
source that supplied the FX minutes may not carry index data, and I will not assume it does. That
has to be checked before anything is promised, and it is a decision for him, not a data problem I
can solve quietly.

**One asset worth naming, and one warning about it.** The 15-minute files carry a measured spread
per bar rather than a modelled one: EURUSD 155,456 bars and USDJPY 155,395 from January 2020 to
March 2026, GBPUSD 155,014 to March 2026, AUDUSD 206,885 from January 2018, XAUUSD 141,646 to
December 2025. Mean spread is 0.21 pips on EURUSD, 0.39 on USDJPY, 0.42 on GBPUSD, 0.66 on AUDUSD
and 22.3 on XAUUSD. Those are raw-account spreads, not the retail spread a challenge account pays,
so they are a floor on the cost model and not a measurement of it. They cover 2020 onward only and
say nothing about 2005-2019.

---

## 3. Bid/ask: what exists and what does not

He asked for bid/ask tick data where available. Stated plainly:

- **Available**: per-bar measured spread, 15-minute, for EURUSD, USDJPY, GBPUSD, AUDUSD and XAUUSD
  (2018 or 2020 onward, per instrument).
- **Not available**: any bid/ask for EURGBP, GBPCHF, UK100 or GER40, at any date. The three new
  minute pulls are bid-only, exactly like the incumbent book's.
- **Not available**: tick data for any instrument at any date.

So the replication can use measured spreads for EURUSD 2020-2026 and a conservative constant
everywhere else, and it will say which was used for which instrument and window. It cannot be a
tick-level test, and I will not describe it as one. For the two indices a constant in basis points
taken from FX would flatter them badly, because index spreads are wider relative to their ranges.

---

## 4. The session mapping, stated before any run

The frozen strategy is a 08:00-09:00 Europe/London range on daily bars, a stop-entry at the range
extreme, a stop at the opposite extreme, and an exit at 16:00 London, with the prior day's range
over ATR20 as the filter. GBPUSD and GBPJPY are both 24-hour pairs with **no opening auction**, so
"the London open" in the incumbent book already means a clock time, not an opening print. That
matters for how the new instruments map.

- **EURUSD, EURGBP, GBPCHF**: mapping unchanged. 08:00-09:00 London range, entry at the extreme,
  stop at the opposite extreme, exit 16:00, same filter. These are 24-hour pairs exactly like the
  incumbents, so this is the same object the strategy was fitted on, not an adaptation.
- **UK100**: the cash market opens at 08:00 London, which is the range start itself. The
  08:00-09:00 window is then the first cash hour including the opening auction. Defensible, but it
  is a different object: an auction plus the first hour rather than a slice of continuous trading.
- **GER40**: Xetra opens at 09:00 Frankfurt, which is 08:00 London. Same situation, plus a pre-open
  phase before it.
- **The choice of series changes the answer for both indices.** A cash index series has no bars
  before 08:00 London, so the range starts at the auction. A broker's near-24-hour CFD series does
  have earlier bars, and if the window is taken from that series the range includes pre-cash trading
  that the cash market never saw.

If the mapping does not transfer mechanically, that is the finding and it gets reported as the
finding. The session is not adjusted per instrument to make the results look better.

---

## 5. Decisions I need before writing the preregistration

1. ~~Authorise the minute-data pull for EURUSD, EURGBP and GBPCHF, 2005-2025.~~ **Done.** Pulled,
   audited and reported in section 2.
2. **UK100 and GER40: cash index, the broker's CFD series, or drop both.** I would rather drop them
   than map them loosely and report a number that means something different from the one he asked
   for. This is the only data decision still open.
3. **Confirm the confirmation period.** The frozen book used 2005-2024 for fitting and 2025 as the
   blind year, and 2025 has since been rebuilt inside the incumbent's own record, so it is no longer
   pristine for the incumbent. For the new instruments I propose 2005-2024 with 2025 held back
   entirely, and I will state in the preregistration that 2025 was already used once on the
   incumbent and is therefore a holdout for the crosses only. The alternative is to hold back a
   different period for the crosses. Either is defensible; it has to be chosen before anything runs,
   not after.

What the preregistration will contain, for his check before anything runs: one experiment, five
instruments or fewer, no per-instrument retuning, the portfolio result as the test and the
best-instrument result as description only, a correction for the whole project's trials rather than
this experiment's alone, measured spread where it exists and a named conservative constant
elsewhere, and a stated bar the portfolio has to clear. If the portfolio does not clear it, the
experiment fails even if one instrument looks good. I am not defining those parameters until the two
decisions above are settled.
