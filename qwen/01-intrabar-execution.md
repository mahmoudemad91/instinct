# 1. The execution logic: how a stop or target is decided inside a bar

**Question answered:** does the engine check `low <= stop` / `high >= target` inside the bar, or only the close, and where exactly is `cost_bp` applied?

**Which engine this is.** The file named in the request, `engine5.py`, is not present in the environment that holds this programme's sweep. It belongs to the earlier programme audit and lives with a different working set. What is present, and what produced every figure this package quotes for the clean sweep, is the execution engine below: `f1_a.py` for implementation A and `plainbreak_b.py` for implementation B. The rules are the same ones section 1.4 and 1.5 of the package describe. If the reviewer wants `engine5.py` itself, it has to be fetched from the audit working set; this file does not substitute for it, and no claim is made that the two are identical.

Files quoted:

- `f1_a.py`, sha256 `b8a65b1a0be582417da3de7363345845d7ffe9d377643780856cc1770651097a`
- `plainbreak_b.py`, sha256 `206d740023238a613700b153b89811c1c8d610879a18ab68347e7131efac1fbc`

## 1.1 The exit loop, verbatim

`f1_a.py`, lines 63 to 96. This is the whole sequential exit engine: entry, stop and target construction, the bar-by-bar test, and the R arithmetic.

```python
    trades=[]; i=300
    while i<len(c)-1:
        s=sig[i]
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; A=atr[i]
        if arm=='X2':
            p=pat[i]
            if p==2: inv = l[i] if s>0 else h[i]
            elif p==3: inv = l[i-1] if s>0 else h[i-1]
            else: inv = min(l[i-1],l[i]) if s>0 else max(h[i-1],h[i])
            if p==4: inv = min(l[i-2],l[i-1],l[i]) if s>0 else max(h[i-2],h[i-1],h[i])
            stop = inv - cbuf*A if s>0 else inv + cbuf*A
            tgt = entry + b*A*s
        elif s>0: stop=entry-a*A; tgt=entry+b*A
        else:   stop=entry+a*A; tgt=entry-b*A
        risk=abs(entry-stop)
        if risk<=0: i+=1; continue
        exit_i=None; exit_p=None; etype=None
        for j in range(e,len(c)):
            if s>0:
                if o[j]<=stop: exit_i,exit_p,etype=j,o[j],'stop'; break
                if o[j]>=tgt: exit_i,exit_p,etype=j,o[j],'target'; break
                if l[j]<=stop: exit_i,exit_p,etype=j,stop,'stop'; break
                if h[j]>=tgt: exit_i,exit_p,etype=j,tgt,'target'; break
            else:
                if o[j]>=stop: exit_i,exit_p,etype=j,o[j],'stop'; break
                if o[j]<=tgt: exit_i,exit_p,etype=j,o[j],'target'; break
                if h[j]>=stop: exit_i,exit_p,etype=j,stop,'stop'; break
                if l[j]<=tgt: exit_i,exit_p,etype=j,tgt,'target'; break
        if exit_i is None: break
        gross=(exit_p-entry)*s/risk
        cost=cost_bp*1e-4*entry/risk
        trades.append((i,e,idx[e],round(float(entry),6),exit_i,str(idx[exit_i]),round(float(exit_p),6),etype,round(float(gross-cost),6)))
        i=exit_i+1
```

## 1.2 The answer to the question, read off those lines

**Intrabar, not close-only.** Lines 85 and 86 test `l[j] <= stop` and `h[j] >= tgt` for a long, and lines 90 and 91 test `h[j] >= stop` and `l[j] <= tgt` for a short. A stop is hit when the bar's low touches it, not when the bar closes beyond it. A close-only engine would test `c[j]` and would miss every intrabar stop-out; this one does not.

**Gaps are handled first, and separately.** Lines 83 and 84 (and 88, 89 for shorts) test the bar's open before its range. If the bar opens beyond the stop, the fill is the open, not the stop price: `exit_p = o[j]`. That is the gap rule in section 1.7 of the package, and it is why a stopped trade can lose more than one R. Row 4 of the golden sample in file 3 is an example: its net R is about minus 1.57, not minus 1.0, because the bar opened through the stop.

**Order inside a bar is stop first, then target.** For a long the tests run in the order open-versus-stop, open-versus-target, low-versus-stop, high-versus-target. So when a single bar's range contains both the stop and the target, the engine records a stop. That is the conservative choice and it is a known pessimism: the bar's own data cannot say which was touched first, and the engine resolves the ambiguity against the strategy rather than in its favour. This is worth stating plainly because the opposite choice, target first, would inflate the results.

**One position at a time.** The loop advances `i` to the exit bar plus one (line 96), so no second entry is taken while a trade is open. Overlapping signals are skipped rather than stacked, which is why the trade counts are lower than a signal census would suggest.

## 1.3 Where `cost_bp` is applied

`f1_a.py`, lines 93 to 95:

```python
        gross=(exit_p-entry)*s/risk
        cost=cost_bp*1e-4*entry/risk
        trades.append((i,e,idx[e],round(float(entry),6),exit_i,str(idx[exit_i]),round(float(exit_p),6),etype,round(float(gross-cost),6)))
```

Cost is applied **in the R calculation, not to either price**. `gross` is the price move in R units, `(exit - entry) * side / risk`. `cost` is `cost_bp * 1e-4 * entry / risk`: the cost expressed as a fraction of price, converted to R by dividing by the risk distance, so it scales with the size of the position that a fixed R would require. The recorded figure is `gross - cost`.

Three consequences worth naming:

1. Neither the entry price nor the exit price in the record is adjusted. The stored prices are the prices at which the engine says the trade filled. The cost lives entirely in the R column.
2. `cost_bp` is deducted once per trade, and the value used in every run quoted here is the default `cost_bp=1.06` on line 59, which is the round-turn figure from section 1.6. It is not deducted twice, and it is not applied per side.
3. Because the deduction is in R, it is larger in R terms for a tight stop than for a wide one on the same instrument: the same 1.06 bp of notional is a bigger fraction of a smaller risk distance.

## 1.4 The independent implementation, for comparison

`plainbreak_b.py`, lines 26 to 41. Implementation B was written separately from A and is the one the two-implementation gate compares against it.

```python
        for j in range(e,N):
            if s>0:
                if o[j]<=stop: px,et=o[j],'stop'
                elif o[j]>=tgt: px,et=o[j],'target'
                elif l[j]<=stop: px,et=stop,'stop'
                elif h[j]>=tgt: px,et=tgt,'target'
            else:
                if o[j]>=stop: px,et=o[j],'stop'
                elif o[j]<=tgt: px,et=o[j],'target'
                elif h[j]>=stop: px,et=stop,'stop'
                elif l[j]<=tgt: px,et=tgt,'target'
            if et: break
        if px is None: break
        gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((i,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),et,round(float(gross-cost),6)))
        i=j+1
```

The test order is identical, including stop-before-target within a bar. That is what the gate checks: agreement on trade count, entry price per trade and exit type. It does not check the R arithmetic independently, because both implementations share the same formula by construction.

**One difference that matters to a reader of the dumps.** Implementation A's trade tuple stores `0` in the datetime positions (see `control_plainbreak.py` line 31) and keeps the bar indices, while implementation B stores the actual timestamps. The golden sample in file 3 comes from an F1 dump of implementation A and therefore carries real timestamps; a Donchian dump from implementation A would not.

