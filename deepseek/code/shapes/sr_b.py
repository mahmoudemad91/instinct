"""Implementation B: written separately from A. Plain lists, dict-based calendar grouping,
event scan per bar. Same declared spec, different construction."""
import numpy as np, pandas as pd, sys
sys.path.insert(0,'/workspace/sr'); from spec import *
def atr_b(h,l,c,n=14):
    out=[None]*len(c); seed=[]
    for i in range(len(c)):
        if i==0: tr=h[0]-l[0]
        else: tr=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: out[i]=sum(seed[1:])/n
        else: out[i]=(out[i-1]*(n-1)+tr)/n
    return out
def build(pair,tf='4h'):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=list(x.index)
    A=atr_b(h,l,c)
    dh={};dl={};wh={};wl={}
    for i,d in enumerate(idx):
        k=d.date(); wk=(d.isocalendar()[0],d.isocalendar()[1])
        dh[k]=max(dh.get(k,-1e18),h[i]); dl[k]=min(dl.get(k,1e18),l[i])
        wh[wk]=max(wh.get(wk,-1e18),h[i]); wl[wk]=min(wl.get(wk,1e18),l[i])
    keys=[d.date() for d in idx]; wkeys=[(d.isocalendar()[0],d.isocalendar()[1]) for d in idx]
    ukeys=sorted(set(keys)); uw=sorted(set(wkeys))
    pdh=[None]*len(c);pdl=[None]*len(c);pwh=[None]*len(c);pwl=[None]*len(c)
    for i in range(len(c)):
        j=ukeys.index(keys[i])
        if j>0: pdh[i]=dh[ukeys[j-1]]; pdl[i]=dl[ukeys[j-1]]
        jw=uw.index(wkeys[i])
        if jw>0: pwh[i]=wh[uw[jw-1]]; pwl[i]=wl[uw[jw-1]]
    phi=[None]*len(c); plo=[None]*len(c); ch=None; cl=None
    for i in range(len(c)):
        if PIV_K<=i<len(c)-PIV_K:
            if h[i]==max(h[i-PIV_K:i+PIV_K+1]) and h[i]>max(h[i-PIV_K:i]): ch=h[i]
            if l[i]==min(l[i-PIV_K:i+PIV_K+1]) and l[i]<min(l[i-PIV_K:i]): cl=l[i]
        phi[i]=phi[i-1] if i else None
        plo[i]=plo[i-1] if i else None
        if PIV_K<=i-PIV_K<len(c)-PIV_K:
            j=i-PIV_K
            if h[j]==max(h[j-PIV_K:j+PIV_K+1]) and h[j]>max(h[j-PIV_K:j]): phi[i]=h[j]
            if l[j]==min(l[j-PIV_K:j+PIV_K+1]) and l[j]<min(l[j-PIV_K:j]): plo[i]=l[j]
        ch,cl=ch,cl
    return dict(o=o,h=h,l=l,c=c,atr=A,n=len(c),pdh=pdh,pdl=pdl,pwh=pwh,pwl=pwl,phi=phi,plo=plo,g=GRID[pair])
def lv(C,t,th,side,filt=True):
    A=C['atr'][t]; g=C['g']; res=[]
    if side>0:
        for v in (C['pdh'][t],C['pwh'][t],C['phi'][t]):
            if v is not None: res.append(v)
        res.append(lvl_above(C['h'][t],g))
        if filt: res=[v for v in res if v>=C['c'][t]-th*A]
    else:
        for v in (C['pdl'][t],C['pwl'][t],C['plo'][t]):
            if v is not None: res.append(v)
        res.append(lvl_below(C['l'][t],g))
        if filt: res=[v for v in res if v<=C['c'][t]+th*A]
    return res
def fire(C,t,st,theta,X,N):
    A=C['atr'][t]
    if not A or A<=0: return 0
    th=theta*A; o,h,l,c=C['o'],C['h'],C['l'],C['c']
    if st==33:
        for s in lv(C,t,th,-1):
            if l[t]-th<=s<=l[t]+th and c[t]>s: return 1
    if st==34:
        for r in lv(C,t,th,1):
            if h[t]-th<=r<=h[t]+th and c[t]<r: return -1
    if st==35:
        for s in lv(C,t,th,-1,False):
            if c[t]<s-th: return -1
    if st==36:
        for r in lv(C,t,th,1,False):
            if c[t]>r+th: return 1
    if st in (37,38):
        for d in (1,-1):
            for v in lv(C,t,th,d,False):
                broken=False
                for b in range(t-1,max(299,t-1-X),-1):
                    if d>0 and c[b]>v+th: broken=True; break
                    if d<0 and c[b]<v-th: broken=True; break
                if not broken: continue
                if d>0:
                    touch=l[t]<=v+th
                    ok=touch if st==37 else (touch and c[t]>v)
                else:
                    touch=h[t]>=v-th
                    ok=touch if st==37 else (touch and c[t]<v)
                if ok: return d
    if st in (39,40):
        d=1 if st==39 else -1
        for v in lv(C,t,th,-1 if d>0 else 1):
            cnt=0; last=-99
            for b in range(max(0,t-TOUCH_LOOKBACK),t+1):
                if d>0: hit=(v-th)<=l[b]<=(v+th)
                else:    hit=(v-th)<=h[b]<=(v+th)
                if hit and (b-last)>2: cnt+=1; last=b
            if cnt<N: continue
            if d>0 and l[t]<=v+th and c[t]>v: return 1
            if d<0 and h[t]>=v-th and c[t]<v: return -1
    if st==41 and C['pdh'][t] is not None and c[t]>C['pdh'][t]: return 1
    if st==42 and C['pdl'][t] is not None and c[t]<C['pdl'][t]: return -1
    if st==43 and C['pwh'][t] is not None and c[t]>C['pwh'][t]: return 1
    if st==44 and C['pwl'][t] is not None and c[t]<C['pwl'][t]: return -1
    if st==45:
        g=C['g']; lo=lvl_below(l[t],g); hi=lvl_above(h[t],g)
        if l[t]<=lo+th and c[t]>lo+th: return 1
        if h[t]>=hi-th and c[t]<hi-th: return -1
    if st==46:
        for b in range(t-3,max(1,t-41),-1):
            if not (l[b]<=l[b+1]<=l[b+2] and h[b+2]<=h[b+1]<=h[b]): continue
            zlo,zhi=l[b+2],h[b]; d=0; k=None
            for q in range(b+3,t):
                if c[q]>zhi+A: d=1; k=q; break
                if c[q]<zlo-A: d=-1; k=q; break
            if d==0 or k is None or t-k>X: continue
            if l[t]<=zhi and h[t]>=zlo: return d
    return 0
def run(pair,st,theta,X,N,tf='4h'):
    C=build(pair,tf); o,h,l,c,A=C['o'],C['h'],C['l'],C['c'],C['atr']; n=C['n']; res=[]
    for t in range(300,n-1):
        d=fire(C,t,st,theta,X,N)
        if d==0: continue
        e=t+1; entry=o[e]; risk=A_STOP*A[t]
        if not risk or risk<=0: continue
        stop=entry-risk*d; tgt=entry+B_TGT*A[t]*d; px=None; et=None
        for j in range(e,min(n,e+MAXHOLD+1)):
            if d>0:
                if o[j]<=stop: px,et=o[j],'stop'; break
                if o[j]>=tgt: px,et=o[j],'target'; break
                if l[j]<=stop: px,et=stop,'stop'; break
                if h[j]>=tgt: px,et=tgt,'target'; break
            else:
                if o[j]>=stop: px,et=o[j],'stop'; break
                if o[j]<=tgt: px,et=o[j],'target'; break
                if h[j]>=stop: px,et=stop,'stop'; break
                if l[j]<=tgt: px,et=tgt,'target'; break
        if px is None:
            if e+MAXHOLD>=n: continue
            px,et=c[e+MAXHOLD],'time'
        g=(px-entry)*d/risk; cost=COST_BP*1e-4*entry/risk
        res.append((t,e,float(entry),et,float(px),d,round(float(g-cost),6)))
    return res
