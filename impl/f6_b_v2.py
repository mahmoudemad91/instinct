"""F6 impl B, INSTRUMENTED COPY of the frozen f6_b.py. FIVE declared changes, and no others:

  1. run() also appends a full trade record to `book`. Logic-neutral.
  2. it reads the rebuilt UTC panels in data/bars_v2. Logic-neutral.
  3. THE MID-BAR FILL RULE (register S3-01). F6 always fills at a level inside a bar, so the exit scan
     starts at the NEXT bar, except where the bar opened beyond the level and the fill is the open, in
     which case the fill bar itself is scanned. The frozen original scanned the fill bar unconditionally,
     which can let a trade exit before it enters. THIS IS THE ONE CHANGE THAT MOVES BEHAVIOUR.
  4. it emits a per-session ledger to `led` with a disposition code. Logic-neutral.
  5. `sess_end` is added to the signature. Logic-neutral and inert: it reaches nothing, because the
     session is the calendar day in both engines. Declared rather than omitted, because a reader diffing
     the signature will see it.
The original is unchanged; its hash is in rebuild/stage0/code-manifest.sha256."""
"""F6 impl B: independent rewrite. Own ATR, own session/stretch construction, own fill walk."""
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
def build_sessions(idx):
    days=[]; 
    for d in idx: 
        dd=d.date()
        if not days or days[-1][0]!=dd: days.append([dd,0,0])
        days[-1][2]+=1
    pos=0; out=[]
    for d,_,n in days:
        out.append((d,pos,pos+n)); pos+=n
    return [s for s in out if s[2]-s[1]>=4]
def run(pair,theta,k,a,b,arm='X1',tf='30min',cost_bp=1.06,cbuf=0.25,sess_end=16,book=None,led=None):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); sess=build_sessions(idx)
    hist=[]; stretch={}
    for d,s,e in sess:
        op=o[s]; hi=max(h[s:e]); lo=min(l[s:e])
        hist.append(min(hi-op,op-lo))
        if len(hist)>=10: stretch[d]=sum(hist[-10:])/10.0
    trades=[]
    for d,s,e in sess:
        _rec={'session_date':str(d),'start_bar':int(s),'end_bar':int(e),'disposition':''}
        if led is not None: led.append(_rec)
        if d not in stretch:
            _rec['disposition']='no_stretch_history'; continue
        S=stretch[d]
        if S<=0:
            _rec['disposition']='stretch_nonpositive'; continue
        orh=max(h[s:s+3]); orl=min(l[s:s+3])
        longtrig=orh+k*S; shorttrig=orl-k*S
        got=False
        for i in range(s+3,e):
            A=atr[i]
            if not A or A<=0: continue
            if h[i]>=longtrig:
                entry = o[i] if o[i]>longtrig else longtrig
                dirn=1; got=True; bi=i; break
            if l[i]<=shorttrig:
                entry = o[i] if o[i]<shorttrig else shorttrig
                dirn=-1; got=True; bi=i; break
        if not got: _rec['disposition']='no_trigger_in_session'; continue
        if arm=='X2':
            lv = orl if dirn>0 else orh
            stop = lv-cbuf*A if dirn>0 else lv+cbuf*A
            risk = abs(entry-stop); tgt = entry+b*A*dirn
        else:
            risk=a*A; stop=entry-risk*dirn; tgt=entry+b*A*dirn
        if risk<=0:
            _rec['disposition']='risk_nonpositive'; continue
        px=None; et=None
        # mid-bar fill rule: scan from the next bar unless the bar opened beyond the level
        start_i = bi if entry == o[bi] else bi + 1
        for j in range(start_i,e):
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
        if px is None: px=c[e-1]; et='session'
        gross=(px-entry)*dirn/risk; cost=cost_bp*1e-4*entry/risk
        _rec['disposition']='entered'
        trades.append((bi,bi,idx[bi],round(float(entry),6),e-1,str(idx[e-1]),round(float(px),6),et,round(float(gross-cost),6)))
        if book is not None:
            book.append(dict(sig_bar=int(bi),entry_bar=int(bi),entry_ts=str(idx[bi]),direction=int(dirn),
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
