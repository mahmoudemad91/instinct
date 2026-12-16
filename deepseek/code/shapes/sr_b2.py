"""Shapes 47-62, implementation B. Separate construction: lists, explicit scans, own exit loop."""
import sys
sys.path.insert(0,'/workspace/sr')
from spec import *
import sr_b
def mn(v,n):
    return min(v) if v else None
def mx(v,n):
    return max(v) if v else None
def fire(C,t,st,P):
    N=P.get('N',20); X=P.get('X',6); K=P.get('K',3); imp=P.get('imp',2.0); reg=P.get('reg',50)
    o,h,l,c=C['o'],C['h'],C['l'],C['c']; A=C['atr'][t]
    if not A or A<=0 or t<max(300,reg+2): return 0
    R=[h[i]-l[i] for i in range(t-12,t+1)]
    def HH(nn,tt): return mx(h[max(0,tt-nn):tt],nn)
    def LL(nn,tt): return mn(l[max(0,tt-nn):tt],nn)
    if st==47:
        if c[t]>HH(N,t): return 1
        if c[t]<LL(N,t): return -1
        return 0
    if st==48:
        H=HH(N,t); L=LL(N,t)
        if H is None or L is None: return 0
        med=sorted([max(h[i-N:i])-min(l[i-N:i]) for i in range(max(301,t-200),t)])
        if not med: return 0
        m=med[len(med)//2]
        if (H-L)>0.75*m: return 0
        if c[t]>H: return 1
        if c[t]<L: return -1
        return 0
    if st==49:
        for d in (1,-1):
            v=HH(N,t-X-1) if d>0 else LL(N,t-X-1)
            if v is None: continue
            hit=None
            b=t-1
            while b>=max(300,t-X):
                if d>0 and c[b]>v: hit=b; break
                if d<0 and c[b]<v: hit=b; break
                b-=1
            if hit is None: continue
            if d>0 and l[t]<=v and c[t]>v: return 1
            if d<0 and h[t]>=v and c[t]<v: return -1
        return 0
    if st in (50,51,52):
        H=HH(N,t); L=LL(N,t)
        if H is None or L is None: return 0
        if st!=52 and h[t]>H and c[t]<H: return -1
        if st!=51 and l[t]<L and c[t]>L: return 1
        return 0
    if st==53:
        ok=True
        for i in range(K):
            if not R[-2-i]<R[-3-i]: ok=False
        if ok and R[-1]>1.5*R[-2]:
            return 1 if c[t]>o[t] else -1
        return 0
    if st==54:
        m=t-1
        while m>=max(300,t-3):
            k=0
            while k<K and h[m-k]<=h[m-k-1] and l[m-k]>=l[m-k-1]: k+=1
            if k>=K:
                H=max(h[m-k+1:m+1]); L=min(l[m-k+1:m+1])
                if c[t]>H: return 1
                if c[t]<L: return -1
                return 0
            m-=1
        return 0
    if st in (55,59):
        hs=[];ls=[]
        for i in range(t-1,max(299,t-40),-1):
            if C['phi'][i] is not None and (not hs or C['phi'][i]!=hs[-1]): hs.append(C['phi'][i])
            if C['plo'][i] is not None and (not ls or C['plo'][i]!=ls[-1]): ls.append(C['plo'][i])
            if len(hs)>=2 and len(ls)>=2: break
        if len(hs)<2 or len(ls)<2: return 0
        if not (hs[0]<hs[1] and ls[0]>ls[1]): return 0
        if st==59 and not ((hs[0]-ls[0])<(hs[1]-ls[1])): return 0
        if c[t]>hs[0]: return 1
        if c[t]<ls[0]: return -1
        return 0
    if st in (56,57):
        d=1 if st==56 else -1
        b=t-1
        while b>=max(300,t-6):
            imp_ok=(c[b]-o[b])>=imp*A*0.5 and c[b]>c[b-1] if d>0 else (o[b]-c[b])>=imp*A*0.5 and c[b]<c[b-1]
            if imp_ok and b+1<=t-1:
                if d>0 and max(h[b+1:t])<=h[b] and c[t]>max(h[b+1:t]): return 1
                if d<0 and min(l[b+1:t])>=l[b] and c[t]<min(l[b+1:t]): return -1
                if d>0 and max(h[b+1:t])>h[b]: b-=1; continue
                if d<0 and min(l[b+1:t])<l[b]: b-=1; continue
            b-=1
        return 0
    if st==58:
        y=c[t-reg:t]
        n=len(y); sx=sum(range(n)); sxx=sum(i*i for i in range(n)); sy=sum(y); sxy=sum(i*y[i] for i in range(n))
        den=n*sxx-sx*sx
        if den==0: return 0
        b1=(n*sxy-sx*sy)/den; b0=(sy-b1*sx)/n
        fit=[b0+b1*i for i in range(n)]
        sd=(sum((y[i]-fit[i])**2 for i in range(n))/n)**0.5
        if c[t]>fit[-1]+max(1.0*A,2.0*sd): return 1
        if c[t]<fit[-1]-max(1.0*A,2.0*sd): return -1
        return 0
    if st==60:
        for d in (1,-1):
            b=t-1
            while b>=max(300,t-X):
                v=HH(N,b) if d>0 else LL(N,b)
                if v is not None and ((c[b]>v) if d>0 else (c[b]<v)):
                    if d>0 and l[t]<=v and c[t]>=v: return 1
                    if d<0 and h[t]>=v and c[t]<=v: return -1
                    break
                b-=1
        return 0
    if st==61:
        for i in range(K):
            if not R[-1-i]>R[-2-i]: return 0
        return 1 if c[t]>o[t] else -1
    if st==62:
        H=HH(N,t-X-1); L=LL(N,t-X-1)
        if H is None or L is None: return 0
        out=0
        b=t-1
        while b>=max(300,t-X):
            if c[b]>H: out=1; break
            if c[b]<L: out=-1; break
            b-=1
        if out==1 and c[t]<H: return -1
        if out==-1 and c[t]>L: return 1
        return 0
    return 0
def run(pair,st,P,tf='4h'):
    C=sr_b.build(pair,tf); o,h,l,c,A=C['o'],C['h'],C['l'],C['c'],C['atr']; n=C['n']; res=[]
    for t in range(300,n-1):
        d=fire(C,t,st,P)
        if d==0: continue
        e=t+1; entry=o[e]; risk=A_STOP*A[t]
        if not risk or risk<=0: continue
        stop=entry-risk*d; tgt=entry+B_TGT*A[t]*d; px=None; et=None
        for j in range(e,min(n,e+MAXHOLD+1)):
            if d>0:
                if o[j]<=stop: px,et=o[j],'stop'; break
                if o[j]>=tgt: px,et=o[j],'target'; break
                if l[j]<=stop: px,et=stop,'stop'; break
                if h[j]>=tgt: px,et=tgt,'target'; break
            else:
                if o[j]>=stop: px,et=o[j],'stop'; break
                if o[j]<=tgt: px,et=o[j],'target'; break
                if h[j]>=stop: px,et=stop,'stop'; break
                if l[j]<=tgt: px,et=tgt,'target'; break
        if px is None:
            if e+MAXHOLD>=n: continue
            px,et=c[e+MAXHOLD],'time'
        g=(px-entry)*d/risk; cost=COST_BP*1e-4*entry/risk
        res.append((t,e,float(entry),et,float(px),d,round(float(g-cost),6)))
    return res
