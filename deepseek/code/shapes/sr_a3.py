"""Shapes 63-100 (new block), implementation A."""
import sys,numpy as np
sys.path.insert(0,'/workspace/sr')
from spec import *
import sr_a
def ctx3(pair,tf='4h'):
    C=sr_a.ctx(pair,tf)
    import pandas as pd
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    C['hour']=np.array([t.hour for t in x.index]); C['day']=np.array([t.date() for t in x.index])
    return C
def fvg_at(C,b):
    """returns (dir, lo, hi) for an FVG completing at bar b, else None"""
    o,h,l,c=C['o'],C['h'],C['l'],C['c']
    if b<2: return None
    if l[b]>h[b-2]: return (1,h[b-2],l[b])
    if h[b]<l[b-2]: return (-1,h[b],l[b-2])
    return None
def sig(C,t,st,P):
    tol=P.get('tol',0.25); disp=P.get('disp',1.0); pin=P.get('pin',0.33); dt=P.get('dt',10)
    X=P.get('X',6); N=P.get('N',20)
    o,h,l,c,A=C['o'],C['h'],C['l'],C['c'],C['atr'][t]
    if not A or A<=0: return 0
    th=tol*A; phi,plo=C['phi'],C['plo']
    if st in (63,64):
        d=-1 if st==63 else 1
        for i in range(t-1,max(299,t-40),-1):
            for j in range(i-2,max(299,i-25),-1):
                if np.isnan(phi[i]) or np.isnan(phi[j]) or np.isnan(plo[i]) or np.isnan(plo[j]): continue
                if d<0 and abs(phi[i]-phi[j])<=th and h[t]>max(phi[i],phi[j]) and c[t]<min(phi[i],phi[j]): return -1
                if d>0 and abs(plo[i]-plo[j])<=th and l[t]<min(plo[i],plo[j]) and c[t]>max(plo[i],plo[j]): return 1
        return 0
    if st in (65,66,96,97,91,92):
        if st in (65,96,91):
            if np.isnan(C['pdh'][t]): return 0
            ref=C['pdh'][t]
            if st==91: ref=max([h[i] for i in range(max(0,t-8),t) if C['hour'][i]<7] or [np.nan])
            if st==96:
                idx=[i for i in range(max(0,t-12),t) if 8<=C['hour'][i]<16]
                ref=max([h[i] for i in idx] or [np.nan])
            if np.isnan(ref): return 0
            if h[t]>ref and c[t]<ref: return -1
        else:
            if np.isnan(C['pdl'][t]): return 0
            ref=C['pdl'][t]
            if st==92: ref=min([l[i] for i in range(max(0,t-8),t) if C['hour'][i]<7] or [np.nan])
            if st==97:
                idx=[i for i in range(max(0,t-12),t) if 8<=C['hour'][i]<16]
                ref=min([l[i] for i in idx] or [np.nan])
            if np.isnan(ref): return 0
            if l[t]<ref and c[t]>ref: return 1
        return 0
    if st==67:
        if not np.isnan(phi[t]) and h[t]>phi[t] and c[t]<phi[t]: return -1
        if not np.isnan(plo[t]) and l[t]<plo[t] and c[t]>plo[t]: return 1
        return 0
    if st==68:
        H=max(h[max(0,t-2*X):t-X]); L=min(l[max(0,t-2*X):t-X])
        sw=[]
        for b in range(t-X,t+1):
            if h[b]>H: sw.append(1)
            elif l[b]<L: sw.append(-1)
        if len(sw)>=2 and sw[0]!=sw[-1]: return -sw[-1]
        return 0
    if st in (69,70,71):
        swept=0
        if not np.isnan(phi[t]) and h[t]>phi[t] and c[t]<phi[t]: swept=-1
        elif not np.isnan(plo[t]) and l[t]<plo[t] and c[t]>plo[t]: swept=1
        if swept==0:
            for b in range(t-1,max(299,t-4),-1):
                if not np.isnan(phi[b]) and h[b]>phi[b] and c[b]<phi[b]: swept=-1; break
                if not np.isnan(plo[b]) and l[b]<plo[b] and c[b]>plo[b]: swept=1; break
        if swept==0: return 0
        if st==69:
            if swept<0 and c[t]<min(l[max(0,t-10):t]): return -1
            if swept>0 and c[t]>max(h[max(0,t-10):t]): return 1
        if st==70:
            if swept<0 and c[t]<o[t] and c[t]<o[t-1] and o[t]>c[t-1]: return -1
            if swept>0 and c[t]>o[t] and c[t]>o[t-1] and o[t]<c[t-1]: return 1
        if st==71:
            if abs(c[t]-o[t])>=disp*A: return swept
        return 0
    if st in (72,73):
        ref=max(h[max(0,t-50):t]) if st==73 else max(h[max(0,t-20):t])
        if h[t]>ref and c[t]<ref: return -1
        ref=min(l[max(0,t-50):t]) if st==73 else min(l[max(0,t-20):t])
        if l[t]<ref and c[t]>ref: return 1
        return 0
    if st in (75,76):
        g=fvg_at(C,t)
        if g and g[0]==(1 if st==75 else -1): return g[0]
        return 0
    if st in (77,82):
        for b in range(t-1,max(299,t-1-X),-1):
            g=fvg_at(C,b)
            if not g: continue
            d,lo,hi=g; mid=(lo+hi)/2
            if d>0 and l[t]<=mid<=h[t] and c[t]>mid: return 1
            if d<0 and l[t]<=mid<=h[t] and c[t]<mid: return -1
        return 0
    if st==78:
        for b in range(t-1,max(299,t-1-X),-1):
            g=fvg_at(C,b)
            if not g: continue
            d,lo,hi=g
            if d>0 and l[t]<=hi and c[t]>lo: return 1
            if d<0 and h[t]>=lo and c[t]<hi: return -1
        return 0
    if st==79:
        for b in range(t-1,max(299,t-1-X),-1):
            g=fvg_at(C,b)
            if not g: continue
            d,lo,hi=g
            if d>0 and l[t]<lo and c[t]>lo: return 1
            if d<0 and h[t]>hi and c[t]<hi: return -1
        return 0
    if st==80:
        for b in range(t-1,max(299,t-1-X),-1):
            g=fvg_at(C,b)
            if not g: continue
            d,lo,hi=g
            if d>0 and c[b]>max(h[max(0,b-10):b]): return 1
            if d<0 and c[b]<min(l[max(0,b-10):b]): return -1
        return 0
    if st==81:
        swept=0
        for b in range(t-1,max(299,t-6),-1):
            if not np.isnan(phi[b]) and h[b]>phi[b] and c[b]<phi[b]: swept=-1; break
            if not np.isnan(plo[b]) and l[b]<plo[b] and c[b]>plo[b]: swept=1; break
        if swept==0: return 0
        g=fvg_at(C,t)
        if g and g[0]==swept: return swept
        return 0
    if st in (86,87):
        if st==86:
            for b in range(t-1,max(299,t-1-X),-1):
                if c[b]<o[b]:
                    lo,hi=l[b],o[b]
                    if l[t]<lo and c[t]>hi: return 1
                if c[b]>o[b]:
                    lo,hi=o[b],h[b]
                    if h[t]>hi and c[t]<lo: return -1
        else:
            for b in range(t-1,max(299,t-1-X),-1):
                if not np.isnan(phi[b]) and h[b]>phi[b] and c[b]<phi[b] and c[t]>phi[b]: return 1
                if not np.isnan(plo[b]) and l[b]<plo[b] and c[b]>plo[b] and c[t]<plo[b]: return -1
        return 0
    if st==88:
        for b in range(t-1,max(299,t-1-X),-1):
            if abs(c[b]-o[b])>=disp*A:
                d=1 if c[b]>o[b] else -1
                lo,hi=min(o[b],c[b]),max(o[b],c[b])
                if lo<=c[t]<=hi: return d
        return 0
    if st==89:
        gs=[]
        for b in range(t-1,max(299,t-40),-1):
            g=fvg_at(C,b)
            if g: gs.append(g)
            if len(gs)>=2: break
        if len(gs)<2 or gs[0][0]==gs[1][0]: return 0
        a1=gs[0]; a2=gs[1]
        lo=max(a1[1],a2[1]); hi=min(a1[2],a2[2])
        if hi<=lo: return 0
        if lo<=c[t]<=hi: return 1 if c[t]>o[t] else -1
        return 0
    if st==94:
        idx=[i for i in range(max(0,t-6),t) if 8<=C['hour'][i]<10]
        if not idx: return 0
        H=max(h[i] for i in idx); L=min(l[i] for i in idx)
        if h[t]>H and c[t]<H and c[t]>L: return -1
        if l[t]<L and c[t]>L and c[t]<H: return 1
        return 0
    if st==98:
        idx=[i for i in range(max(0,t-6),t) if C['hour'][i]==0]
        if not idx: return 0
        op=o[idx[0]]
        if l[t]<op and c[t]>op: return 1
        if h[t]>op and c[t]<op: return -1
        return 0
    if st==99:
        idx=[i for i in range(max(0,t-6),t) if 8<=C['hour'][i]<10]
        if not idx: return 0
        H=max(h[i] for i in idx); L=min(l[i] for i in idx)
        for b in range(t-1,max(299,t-1-X),-1):
            if c[b]>H and l[t]<=H and c[t]>=H: return 1
            if c[b]<L and h[t]>=L and c[t]<=L: return -1
        return 0
    if st==100:
        idx=[i for i in range(max(0,t-8),t) if C['hour'][i]<16]
        if not idx: return 0
        H=max(h[i] for i in idx); L=min(l[i] for i in idx)
        if h[t]>H and c[t]<H: return -1
        if l[t]<L and c[t]>L: return 1
        return 0
    return 0
def run(pair,st,P,tf='4h'):
    C=ctx3(pair,tf); o,h,l,c,atr=C['o'],C['h'],C['l'],C['c'],C['atr']; Nbar=C['N']; out=[]
    for t in range(300,Nbar-1):
        d=sig(C,t,st,P)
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
