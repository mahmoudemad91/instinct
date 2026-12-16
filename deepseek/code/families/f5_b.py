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
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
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
def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,mode='L',cbuf=0.25):
    key=(pair,tf)
    if key not in CACHE: CACHE[key]=build(pair,tf)
    x,UP,LO,SU,SL=CACHE[key]
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); N=len(c); trades=[]; t=300
    while t<N-1:
        A=atr[t]
        if not A or A<=0 or UP[t] is None or UP[t-1] is None: t+=1; continue
        up,lo,su,sl=UP[t],LO[t],SU[t],SL[t]
        width=up-lo
        if width<=0 or width>theta*A: t+=1; continue
        if mode=='S' and not su<sl: t+=1; continue
        s=0
        if c[t]>up and c[t-1]<=UP[t-1]: s=1
        elif c[t]<lo and c[t-1]>=LO[t-1]: s=-1
        if s==0: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            stop=lo-cbuf*A if s>0 else up+cbuf*A
            risk=abs(entry-stop); tgt=entry+b*A*s
        else:
            risk=a*A; stop=entry-risk*s; tgt=entry+b*A*s
        if risk<=0: t+=1; continue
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
        if px is None: break
        gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((t,e,idx[e],round(float(entry),6),k,str(idx[k]),round(float(px),6),et,round(float(gross-cost),6)))
        t=k+1
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    mode=sys.argv[5] if len(sys.argv)>5 else 'L'; arm=sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    tr=run(pair,theta,a,b,arm=arm,mode=mode,cbuf=cbuf)
    m=sum(x[8] for x in tr)/len(tr) if tr else None
    print(pair,mode,arm,theta,a,b,'n=',len(tr),'meanR=',round(m,4) if m else None)
