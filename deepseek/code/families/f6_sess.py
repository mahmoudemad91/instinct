"""F6 session-shift null: identical rule, different session anchor (London hours)."""
import sys, numpy as np, pandas as pd
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def daily_atr(days,h,l,c,n=14):
    dh=[h[s:e].max() for d,s,e in days]; dl=[l[s:e].min() for d,s,e in days]; dc=[c[e-1] for d,s,e in days]
    out=[np.nan]*len(days); prev=None; seed=[]
    for i in range(len(days)):
        tr=dh[i]-dl[i] if i==0 else max(dh[i]-dl[i],abs(dh[i]-dc[i-1]),abs(dl[i]-dc[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def days_of(x):
    d=np.array([t.date() for t in x.index]); out=[]; s=0
    for i in range(1,len(d)+1):
        if i==len(d) or d[i]!=d[s]:
            if i-s>=4: out.append((d[s],s,i))
            s=i
    return out
def stretch(days,o,h,l):
    vals=[]; res={}
    for d,s,e in days:
        op=o[s]; hi=h[s:e].max(); lo=l[s:e].min()
        vals.append(min(hi-op,op-lo))
        if len(vals)>=10: res[d]=sum(vals[-10:])/10
    return res
def run(pair,start_hour,k,a,b,arm='X2',tf='30min',cost_bp=1.06,cbuf=0.25,window_hours=8):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    hours=np.array([t.hour+t.minute/60.0 for t in idx])
    days=days_of(x); st=stretch(days,o,h,l); datr=daily_atr(days,h,l,c)
    trades=[]
    for di,(d,s,e) in enumerate(days):
        if d not in st or di<2: continue
        S=st[d]; A_day=datr[di-1]
        if S<=0 or np.isnan(A_day): continue
        start=None
        for i in range(s,e):
            if hours[i]>=start_hour-1e-9: start=i; break
        if start is None or start+3>e: continue
        orh=h[start:start+3].max(); orl=l[start:start+3].min()
        up=orh+k*S; dn=orl-k*S
        end=None
        for i in range(start,e):
            if hours[i]>=start_hour+window_hours-1e-9: end=i; break
        if end is None: end=e
        filled=None
        for i in range(start+3,end):
            A=A_day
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
        px=None; et=None
        for j in range(i,end):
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
        if px is None: px=c[end-1]; et='session'
        gross=(px-entry)*dirn/risk; cost=cost_bp*1e-4*entry/risk
        trades.append((i,i,idx[i],entry,j,str(idx[j]),px,et,gross-cost,dirn))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]
    for hh,lab in [(8.0,'London 08:00'),(13.0,'London 13:00'),(14.5,'NY 14:30')]:
        for c,b in [(0.25,1.0),(0.25,2.0)]:
            tr=run(pair,hh,1.0,1.5,b,arm='X2',cbuf=c)
            n=len(tr); m=sum(x[8] for x in tr)/n
            sd=(sum((v-m)**2 for v in [x[8] for x in tr])/(n-1))**0.5
            L=[x[8] for x in tr if x[9]>0]; S=[x[8] for x in tr if x[9]<0]
            print('%-6s %-12s c=%.2f b=%.1f n=%4d meanR=%+.4f t=%+.2f long %+.4f short %+.4f'%(pair,lab,c,b,n,m,m/(sd/n**0.5),sum(L)/len(L),sum(S)/len(S)))
