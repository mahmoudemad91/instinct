"""F4 impl A, INSTRUMENTED COPY of the frozen f4_a.py. Two declared changes: run() also appends a full trade
record to `book`, and it reads the rebuilt UTC panels in data/bars_v2. No trading logic is altered: these
families fill at the next bar's open, so the mid-bar rule of register S3-01 does not apply to them.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F4 impl A: order blocks. Displacement leg, last opposing candle before it, return to the zone."""
import sys, numpy as np, pandas as pd
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
M=3
def blocks(o,h,l,c,atr,theta):
    """returns list of (bar_of_block, dir, zone_lo, zone_hi) confirmed at leg end"""
    N=len(c); out=[]
    for t in range(M+1,N):
        if np.isnan(atr[t]) or atr[t]<=0: continue
        th=theta*atr[t]
        up = all(c[t-k]>c[t-k-1] for k in range(M)) and (c[t]-c[t-M])>=th
        dn = all(c[t-k]<c[t-k-1] for k in range(M)) and (c[t-M]-c[t])>=th
        if up:
            j=t-M
            while j>0 and c[j]>o[j]: j-=1
            if c[j]<o[j]: out.append((j,1,l[j],h[j],t))
        elif dn:
            j=t-M
            while j>0 and c[j]<o[j]: j-=1
            if c[j]>o[j]: out.append((j,-1,l[j],h[j],t))
    return out
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); bl=blocks(o,h,l,c,atr,theta)
    trades=[]; i=300; bi=0
    while i<len(c)-1:
        # find an unconsumed block confirmed before bar i
        cand=None
        while bi<len(bl) and bl[bi][4]<i:
            j,d,zl,zh,conf=bl[bi]
            if conf<i and ((d>0 and l[i]<=zh and c[i]>=zl) or (d<0 and h[i]>=zl and c[i]<=zh)):
                cand=(j,d,zl,zh); break
            bi+=1
        if cand is None: i+=1; continue
        j,d,zl,zh=cand; bi+=1
        if mode=='S':
            # strict: close back out of the zone in the displacement direction
            if d>0 and not c[i]>=zh: i+=1; continue
            if d<0 and not c[i]<=zl: i+=1; continue
        e=i+1; entry=o[e]; A=atr[i]
        if arm=='X2':
            stop=zl-cbuf*A if d>0 else zh+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*d
        else:
            risk=a*A; stop=entry-risk*d; tgt=entry+b*A*d
        if risk<=0: i+=1; continue
        done=False
        for k in range(e,len(c)):
            px=None; et=None
            if d>0:
                if o[k]<=stop: px,et=o[k],'stop'
                elif o[k]>=tgt: px,et=o[k],'target'
                elif l[k]<=stop: px,et=stop,'stop'
                elif h[k]>=tgt: px,et=tgt,'target'
            else:
                if o[k]>=stop: px,et=o[k],'stop'
                elif o[k]<=tgt: px,et=o[k],'target'
                elif h[k]>=stop: px,et=stop,'stop'
                elif l[k]<=tgt: px,et=tgt,'target'
            if et:
                gross=(px-entry)*d/risk; cost=cost_bp*1e-4*entry/risk
                trades.append((i,e,idx[e],round(float(entry),6),k,str(idx[k]),round(float(px),6),et,round(float(gross-cost),6)))
                if book is not None:
                    book.append(dict(sig_bar=int(i),entry_bar=int(e),entry_ts=idx[e],direction=int(d),
                                     entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(k),exit_ts=str(idx[k]),exit_px=float(round(float(px),6)),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
                i=k+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
