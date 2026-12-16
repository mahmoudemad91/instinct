"""Plain-break control for F2: Donchian breakout with no level requirement, same exits and cost.
Isolates whether the level contributes anything beyond a bare breakout."""
import sys, numpy as np, pandas as pd, f1_a
def run(pair,k,a,b,dirn=1,tf='4h',cost_bp=1.06):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values; h=x['h'].values; l=x['l'].values; c=x['c'].values
    atr=f1_a.atr_wilder(h,l,c); N=len(c); trades=[]; i=300
    while i<N-1:
        if np.isnan(atr[i]) or atr[i]<=0: i+=1; continue
        win_h=h[max(0,i-k):i].max(); win_l=l[max(0,i-k):i].min()
        s=0
        if dirn>0 and c[i]>win_h: s=1
        elif dirn<0 and c[i]<win_l: s=-1
        if s==0: i+=1; continue
        e=i+1; entry=o[e]; risk=a*atr[i]; stop=entry-risk*s; tgt=entry+b*atr[i]*s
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
                trades.append((i,e,0,round(float(entry),6),j,0,round(float(px),6),et,round(float(gross-cost),6))); i=j+1; done=True; break
        if not done: break
    return trades
if __name__=='__main__':
    pair=sys.argv[1]
    for k in [10,20,50]:
        for d in [1,-1]:
            for a,b in [(1.5,2.0),(1.0,3.0)]:
                r=run(pair,k,a,b,d)
                n=len(r); m=sum(r)/n; sd=(sum((v-m)**2 for v in r)/(n-1))**0.5
                print('%-7s k=%2d dir=%+d a=%.1f b=%.1f n=%4d meanR=%+.4f t=%+.2f'%(pair,k,d,a,b,n,m,m/(sd/n**0.5)))
