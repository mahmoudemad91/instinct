"""Donchian breakout control, implementation B. Written separately from control_plainbreak.py."""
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
def run(pair,k,a,b,dirn=1,tf='4h',cost_bp=1.06):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=list(x['o']);h=list(x['h']);l=list(x['l']);c=list(x['c']); idx=x.index
    atr=atr_list(h,l,c); N=len(c); trades=[]; i=300
    while i<N-1:
        if not atr[i] or atr[i]<=0: i+=1; continue
        lo=max(0,i-k)
        s=0
        if dirn>0 and c[i]>max(h[lo:i]): s=1
        elif dirn<0 and c[i]<min(l[lo:i]): s=-1
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; risk=a*atr[i]
        stop=entry-risk*s; tgt=entry+b*atr[i]*s
        px=None; et=None
        for j in range(e,N):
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
            if et: break
        if px is None: break
        gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((i,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),et,round(float(gross-cost),6)))
        i=j+1
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=int(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4]); d=int(sys.argv[5])
    tr=run(pair,k,a,b,d)
    print(pair,k,d,len(tr),round(sum(x[8] for x in tr)/len(tr),4))
