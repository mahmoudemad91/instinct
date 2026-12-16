"""F6 conformant, implementation D, written independently of f6_c.py."""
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
def sessions(idx):
    out=[]; cur=None
    for k,t in enumerate(idx):
        d=t.date()
        if cur is None or cur[0]!=d:
            if cur: out.append((cur[0],cur[1],k))
            cur=(d,k)
    out.append((cur[0],cur[1],len(idx)))
    return out
def daily_series(sess,h,l,c,o):
    vals=[]; atrs=[]; prev=None; seed=[]
    for d,s,e in sess:
        hi=max(h[s:e]); lo=min(l[s:e]); cl=c[e-1]; op=o[s]
        vals.append(min(hi-op,op-lo))
        tr=hi-lo if not atrs else max(hi-lo,abs(hi-c[s-1]),abs(lo-c[s-1]))
        atrs.append(tr)
        if len(atrs)==15: prev=sum(atrs[1:])/15.0
    return vals,atrs
def run(pair,k,a,b,arm='X2',entry_mode='touch',atr_mode='daily',tf='30min',cost_bp=1.06,cbuf=0.25):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    hours=[t.hour+t.minute/60.0 for t in idx]
    sess=sessions(idx); a30=atr_list(h,l,c)
    # daily ATR and stretch from completed days
    dtr=[]; dmin=[]; prevA=None; seed=[]
    stretch={}; satr={}
    for di,(d,s,e) in enumerate(sess):
        hi=max(h[s:e]); lo=min(l[s:e]); op=o[s]
        dmin.append(min(hi-op,op-lo))
        tr=hi-lo if di==0 else max(hi-lo,abs(hi-c[s-1]),abs(lo-c[s-1]))
        dtr.append(tr)
        if di==14: prevA=sum(dtr[1:15])/14.0; satr[d]=prevA
        elif di>14: prevA=(prevA*13+dtr[di])/14.0; satr[d]=prevA
        if len(dmin)>=10: stretch[d]=sum(dmin[-10:])/10.0
    trades=[]
    for di,(d,s,e) in enumerate(sess):
        if d not in stretch or di==0: continue
        S=stretch[d]
        if S<=0: continue
        rb=[i for i in range(s,e) if 8.0<=hours[i]<9.5]
        if len(rb)<3: continue
        orh=max(h[rb[0]:rb[0]+3]); orl=min(l[rb[0]:rb[0]+3])
        win=[i for i in range(s,e) if 9.5<=hours[i]<16.0]
        if not win: continue
        up=orh+k*S; dn=orl-k*S
        Ad=satr.get(sess[di-1][0])
        got=False
        for i in win:
            A=a30[i] if atr_mode=='m30' else Ad
            if A is None or A!=A or A<=0: continue
            if entry_mode=='touch':
                if h[i]>=up: entry=max(up,o[i]); dirn=1; got=True; bi=i; break
                if l[i]<=dn: entry=min(dn,o[i]); dirn=-1; got=True; bi=i; break
            else:
                if c[i]>up and i<win[-1]: entry=o[i+1]; dirn=1; got=True; bi=i+1; break
                if c[i]<dn and i<win[-1]: entry=o[i+1]; dirn=-1; got=True; bi=i+1; break
        if not got: continue
        if arm=='X2':
            lv=orl if dirn>0 else orh
            stop=lv-cbuf*A if dirn>0 else lv+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*dirn
        else:
            risk=a*A; stop=entry-risk*dirn; tgt=entry+b*A*dirn
        if risk<=0: continue
        px=None; et=None
        for j in range(bi,win[-1]+1):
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
        if px is None: px=c[win[-1]]; et='close'
        gross=(px-entry)*dirn/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((bi,bi,idx[bi],round(float(entry),6),win[-1],str(idx[win[-1]]),round(float(px),6),et,round(float(gross-cost),6),dirn))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    em=sys.argv[5] if len(sys.argv)>5 else 'touch'; am=sys.argv[6] if len(sys.argv)>6 else 'daily'
    arm=sys.argv[7] if len(sys.argv)>7 else 'X2'; cbuf=float(sys.argv[8]) if len(sys.argv)>8 else 0.25
    tr=run(pair,k,a,b,arm=arm,entry_mode=em,atr_mode=am,cbuf=cbuf)
    n=len(tr); m=sum(x[8] for x in tr)/n if n else None
    print(pair,k,em,am,arm,'n=',n,'meanR=',round(m,4) if m else None)
