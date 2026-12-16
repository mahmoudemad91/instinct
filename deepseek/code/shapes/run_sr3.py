import sys,json,math,warnings
warnings.filterwarnings('ignore'); sys.path.insert(0,'/workspace/sr')
from multiprocessing import Pool
import sr_a3 as sr_a2, sr_b3 as sr_b2
from spec import *
def stats(tr):
    n=len(tr)
    if n<30: return dict(n=n,meanR=None,t=None,L=None,S=None)
    r=[x[7] for x in tr]; m=sum(r)/n; sd=(sum((v-m)**2 for v in r)/(n-1))**0.5
    t=m/(sd/math.sqrt(n)) if sd>0 else None
    L=[x[7] for x in tr if x[6]>0]; S=[x[7] for x in tr if x[6]<0]
    return dict(n=n,meanR=round(m,5),t=round(t,3) if t else None,
                L=round(sum(L)/len(L),5) if L else None,S=round(sum(S)/len(S),5) if S else None)
def job(a):
    pair,st,P=a
    A=sr_a2.run(pair,st,P); B=sr_b2.run(pair,st,P)
    if len(A)!=len(B): g=dict(agree=False,nA=len(A),nB=len(B),ed=None,td=None)
    else:
        ed=sum(1 for x,y in zip(A,B) if abs(x[2]-y[2])>1e-9); td=sum(1 for x,y in zip(A,B) if x[4]!=y[3])
        g=dict(agree=(ed==0 and td==0),nA=len(A),ed=ed,td=td)
    return (pair,st,stats(A),g)
if __name__=='__main__':
    pairs=sys.argv[1].split(','); sts=[int(x) for x in sys.argv[2].split(',')]
    P=dict(tol=0.25,disp=1.0,pin=0.33,dt=10,X=6,N=20)
    if len(sys.argv)>3: P.update(json.loads(sys.argv[3]))
    done=set()
    import os,glob
    for f in glob.glob('/workspace/sr/out3_*.jsonl'):
        if 'n10' in f: continue
        for l in open(f):
            l=l.strip()
            if l.startswith('{'):
                d=json.loads(l); done.add((d['pair'],d['st']))
    jobs=[(p,s,P) for p in pairs for s in sts if (p,s) not in done]
    print('todo',len(jobs),flush=True)
    with Pool(12) as pool:
        for r in pool.imap_unordered(job,jobs):
            print(json.dumps(dict(pair=r[0],st=r[1],**r[2],gate=r[3])),flush=True)
