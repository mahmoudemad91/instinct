"""Shapes 47-62, implementation A. Same engine and conventions as sr_a; new signal layer."""
import sys,numpy as np
sys.path.insert(0,'/workspace/sr')
from spec import *
import sr_a
def hiN(h,t,N): return max(h[max(0,t-N):t]) if t>0 else None
def loN(l,t,N): return min(l[max(0,t-N):t]) if t>0 else None
def sig(C,t,st,P):
    N=P.get('N',20); X=P.get('X',6); K=P.get('K',3); imp=P.get('imp',2.0); reg=P.get('reg',50)
    o,h,l,c,A=C['o'],C['h'],C['l'],C['c'],C['atr'][t]
    if not A or A<=0 or t<max(300,reg+2): return 0
    rng=[h[i]-l[i] for i in range(t-10,t+1)]
    if st==47:
        return 1 if c[t]>hiN(h,t,N) else (-1 if c[t]<loN(l,t,N) else 0)
    if st==48:
        H,L=hiN(h,t,N),loN(l,t,N)
        if H is None: return 0
        _m=sorted([max(h[i-N:i])-min(l[i-N:i]) for i in range(max(301,t-200),t)])
        if not _m: return 0
        med=_m[len(_m)//2]
        if (H-L)>0.75*med: return 0
        return 1 if c[t]>H else (-1 if c[t]<L else 0)
    if st==49:
        for d in (1,-1):
            v=hiN(h,t-X-1,N) if d>0 else loN(l,t-X-1,N)
            if v is None: continue
            brk=None
            for b in range(t-1,max(299,t-1-X),-1):
                if (c[b]>v) if d>0 else (c[b]<v): brk=b; break
            if brk is None: continue
            if d>0 and l[t]<=v and c[t]>v: return 1
            if d<0 and h[t]>=v and c[t]<v: return -1
    if st in (50,51,52):
        H,L=hiN(h,t,N),loN(l,t,N)
        if H is None: return 0
        if st in (50,51) and h[t]>H and c[t]<H: return -1
        if st in (50,52) and l[t]<L and c[t]>L: return 1
    if st==53:
        if all(rng[-2-i]<rng[-3-i] for i in range(K)) and rng[-1]>1.5*rng[-2]:
            return 1 if c[t]>o[t] else -1
    if st==54:
        for m in range(t-1,max(t-4,299),-1):
            k=0
            while k<K and m-k-1>=0 and h[m-k]<=h[m-k-1] and l[m-k]>=l[m-k-1]: k+=1
            if k>=K:
                H=max(h[m-k+1:m+1]); L=min(l[m-k+1:m+1])
                if c[t]>H: return 1
                if c[t]<L: return -1
                break
    if st in (55,59):
        phi,plo=C['phi'],C['plo']
        if np.isnan(phi[t]) or np.isnan(plo[t]): return 0
        hs=[];ls=[]
        for i in range(t-1,max(299,t-40),-1):
            if not np.isnan(phi[i]) and (not hs or phi[i]!=hs[-1]): hs.append(phi[i])
            if not np.isnan(plo[i]) and (not ls or plo[i]!=ls[-1]): ls.append(plo[i])
            if len(hs)>=2 and len(ls)>=2: break
        if len(hs)<2 or len(ls)<2: return 0
        if st==55:
            if hs[0]<hs[1] and ls[0]>ls[1]:
                if c[t]>hs[0]: return 1
                if c[t]<ls[0]: return -1
        else:
            if hs[0]<hs[1] and ls[0]>ls[1] and (hs[0]-ls[0])<(hs[1]-ls[1]):
                if c[t]>hs[0]: return 1
                if c[t]<ls[0]: return -1
    if st in (56,57):
        d=1 if st==56 else -1
        for b in range(t-1,max(t-7,299),-1):
            if d>0 and (c[b]-o[b])>=imp*A*0.5 and c[b]>c[b-1]: pass
            elif d<0 and (o[b]-c[b])>=imp*A*0.5 and c[b]<c[b-1]: pass
            else: continue
            if b+1>t-1: continue
            if d>0:
                if max(h[b+1:t])>h[b]: continue
                if c[t]>max(h[b+1:t]): return 1
            else:
                if min(l[b+1:t])<l[b]: continue
                if c[t]<min(l[b+1:t]): return -1
            break
    if st==58:
        y=np.array(c[t-reg:t]); xx=np.arange(reg)
        b1=np.polyfit(xx,y,1); fit=b1[0]*xx+b1[1]
        sd=float(np.std(y-fit))
        if c[t]>fit[-1]+max(1.0*A,2.0*sd): return 1
        if c[t]<fit[-1]-max(1.0*A,2.0*sd): return -1
    if st==60:
        for d in (1,-1):
            for b in range(t-1,max(299,t-1-X),-1):
                v=hiN(h,b,N) if d>0 else loN(l,b,N)
                if v is None: continue
                if (c[b]>v) if d>0 else (c[b]<v):
                    if d>0 and l[t]<=v and c[t]>=v: return 1
                    if d<0 and h[t]>=v and c[t]<=v: return -1
                    break
    if st==61:
        if all(rng[-1-i]>rng[-2-i] for i in range(K)):
            return 1 if c[t]>o[t] else -1
    if st==62:
        H,L=hiN(h,t-X-1,N),loN(l,t-X-1,N)
        if H is None: return 0
        out=None
        for b in range(t-1,max(299,t-1-X),-1):
            if c[b]>H: out=1; break
            if c[b]<L: out=-1; break
        if out==1 and c[t]<H: return -1
        if out==-1 and c[t]>L: return 1
    return 0
def run(pair,st,P,tf='4h'):
    C=sr_a.ctx(pair,tf); o,h,l,c,atr=C['o'],C['h'],C['l'],C['c'],C['atr']; Nbar=C['N']; out=[]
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
