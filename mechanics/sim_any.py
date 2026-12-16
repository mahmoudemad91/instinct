"""Sizing study on any saved sequence: prereg 25/28 mechanics."""
import json, sys, numpy as np, statistics as st, datetime as dt
def load(path):
    seq=json.load(open(path))
    DATES=[dt.date.fromisoformat(s[0]) for s in seq]; RS=[s[1] for s in seq]
    CUM=[(d-DATES[0]).days for d in DATES]
    return DATES,RS,CUM
def study(path,risk,conv,paths=1000,seed=7,maxn=2500):
    DATES,RS,CUM=load(path); N=len(RS); SPAN=CUM[-1]
    rng=np.random.default_rng(seed); starts=rng.integers(0,N,paths)
    passes=[]; breach=0; inc=0; p60=0; b60=0
    for s0 in starts:
        bal=5000.0; init=5000.0; floor=init*0.90; phase=1; p1t=init*1.08; p2t=None
        day0=None; days=set(); done=None
        for step in range(maxn):
            j=(int(s0)+step)%N; off=CUM[j]+((int(s0)+step)//N)*SPAN
            if day0 is None: day0=off
            days.add(off); bal*=(1.0+risk*RS[j])
            if bal<=floor: done=('breach',off); break
            nd=len(days)
            if phase==1 and bal>=p1t and nd>=3:
                phase=2; p2t=bal*1.05
                if conv=='B': floor=bal*0.90
                days={off}
            elif phase==2 and bal>=p2t and nd>=3:
                done=('pass',off); break
        if done is None: inc+=1
        elif done[0]=='pass':
            dd=done[1]-day0; passes.append(dd)
            if dd<=60: p60+=1
        else:
            breach+=1
            if done[1]-day0<=60: b60+=1
    passes.sort()
    return dict(p=len(passes)/paths,p60=p60/paths,b=breach/paths,b60=b60/paths,inc=inc/paths,
                med=st.median(passes) if passes else None)
if __name__=='__main__':
    path=sys.argv[1]
    print('%-22s %5s %7s %7s %7s %7s %8s'%('sequence','risk','pass','pass60','breach','breach60','med_days'))
    for conv in ['A','B']:
        for r in [0.005,0.01,0.02,0.03,0.05]:
            s=study(path,r,conv)
            print('%-22s %4.1f%% %6.1f%% %6.1f%% %6.1f%% %6.1f%% %8s  [conv %s]'%(path.split('/')[-1][:22],r*100,100*s['p'],100*s['p60'],100*s['b'],100*s['b60'],s['med'],conv))
