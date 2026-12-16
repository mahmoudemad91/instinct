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
def daily_atr(sess,o,h,l,c,n=14):
    dh=[max(h[s:e]) for d,s,e in sess]; dl=[min(l[s:e]) for d,s,e in sess]
    dc=[c[e-1] for d,s,e in sess]; do=[o[s] for d,s,e in sess]
    out=[None]*len(sess); prev=None; seed=[]
    for i in range(len(sess)):
        tr=dh[i]-dl[i] if i==0 else max(dh[i]-dl[i],abs(dh[i]-dc[i-1]),abs(dl[i]-dc[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def run(pair,theta,k,a,b,arm='X1',tf='30min',cost_bp=1.06,cbuf=0.25,atr_mode='m30'):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); sess=build_sessions(idx); datr=daily_atr(sess,o,h,l,c)
    hist=[]; stretch={}
    for d,s,e in sess:
        op=o[s]; hi=max(h[s:e]); lo=min(l[s:e])
        hist.append(min(hi-op,op-lo))
        if len(hist)>=10: stretch[d]=sum(hist[-10:])/10.0
    trades=[]
    for si,(d,s,e) in enumerate(sess):
        if d not in stretch: continue
        if atr_mode=='daily':
            if si<2 or datr[si-1] is None: continue
            A_day=datr[si-1]
        S=stretch[d]
        if S<=0: continue
        orh=max(h[s:s+3]); orl=min(l[s:s+3])
        longtrig=orh+k*S; shorttrig=orl-k*S
        got=False
        for i in range(s+3,e):
            A=atr[i] if atr_mode=='m30' else A_day
            if not A or A<=0: continue
            if h[i]>=longtrig:
                entry = o[i] if o[i]>longtrig else longtrig
                dirn=1; got=True; bi=i; break
            if l[i]<=shorttrig:
                entry = o[i] if o[i]<shorttrig else shorttrig
                dirn=-1; got=True; bi=i; break
        if not got: continue
        if arm=='X2':
            lv = orl if dirn>0 else orh
            stop = lv-cbuf*A if dirn>0 else lv+cbuf*A
            risk = abs(entry-stop); tgt = entry+b*A*dirn
        else:
            risk=a*A; stop=entry-risk*dirn; tgt=entry+b*A*dirn
        if risk<=0: continue
        px=None; et=None
        for j in range(bi,e):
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
        trades.append((bi,bi,idx[bi],round(float(entry),6),e-1,str(idx[e-1]),round(float(px),6),et,round(float(gross-cost),6)))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    arm=sys.argv[5] if len(sys.argv)>5 else 'X1'
    tr=run(pair,0.0,k,a,b,arm=arm)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,'k',k,arm,'n=',len(tr),'meanR=',round(m,4) if m else None)
