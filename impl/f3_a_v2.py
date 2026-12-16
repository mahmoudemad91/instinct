"""F3 impl A, INSTRUMENTED COPY of the frozen f3_a.py. Two declared changes: run() also appends a full trade
record to `book`, and it reads the rebuilt UTC panels in data/bars_v2. No trading logic is altered: these
families fill at the next bar's open, so the mid-bar rule of register S3-01 does not apply to them.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F3 impl A: structure, BOS and CHoCH. State machine over confirmed pivots."""
import sys, numpy as np, pandas as pd
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def structure_events(h,l,c,atr,theta,mode):
    """returns sig[t] in {-1,0,1} and invalidation level per event."""
    N=len(c); sig=np.zeros(N,np.int8); inv=np.full(N,np.nan)
    lastH=np.nan; lastL=np.nan; lastdir=0
    for t in range(2,N):
        p=t-2   # pivot at p becomes usable at p+2 == t
        if p>=2:
            if l[p]==min(l[p-2:p+3]) and l[p]<min(l[p-2:p]) and l[p]<=min(l[p+1:p+3]): lastL=l[p]
            if h[p]==max(h[p-2:p+3]) and h[p]>max(h[p-2:p]) and h[p]>=max(h[p+1:p+3]): lastH=h[p]
        if np.isnan(atr[t]) or atr[t]<=0: continue
        th=theta*atr[t]
        if not np.isnan(lastH) and c[t]>=lastH+th:
            kind='BOS' if lastdir==1 else 'CHoCH'
            if mode=='L' or kind=='CHoCH':
                sig[t]=1; inv[t]=lastL
            lastdir=1; lastH=np.nan
        elif not np.isnan(lastL) and c[t]<=lastL-th:
            kind='BOS' if lastdir==-1 else 'CHoCH'
            if mode=='L' or kind=='CHoCH':
                sig[t]=-1; inv[t]=lastH
            lastdir=-1; lastL=np.nan
    return sig,inv
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); sig,inv=structure_events(h,l,c,atr,theta,mode)
    trades=[]; i=300
    while i<len(c)-1:
        if sig[i]==0: i+=1; continue
        s=int(sig[i]); e=i+1; entry=o[e]; A=atr[i]
        if arm=='X2':
            lv=inv[i]
            if np.isnan(lv): i+=1; continue
            stop=lv-cbuf*A if s>0 else lv+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*s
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
                    book.append(dict(sig_bar=int(i),entry_bar=int(e),entry_ts=idx[e],direction=int(s),
                                     entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(round(float(px),6)),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
                i=j+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
