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
def daily_atr_map(x,days,n=14):
    import numpy as np
    dh=[];dl=[];dc=[]
    for d,s,e in days:
        dh.append(x['h'].values[s:e].max()); dl.append(x['l'].values[s:e].min()); dc.append(x['c'].values[e-1])
    import numpy as _np
    a=_np.full(len(dh),_np.nan)
    tr=[max(dh[0]-dl[0],abs(dh[0]-dl[0]),abs(dl[0]-dl[0]))]
    for i in range(1,len(dh)):
        tr.append(max(dh[i]-dl[i],abs(dh[i]-dc[i-1]),abs(dl[i]-dc[i-1])))
    if len(tr)>n:
        a[n]=sum(tr[1:n+1])/n
        for i in range(n+1,len(tr)): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def run(pair,theta,k,a,b,arm='X1',tf='30min',cost_bp=1.06,cbuf=0.25,sess_end=16,atr_mode='m30'):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    atr=atr_wilder(h,l,c); days=sessions(x); st=stretch_series(x,days)
    datr=daily_atr_map(x,days) if atr_mode=='daily' else None
    day_index={d:i for i,(d,_,_) in enumerate(days)}
    trades=[]
    for di,(d,s,e) in enumerate(days):
        if d not in st: continue
        if atr_mode=='daily':
            prev=di-1
            if prev<1 or np.isnan(datr[prev]): continue
            A_day=datr[prev]
        S=st[d]
        if S<=0: continue
        orh=h[s:s+3].max(); orl=l[s:s+3].min()
        up=orh+k*S; dn=orl-k*S
        filled=None
        for i in range(s+3,e):
            A=atr[i] if atr_mode=='m30' else A_day
            if np.isnan(A) or A<=0: continue
            if h[i]>=up:
                px=o[i] if o[i]>up else up; filled=(i,1,px,A); break
            if l[i]<=dn:
                px=o[i] if o[i]<dn else dn; filled=(i,-1,px,A); break
        if filled is None: continue
        i,dirn,entry,A=filled
        if arm=='X2':
            lv=orl if dirn>0 else orh
            stop=lv-cbuf*A if dirn>0 else lv+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*dirn
        else:
            risk=a*A; stop=entry-risk*dirn; tgt=entry+b*A*dirn
        if risk<=0: continue
        done=False
        for j in range(i,e):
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
        trades.append((i,i,idx[i],round(float(entry),6),e-1,str(idx[e-1]),round(float(px),6),et,round(float(gross-cost),6),dirn))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    arm=sys.argv[5] if len(sys.argv)>5 else 'X1'
    tr=run(pair,0.0,k,a,b,arm=arm)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,'k',k,arm,'n=',len(tr),'meanR=',round(m,4) if m else None)
