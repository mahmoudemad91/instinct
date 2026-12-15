# MT5 history export and parser

Two files, run in this order.

## 1. export_mt5_deals.mq5

Put it in `MQL5/Scripts/`, compile in MetaEditor, run it once from the Navigator on the
account you want. It writes TWO files into the terminal's COMMON folder
(`...\Terminal\Common\Files\`), and prints the full path of each at the end so you do not
have to hunt:

    mt5_history_deals.csv    one row per DEAL, with position_id on every row
    mt5_history_orders.csv   one row per ORDER, which is where the stop loss lives

Before running, raise **Tools > Options > Charts > Max bars in history** to the maximum.
If it is low the terminal keeps less history and the export is silently truncated while
looking complete. The script prints the current value at the top of the Experts log.

If it exports nothing it says so and writes NO file, deliberately, so an empty export
cannot be mistaken for a good one. The usual cause is an empty history cache: open the
Account History tab, scroll to the very top, right-click, choose "All history", run again.

## 2. parse_mt5_deals.py

    python3 parse_mt5_deals.py --deals mt5_history_deals.csv \
                               --orders mt5_history_orders.csv \
                               --out positions.csv

Needs pandas and numpy. Options:

    --fallback population|parent|none   denominator for trades with no stop (default population)
    --server-offset-min N               override the UTC shift in minutes
    --out FILE                          write the position table

It prints the reconstruction, the R-denominator availability breakdown, and any flags.

## Two things that are not obvious

**Deal history has no stop loss.** MT5 records SL on the ORDER, not the deal. That is why
there is a second file. Without it no trade has a real risk denominator and every R is a
population guess. The parser warns loudly if you forget it.

**R needs a denominator that is not the realised loss.** If you use the position's own
realised loss for losers, every loser scores exactly -1.0000R and every winner scores
nothing. That is implemented as `--fallback parent` so you can see it, and it is not
recommended. Use `sl` rows for real analysis.

## What to check on the real export

1. The two printed file paths, and that the Experts log shows a non-zero deal count.
2. The "R DENOMINATOR AVAILABILITY" block. This is the number that decides whether the
   record is usable at all: it is the share of your closed trades that carry a stop loss.
3. Position counts against the MT5 Account History tab, filtered to the same period.
4. One trade you remember, checked against the reconstructed entry VWAP, exit VWAP and
   net money. If those match, the grouping is right.
