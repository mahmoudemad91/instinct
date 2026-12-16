"""F6 impl A, INSTRUMENTED COPY of the frozen f6_a.py. FIVE declared changes, and no others:

  1. run() also appends a full trade record to `book`. Logic-neutral.
  2. it reads the rebuilt UTC panels in data/bars_v2. Logic-neutral.
  3. THE MID-BAR FILL RULE (register S3-01). F6 always fills at a level inside a bar, so the exit scan
     starts at the NEXT bar, except where the bar opened beyond the level and the fill is the open, in
     which case the fill bar itself is scanned. The frozen original scanned the fill bar unconditionally,
     which can let a trade exit before it enters. THIS IS THE ONE CHANGE THAT MOVES BEHAVIOUR.
  4. px and et are reset before the exit scan, immediately after the risk guard. THIS LINE IS LOAD-BEARING
     and must not be deleted as redundant. The scan's own first statement also resets px and et, and that
     inner reset shadows this one on every path where the scan runs at least once. It does NOT shadow it
     when the mid-bar rule empties the scan: a trade that fills at a level on the last bar of its session
     gets start_i equal to e, so the loop body never executes, and this line is the only thing that makes
     px None. The fallback below then closes the trade at the session's last close with reason `session`.
     Delete this line and such a trade silently inherits the previous session's exit price and reason.
     Measured, EURUSD theta 2.0 k 10 a 1.0 b 3.0 X1: 3 of 136 trades change, the first at
     2016-12-29 23:30 UTC from 1.05652/session to 1.05428/stop. The frozen original cannot reach this
     path at all, because it scans from the fill bar and its loop always runs once.
  5. it emits a per-session ledger to `led` with a disposition code. Logic-neutral.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F6 impl A: opening-range breakout, Crabel stretch. M30, London session, stop orders."""
import sys, numpy as np, pandas as pd
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def sessions(x):
    """yield (date, start_idx, end_idx_exclusive) for London sessions with >=4 bars"""
    day=np.array([d.date() for d in x.index])
    out=[]; start=0
    for i in range(1,len(day)+1):
        if i==len(day) or day[i]!=day[start]:
            if i-start>=4: out.append((day[start],start,i))
            start=i
    return out
def stretch_series(x,day_bounds):
    """10-day average of min(high-open, open-low) from completed London days."""
    vals=[]; out={}
    for d,s,e in day_bounds:
        o=x['o'].values[s]; h=x['h'].values[s:e].max(); l=x['l'].values[s:e].min()
        vals.append(min(h-o,o-l))
        if len(vals)>=10: out[d]=sum(vals[-10:])/10
    return out
def run(pair,theta,k,a,b,arm='X1',tf='30min',cost_bp=1.06,cbuf=0.25,sess_end=16,book=None,led=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); days=sessions(x); st=stretch_series(x,days)
    trades=[]
    for d,s,e in days:
        _rec={'session_date':str(d),'start_bar':int(s),'end_bar':int(e),'disposition':''}
        if led is not None: led.append(_rec)
        if d not in st:
            _rec['disposition']='no_stretch_history'; continue
        S=st[d]
        if S<=0:
            _rec['disposition']='stretch_nonpositive'; continue
        orh=h[s:s+3].max(); orl=l[s:s+3].min()
        up=orh+k*S; dn=orl-k*S
        filled=None
        for i in range(s+3,e):
            A=atr[i]
            if np.isnan(A) or A<=0: continue
            if h[i]>=up:
                px=o[i] if o[i]>up else up; filled=(i,1,px,A); break
            if l[i]<=dn:
                px=o[i] if o[i]<dn else dn; filled=(i,-1,px,A); break
        if filled is None: _rec['disposition']='no_trigger_in_session'; continue
        i,dirn,entry,A=filled
        if arm=='X2':
            lv=orl if dirn>0 else orh
            stop=lv-cbuf*A if dirn>0 else lv+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*dirn
        else:
            risk=a*A; stop=entry-risk*dirn; tgt=entry+b*A*dirn
        if risk<=0:
            _rec['disposition']='risk_nonpositive'; continue
        px=None; et=None   # CHANGE 4: reset per session. The frozen original kept the previous
                           # session's px/et when the exit loop did not run, which the mid-bar rule exposes.
        done=False
        # mid-bar fill rule: scan from the next bar unless the bar opened beyond the level
        start_i = i if entry == o[i] else i + 1
        for j in range(start_i,e):
            px=None; et=None
            if dirn>0:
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
        if px is None:
            px=c[e-1]; et='session'
        gross=(px-entry)*dirn/risk; cost=cost_bp*1e-4*entry/risk
        _rec['disposition']='entered'
        trades.append((i,i,idx[i],round(float(entry),6),e-1,str(idx[e-1]),round(float(px),6),et,round(float(gross-cost),6)))
        if book is not None:
            book.append(dict(sig_bar=int(i),entry_bar=int(i),entry_ts=str(idx[i]),direction=int(dirn),
                             entry_px=float(entry),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                             exit_bar=int(e-1),exit_ts=str(idx[e-1]),exit_px=float(px),exit_reason=et,
                             gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost)))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    arm=sys.argv[5] if len(sys.argv)>5 else 'X1'
    tr=run(pair,0.0,k,a,b,arm=arm)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,'k',k,arm,'n=',len(tr),'meanR=',round(m,4) if m else None)
