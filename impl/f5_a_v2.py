"""F5 impl A, INSTRUMENTED COPY of the frozen f5_a.py. FOUR declared changes, and no others:

  1. run() also appends a full trade record to `book`. Logic-neutral.
  2. it reads the rebuilt UTC panels in data/bars_v2. Logic-neutral.
  3. it emits a per-bar ledger to `led`: one record per scan bar, carrying a disposition code, and every
     branch that skipped a bar is labelled rather than left as a bare `continue`. The six codes are
     atr_unavailable, line_unavailable, channel_too_wide_or_invalid, slope_gate, no_break and
     risk_nonpositive. Logic-neutral: the branches themselves are unchanged, they are only named.
  4. DECLARED CHANGE 5 (stage 5, censoring): the record written on the no-exit-before-end-of-data branch
     also carries the censored entry's identifying fields (entry bar, entry time, direction, entry price,
     stop, target). Logic-neutral: that branch still books nothing and still breaks the loop.
No trading logic is altered. These families fill at the next bar's open, so the mid-bar rule of register
S3-01 does not apply to them. The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F5 impl A: chart geometry. Two fitted lines through the last two pivot highs and last two pivot lows."""
import sys, numpy as np, pandas as pd
W=60
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def pivots(h,l):
    N=len(h); ph=[]; pl=[]
    for i in range(2,N-2):
        if h[i]==max(h[i-2:i+3]) and h[i]>max(h[i-2:i]) and h[i]>=max(h[i+1:i+3]): ph.append(i)
        if l[i]==min(l[i-2:i+3]) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3]): pl.append(i)
    return ph,pl
def lines_at(t,ph,pl,h,l):
    hs=[i for i in ph if i<=t-2 and i>=t-W]
    ls=[i for i in pl if i<=t-2 and i>=t-W]
    if len(hs)<2 or len(ls)<2: return None
    i1,i2=hs[-2],hs[-1]; j1,j2=ls[-2],ls[-1]
    if i2==i1 or j2==j1: return None
    su=(h[i2]-h[i1])/(i2-i1); sl=(l[j2]-l[j1])/(j2-j1)
    up=h[i2]+su*(t-i2); lo=l[j2]+sl*(t-j2)
    return up,lo,su,sl
import bisect, functools
@functools.lru_cache(maxsize=8)
def line_arrays(pair,tf='4h'):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    h=x['h'].values; l=x['l'].values
    ph,pl=pivots(h,l); N=len(h)
    UP=np.full(N,np.nan); LO=np.full(N,np.nan); SU=np.full(N,np.nan); SL=np.full(N,np.nan)
    for t in range(N):
        hs=[i for i in ph if i<=t-2 and i>=t-W]
        ls=[i for i in pl if i<=t-2 and i>=t-W]
        if len(hs)<2 or len(ls)<2: continue
        i1,i2=hs[-2],hs[-1]; j1,j2=ls[-2],ls[-1]
        if i2==i1 or j2==j1: continue
        su=(h[i2]-h[i1])/(i2-i1); sl=(l[j2]-l[j1])/(j2-j1)
        UP[t]=h[i2]+su*(t-i2); LO[t]=l[j2]+sl*(t-j2); SU[t]=su; SL[t]=sl
    return UP,LO,SU,SL
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25,book=None,led=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); UP,LO,SU,SL=line_arrays(pair,tf)
    trades=[]; i=300
    while i<len(c)-1:
        _rec={'bar':int(i),'ts':str(idx[i]),'disposition':''}
        if led is not None: led.append(_rec)
        A=atr[i]
        if np.isnan(A) or A<=0:
            _rec['disposition']='atr_unavailable'; i+=1; continue
        if np.isnan(UP[i]) or np.isnan(UP[i-1]):
            _rec['disposition']='line_unavailable'; i+=1; continue
        up,lo,su,sl=UP[i],LO[i],SU[i],SL[i]; up0=UP[i-1]; lo0=LO[i-1]
        width=up-lo
        if width<=0 or width>theta*A:
            _rec['disposition']='channel_too_wide_or_invalid'; i+=1; continue
        if mode=='S' and not (su<sl):
            _rec['disposition']='slope_gate'; i+=1; continue
        s=0
        if c[i]>up and c[i-1]<=up0: s=1
        elif c[i]<lo and c[i-1]>=lo0: s=-1
        if s==0:
            _rec['disposition']='no_break'; i+=1; continue
        e=i+1; entry=o[e]
        if arm=='X2':
            stop=lo-cbuf*A if s>0 else up+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*s
        else:
            risk=a*A; stop=entry-risk*s; tgt=entry+b*A*s
        if risk<=0:
            _rec['disposition']='risk_nonpositive'; i+=1; continue
        done=False
        for k in range(e,len(c)):
            px=None; et=None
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
            if et:
                gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
                trades.append((i,e,idx[e],round(float(entry),6),k,str(idx[k]),round(float(px),6),et,round(float(gross-cost),6)))
                _rec['disposition']='entered'
                if book is not None:
                    book.append(dict(sig_bar=int(i),entry_bar=int(e),entry_ts=idx[e],direction=int(s),
                                     entry_px=float(round(float(entry),6)),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(k),exit_ts=str(idx[k]),exit_px=float(round(float(px),6)),exit_reason=et,
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(round(float(gross-cost),6))))
                i=k+1; done=True; break
        if not done:
            # DECLARED CHANGE 5 (stage 5, censoring): the record now carries the identifying fields of
            # the censored entry (spec F5-CENSORING.md 4.4). No trading logic changed; this branch still
            # books nothing and still breaks the loop exactly as before.
            _rec['disposition']='no_exit_before_end_of_data'
            _rec['entry_bar']=int(e); _rec['entry_ts']=str(idx[e]); _rec['direction']=int(s)
            _rec['entry_px']=float(round(float(entry),6)); _rec['stop_px']=float(stop); _rec['tgt_px']=float(tgt)
            break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
