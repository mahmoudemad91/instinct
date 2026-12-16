"""F2 impl A, INSTRUMENTED COPY of the frozen f2_a.py. Two declared changes: run() also appends a full trade record to `book`,
and it reads the rebuilt UTC panels in data/bars_v2. The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F2 impl A: support/resistance levels. Array construction, then sequential exit engine."""
import sys, numpy as np, pandas as pd
GRID={'EURUSD':0.0100,'GBPUSD':0.0100,'USDJPY':1.00,'XAUUSD':25.00,'NSXUSD':250.00}
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
import functools
@functools.lru_cache(maxsize=8)
def _levels(pair,tf):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf)); return levels(x,pair)
def levels(x,pair):
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values
    day=x.index.normalize(); wk=x.index.to_period('W')
    dh=pd.Series(h,index=day).groupby(level=0).max(); dl=pd.Series(l,index=day).groupby(level=0).min()
    wh=pd.Series(h,index=wk).groupby(level=0).max(); wl=pd.Series(l,index=wk).groupby(level=0).min()
    N=len(h); dhp=np.full(N,np.nan); dlp=np.full(N,np.nan); whp=np.full(N,np.nan); wlp=np.full(N,np.nan)
    days=list(dh.index); dpos={d:i for i,d in enumerate(days)}
    weeks=list(wh.index); wpos={w:i for i,w in enumerate(weeks)}
    for i in range(N):
        dp=dpos[day[i]]-1; wp=wpos[wk[i]]-1
        if dp>=0: dhp[i]=dh.iloc[dp]; dlp[i]=dl.iloc[dp]
        if wp>=0: whp[i]=wh.iloc[wp]; wlp[i]=wl.iloc[wp]
    # pivots, same rule as F1 amendment, usable from p+2
    plo=np.full(N,np.nan); phi=np.full(N,np.nan); cur_lo=np.nan; cur_hi=np.nan
    for i in range(2,N-2):
        if l[i]==min(l[i-2:i+3]) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3]): cur_lo=l[i]
        if h[i]==max(h[i-2:i+3]) and h[i]>max(h[i-2:i]) and h[i]>=max(h[i+1:i+3]): cur_hi=h[i]
        plo[i+2]=cur_lo; phi[i+2]=cur_hi
    for i in range(1,N):
        if np.isnan(plo[i]): plo[i]=plo[i-1]
        if np.isnan(phi[i]): phi[i]=phi[i-1]
    g=GRID[pair]
    rb=np.floor(l/g+1e-9)*g; ra=np.floor(h/g+1e-9)*g+g
    return dhp,dlp,whp,wlp,plo,phi,rb,ra
def signal(t,o,h,l,c,atr,theta,mode,L):
    dhp,dlp,whp,wlp,plo,phi,rb,ra=L
    A=atr[t]; band=theta*A
    sup=[(dlp[t],0),(wlp[t],1),(plo[t],3),(rb[t],4)]
    res=[(dhp[t],0),(whp[t],1),(phi[t],3),(ra[t],4)]
    sup=[(v,k) for v,k in sup if not np.isnan(v)]
    res=[(v,k) for v,k in res if not np.isnan(v)]
    if mode=='S':   # rejection
        sup=[(v,k) for v,k in sup if v<c[t]]; res=[(v,k) for v,k in res if v>c[t]]
        cand=[(v,k) for v,k in sup if l[t]<=v+band and c[t]>=v+band]
        cand.sort(key=lambda z:(-z[0],z[1]))
        if cand: return 1,cand[0][0]
        cand=[(v,k) for v,k in res if h[t]>=v-band and c[t]<=v-band]
        cand.sort(key=lambda z:(z[0],z[1]))
        if cand: return -1,cand[0][0]
        return 0,0
    else:           # break: level must sit above the prior close, close must clear it
        cand=[(v,k) for v,k in res if v>c[t-1] and c[t]>=v+band]
        cand.sort(key=lambda z:(z[0],z[1]))
        if cand: return 1,cand[0][0]
        cand=[(v,k) for v,k in sup if v<c[t-1] and c[t]<=v-band]
        cand.sort(key=lambda z:(-z[0],z[1]))
        if cand: return -1,cand[0][0]
        return 0,0
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='S',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); L=_levels(pair,tf)
    trades=[]; i=300
    while i<len(c)-1:
        if np.isnan(atr[i]) or atr[i]<=0: i+=1; continue
        s,lev=signal(i,o,h,l,c,atr,theta,mode,L)
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; A=atr[i]
        if arm=='X2':
            stop=lev-cbuf*A if s>0 else lev+cbuf*A
            risk=abs(entry-stop)
            tgt=entry+b*A*s
        else:
            risk=a*A; stop=entry-risk*s; tgt=entry+b*A*s
        if risk<=0: i+=1; continue
        done=False
        for j in range(e,len(c)):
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
                trades.append((i,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),et,round(float(gross-cost),6)))
                if book is not None:
                    book.append(dict(sig_bar=int(i),entry_bar=int(e),entry_ts=str(idx[e]),direction=int(s),
                                     entry_px=float(entry),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(px),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost)))
                i=j+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'S'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    t=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in t)/len(t) if t else None
    print(pair,mode,arm,theta,a,b,'n=',len(t),'meanR=',round(m,4) if m else None)
