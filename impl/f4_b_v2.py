"""F4 impl B, INSTRUMENTED COPY of the frozen f4_b.py. Two declared changes: run() also appends a full trade
record to `book`, and it reads the rebuilt UTC panels in data/bars_v2. No trading logic is altered: these
families fill at the next bar's open, so the mid-bar rule of register S3-01 does not apply to them.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F4 impl B: independent rewrite of the order-block family."""
import sys, pandas as pd
M=3
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def build_blocks(o,h,l,c,atr,theta):
    N=len(c); res=[]
    for t in range(M+1,N):
        A=atr[t]
        if not A or A<=0: continue
        th=theta*A
        rising=sum(1 for k in range(M) if c[t-k]>c[t-k-1])
        falling=sum(1 for k in range(M) if c[t-k]<c[t-k-1])
        if rising==M and c[t]-c[t-M]>=th:
            j=t-M
            while j>0 and c[j]>o[j]: j-=1
            if c[j]<o[j]: res.append([j,1,l[j],h[j],t])
        elif falling==M and c[t-M]-c[t]>=th:
            j=t-M
            while j>0 and c[j]<o[j]: j-=1
            if c[j]>o[j]: res.append([j,-1,l[j],h[j],t])
    return res
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); bl=build_blocks(o,h,l,c,atr,theta); N=len(c)
    trades=[]; t=300; ptr=0
    while t<N-1:
        chosen=None
        while ptr<len(bl) and bl[ptr][4]<t:
            j,d,zl,zh,conf=bl[ptr]
            inside = (l[t]<=zh and c[t]>=zl) if d>0 else (h[t]>=zl and c[t]<=zh)
            if inside: chosen=bl[ptr]; break
            ptr+=1
        if chosen is None: t+=1; continue
        j,d,zl,zh,conf=chosen; ptr+=1
        if mode=='S':
            if d>0 and c[t]<zh: t+=1; continue
            if d<0 and c[t]>zl: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            stop = zl-cbuf*atr[t] if d>0 else zh+cbuf*atr[t]
            risk = abs(entry-stop); tgt = entry+b*atr[t]*d
        else:
            risk = a*atr[t]; stop = entry-risk*d; tgt = entry+b*atr[t]*d
        if risk<=0: t+=1; continue
        px=None; et=None
        for k in range(e,N):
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
            if et: break
        if px is None: break
        gross=(px-entry)*d/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((t,e,idx[e],round(float(entry),6),k,str(idx[k]),round(float(px),6),et,round(float(gross-cost),6)))
        if book is not None:
            book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=idx[e],direction=int(d),
                             entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                             exit_bar=int(k),exit_ts=str(idx[k]),exit_px=float(round(float(px),6)),exit_reason=et,
                             gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
        t=k+1
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
