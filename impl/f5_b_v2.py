"""F5 impl B, INSTRUMENTED COPY of the frozen f5_b.py. FOUR declared changes, and no others:

  1. run() also appends a full trade record to `book`. Logic-neutral.
  2. it reads the rebuilt UTC panels in data/bars_v2. Logic-neutral.
  3. it emits a per-bar ledger to `led` with a disposition code on every branch. Logic-neutral.
  4. DECLARED CHANGE 5 (stage 5, censoring): the no-exit record carries the censored entry's identifying
     fields. Logic-neutral.

ONE DIFFERENCE FROM IMPLEMENTATION A THAT A READER MUST KNOW: this ledger has no line_unavailable
disposition. Where A labels a bar whose channel line is unavailable separately, B folds that case into
atr_unavailable, because its guard tests the ATR and both lines in one condition. The books agree; the
ledgers are not comparable code by code, and A-41 records it. Fixing it would change the ledger, not the
trades, and it has not been fixed here because the F5 gate was produced against this file.
No trading logic is altered. The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F5 impl B: independent rewrite of the geometry family. Own pivots, own line construction."""
import sys, pandas as pd
W=60
def atr_list(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        tr=h[0]-l[0] if i==0 else max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def pivot_idx(h,l):
    ph=[];pl=[]
    for i in range(2,len(h)-2):
        seg_h=h[i-2:i+3]; seg_l=l[i-2:i+3]
        if h[i]==max(seg_h) and h[i]>max(h[i-2:i]) and h[i]>=max(h[i+1:i+3]): ph.append(i)
        if l[i]==min(seg_l) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3]): pl.append(i)
    return ph,pl
def build(pair,tf='4h'):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    h=list(x['h']); l=list(x['l']); N=len(h)
    ph,pl=pivot_idx(h,l)
    UP=[None]*N; LO=[None]*N; SU=[None]*N; SL=[None]*N
    for t in range(N):
        hs=[i for i in ph if t-W<=i<=t-2]
        ls=[i for i in pl if t-W<=i<=t-2]
        if len(hs)<2 or len(ls)<2: continue
        a1,a2=hs[-2],hs[-1]; b1,b2=ls[-2],ls[-1]
        if a2==a1 or b2==b1: continue
        su=(h[a2]-h[a1])/(a2-a1); sl=(l[b2]-l[b1])/(b2-b1)
        UP[t]=h[a2]+su*(t-a2); LO[t]=l[b2]+sl*(t-b2); SU[t]=su; SL[t]=sl
    return x,UP,LO,SU,SL
CACHE={}
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None,led=None):
    key=(pair,tf)
    if key not in CACHE: CACHE[key]=build(pair,tf)
    x,UP,LO,SU,SL=CACHE[key]
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); N=len(c); trades=[]; t=300
    while t<N-1:
        _rec={'bar':int(t),'ts':str(idx[t]),'disposition':''}
        if led is not None: led.append(_rec)
        A=atr[t]
        if not A or A<=0 or UP[t] is None or UP[t-1] is None:
            _rec['disposition']='atr_unavailable'; t+=1; continue
        up,lo,su,sl=UP[t],LO[t],SU[t],SL[t]
        width=up-lo
        if width<=0 or width>theta*A:
            _rec['disposition']='channel_too_wide_or_invalid'; t+=1; continue
        if mode=='S' and not su<sl:
            _rec['disposition']='slope_gate'; t+=1; continue
        s=0
        if c[t]>up and c[t-1]<=UP[t-1]: s=1
        elif c[t]<lo and c[t-1]>=LO[t-1]: s=-1
        if s==0:
            _rec['disposition']='no_break'; t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            stop=lo-cbuf*A if s>0 else up+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*s
        else:
            risk=a*A; stop=entry-risk*s; tgt=entry+b*A*s
        if risk<=0:
            _rec['disposition']='risk_nonpositive'; t+=1; continue
        px=None; et=None
        for k in range(e,N):
            if s>0:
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
        if px is None:
            # DECLARED CHANGE 5 (stage 5, censoring): identifying fields of the censored entry added
            # (spec F5-CENSORING.md 4.4). No trading logic changed.
            _rec['disposition']='no_exit_before_end_of_data'
            _rec['entry_bar']=int(e); _rec['entry_ts']=str(idx[e]); _rec['direction']=int(s)
            _rec['entry_px']=float(round(float(entry),6)); _rec['stop_px']=float(stop); _rec['tgt_px']=float(tgt)
            break
        gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
        _rec['disposition']='entered'
        trades.append((t,e,idx[e],round(float(entry),6),k,str(idx[k]),round(float(px),6),et,round(float(gross-cost),6)))
        if book is not None:
            book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=idx[e],direction=int(s),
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
