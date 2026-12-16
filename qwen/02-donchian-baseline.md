# 2. The Donchian baseline: k=10, 1.5 ATR stop, 2.0 ATR target

**Question answered:** how ATR is computed, whether entry is at the breakout bar's close or the next bar's open, and whether the stop and target distances are fixed at entry.

**Which code this is.** Two implementations exist, written separately, and both are quoted here. `control_plainbreak.py` is implementation A; `plainbreak_b.py` is implementation B. The file header of A describes it as the plain-break control for F2, a Donchian breakout with no level requirement and the same exits and cost. With `k=10`, `a=1.5`, `b=2.0` it is the Donchian baseline the package refers to.

`engine5.py`, the file the reviewer named, is not present in this environment. The Donchian as it exists here is the clean-sweep implementation. No claim is made that it is byte-identical to the earlier engine.

Files quoted:

- `control_plainbreak.py`, sha256 `8d701946c6b6047da43799fec4bc3cebc7f317847e7bbdcae5a801bb5dc1d19b`
- `plainbreak_b.py`, sha256 `206d740023238a613700b153b89811c1c8d610879a18ab68347e7131efac1fbc`
- `f1_a.py` lines 4 to 13, the ATR function A imports, sha256 `b8a65b1a0be582417da3de7363345845d7ffe9d377643780856cc1770651097a`

## 2.1 Implementation A, verbatim

```python
"""Plain-break control for F2: Donchian breakout with no level requirement, same exits and cost.
Isolates whether the level contributes anything beyond a bare breakout."""
import sys, numpy as np, pandas as pd, f1_a
def run(pair,k,a,b,dirn=1,tf='4h',cost_bp=1.06):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values
    atr=f1_a.atr_wilder(h,l,c); N=len(c); trades=[]; i=300
    while i<N-1:
        if np.isnan(atr[i]) or atr[i]<=0: i+=1; continue
        win_h=h[max(0,i-k):i].max(); win_l=l[max(0,i-k):i].min()
        s=0
        if dirn>0 and c[i]>win_h: s=1
        elif dirn<0 and c[i]<win_l: s=-1
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; risk=a*atr[i]; stop=entry-risk*s; tgt=entry+b*atr[i]*s
        done=False
        for j in range(e,N):
            px=None; et=None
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
            if et:
                gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
                trades.append((i,e,0,round(float(entry),6),j,0,round(float(px),6),et,round(float(gross-cost),6))); i=j+1; done=True; break
        if not done: break
    return trades
```

Its entry point, lines 34 to 41:

```python
if __name__=='__main__':
    pair=sys.argv[1]
    for k in [10,20,50]:
        for d in [1,-1]:
            for a,b in [(1.5,2.0),(1.0,3.0)]:
                r=run(pair,k,a,b,d)
                n=len(r); m=sum(r)/n; sd=(sum((v-m)**2 for v in r)/(n-1))**0.5
                print('%-7s k=%2d dir=%+d a=%.1f b=%.1f n=%4d meanR=%+.4f t=%+.2f'%(pair,k,d,a,b,n,m,m/(sd/n**0.5)))
```

## 2.2 The ATR convention

Wilder, not a simple moving average. `control_plainbreak.py` line 7 imports `f1_a.atr_wilder`, which is:

```python
def atr_wilder(h,l,c,n=14):
    n_=len(h); tr=np.empty(n_)
    tr[0]=h[0]-l[0]
    for i in range(1,n_):
        tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(n_,np.nan)
    if n_>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,n_): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
```

Two things to check in it. The seed at line 11 is the mean of true ranges 1 to 14 inclusive, not a simple average of the whole series and not a rolling average. The recursion at line 12 is the Wilder smoothing, `(previous * 13 + TR) / 14`. The true range itself, line 8, includes the gap term `abs(high - previous close)`, so an overnight gap widens the ATR. The first bar uses `high - low` because it has no predecessor.

`plainbreak_b.py` lines 3 to 11 implement the same convention independently, with the same seed and the same recursion. The two agree, which is what the gate requires.

## 2.3 Entry timing: the next bar's open, not the breakout bar's close

Line 12 of `control_plainbreak.py`: `if dirn>0 and c[i]>win_h: s=1`. The breakout is detected on the close of bar `i`.

Line 15: `e=i+1; entry=o[e]`. The entry is the open of the following bar.

There is no look-ahead in either half of that. The level being tested, line 10, is `win_h = h[max(0,i-k):i].max()`, a window that ends at `i-1` and excludes the current bar, so the bar cannot be compared with a high it helped create. And the fill is the next bar's open, which is the first price available after the close that generated the signal.

The same two properties hold in implementation B at lines 18 to 23.

## 2.4 Stop and target fixed at entry

Lines 15 of A and 23 to 24 of B: `risk = a*atr[i]`, `stop = entry - risk*s`, `tgt = entry + b*atr[i]*s`.

The ATR is the signal bar's, `atr[i]`, not the entry bar's and not a later one. Both distances are computed once, before the exit loop starts, from the entry price and that ATR. Nothing inside the loop moves either of them: there is no trailing stop, no time-based widening, no re-anchoring to a new swing. A trade is therefore judged against the geometry it was opened with, which is what makes the R column comparable across trades.

The multipliers are parameters of the run, not constants of the engine: `a` is the stop multiple and `b` the target multiple. The baseline the reviewer asked about is `a=1.5`, `b=2.0`.

## 2.5 Implementation B, verbatim

```python
"""Donchian breakout control, implementation B. Written separately from control_plainbreak.py."""
import sys, pandas as pd
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def run(pair,k,a,b,dirn=1,tf='4h',cost_bp=1.06):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); N=len(c); trades=[]; i=300
    while i<N-1:
        if not atr[i] or atr[i]<=0: i+=1; continue
        lo=max(0,i-k)
        s=0
        if dirn>0 and c[i]>max(h[lo:i]): s=1
        elif dirn<0 and c[i]<min(l[lo:i]): s=-1
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; risk=a*atr[i]
        stop=entry-risk*s; tgt=entry+b*atr[i]*s
        px=None; et=None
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
    return trades
```

## 2.6 Two properties a reader should know before comparing this with a trade log

**The first 300 bars are skipped.** Both implementations start the loop at `i=300`. That is a warm-up for the ATR and for the lookback window; no trade can be generated in the first 300 bars of a series, which on H4 is roughly the first eleven weeks.

**One direction per run.** `dirn` is `+1` for longs only or `-1` for shorts only. The long and short results in the package are separate runs, not one run with both sides. That is why the file names carry an `_L` or an `_S`.

**What implementation A's dump does not carry.** Its trade tuple writes `0` into the datetime positions (line 31), so a dump from A keeps bar indices where a timestamp would be. Implementation B writes real timestamps. The Donchian per-trade record that survives as `results/donch_*.json` holds a date and a net R per trade and nothing else; the script that wrote it is not among the surviving files, and `plainbreak_b.py` is the only Donchian implementation here that returns a date and a net R in the same tuple, so it is the plausible source, but that is a reading and not a record.

