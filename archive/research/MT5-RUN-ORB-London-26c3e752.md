# Running ORB_London_Book in MT5, and what the result has to show

This is the external check. It uses your own MT5 Strategy Tester on your FundingPips trial
account, so the engine and the price feed are both outside our stack. Nothing here needs me.

## What the EA is, and which cell it belongs to

`ORB_London_Book` is the **A1 London opening-range cell**, one symbol per run. Its rule:
opening range 08:00-09:00 London from one-minute bars, stop orders at the range high and low
from 09:00, first one hit is the trade and the other is cancelled, stop at the opposite extreme,
no target and no trail, exit at the stop or at the 16:00 London close, one trade a day at most.

That is the same rule as the A1 cell in our trade lists, so the two are comparable. Two
differences you should know before you read the numbers: the cell is an eight-pair book and the
EA trades one chart at a time, so the cell is eight runs; and our trade lists were built from
HistData minute files while your tester will use FundingPips' own feed, so the bars differ even
where the rule agrees.

## The files

- `ORB_London_Book_EU-1c9c7d90.mq5` is the one to compile. It is identical to the base
  EA except that its default server summer-time rule is Europe, which is what FundingPips runs.
  The base file defaults to Egypt, which would shift the session by an hour and silently produce
  a different rule.
- `ORB_London_Book_A1.set` carries the inputs. Load it with the **Load** button in the Inputs tab.

## Steps

1. In MT5: File > Open Data Folder > MQL5 > Experts. Copy the `.mq5` file there.
2. In MetaEditor, open it and press Compile. It should compile with no errors.
3. Open the Strategy Tester (Ctrl+R). Choose the EA, then:
   - Symbol: one of AUDUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, USDCAD, USDCHF, USDJPY.
   - Period: **M1**. The EA builds the range from one-minute bars and will refuse the day if the
     window holds fewer than 55 bars.
   - Modelling: **Every tick based on real ticks** if your account has the history, otherwise
     **1 minute OHLC**. Real ticks is the better test.
   - Deposit: **100,000**. The EA risks a percentage of the *current* balance, so the money at
     risk grows as the account compounds. See the R section below: do not convert the total
     profit by a single divisor.
   - Dates: 2025-01-01 to 2025-12-31, then repeat for 2024 if the history reaches back.
4. Load `ORB_London_Book_A1.set` in the Inputs tab, run, and read the **Deals** tab.
5. Repeat for the other seven symbols. The inputs do not change between symbols.

Before you trust any of it, do the ten-second clock check in the README: find the 08:00 London
candle on your GBPUSD M1 chart. Stamped 10:00 means the defaults are right. Stamped 09:00 means
set `InpServerWinterOffset=1`. Stamped 11:00 means set it to 3.

## Turning the tester's money into R

The EA has no fixed-lot input; it sizes from `InpRiskPercent` of the balance at the time of the
trade. So the risk per trade is **not** constant, and dividing total profit by one number is
wrong: a pair that gains 39R is risking about 1.39 percent by December, and a single divisor is
out by up to 40 percent late in the year.

The correct reading, from the deals list alone:

1. Sort the deals by time. Start a running balance at the deposit.
2. For each closed trade, take the balance *before* it, and the money at risk that trade was
   `0.01 x balance_before` (1.00 percent).
3. `net_R = profit / (0.01 x balance_before)`, then add the profit to the running balance.

That gives one R per trade and is exact except for lot rounding, which the EA rounds **down** to
the lot step, so a trade occasionally risks slightly less than the target and its R comes out
slightly large. On a 100,000 deposit with 1,000 at risk that effect is small; on tight-stop pairs
it is larger, which is why the trade counts are the primary check and the R totals the secondary.

## What confirms the figures

Our A1 trade list, 2025, per pair. Trades and net R:

| pair | trades | net R |
|---|---|---|
| AUDUSD | 257 | -25.5 |
| EURJPY | 254 | +19.7 |
| EURUSD | 257 | -7.9 |
| GBPJPY | 256 | -4.6 |
| GBPUSD | 257 | -22.9 |
| USDCAD | 257 | -22.0 |
| USDCHF | 259 | +11.1 |
| USDJPY | 256 | +39.2 |
| **all eight** | **2,053** | **-12.8** |

For 2024 the same list gives 2,045 trades and +131.6R.

**Confirms:** each pair lands within about 5 percent of its trade count, and the aggregate net R
has the same sign and is within roughly 10 to 15 percent. On a different feed with different
spreads that is as close as two engines can get, and it would mean the rule, the session
conversion and the exit are all what we say they are.

**Contradicts:** a pair producing 10 to 15 percent more or fewer trades, a pair whose net R has
the opposite sign, or the aggregate landing on the other side of zero. Any of those means the
rule in the EA is not the rule in our lists, and the trade counts will tell you which one is
wrong before the R does.

**Not a contradiction, and worth knowing in advance:** 2025 was a losing year for this cell in our
data (-12.8R across eight pairs) while 2024 was strongly positive (+131.6R). If the tester shows
2025 negative, it is agreeing with us, not disagreeing.

## What I could not do and you should not expect

- I cannot run the tester myself: there is no MT5 here and no FundingPips account. Everything
  above is prepared, not executed.
- Your broker's M1 history probably does not reach back to 2005, so the full-period check of this
  cell is not possible in the tester either. The tester verifies the rule on the years your feed
  holds; the years before that stay unverified on every engine.
- The EA risks a fixed percentage of balance. The cell's trade list is in R, so the conversion
  above is what makes the two comparable. Do not compare the tester's money profit to our R
  total directly.
