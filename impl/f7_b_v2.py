"""F7 impl B, INSTRUMENTED COPY of the frozen f7_b.py. Two declared changes: run() also appends a full trade
record to `book`, and it reads the rebuilt UTC panels in data/bars_v2. No trading logic is altered: these
families fill at the next bar's open, so the mid-bar rule of register S3-01 does not apply to them.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F7 impl B: independent rewrite of the failed-breakout reversal."""
import sys, pandas as pd
K=20
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); N=len(c)
    start=max(K,15)
    sig=[0]*N; inv=[None]*N
    for t in range(start,N):
        A=atr[t]
        if not A or A<=0: continue
        th=theta*A
        lo=min(l[t-K:t]); hi=max(h[t-K:t])
        if l[t]<lo and c[t]>lo:
            if (mode=='L') or (lo-l[t]>=th):
                sig[t]=1; inv[t]=l[t]
        if sig[t]==0 and h[t]>hi and c[t]<hi:
            if (mode=='L') or (h[t]-hi>=th):
                sig[t]=-1; inv[t]=h[t]
    trades=[]; t=start
    while t<N-1:
        s=sig[t]
        if s==0: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            lv=inv[t]; stop=lv-cbuf*atr[t] if s>0 else lv+cbuf*atr[t]
            risk=abs(entry-stop); tgt=entry+b*atr[t]*s
        else:
            risk=a*atr[t]; stop=entry-risk*s; tgt=entry+b*atr[t]*s
        if risk<=0: t+=1; continue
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
        trades.append((t,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),et,round(float(gross-cost),6)))
        if book is not None:
            book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=idx[e],direction=int(s),
                             entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                             exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(round(float(px),6)),exit_reason=et,
                             gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
        t=j+1
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
