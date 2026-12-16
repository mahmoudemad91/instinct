"""Shapes 63-100 (new block), implementation B. Separate construction."""
import sys
sys.path.insert(0,'/workspace/sr')
from spec import *
import sr_b
def ctx3(pair,tf='4h'):
    import pandas as pd
    C=sr_b.build(pair,tf)
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    C['hour']=[t.hour for t in x.index]
    return C
def gap(C,b):
    o,h,l,c=C['o'],C['h'],C['l'],C['c']
    if b<2: return None
    if l[b]>h[b-2]: return (1,h[b-2],l[b])
    if h[b]<l[b-2]: return (-1,h[b],l[b-2])
    return None
def fire(C,t,st,P):
    tol=P.get('tol',0.25); disp=P.get('disp',1.0); X=P.get('X',6)
    o,h,l,c=C['o'],C['h'],C['l'],C['c']; A=C['atr'][t]
    if not A or A<=0: return 0
    th=tol*A; phi,plo=C['phi'],C['plo']; hr=C['hour']
    def swept_at(b):
        if phi[b] is not None and h[b]>phi[b] and c[b]<phi[b]: return -1
        if plo[b] is not None and l[b]<plo[b] and c[b]>plo[b]: return 1
        return 0
    if st in (63,64):
        for i in range(t-1,max(299,t-40),-1):
            if phi[i] is None or plo[i] is None: continue
            for j in range(i-2,max(299,i-25),-1):
                if phi[j] is None or plo[j] is None: continue
                if st==63 and abs(phi[i]-phi[j])<=th and h[t]>phi[i] and h[t]>phi[j] and c[t]<phi[i] and c[t]<phi[j]: return -1
                if st==64 and abs(plo[i]-plo[j])<=th and l[t]<plo[i] and l[t]<plo[j] and c[t]>plo[i] and c[t]>plo[j]: return 1
        return 0
    if st in (65,66,91,92,96,97):
        ref=None
        if st in (65,91,96):
            if st==65: ref=C['pdh'][t]
            elif st==91:
                v=[h[i] for i in range(max(0,t-8),t) if hr[i]<7]; ref=max(v) if v else None
            else:
                v=[h[i] for i in range(max(0,t-12),t) if 8<=hr[i]<16]; ref=max(v) if v else None
            if ref is None: return 0
            return -1 if (h[t]>ref and c[t]<ref) else 0
        else:
            if st==66: ref=C['pdl'][t]
            elif st==92:
                v=[l[i] for i in range(max(0,t-8),t) if hr[i]<7]; ref=min(v) if v else None
            else:
                v=[l[i] for i in range(max(0,t-12),t) if 8<=hr[i]<16]; ref=min(v) if v else None
            if ref is None: return 0
            return 1 if (l[t]<ref and c[t]>ref) else 0
    if st==67:
        if phi[t] is not None and h[t]>phi[t] and c[t]<phi[t]: return -1
        if plo[t] is not None and l[t]<plo[t] and c[t]>plo[t]: return 1
        return 0
    if st==68:
        H=max(h[max(0,t-2*X):t-X]); L=min(l[max(0,t-2*X):t-X])
        sw=[]
        for b in range(t-X,t+1):
            if h[b]>H: sw.append(1)
            elif l[b]<L: sw.append(-1)
        if len(sw)>1 and sw[0]!=sw[-1]: return -sw[-1]
        return 0
    if st in (69,70,71):
        s0=swept_at(t); b0=t
        if s0==0:
            for b in range(t-1,max(299,t-4),-1):
                s0=swept_at(b)
                if s0: b0=b; break
        if s0==0: return 0
        if st==69:
            if s0<0 and c[t]<min(l[max(0,t-10):t]): return -1
            if s0>0 and c[t]>max(h[max(0,t-10):t]): return 1
        if st==70:
            eng=(c[t]<o[t] and o[t]>c[t-1] and c[t]<o[t-1]) if s0<0 else (c[t]>o[t] and o[t]<c[t-1] and c[t]>o[t-1])
            if eng: return s0
        if st==71:
            if abs(c[t]-o[t])>=disp*A: return s0
        return 0
    if st in (72,73):
        lb=50 if st==73 else 20
        H=max(h[max(0,t-lb):t]); L=min(l[max(0,t-lb):t])
        if h[t]>H and c[t]<H: return -1
        if l[t]<L and c[t]>L: return 1
        return 0
    if st in (75,76):
        g=gap(C,t)
        if g is None: return 0
        want=1 if st==75 else -1
        return g[0] if g[0]==want else 0
    if st in (77,82):
        for b in range(t-1,max(299,t-1-X),-1):
            g=gap(C,b)
            if g is None: continue
            d,lo,hi=g; mid=lo+(hi-lo)/2
            if l[t]<=mid<=h[t]:
                if d>0 and c[t]>mid: return 1
                if d<0 and c[t]<mid: return -1
        return 0
    if st==78:
        for b in range(t-1,max(299,t-1-X),-1):
            g=gap(C,b)
            if g is None: continue
            d,lo,hi=g
            if d>0 and l[t]<=hi and c[t]>lo: return 1
            if d<0 and h[t]>=lo and c[t]<hi: return -1
        return 0
    if st==79:
        for b in range(t-1,max(299,t-1-X),-1):
            g=gap(C,b)
            if g is None: continue
            d,lo,hi=g
            if d>0 and l[t]<lo and c[t]>lo: return 1
            if d<0 and h[t]>hi and c[t]<hi: return -1
        return 0
    if st==80:
        for b in range(t-1,max(299,t-1-X),-1):
            g=gap(C,b)
            if g is None: continue
            d,lo,hi=g
            if d>0 and c[b]>max(h[max(0,b-10):b]): return 1
            if d<0 and c[b]<min(l[max(0,b-10):b]): return -1
        return 0
    if st==81:
        s0=0
        for b in range(t-1,max(299,t-6),-1):
            s0=swept_at(b)
            if s0: break
        if s0==0: return 0
        g=gap(C,t)
        return s0 if (g is not None and g[0]==s0) else 0
    if st==86:
        for b in range(t-1,max(299,t-1-X),-1):
            if c[b]<o[b] and l[t]<l[b] and c[t]>o[b]: return 1
            if c[b]>o[b] and h[t]>h[b] and c[t]<o[b]: return -1
        return 0
    if st==87:
        for b in range(t-1,max(299,t-1-X),-1):
            s=swept_at(b)
            if s<0 and c[t]>phi[b]: return 1
            if s>0 and c[t]<plo[b]: return -1
        return 0
    if st==88:
        for b in range(t-1,max(299,t-1-X),-1):
            if abs(c[b]-o[b])>=disp*A:
                d=1 if c[b]>o[b] else -1
                lo,hi=min(o[b],c[b]),max(o[b],c[b])
                return d if lo<=c[t]<=hi else 0
        return 0
    if st==89:
        gs=[]
        for b in range(t-1,max(299,t-40),-1):
            g=gap(C,b)
            if g: gs.append(g)
            if len(gs)==2: break
        if len(gs)<2 or gs[0][0]==gs[1][0]: return 0
        lo=max(gs[0][1],gs[1][1]); hi=min(gs[0][2],gs[1][2])
        if hi<=lo: return 0
        if lo<=c[t]<=hi: return 1 if c[t]>o[t] else -1
        return 0
    if st in (94,99,100):
        if st==94:
            idx=[i for i in range(max(0,t-6),t) if 8<=hr[i]<10]
            if not idx: return 0
            H=max(h[i] for i in idx); L=min(l[i] for i in idx)
            if h[t]>H and L<c[t]<H: return -1
            if l[t]<L and L<c[t]<H: return 1
            return 0
        if st==99:
            idx=[i for i in range(max(0,t-6),t) if 8<=hr[i]<10]
            if not idx: return 0
            H=max(h[i] for i in idx); L=min(l[i] for i in idx)
            for b in range(t-1,max(299,t-1-X),-1):
                if c[b]>H and l[t]<=H and c[t]>=H: return 1
                if c[b]<L and h[t]>=L and c[t]<=L: return -1
            return 0
        idx=[i for i in range(max(0,t-8),t) if hr[i]<16]
        if not idx: return 0
        H=max(h[i] for i in idx); L=min(l[i] for i in idx)
        if h[t]>H and c[t]<H: return -1
        if l[t]<L and c[t]>L: return 1
        return 0
    if st==98:
        idx=[i for i in range(max(0,t-6),t) if hr[i]==0]
        if not idx: return 0
        op=o[idx[0]]
        if l[t]<op and c[t]>op: return 1
        if h[t]>op and c[t]<op: return -1
        return 0
    return 0
def run(pair,st,P,tf='4h'):
    C=ctx3(pair,tf); o,h,l,c,A=C['o'],C['h'],C['l'],C['c'],C['atr']; n=C['n']; res=[]
    for t in range(300,n-1):
        d=fire(C,t,st,P)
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
