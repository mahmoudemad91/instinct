"""F6 conformant: range 08:00-09:29 London, break window 09:30-15:59, exit at the 16:00 London close.
entry_mode 'touch' fills at the trigger when the bar's range reaches it; 'strict' requires a close beyond
the trigger and fills at the next bar's open. Stop arm and ATR mode as parameters."""
import sys, numpy as np, pandas as pd
def atr_wilder(h,l,c,n=14):
    N=len(h); tr=np.empty(N); tr[0]=h[0]-l[0]
    for i in range(1,N): tr[i]=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
    a=np.full(N,np.nan)
    if N>n:
        a[n]=tr[1:n+1].mean()
        for i in range(n+1,N): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def day_blocks(x):
    d=np.array([t.date() for t in x.index]); out=[]; s=0
    for i in range(1,len(d)+1):
        if i==len(d) or d[i]!=d[s]:
            out.append((d[s],s,i)); s=i
    return out
def daily_atr(blocks,h,l,c,n=14):
    dh=[h[s:e].max() for d,s,e in blocks]; dl=[l[s:e].min() for d,s,e in blocks]; dc=[c[e-1] for d,s,e in blocks]
    out=[np.nan]*len(blocks); prev=None; seed=[]
    for i in range(len(blocks)):
        tr=dh[i]-dl[i] if i==0 else max(dh[i]-dl[i],abs(dh[i]-dc[i-1]),abs(dl[i]-dc[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n: prev=sum(seed[1:])/n; out[i]=prev
        else: prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out
def stretch(blocks,o,h,l):
    vals=[]; res={}
    for d,s,e in blocks:
        op=o[s]; hi=h[s:e].max(); lo=l[s:e].min()
        vals.append(min(hi-op,op-lo))
        if len(vals)>=10: res[d]=sum(vals[-10:])/10
    return res
def run(pair,k,a,b,arm='X2',entry_mode='touch',atr_mode='daily',tf='30min',cost_bp=1.06,cbuf=0.25):
    x=pd.read_pickle('/workspace/data/bars/%s_%s.pkl'%(pair,tf))
    o=x['o'].values;h=x['h'].values;l=x['l'].values;c=x['c'].values; idx=x.index
    hours=np.array([t.hour+t.minute/60.0 for t in idx])
    blocks=day_blocks(x); st=stretch(blocks,o,h,l); datr=daily_atr(blocks,h,l,c)
    atr30=atr_wilder(h,l,c)
    trades=[]
    for di,(d,s,e) in enumerate(blocks):
        if d not in st or di<1: continue
        S=st[d]
        if S<=0: continue
        idxs=[i for i in range(s,e) if 8.0-1e-9<=hours[i]<9.5-1e-9]
        if len(idxs)<3: continue
        r0=idxs[0]
        orh=h[r0:r0+3].max(); orl=l[r0:r0+3].min()
        win=[i for i in range(s,e) if 9.5-1e-9<=hours[i]<16.0-1e-9]
        if not win: continue
        up=orh+k*S; dn=orl-k*S
        A_day=datr[di-1]
        filled=None
        for i in win:
            A = atr30[i] if atr_mode=='m30' else A_day
            if (isinstance(A,float) and np.isnan(A)) or A is None or A<=0: continue
            if entry_mode=='touch':
                if h[i]>=up: filled=(i,1,(o[i] if o[i]>up else up),A); break
                if l[i]<=dn: filled=(i,-1,(o[i] if o[i]<dn else dn),A); break
            else:
                if c[i]>up and i+1<=win[-1]: filled=(i+1,1,o[i+1],A); break
                if c[i]<dn and i+1<=win[-1]: filled=(i+1,-1,o[i+1],A); break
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
        for j in range(i,win[-1]+1):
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
        trades.append((i,i,idx[i],round(float(entry),6),win[-1],str(idx[win[-1]]),round(float(px),6),et,round(float(gross-cost),6),dirn))
    return trades
if __name__=='__main__':
    pair=sys.argv[1]; k=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    em=sys.argv[5] if len(sys.argv)>5 else 'touch'; am=sys.argv[6] if len(sys.argv)>6 else 'daily'
    arm=sys.argv[7] if len(sys.argv)>7 else 'X2'; cbuf=float(sys.argv[8]) if len(sys.argv)>8 else 0.25
    tr=run(pair,k,a,b,arm=arm,entry_mode=em,atr_mode=am,cbuf=cbuf)
    n=len(tr); m=sum(x[8] for x in tr)/n if n else None
    print(pair,k,em,am,arm,'n=',n,'meanR=',round(m,4) if m else None)
