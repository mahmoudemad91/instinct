"""Implementation A: numpy array construction, then a sequential exit engine."""
import numpy as np, pandas as pd, sys
sys.path.insert(0,'/workspace/sr'); from spec import *
def atr_w(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def ctx(pair,tf='4h'):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; N=len(c)
    atr=atr_w(h,l,c)
    day=x.index.normalize(); wk=x.index.to_period('W')
    dh=pd.Series(h,index=day).groupby(level=0).max(); dl=pd.Series(l,index=day).groupby(level=0).min()
    wh=pd.Series(h,index=wk).groupby(level=0).max(); wl=pd.Series(l,index=wk).groupby(level=0).min()
    days=list(dh.index); dpos={d:i for i,d in enumerate(days)}
    weeks=list(wh.index); wpos={w:i for i,w in enumerate(weeks)}
    pdh=np.full(N,np.nan);pdl=np.full(N,np.nan);pwh=np.full(N,np.nan);pwl=np.full(N,np.nan)
    for i in range(N):
        dp=dpos[day[i]]-1; wp=wpos[wk[i]]-1
        if dp>=0: pdh[i]=dh.iloc[dp]; pdl[i]=dl.iloc[dp]
        if wp>=0: pwh[i]=wh.iloc[wp]; pwl[i]=wl.iloc[wp]
    phi=np.full(N,np.nan); plo=np.full(N,np.nan); chi=np.nan; clo=np.nan
    for i in range(PIV_K,N-PIV_K):
        if h[i]==max(h[i-PIV_K:i+PIV_K+1]) and h[i]>max(h[i-PIV_K:i]): chi=h[i]
        if l[i]==min(l[i-PIV_K:i+PIV_K+1]) and l[i]<min(l[i-PIV_K:i]): clo=l[i]
        phi[i+PIV_K]=chi; plo[i+PIV_K]=clo
    for i in range(1,N):
        if np.isnan(phi[i]): phi[i]=phi[i-1]
        if np.isnan(plo[i]): plo[i]=plo[i-1]
    g=GRID[pair]
    return dict(o=o,h=h,l=l,c=c,atr=atr,N=N,pdh=pdh,pdl=pdl,pwh=pwh,pwl=pwl,phi=phi,plo=plo,g=g)
def levels_below(C,t,th,filt=True):
    A=C['atr'][t]; out=[]
    for v in (C['pdl'][t],C['pwl'][t],C['plo'][t]):
        if not np.isnan(v): out.append(v)
    g=C['g']; out.append(lvl_below(C['l'][t],g))
    return [v for v in out if (v<=C['c'][t]+th*A or not filt)]
def levels_above(C,t,th,filt=True):
    A=C['atr'][t]; out=[]
    for v in (C['pdh'][t],C['pwh'][t],C['phi'][t]):
        if not np.isnan(v): out.append(v)
    g=C['g']; out.append(lvl_above(C['h'][t],g))
    return [v for v in out if (v>=C['c'][t]-th*A or not filt)]
def sig(C,t,st,theta,X,N):
    A=C['atr'][t]; th=theta*A
    if np.isnan(A) or A<=0: return 0
    o,h,l,c=C['o'],C['h'],C['l'],C['c']
    if st==33:
        for s in levels_below(C,t,th):
            if abs(l[t]-s)<=th and c[t]>s: return 1
    elif st==34:
        for r in levels_above(C,t,th):
            if abs(h[t]-r)<=th and c[t]<r: return -1
    elif st==35:
        for s in levels_below(C,t,th,False):
            if c[t]<s-th: return -1
    elif st==36:
        for r in levels_above(C,t,th,False):
            if c[t]>r+th: return 1
    elif st==41:
        if not np.isnan(C['pdh'][t]) and c[t]>C['pdh'][t]: return 1
    elif st==42:
        if not np.isnan(C['pdl'][t]) and c[t]<C['pdl'][t]: return -1
    elif st==43:
        if not np.isnan(C['pwh'][t]) and c[t]>C['pwh'][t]: return 1
    elif st==44:
        if not np.isnan(C['pwl'][t]) and c[t]<C['pwl'][t]: return -1
    elif st in (37,38):
        for d,L in ((1,levels_above(C,t,th,False)),(-1,levels_below(C,t,th,False))):
            for v in L:
                brk=None
                for b in range(t-1,max(t-1-X,299),-1):
                    if (c[b]>v+th) if d>0 else (c[b]<v-th): brk=b; break
                if brk is None: continue
                if st==37:
                    touch=(l[t]<=v+th) if d>0 else (h[t]>=v-th)
                    if touch: return d
                else:
                    back=(l[t]<=v+th and c[t]>v) if d>0 else (h[t]>=v-th and c[t]<v)
                    if back: return d
    elif st in (39,40):
        d=1 if st==39 else -1
        if True:
            for v in (levels_below(C,t,th) if d>0 else levels_above(C,t,th)):
                cnt=0; last=-99
                for b in range(max(0,t-TOUCH_LOOKBACK),t+1):
                    hit=(l[b]<=v+th and l[b]>=v-th) if d>0 else (h[b]>=v-th and h[b]<=v+th)
                    if hit and b-last>2: cnt+=1; last=b
                if cnt>=N and ((l[t]<=v+th and c[t]>v) if d>0 else (h[t]>=v-th and c[t]<v)): return d
    elif st==45:
        g=C['g']; lo=lvl_below(l[t],g); hi=lvl_above(h[t],g)
        if l[t]<=lo+th and c[t]>lo+th: return 1
        if h[t]>=hi-th and c[t]<hi-th: return -1
    elif st==46:
        for b in range(max(2,t-40),t-2):
            if l[b]<=l[b+1]<=l[b+2] and h[b+2]<=h[b+1]<=h[b]:
                zlo,zhi=l[b+2],h[b]
                d=0
                for k in range(b+3,t):
                    if c[k]>zhi+A: d=1; break
                    if c[k]<zlo-A: d=-1; break
                if d==0 or t-k>X: continue
                if l[t]<=zhi and h[t]>=zlo: return d
    return 0
def run(pair,st,theta,X,N,tf='4h'):
    C=ctx(pair,tf); o,h,l,c,atr=C['o'],C['h'],C['l'],C['c'],C['atr']; Nbar=C['N']; out=[]
    for t in range(300,Nbar-1):
        d=sig(C,t,st,theta,X,N)
        if not d: continue
        e=t+1; entry=o[e]; risk=A_STOP*atr[t]
        if risk<=0: continue
        stop=entry-risk*d; tgt=entry+B_TGT*atr[t]*d; px=None; et=None; j=e
        while j<Nbar and j<=e+MAXHOLD:
            if d>0:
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
            j+=1
        if px is None:
            if j>=Nbar: continue
            px,et=c[j],'time'
        gross=(px-entry)*d/risk; cost=COST_BP*1e-4*entry/risk
        out.append((t,e,float(entry),j,et,float(px),d,round(float(gross-cost),6)))
    return out
