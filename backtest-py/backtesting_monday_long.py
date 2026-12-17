#!/usr/bin/env python3
"""
Monday long: EURUSD, long only, one position at a time, at most one entry per week.

Rules
-----
* Entry: the first bar of the new trading week (Sunday 17:00 New York open in the
  shipped data), or the close of the Monday bar with --entry monday_close.
* Bracket: stop 30 pips below the entry fill, target 30 pips above it.
* Time exit: if neither barrier is touched, close at the Friday session close
  (default), or at the close of the Nth trading day after the entry day with
  --exit time --hold-days N.
* Size: 1% of equity risked per trade, size = equity * 0.01 / 30 pips.

Costs
-----
The round trip is 1.8 pips by default, split into 0.5 pip per side as `spread`
and 0.4 pip per side as a cash `commission`. backtesting.py applies both twice,
once at entry and once at exit, so 0.5 + 0.4 per side = 1.8 pips round trip.
The spread is a fraction of price anchored at 1.10; the commission is a fixed
price distance per unit, so it does not drift with the price level.
--cost 1.0 and --cost 2.5 rescale both parts proportionally.

Fill mechanics (backtesting.py limitation, stated in the README)
---------------------------------------------------------------
backtesting.py fills a market order at the NEXT bar's open. Entry orders are
therefore placed on the last bar before the week starts, which fills at the true
first bar of the week. Session-close exits are placed one bar before the last bar
of the session, so they fill at that last bar's open: one 5-minute bar before the
close, and never across the weekend gap.

Usage
-----
    python backtesting_monday_long.py
    python backtesting_monday_long.py --data path/to/file.csv --cost 2.5
    python backtesting_monday_long.py --entry monday_close --exit time --hold-days 4
    python backtesting_monday_long.py --sensitivity --plot plot.html --trades-csv trades.csv
"""

from __future__ import annotations

import argparse
import os
import sys
import warnings

os.environ.setdefault("TQDM_DISABLE", "1")

import numpy as np
import pandas as pd

from backtesting import Backtest, Strategy
import backtesting.backtesting as _bt

# Silence the progress bar so the summary prints clean.
_bt._tqdm = lambda iterable=None, **kw: iterable if iterable is not None else iter(())

PIP = 0.0001
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DATA = os.path.join(HERE, "eurusd_5m_2011_2025.csv")
SPREAD_REF_PRICE = 1.10           # anchor for turning pips into a spread fraction
SPREAD_SHARE = 0.5 / 1.8          # 0.5 of the 1.8 pips, per side
COMMISSION_SHARE = 0.4 / 1.8      # 0.4 of the 1.8 pips, per side


# --------------------------------------------------------------------------- data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=[0], index_col=0)
    df.columns = [c.strip().capitalize() for c in df.columns]
    missing = {"Open", "High", "Low", "Close"} - set(df.columns)
    if missing:
        raise SystemExit(f"{path}: missing columns {sorted(missing)}")
    df = df[["Open", "High", "Low", "Close"]].astype(float)
    df = df[~df.index.duplicated(keep="first")].sort_index().dropna()

    idx = df.index
    # Week identity: the Friday that closes the trading week. Sunday 17:00 and the
    # following Monday-Friday bars all map to the same Friday.
    to_friday = (4 - idx.dayofweek) % 7
    df["WeekId"] = (idx + pd.to_timedelta(to_friday, unit="D")).normalize()
    df["NextWeekId"] = df["WeekId"].shift(-1)

    dates = pd.Series(idx.normalize(), index=idx)
    df["DaySeq"] = dates.rank(method="dense").astype(int).to_numpy()
    last_of_day = dates.ne(dates.shift(-1)).to_numpy()
    df["LastBarOfDay"] = last_of_day
    next_last = np.roll(last_of_day, -1)
    next_last[-1] = True
    df["LastBarOfDayNext"] = next_last
    next_dow = np.roll(idx.dayofweek.to_numpy(), -1)
    df["LastBarOfFridayNext"] = next_last & (next_dow == 4)
    df["MondayLastBar"] = last_of_day & (idx.dayofweek.to_numpy() == 0)

    # Price the next market order will fill at: used only to attach the bracket to
    # the actual fill, which is what a broker does at execution.
    df["NextOpen"] = df["Open"].shift(-1).fillna(df["Close"])
    return df


# ----------------------------------------------------------------------- strategy
class MondayLong(Strategy):
    entry_mode = "week_open"      # week_open | monday_close
    exit_mode = "barriers"        # barriers | time
    hold_days = 4
    risk_pct = 0.01
    sl_pips = 30.0
    tp_pips = 30.0
    cost_pips = 1.8
    spread_rate = 0.0             # fraction of price, set per run
    commission_pips = 0.0         # pips per unit per side, set per run

    def init(self):
        self.last_entry_week = None
        self.entry_day = None

    def _enter(self):
        d = self.data
        fill = float(d.NextOpen[-1]) * (1.0 + self.spread_rate)
        stop_dist = self.sl_pips * PIP
        size = int(self.equity * self.risk_pct / stop_dist)
        if size < 1:
            return
        # A limit at the next open: it always fills there, and it lets the bracket
        # sit either side of the fill even when the week opens beyond a 30 pip gap.
        self.buy(size=size, limit=fill, sl=fill - stop_dist, tp=fill + self.tp_pips * PIP,
                 tag="monday_long")
        self.last_entry_week = d.NextWeekId[-1]
        self.entry_day = int(d.DaySeq[-1])

    def next(self):
        d = self.data

        if self.position:
            if self.exit_mode == "time":
                if d.LastBarOfDayNext[-1] and (int(d.DaySeq[-1]) - self.entry_day) >= self.hold_days:
                    self.position.close()
            elif d.LastBarOfFridayNext[-1]:
                self.position.close()
            return

        if self.entry_mode == "week_open":
            if d.NextWeekId[-1] != d.WeekId[-1] and d.NextWeekId[-1] != self.last_entry_week:
                self._enter()
        elif self.entry_mode == "monday_close":
            if d.MondayLastBar[-1] and d.NextWeekId[-1] != self.last_entry_week:
                self._enter()


# ------------------------------------------------------------------------ metrics
def trade_table(stats, cost_pips: float) -> pd.DataFrame:
    t = stats._trades.copy()
    if len(t) == 0:
        return pd.DataFrame(columns=["entry_time", "exit_time", "entry", "exit", "size",
                                     "pips_net", "pips_gross", "R_net", "R_gross",
                                     "hours", "exit_reason", "pnl"])
    size = t["Size"].to_numpy()
    entry = t["EntryPrice"].to_numpy()
    exit_ = t["ExitPrice"].to_numpy()
    sl_pips = np.abs(entry - t["SL"].to_numpy()) / PIP
    sl_pips = np.where(sl_pips > 0, sl_pips, 30.0)
    pnl = t["PnL"].to_numpy()                       # net of commission; spread is in the prices
    pips_net = pnl / (np.abs(size) * PIP)
    out = pd.DataFrame({
        "entry_time": t["EntryTime"].to_numpy(),
        "exit_time": t["ExitTime"].to_numpy(),
        "entry": entry,
        "exit": exit_,
        "size": size,
        "pnl": pnl,
        "pips_net": pips_net,
        "pips_gross": pips_net + cost_pips,
        "R_net": pips_net / sl_pips,
        "R_gross": (pips_net + cost_pips) / sl_pips,
        "hours": (t["ExitTime"] - t["EntryTime"]).dt.total_seconds().to_numpy() / 3600.0,
    })
    tp = t["TP"].to_numpy()
    sl = t["SL"].to_numpy()
    out["exit_reason"] = np.where(exit_ <= sl + 1e-9, "stop",
                                  np.where(exit_ >= tp - 1e-9, "target", "time"))
    return out


def challenge(trades: pd.DataFrame, risk: float = 0.01,
              p1: float = 0.08, p2: float = 0.05, floor: float = 0.10) -> dict:
    """Two-phase 8% then 5% evaluation, static 10% floor, 1% risk per trade,
    started at every possible trade index."""
    r = trades["R_net"].to_numpy()
    n = len(r)
    p1_pass = np.zeros(n, dtype=bool)
    p2_pass = np.zeros(n, dtype=bool)
    for start in range(n):
        eq, hit = 1.0, False
        for j in range(start, n):
            eq *= (1.0 + risk * r[j])
            if eq <= 1.0 - floor:
                break
            if eq >= 1.0 + p1:
                hit = True
                break
        if not hit:
            continue
        p1_pass[start] = True
        eq2, lo2, hi2 = eq, eq * (1.0 - floor), eq * (1.0 + p2)
        for k in range(j + 1, n):
            eq2 *= (1.0 + risk * r[k])
            if eq2 <= lo2:
                break
            if eq2 >= hi2:
                p2_pass[start] = True
                break
    return {"starts": n, "phase1": int(p1_pass.sum()), "phase2": int(p2_pass.sum()),
            "phase1_rate": p1_pass.sum() / n if n else np.nan,
            "phase2_given_phase1": p2_pass.sum() / p1_pass.sum() if p1_pass.sum() else np.nan,
            "joint": p2_pass.sum() / n if n else np.nan}


# -------------------------------------------------------------------------- report
def run_once(df: pd.DataFrame, cost_pips: float, args):
    spread_rate = (cost_pips * SPREAD_SHARE * PIP) / SPREAD_REF_PRICE
    commission_pips = cost_pips * COMMISSION_SHARE

    def commission_func(order_size, price):
        return abs(order_size) * commission_pips * PIP

    bt = Backtest(df, MondayLong, cash=args.cash, spread=spread_rate, margin=0.01,
                  commission=commission_func, exclusive_orders=True, finalize_trades=True)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        stats = bt.run(entry_mode=args.entry, exit_mode=args.exit, hold_days=args.hold_days,
                       cost_pips=cost_pips, spread_rate=spread_rate,
                       commission_pips=commission_pips)
    deferred = sum("contingent SL/TP" in str(w.message) for w in caught)
    return bt, stats, trade_table(stats, cost_pips), deferred


def main(argv=None):
    ap = argparse.ArgumentParser(description="Backtest the EURUSD Monday long strategy.")
    ap.add_argument("--data", default=DEFAULT_DATA, help="CSV of OHLC bars (default: shipped file)")
    ap.add_argument("--entry", default="week_open", choices=["week_open", "monday_close"])
    ap.add_argument("--exit", default="barriers", choices=["barriers", "time"])
    ap.add_argument("--hold-days", type=int, default=4)
    ap.add_argument("--cost", type=float, default=1.8, help="round-trip cost in pips")
    ap.add_argument("--cash", type=float, default=10_000.0)
    ap.add_argument("--sensitivity", action="store_true", help="also run 1.0 and 2.5 pips")
    ap.add_argument("--trades-csv", default=None, help="write the trade-by-trade CSV here")
    ap.add_argument("--plot", default=None, help="write an HTML plot to this path")
    args = ap.parse_args(argv)

    if not os.path.exists(args.data):
        raise SystemExit(f"data file not found: {args.data}")

    df = load_data(args.data)
    step = pd.Series(df.index).diff().dropna().median()
    years = (df.index[-1] - df.index[0]).days / 365.25
    weeks = int((df["NextWeekId"] != df["WeekId"]).sum())

    print("=" * 74)
    print("Monday long - EURUSD, long only, one entry per week")
    print("=" * 74)
    print(f"data file        : {os.path.basename(args.data)}")
    print(f"bar size         : {step} (median bar spacing)")
    print(f"date range       : {df.index[0]:%Y-%m-%d %H:%M} to {df.index[-1]:%Y-%m-%d %H:%M} "
          f"({years:.1f} years)")
    print(f"rows             : {len(df):,}   trading weeks: {weeks:,}")
    print(f"entry / exit     : {args.entry} / {args.exit}"
          + (f" (hold {args.hold_days} daily bars)" if args.exit == "time" else ""))
    print(f"cost             : {args.cost:.1f} pips round trip = spread "
          f"{args.cost * SPREAD_SHARE:.2f} pip/side + commission "
          f"{args.cost * COMMISSION_SHARE:.2f} pip/side")

    bt, stats, trades, deferred = run_once(df, args.cost, args)
    n = len(trades)
    print("-" * 74)
    print(f"trades                   : {n}")
    if n:
        wins = trades["pips_net"] > 0
        print(f"win rate                 : {wins.mean() * 100:.1f}%  ({int(wins.sum())} wins)")
        print(f"avg R per trade (gross)  : {trades['R_gross'].mean():+.3f}")
        print(f"avg R per trade (net)    : {trades['R_net'].mean():+.3f}")
        print(f"avg pips per trade (gross): {trades['pips_gross'].mean():+.2f}")
        print(f"avg pips per trade (net) : {trades['pips_net'].mean():+.2f}")
        print(f"avg holding period       : {trades['hours'].mean():.1f} hours "
              f"({trades['hours'].mean() / 24:.2f} days)")
        reasons = trades["exit_reason"].value_counts()
        print("exit reasons             : " + ", ".join(
            f"{k} {v} ({v / n * 100:.1f}%)" for k, v in reasons.items()))
    print(f"final equity             : {stats['Equity Final [$]']:,.2f} "
          f"({stats['Return [%]']:+.2f}%)")
    print(f"max drawdown             : {stats['Max. Drawdown [%]']:.2f}%")
    print(f"buy & hold return        : {stats['Buy & Hold Return [%]']:+.2f}%")
    if deferred:
        print(f"same-bar barrier deferrals: {deferred} trade(s) opened on a gap where the stop "
              f"and target sat in the entry bar; backtesting.py moved them to the next bar")

    if n:
        ch = challenge(trades, risk=MondayLong.risk_pct)
        print("-" * 74)
        print("two-phase challenge (8% then 5%, static 10% floor, 1% risk)")
        print(f"starting indices         : {ch['starts']}")
        print(f"phase 1 pass             : {ch['phase1_rate'] * 100:.1f}%")
        print(f"phase 2 given phase 1    : {ch['phase2_given_phase1'] * 100:.1f}%")
        print(f"joint pass               : {ch['joint'] * 100:.1f}%")

    if args.sensitivity:
        print("-" * 74)
        print("cost sensitivity")
        print(f"{'cost (pips)':>12}{'trades':>8}{'win %':>8}{'pips/trade':>12}"
              f"{'R net':>8}{'final equity':>15}{'joint pass':>12}")
        for c in (1.0, 1.8, 2.5):
            _, st, tr, _ = run_once(df, c, args)
            if len(tr):
                ch = challenge(tr, risk=MondayLong.risk_pct)
                print(f"{c:>12.1f}{len(tr):>8}{(tr['pips_net'] > 0).mean() * 100:>7.1f}%"
                      f"{tr['pips_net'].mean():>+12.2f}{tr['R_net'].mean():>+8.3f}"
                      f"{st['Equity Final [$]']:>15,.0f}{ch['joint'] * 100:>11.1f}%")

    if args.trades_csv:
        trades.to_csv(args.trades_csv, index=False, float_format="%.5f")
        print(f"trade log written to     : {args.trades_csv}")

    if args.plot:
        bt.plot(filename=args.plot, open_browser=False, resample=False)
        print(f"plot written to          : {args.plot} "
              f"({os.path.getsize(args.plot) / 1e6:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
