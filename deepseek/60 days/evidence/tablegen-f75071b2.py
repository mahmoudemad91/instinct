"""Build table.md from out/results.json. FX-HORIZON-COST-2026-12-17."""
import json
r=json.load(open('out/results.json'))
HZ=['M15','H1','H4','D1']
P=['EURUSD','GBPUSD']
L=[]
L.append("# Tables: gross edge versus cost by horizon (FX-HORIZON-COST-2026-12-17)\n")
L.append("All figures in R (multiples of the 1x ATR stop). Full sample 2003-2025; in-sample 2003-2016; hold-out 2017-2025.\n")
L.append("Cost in R = round-turn transaction cost (EURUSD 3.5 pips, GBPUSD 4.0 pips) divided by the trade's own ATR(14).\n")
L.append("## Table 1. The ratio itself: ATR, cost in R, and the break-even hurdle\n")
L.append("| pair | horizon | median ATR (pips) | mean ATR (pips) | cost in R (mean) | cost in R (median) | hurdle as x M15 | trades | trades/yr |")
L.append("|---|---|---|---|---|---|---|---|---|")
for p in P:
    base=r[f'{p}_M15']['full']['cost']
    for hz in HZ:
        c=r[f'{p}_{hz}']
        L.append(f"| {p} | {hz} | {c['atr_pips_med']:.1f} | {c['atr_pips_mean']:.1f} | {c['full']['cost']:.4f} | {c['full']['cost_med']:.4f} | {c['full']['cost']/base:.3f} | {c['trades']:,} | {c['trades']/23:,.0f} |")
L.append("")
L.append("Cost in R is transaction cost plus swap. Swap applies only at D1 (0.4 pip adverse per night), so the D1 column is 0.0435 EURUSD and 0.0379 GBPUSD of which 0.0045 and 0.0034 is swap; transaction-only cost at D1 is 0.0390 and 0.0345. The M15, H1 and H4 columns contain no swap, because a bar-anchored holding window never contains the 17:00 New York rollover.")
L.append("")
L.append("## Table 2. Full sample 2003-2025, gross and net per trade\n")
L.append("| pair | horizon | trades | win % | gross R | sd(R) | t | t Newey-West(1) | cost R | net R | t(net) |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for p in P:
    for hz in HZ:
        s=r[f'{p}_{hz}']['full']
        L.append(f"| {p} | {hz} | {s['n']:,} | {s['win']*100:.1f} | {s['gross']:+.4f} | {s['sd']:.3f} | {s['t']:+.2f} | {s['t_nw']:+.2f} | {s['cost']:.4f} | {s['net']:+.4f} | {s['t_net']:+.1f} |")
L.append("")
L.append("## Table 3. In-sample (2003-2016) and hold-out (2017-2025)\n")
L.append("| pair | horizon | IS n | IS gross | IS cost | IS net | OOS n | OOS gross | OOS cost | OOS net | OOS t |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for p in P:
    for hz in HZ:
        c=r[f'{p}_{hz}']; i=c['is']; o=c['oos']
        L.append(f"| {p} | {hz} | {i['n']:,} | {i['gross']:+.4f} | {i['cost']:.4f} | {i['net']:+.4f} | {o['n']:,} | {o['gross']:+.4f} | {o['cost']:.4f} | {o['net']:+.4f} | {o['t']:+.2f} |")
L.append("")
L.append("## Table 4. How the trades end\n")
L.append("| pair | horizon | time exit % | stop % | target % |")
L.append("|---|---|---|---|---|")
for p in P:
    for hz in HZ:
        c=r[f'{p}_{hz}']
        L.append(f"| {p} | {hz} | {c['exit_time']*100:.1f} | {c['exit_stop']*100:.1f} | {c['exit_target']*100:.1f} |")
L.append("")
L.append("## Table 5. The registered bar, scored\n")
L.append("Bar: mean gross R > mean cost R on BOTH instruments (full sample), t(gross R) >= 2.0 on BOTH instruments (full sample), and mean net R > 0 on BOTH instruments (hold-out).\n")
L.append("| horizon | gross>cost EURUSD | gross>cost GBPUSD | t>=2 EURUSD | t>=2 GBPUSD | OOS net>0 EURUSD | OOS net>0 GBPUSD | tradeable |")
L.append("|---|---|---|---|---|---|---|---|")
for hz in HZ:
    e=r[f'EURUSD_{hz}']; g=r[f'GBPUSD_{hz}']
    a=e['full']['gross']>e['full']['cost']; b=g['full']['gross']>g['full']['cost']
    c=e['full']['t']>=2; d=g['full']['t']>=2
    f=e['oos']['net']>0; h=g['oos']['net']>0
    ok = a and b and c and d and f and h
    yn=lambda x: "yes" if x else "no"
    L.append(f"| {hz} | {yn(a)} | {yn(b)} | {yn(c)} | {yn(d)} | {yn(f)} | {yn(h)} | {'YES' if ok else 'no'} |")
L.append("")
open('table.md','w').write("\n".join(L))
print("\n".join(L))
