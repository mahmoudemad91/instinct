"""F1 impl A, INSTRUMENTED COPY of the frozen f1_a.py. Two declared changes: run() also appends a full trade record to `book`, and it reads the rebuilt UTC panels in data/bars_v2.
The original at /workspace/f1_a.py is unchanged and its hash is in rebuild/stage0/code-manifest.sha256."""
"""F1 impl A: array/vectorised signal construction, then sequential exit engine."""
import sys, numpy as np, pandas as pd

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

def swing_ok(h,l,atr,theta,strict):
    n=len(h); lastlo=np.full(n,np.nan); lasthi=np.full(n,np.nan); lo=np.nan; hi=np.nan
    for i in range(2,n-2):
        if l[i]==min(l[i-2:i+3]) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3]): lo=l[i]
        if h[i]==max(h[i-2:i+3]) and h[i]>max(h[i-2:i]) and h[i]>=max(h[i+1:i+3]): hi=h[i]
        j=i+2
        if j<n: lastlo[j]=lo; lasthi[j]=hi
    # forward fill
    for j in range(1,n):
        if np.isnan(lastlo[j]): lastlo[j]=lastlo[j-1]
        if np.isnan(lasthi[j]): lasthi[j]=lasthi[j-1]
    return lastlo,lasthi

def signals(o,h,l,c,atr,theta,strict=False,lastlo=None,lasthi=None):
    n=len(c); sig=np.zeros(n,np.int8); pat=np.zeros(n,np.int8)
    body=np.abs(c-o); rng=h-l
    up=(np.minimum(o,c)-l); lo=(h-np.maximum(o,c))
    for t in range(2,n):
        if np.isnan(atr[t]) or atr[t]<=0: continue
        th=theta*atr[t]
        bull = (c[t]>o[t]) and (c[t-1]<o[t-1]) and body[t]>body[t-1] and c[t]>=h[t-1] and o[t]<=c[t-1]
        bear = (c[t]<o[t]) and (c[t-1]>o[t-1]) and body[t]>body[t-1] and c[t]<=l[t-1] and o[t]>=c[t-1]
        if bull and body[t]>=th: sig[t]=1; pat[t]=1
        elif bear and body[t]>=th: sig[t]=-1; pat[t]=1
        if sig[t]==0:
            if up[t]>=2*body[t] and c[t]>=h[t]-rng[t]/3.0 and up[t]>=(2+theta)*atr[t]: sig[t]=1; pat[t]=2
            elif lo[t]>=2*body[t] and c[t]<=l[t]+rng[t]/3.0 and lo[t]>=(2+theta)*atr[t]: sig[t]=-1; pat[t]=2
        if sig[t]==0:
            if h[t-1]<h[t-2] and l[t-1]>l[t-2]:
                if c[t]>h[t-1] and body[t]>=th: sig[t]=1; pat[t]=3
                elif c[t]<l[t-1] and body[t]>=th: sig[t]=-1; pat[t]=3
        if sig[t]==0:
            if c[t]>o[t] and c[t-1]>o[t-1] and c[t-2]>o[t-2] and body[t]>body[t-1]>body[t-2] and body[t]>=th: sig[t]=1; pat[t]=4
            elif c[t]<o[t] and c[t-1]<o[t-1] and c[t-2]<o[t-2] and body[t]>body[t-1]>body[t-2] and body[t]>=th: sig[t]=-1; pat[t]=4
    if strict:
        for t in range(n):
            if sig[t]==0: continue
            if sig[t]>0:
                ok = (not np.isnan(lastlo[t])) and abs(l[t]-lastlo[t])<=theta*atr[t]
            else:
                ok = (not np.isnan(lasthi[t])) and abs(h[t]-lasthi[t])<=theta*atr[t]
            if not ok: sig[t]=0; pat[t]=0
    return sig,pat

def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,strict=False,cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))   # stage 3: rebuilt UTC panels
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); ll,lh=swing_ok(h,l,atr,theta,strict); sig,pat=signals(o,h,l,c,atr,theta,strict,ll,lh)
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
        rec=(i,e,idx[e],round(float(entry),6),exit_i,str(idx[exit_i]),round(float(exit_p),6),etype,round(float(gross-cost),6))
        trades.append(rec)
        if book is not None:
            book.append(dict(sig_bar=int(i),entry_bar=int(e),entry_ts=str(idx[e]),direction=int(s),
                             entry_px=float(entry),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                             exit_bar=int(exit_i),exit_ts=str(idx[exit_i]),exit_px=float(exit_p),exit_reason=etype,
                             gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost)))
        i=exit_i+1
    return trades

if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    strict = len(sys.argv)>5 and sys.argv[5]=='strict'
    arm = sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf = float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    t=run(pair,theta,a,b,arm=arm,strict=strict,cbuf=cbuf)
    print(pair,theta,a,b,'strict' if strict else 'loose','n=',len(t),'meanR=',round(float(np.mean([r[8] for r in t])),4) if t else None)
    import csv,sys
    with open('/tmp/f1a_%s_%s_%s_%s_%s_%s.csv'%(pair,theta,a,b,'S' if strict else 'L',arm),'w',newline='') as f:
        w=csv.writer(f)
        for r in t: w.writerow(r)
