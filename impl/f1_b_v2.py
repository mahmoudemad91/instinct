"""F1 impl B, INSTRUMENTED COPY of the frozen f1_b.py. Two declared changes: run() also appends a full trade record to `book`, and it reads the rebuilt UTC panels in data/bars_v2.
The original at /workspace/f1_b.py is unchanged and its hash is in rebuild/stage0/code-manifest.sha256."""
"""F1 impl B: independent bar-by-bar state machine, written from the specification text.
No shared code with f1_a.py: own ATR recursion, own pattern tests, own position walk."""
import sys, csv, pandas as pd

def load(pair,tf='4h'):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(pair,tf))   # stage 3: rebuilt UTC panels
    return list(x['o']),list(x['h']),list(x['l']),list(x['c']),list(x.index)

def atr_series(h,l,c,n=14):
    out=[None]*len(c); prev=None; seed=[]
    for i in range(len(c)):
        if i==0: tr=h[0]-l[0]
        else: tr=max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1]))
        if i<=n:
            seed.append(tr)
            if i==n:
                prev=sum(seed[1:n+1])/n; out[i]=prev
        else:
            prev=(prev*(n-1)+tr)/n; out[i]=prev
    return out

def pattern(t,o,h,l,c,atr,theta):
    """returns +1/-1/0 for bar t, precedence C1,C2,C3,C4"""
    bt=abs(c[t]-o[t]); bt1=abs(c[t-1]-o[t-1]); rng=h[t]-l[t]
    th=theta*atr
    # C1 engulfing
    if c[t]>o[t] and c[t-1]<o[t-1] and bt>bt1 and c[t]>=h[t-1] and o[t]<=c[t-1] and bt>=th: return 1,1
    if c[t]<o[t] and c[t-1]>o[t-1] and bt>bt1 and c[t]<=l[t-1] and o[t]>=c[t-1] and bt>=th: return -1,1
    # C2 rejection
    lower=min(o[t],c[t])-l[t]; upper=h[t]-max(o[t],c[t])
    if lower>=2*bt and c[t]>=h[t]-rng/3.0 and lower>=(2+theta)*atr: return 1,2
    if upper>=2*bt and c[t]<=l[t]+rng/3.0 and upper>=(2+theta)*atr: return -1,2
    # C3 inside bar break
    if h[t-1]<h[t-2] and l[t-1]>l[t-2]:
        if c[t]>h[t-1] and bt>=th: return 1,3
        if c[t]<l[t-1] and bt>=th: return -1,3
    # C4 three-bar thrust
    if c[t]>o[t] and c[t-1]>o[t-1] and c[t-2]>o[t-2] and bt>bt1>abs(c[t-2]-o[t-2]) and bt>=th: return 1,4
    if c[t]<o[t] and c[t-1]<o[t-1] and c[t-2]<o[t-2] and bt>bt1>abs(c[t-2]-o[t-2]) and bt>=th: return -1,4
    return 0,0

def run(pair,theta,a,b,arm='X1',tf='4h',cost_bp=1.06,strict=False,cbuf=0.25,book=None):
    o,h,l,c,idx=load(pair,tf); atr=atr_series(h,l,c)
    trades=[]; t=300; n=len(c)
    while t<n-1:
        if atr[t] is None or atr[t]<=0: t+=1; continue
        s,pid=pattern(t,o,h,l,c,atr[t],theta)
        if s==0: t+=1; continue
        if strict:
            ok=False; want_low = s>0
            for p in range(t-2,1,-1):
                seg_l=l[p-2:p+3]; seg_h=h[p-2:p+3]
                if want_low:
                    isp = (l[p]==min(seg_l) and l[p]<min(l[p-2:p]) and l[p]<=min(l[p+1:p+3]))
                    if isp:
                        ok = abs(l[t]-l[p])<=theta*atr[t]; break
                else:
                    isp = (h[p]==max(seg_h) and h[p]>max(h[p-2:p]) and h[p]>=max(h[p+1:p+3]))
                    if isp:
                        ok = abs(h[t]-h[p])<=theta*atr[t]; break
            if not ok: t+=1; continue
        e=t+1; entry=o[e]
        if arm=='X2':
            if pid==2: inv=l[t] if s>0 else h[t]
            elif pid==3: inv=l[t-1] if s>0 else h[t-1]
            elif pid==4: inv=min(l[t-2],l[t-1],l[t]) if s>0 else max(h[t-2],h[t-1],h[t])
            else: inv=min(l[t-1],l[t]) if s>0 else max(h[t-1],h[t])
            stop=inv-cbuf*atr[t] if s>0 else inv+cbuf*atr[t]
            risk=abs(entry-stop)
            tgt=entry+b*atr[t]*s
        else:
            risk=a*atr[t]; stop=entry-risk*s; tgt=entry+b*atr[t]*s
        if risk<=0: t+=1; continue
        done=False
        for j in range(e,n):
            hit_stop=False; hit_tgt=False; px=None
            if s>0:
                if o[j]<=stop: hit_stop=True; px=o[j]
                elif o[j]>=tgt: hit_tgt=True; px=o[j]
                elif l[j]<=stop: hit_stop=True; px=stop
                elif h[j]>=tgt: hit_tgt=True; px=tgt
            else:
                if o[j]>=stop: hit_stop=True; px=o[j]
                elif o[j]<=tgt: hit_tgt=True; px=o[j]
                elif h[j]>=stop: hit_stop=True; px=stop
                elif l[j]<=tgt: hit_tgt=True; px=tgt
            if hit_stop or hit_tgt:
                gross=(px-entry)*s/risk; cost=cost_bp*1e-4*entry/risk
                rec=(t,e,idx[e],round(float(entry),6),j,str(idx[j]),round(float(px),6),
                     'stop' if hit_stop else 'target',round(float(gross-cost),6))
                trades.append(rec)
                if book is not None:
                    book.append(dict(sig_bar=int(t),entry_bar=int(e),entry_ts=str(idx[e]),direction=int(s),
                                     entry_px=float(entry),stop_px=float(stop),tgt_px=float(tgt),risk_dist=float(risk),
                                     exit_bar=int(j),exit_ts=str(idx[j]),exit_px=float(px),
                                     exit_reason=('stop' if hit_stop else 'target'),
                                     gross_r=float(gross),cost_r=float(cost),net_r=float(gross-cost)))
                t=j+1; done=True; break
        if not done: break
    return trades

if __name__=='__main__':
    pair=sys.argv[1]; theta=float(sys.argv[2]); a=float(sys.argv[3]); b=float(sys.argv[4])
    strict = len(sys.argv)>5 and sys.argv[5]=='strict'
    arm = sys.argv[6] if len(sys.argv)>6 else 'X1'
    cbuf = float(sys.argv[7]) if len(sys.argv)>7 else 0.25
    t=run(pair,theta,a,b,arm=arm,strict=strict,cbuf=cbuf)
    m=sum(r[8] for r in t)/len(t) if t else None
    print(pair,theta,a,b,arm,'n=',len(t),'meanR=',round(m,4) if m else None)
    with open('/tmp/f1b_%s_%s_%s_%s_%s_%s.csv'%(pair,theta,a,b,'S' if strict else 'L',arm),'w',newline='') as f:
        w=csv.writer(f)
        for r in t: w.writerow(r)
