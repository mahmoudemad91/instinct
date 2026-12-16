"""F2 impl B, INSTRUMENTED COPY of the frozen f2_b.py. Two declared changes: run() also appends a full trade record to `book`,
and it reads the rebuilt UTC panels in data/bars_v2. The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F2 impl B: independent rewrite of the levels family. Per-bar level construction, own ATR, own pivots."""
import sys, pandas as pd
GRID={'EURUSD':0.0100,'GBPUSD':0.0100,'USDJPY':1.00,'XAUUSD':25.00,'NSXUSD':250.00}
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else:
            prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def pivot_series(h,l):
    n=len(h); lo=[None]*n; hi=[None]*n; cl=None; ch=None
    for i in range(2,n-2):
        win_l=l[i-2:i+3]; win_h=h[i-2:i+3]
        if l[i]==min(win_l) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3]): cl=l[i]
        if h[i]==max(win_h) and h[i]>max(h[i-2:i]) and h[i]>=max(h[i+1:i+3]): ch=h[i]
        lo[i+2]=cl; hi[i+2]=ch
    for i in range(1,n):
        if lo[i] is None: lo[i]=lo[i-1]
        if hi[i] is None: hi[i]=hi[i-1]
    return lo,hi
def prior_extremes(idx,h,l):
    n=len(h)
    day=[d.date() for d in idx]; wk=[d.isocalendar()[:2] for d in idx]
    dh={}; dl={}; wh={}; wl={}
    for i in range(n):
        d=day[i]; w=wk[i]
        dh[d]=max(dh.get(d,-1e18),h[i]); dl[d]=min(dl.get(d,1e18),l[i])
        wh[w]=max(wh.get(w,-1e18),h[i]); wl[w]=min(wl.get(w,1e18),l[i])
    dorder=[]; worder=[]
    for d in day:
        if not dorder or dorder[-1]!=d: dorder.append(d)
    for w in wk:
        if not worder or worder[-1]!=w: worder.append(w)
    dprev={}; wprev={}
    for k in range(1,len(dorder)): dprev[dorder[k]]=dorder[k-1]
    for k in range(1,len(worder)): wprev[worder[k]]=worder[k-1]
    return day,wk,dh,dl,wh,wl,dprev,wprev
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='S',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=list(x['o']); h=list(x['h']); l=list(x['l']); c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); plo,phi=pivot_series(h,l)
    day,wk,dh,dl,wh,wl,dprev,wprev=prior_extremes(idx,h,l)
    g=GRID[pair]; n=len(c); trades=[]; t=300
    while t<n-1:
        A=atr[t]
        if not A or A<=0: t+=1; continue
        band=theta*A
        dp=dprev.get(day[t]); wp=wprev.get(wk[t])
        sup=[]; res=[]
        if dp is not None:
            sup.append((dl[dp],0)); res.append((dh[dp],0))
        if wp is not None:
            res.append((wh[wp],1)); sup.append((wl[wp],1))
        if plo[t] is not None: sup.append((plo[t],3))
        if phi[t] is not None: res.append((phi[t],3))
        import math
        sup.append((math.floor(l[t]/g+1e-9)*g,4)); res.append((math.floor(h[t]/g+1e-9)*g+g,4))
        if mode=='S':
            sup=[v for v in sup if v[0]<c[t]]; res=[v for v in res if v[0]>c[t]]
        s=0; lev=0
        if mode=='S':
            cand=sorted([v for v in sup if l[t]<=v[0]+band and c[t]>=v[0]+band],key=lambda z:(-z[0],z[1]))
            if cand: s=1; lev=cand[0][0]
            else:
                cand=sorted([v for v in res if h[t]>=v[0]-band and c[t]<=v[0]-band],key=lambda z:(z[0],z[1]))
                if cand: s=-1; lev=cand[0][0]
        else:
            cand=sorted([v for v in res if v[0]>c[t-1] and c[t]>=v[0]+band],key=lambda z:(z[0],z[1]))
            if cand: s=1; lev=cand[0][0]
            else:
                cand=sorted([v for v in sup if v[0]<c[t-1] and c[t]<=v[0]-band],key=lambda z:(-z[0],z[1]))
                if cand: s=-1; lev=cand[0][0]
        if s==0: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            stop=lev-cbuf*A if s>0 else lev+cbuf*A; risk=abs(entry-stop); tgt=entry+b*A*s
        else:
            risk=a*A; stop=entry-risk*s; tgt=entry+b*A*s
        if risk<=0: t+=1; continue
        done=False
        for j in range(e,n):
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
                trades.append((t,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),et,round(float(gross-cost),6)))
                if book is not None:
                    book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=str(idx[e]),direction=int(s),
                                     entry_px=float(entry),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(px),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost)))
                t=j+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'S'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
