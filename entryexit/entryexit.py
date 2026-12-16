"""Conditional entry and trailing exit, per PREREG-ENTRY-EXIT.md. NOT YET VALIDATED: see the audit list at the end.

Every decision the frozen text leaves open is fixed in the constants below and recorded in the preregistration.
Nothing here is tuned: the values are the preregistered ones, run once.
"""
import sys, math, json
import numpy as np, pandas as pd

A_STOP=1.5          # baseline ATR stop multiple (the best cell's a), 4-hour ATR at entry
B_TGT=1.0           # baseline target multiple, used only in experiment A
RV_WIN=20           # sessions for realised volatility
RV_PCTL=0.20        # 20th percentile
MA_WIN=50           # daily moving average
MA_SLOPE=20         # slope window on the moving average
BRK_WIN=20          # 30-minute breakout window
TR_MULT=1.5         # expansion: true range over 1.5 times the median of the prior 20
RETEST_BARS=6       # bars allowed for the retest
TRAIL_ATR=3.0       # trailing distance once +1R is reached
MAX_HOLD_4H=40      # operational safeguard only
COST_BP={'EURUSD':0.20,'USDJPY':0.26,'GBPUSD':0.33,'USDCAD':0.31,'AUDUSD':0.37,'USDCHF':0.70,
         'EURJPY':0.55,'GBPJPY':1.00,'XAUUSD':0.66,'NSXUSD':0.38}
FLAT=1.06

def atr_wilder(h,l,c,n=14):
    n_=len(h); tr=np.empty(n_); tr[0]=h[0]-l[0]
    for i in range(1,n_): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(n_,np.nan)
    if n_>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,n_): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a

def daily_state(pair):
    """Point-in-time daily compression and alignment, one row per calendar day."""
    x=pd.read_pickle('/workspace/data/bars_v2/%s_4h.pkl'%pair)
    d=x.groupby(x.index.normalize()).agg({'o':'first','h':'max','l':'min','c':'last'})
    r=d['c'].pct_change()
    rv=r.rolling(RV_WIN).std()*math.sqrt(252)
    pctl=pd.Series(np.nan,index=rv.index)
    hist=[]
    for i,(ts,v) in enumerate(rv.items()):
        if len(hist)>=250 and not np.isnan(v):
            pctl.iloc[i]=float(np.mean(np.array(hist)<=v))
        if not np.isnan(v): hist.append(v)
    ma=d['c'].rolling(MA_WIN).mean()
    slope=ma-ma.shift(MA_SLOPE)
    out=pd.DataFrame({'compress':pctl<RV_PCTL,'up':(d['c']>ma)&(slope>0),'down':(d['c']<ma)&(slope<0)})
    out.index=pd.DatetimeIndex(out.index).normalize()
    return out

def run(pair, experiment='A', invalidate=False):
    x30=pd.read_pickle('/workspace/data/bars_v2/%s_30min.pkl'%pair)
    o=x30['o'].values; h=x30['h'].values; l=x30['l'].values; c=x30['c'].values; idx=x30.index
    n=len(c)
    tr=np.empty(n); tr[0]=h[0]-l[0]
    for i in range(1,n): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    prior_hi=pd.Series(h).rolling(BRK_WIN).max().shift(1).values
    prior_lo=pd.Series(l).rolling(BRK_WIN).min().shift(1).values
    med_tr=pd.Series(tr).rolling(BRK_WIN).median().shift(1).values
    x4=pd.read_pickle('/workspace/data/bars_v2/%s_4h.pkl'%pair)
    st=daily_state(pair)
    # POINT-IN-TIME: day D's compression and alignment are only known when day D closes, so the state that governs an
    # intraday entry on day D is the state from day D-1. Without this shift the filter would see the day's own close.
    st=st.shift(1)
    day=pd.DatetimeIndex(idx).normalize()
    comp=st['compress'].reindex(day).values; up=st['up'].reindex(day).values; dn=st['down'].reindex(day).values
    comp_i=pd.Series(comp).ffill().fillna(False).values; up_i=pd.Series(up).ffill().fillna(False).values; dn_i=pd.Series(dn).ffill().fillna(False).values
    is4h=pd.DatetimeIndex(idx).isin(x4.index)
    atr4=pd.Series(atr_wilder(x4['h'].values,x4['l'].values,x4['c'].values),index=x4.index)
    trades=[]; i=BRK_WIN+1
    while i<n-2:
        if np.isnan(prior_hi[i]) or np.isnan(med_tr[i]) or not comp[i]: i+=1; continue
        long = (c[i]>prior_hi[i]) and (tr[i]>TR_MULT*med_tr[i]) and up[i]
        short= (c[i]<prior_lo[i]) and (tr[i]>TR_MULT*med_tr[i]) and dn[i]
        if not (long or short): i+=1; continue
        level = prior_hi[i] if long else prior_lo[i]
        hold=None
        for k in range(i+1, min(i+1+RETEST_BARS, n)):
            if long and l[k]<=level and c[k]>level: hold=k; break
            if short and h[k]>=level and c[k]<level: hold=k; break
        if hold is None: i+=1; continue
        e=hold+1
        if e>=n: break
        A=float(atr4.asof(idx[e]))
        if not np.isfinite(A) or A<=0: i+=1; continue
        entry=o[e]; s=1 if long else -1
        stop=entry-A_STOP*A*s if s>0 else entry+A_STOP*A
        risk=abs(entry-stop)
        if risk<=0: i+=1; continue
        tgt=entry+B_TGT*A*s
        exit_i=None; exit_p=None; etype=None
        best=entry; armed=False
        # 4-hour close series for the trailing rule
        c4=x4['c']
        for j in range(e,n):
            # EVENT INVALIDATION: the premise is compression plus directional alignment. It is re-checked on the
            # completed daily state at each four-hour boundary, and the position is closed at the next bar's open when
            # it no longer holds. The ATR stop stays as a disaster stop, because R has to be defined for sizing; it is
            # not the exit.
            if invalidate and is4h[j]:
                alive = (comp_i[j-1] if j>=1 else False) and ((up_i[j-1] if s>0 else dn_i[j-1]) if j>=1 else False)
                if not alive:
                    exit_i,exit_p,etype=j,o[j],'premise'; break
            if s>0:
                if l[j]<=stop: exit_i,exit_p,etype=j,min(o[j],stop),'stop'; break
                if experiment=='A' and h[j]>=tgt: exit_i,exit_p,etype=j,max(o[j],tgt),'target'; break
                if is4h[j]: best=max(best,h[j])
                if experiment in ('B','C') and best-entry>=risk: armed=True
                if armed and is4h[j]:
                    ts=max(stop, best-TRAIL_ATR*A)
                    if ts>stop: stop=ts
            else:
                if h[j]>=stop: exit_i,exit_p,etype=j,max(o[j],stop),'stop'; break
                if experiment=='A' and l[j]<=tgt: exit_i,exit_p,etype=j,min(o[j],tgt),'target'; break
                if is4h[j]: best=min(best,l[j])
                if entry-best>=risk: armed=True
                if armed and is4h[j]:
                    ts=min(stop, best+TRAIL_ATR*A)
                    if ts<stop: stop=ts
            if experiment in ('B','C') and (j-e)>=MAX_HOLD_4H*8:
                exit_i,exit_p,etype=j,o[j],'time'; break
        if exit_i is None: break
        gross=(exit_p-entry)*s/risk
        cost=COST_BP.get(pair,FLAT)*1e-4*entry/risk
        trades.append(dict(entry_ts=str(idx[e]),dir=int(s),gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost),reason=etype))
        i=exit_i+1
    return trades

if __name__=='__main__':
    pair=sys.argv[1]; exp=sys.argv[2] if len(sys.argv)>2 else 'A'
    t=run(pair,exp)
    g=np.array([r['gross_r'] for r in t]); nn=np.array([r['net_r'] for r in t])
    print('%s exp %s trades %d gross mean %.4f net mean %.4f'%(pair,exp,len(t),g.mean() if len(g) else 0,nn.mean() if len(nn) else 0))
