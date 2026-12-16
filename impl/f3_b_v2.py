"""F3 impl B, INSTRUMENTED COPY of the frozen f3_b.py. Two declared changes: run() also appends a full trade
record to `book`, and it reads the rebuilt UTC panels in data/bars_v2. No trading logic is altered: these
families fill at the next bar's open, so the mid-bar rule of register S3-01 does not apply to them.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F3 impl B: independent rewrite. Pivot list built first, then a bar walk consuming it."""
import sys, pandas as pd
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def pivot_list(h,l):
    ev=[]
    for p in range(2,len(h)-2):
        wl=l[p-2:p+3]; wh=h[p-2:p+3]
        if l[p]==min(wl) and l[p]<min(l[p-2:p]) and l[p]<=min(l[p+1:p+3]): ev.append((p+2,'L',l[p]))
        if h[p]==max(wh) and h[p]>max(h[p-2:p]) and h[p]>=max(h[p+1:p+3]): ev.append((p+2,'H',h[p]))
    ev.sort(key=lambda z:(z[0],z[1]))
    return ev
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=list(x['o']); h=list(x['h']); l=list(x['l']); c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); ev=pivot_list(h,l); N=len(c)
    sig=[0]*N; inv=[None]*N
    lastH=None; lastL=None; lastdir=0; k=0
    for t in range(N):
        while k<len(ev) and ev[k][0]==t:
            _,kind,val=ev[k]
            if kind=='L': lastL=val
            else: lastH=val
            k+=1
        A=atr[t]
        if not A or A<=0: continue
        th=theta*A
        if lastH is not None and c[t]>=lastH+th:
            kind='BOS' if lastdir==1 else 'CHoCH'
            if mode=='L' or kind=='CHoCH':
                sig[t]=1; inv[t]=lastL
            lastdir=1; lastH=None
        elif lastL is not None and c[t]<=lastL-th:
            kind='BOS' if lastdir==-1 else 'CHoCH'
            if mode=='L' or kind=='CHoCH':
                sig[t]=-1; inv[t]=lastH
            lastdir=-1; lastL=None
    trades=[]; t=300
    while t<N-1:
        s=sig[t]
        if s==0: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            lv=inv[t]
            if lv is None: t+=1; continue
            stop=lv-cbuf*atr[t] if s>0 else lv+cbuf*atr[t]
            risk=abs(entry-stop); tgt=entry+b*atr[t]*s
        else:
            risk=a*atr[t]; stop=entry-risk*s; tgt=entry+b*atr[t]*s
        if risk<=0: t+=1; continue
        done=False
        for j in range(e,N):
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
                    book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=idx[e],direction=int(s),
                                     entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(round(float(px),6)),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
                t=j+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
