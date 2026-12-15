# PROGRAMME STATE, 12 December 2026

Written on the parent's instruction to consolidate rather than keep searching. This document answers "where
are we" without re-deriving anything. It is the state document for the register; the closure index is the
authority on which families are closed, and this document points at it rather than replacing it.

**How to read the voice.** Two kinds of sentence appear here and they are kept apart on purpose. "Our search
measured X" is a fact about our effort. "The world is Y" is a fact about the world, and it carries its scope
in the same sentence, every time, because the version without the scope is the version that gets quoted back
in a year.

---

## 1. What the programme has established

Four claims, in the order they were established. Each is stated with the number that supports it and the
scope it holds in.

**One. At this venue, an intraday pattern earns about 1bp of price a trade against a round turn of 1.06 to
2.20bp.**

Scope, in one clause: the 29 FX pairs and gold that can be priced at the settled basis, plus the index CFDs
measured on the family's own cost model, over 2005-2025. It does not claim that no intraday pattern anywhere
pays. It claims that this class of them, in this universe, at this cost, does not.

The evidence is three measurements, each its own ledger row, and it is listed here rather than inside the
scope so that the scope stays a scope: 396 FX pair-settings where the fee was 10.5 times the gross in the best
arm (T987); 108 index and metal cells where it was 2.4 times the gross on gold, on the family's own cost
model rather than the settled basis (T984); and the one-position book on the 30 instruments with a defined
cost, at **-0.0036R gross and -0.0787R net** (T952, which is both the cost-basis row and the row that holds
those figures).

**Two. Holding a pattern longer does not grow the gross, because the information is spent inside three
sessions.** Scope: the opening-range break, 23 instruments, six holding periods, 138 cells, 586,233 trades.
Gross ran 0.75bp at one day, 1.40bp at three, 1.09bp at five, -0.15bp at ten, 0.18bp at twenty. The general
statement this supports is narrow: **the fee-per-trade argument for a longer hold only works for a signal
whose information actually lasts, and this intraday pattern is not one.** It does not claim that no multi-day
signal pays.

**Three. A return that comes from the interest differential belongs to the broker at retail.** Scope: the 22
register pairs, monthly, 225 months. A plain cross-sectional carry basket produced +28.55bp a month of
interest accrual and -5.91bp of spot, total +22.63bp at t 0.95: **the entire gross is the differential, so the
broker's markup is a haircut on the numerator rather than a deduction from the result.** Break-even markup
0.754bp per night per unit of notional, about 2.75 percent annualised.

The general form of this one is **arithmetic rather than measurement**: if a strategy's gross is the
differential, and the broker's markup reduces the differential, then the markup reduces the gross. What was
measured is the size of the differential on one construction. The scope that matters: this says a strategy
*whose return is the differential* is structurally unavailable at a retail venue. It does not say the carry
premium is absent, and it does not say anything about strategies that earn their return from price.

**Four. A move can only pay the fee when the target is sized to the life of the information.**

**This one is a rule and not a measurement. It predicts; it does not prove, and a family that passes it can
still fail the run.** It is the design principle in the register above the family list: gross per trade is set
by target size, and target size is capped by signal half-life. What it is built from is claims one to three
plus the persistence screen, which found the session direction call does not survive the close (half-life
under two sessions in one form, about three in the other, best pooled gross 0.45 of the round turn at any
horizon), so no multi-day target could be sized to it. That is the evidence for the rule, not a demonstration
of it.

## 2. The ratio, stated plainly

**One thousand ledger rows. At least 668 cells searched in five constructions that can each be traced to a
ledger row** (396 FX intraday momentum, 138 multi-day hold, 108 index and metal intraday momentum, 12
stop-width multiples, 14 instrument substitutions). **One cell has cleared a random-entry benchmark, and it
has not cleared the programme's evidence bar.**

Those two facts belong in one sentence, because either alone misleads. The USDJPY 90-minute opening-range
break with a 16:00 London exit produced an excess of **+0.1052R at a paired t of 2.91** over a random entry on
its own construction (T965): the direction call carries information a coin flip does not. Its own t is
**2.49**, and the programme's evidence bar is **4.53**, so **it has not passed and nothing here calls it a
result**. That is exactly why it is running forward for three years rather than being announced: a cleared
benchmark says the signal is not noise, and it does not say the edge is large enough to be sure of.

The opening-range grid's own cell count is **deliberately not added to this floor.** The register holds three
different numbers for it, 24 corrected cells in section 15, a 126-cell grid in row R02 and 21 in the withdrawn
certification, and they are not interchangeable. An exact floor of 668 is worth more than a larger total that
depends on which of three numbers a reader picks, so the grid's count stays where it is defined.

This is a measurement of our search, not a statement about markets. It is what a venue with a 1.7bp round
turn does to a search for intraday edges, and it is the number that should govern how much more searching is
worth doing: at this ratio the next family is more likely to be another closed row than a second candidate,
which is why the search stopped.

## 3. The one thing still alive

**The cell**: USDJPY opening-range break, 90-minute range from the 08:00 London open, 16:00 London exit, one
position a day, stop at the opposite extreme of the range. Frozen at
`frozen_usdjpy_orb_90_16_12dec.md`, hash `68c638af...` for the body, with section 14 appended recording the
correction below.

**Why this is the live cell when the register rejects the same construction in row R01.** R01 rejects the
USDJPY 90/16 opening-range construction on three grounds: selection, cost and tail. All three still stand, and
what changed is which of them the work addresses. **Cost**: R01's rejection was recorded against the cost
model of its time, and the settled basis of T952 replaced it with 5.00 USD a lot plus the firm-measured
spread, then section 7 of the frozen specification added the slippage on stop exits, so the number R01
rejected is not the number this cell is measured on. **Selection**: the ground is not argued away, it is
answered by the forward record, which runs a hashed specification written before the first signal and cannot
select. **Tail**: accepted in full and priced into the size, 0.20 percent per R against a -39.6R drawdown.
A reader meeting R01 first and this section second should read R01 as a statement about an earlier cost model
and an unregistered construction, not about this one.

- **Corrected figure: +0.0749R a trade at t 2.49**, on the section 7 cost basis, which is the basis the
  forward record runs on. The older +0.0876R at t 2.93 used a flat cost with no slippage on the 41.6 percent
  of trades that stop; the older +0.1130R predates the settled cost basis. **Neither may be quoted.**
- **Honest range: +0.0707R to +0.0749R**, the lower end being the window with the half-missing 2023 excluded.
- **Size: 0.20 percent per R**, set by a -39.6R worst drawdown with a 20 percent margin inside the 10 percent
  limit. **26 months to the phase-one target, 42 months to both phases.**
- **The drawdown is a grind, not a crash**: 2016 -5.6R, 2017 -5.6R, 2019 +0.1R, cumulating before the good
  years from 2020. A 10 percent rule catches a grind more reliably than a crash, which is why 0.20 percent is
  honest rather than conservative, and it is the number any future candidate must beat to be faster.
- **The daily rule has 7.5 times of headroom**: worst day -1.98R is 0.40 percent of equity, 13 percent of the
  3 percent allowance. Any candidate running concurrent legs gives that up.
- **The zero case is a flat decade with an 8 percent hole in it, not a lost account.** If the edge is zero the
  targets are never reached and the worst stretch still costs 8.0 percent at 0.20 percent per R.
- **The forward record has zero rows.** It opens with the December 2026 pull, first fire 5 January 2027, and
  the formal test is 1 January 2030.

## 4. What would change the answer

Stated as falsifiable conditions, not hopes.

1. **A second cell clearing the same benchmark** would change the count, and a higher count changes the
   speed, because a book of two or three uncorrelated cells at 0.20 percent per R reaches the target in
   roughly a third of the time. Concretely: a second construction with date-clustered t at or above the
   programme bar on a window that is not spent.
2. **The forward record beating its registered range** would change the confidence. If the first twelve
   months deliver more than +0.0749R a trade with the running drawdown inside 43.3R, the historical range
   becomes the floor rather than the estimate. Three numbers sit near each other here and they are three
   different objects, so each carries its derivation: **43.3R** is the largest drawdown measured on this
   construction over **2005-2025**, which is the pre-registered stopping rule S1 in section 12 of the frozen
   specification, and it spans a wider window than the sizing figure; **39.6R** is the worst drawdown on the
   **2016-2025** window that sets the size; and at 0.20 percent per R the challenge arithmetic gives **50R**
   as the hard 10 percent limit and **40R** as that limit with a 20 percent margin. 43.3R is neither a margin
   nor a second estimate of the 39.6R, and reading it as either would be the error.
3. **A cheaper venue** would change the arithmetic on every family at once, and it is the one lever that
   belongs to the user rather than to the research: the fee is 54 percent of gross on this cell, and every
   closed family died with gross between a fifth and a half of its round turn. A round turn at half the
   settled basis would reopen classes that are closed for cost rather than for absence of signal.

None of these is a plan. They are the conditions under which the answer changes, written down so that a
future reader can tell whether the answer has changed or only been argued with.

---

**Sources**: ledger `trial_ledger.csv` rows T952 (cost basis), T956 (frozen cell), T965 (random entry), T975
(stop width), T987 (FX momentum), T990 (ATR reconciliation and the cost-basis correction), T991 (2023), T995
(multi-day), T996 (challenge arithmetic), T998 (persistence screen), T1000 (carry and momentum gross). Family
closures: register section 17, the closure index, which is the authority.
