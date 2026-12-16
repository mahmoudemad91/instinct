"""Headline cells re-measured: bisection at 2000 paths, final at 6000 paths, so the 10 per cent breach limit is held tightly."""
import sys, math, json
sys.path.insert(0,'/workspace'); import sim_any
from band import build
OUT='/workspace/rebuild/stage3/out'
TARGET=0.10
res={}
for shape in ['normal','t3']:
    for s in [0.8,1.0]:
        for n in [4]:
            for rho in [0.2,0.4]:
                p=build(s,n,rho,shape)
                lo,hi=0.002,0.12
                for _ in range(9):
                    mid=math.sqrt(lo*hi)
                    b=sim_any.study(p,mid,'A',paths=2000,seed=9)['b60']
                    if b>TARGET: hi=mid
                    else: lo=mid
                r=math.sqrt(lo*hi)
                st=sim_any.study(p,r,'A',paths=6000,seed=13)
                port=s*math.sqrt(n)/math.sqrt(1+(n-1)*rho)
                res['%s|%.1f|%d|%.1f'%(shape,s,n,rho)]=dict(risk=r,p60=st['p60'],b60=st['b60'],port=port)
                print('%s s %.1f n %d rho %.1f | port %.2f | r %.3f | pass60 %.1f%% breach60 %.1f%%'%(shape,s,n,rho,port,r,100*st['p60'],100*st['b60']),flush=True)
json.dump(res,open(OUT+'/BAND_HEAD.json','w'),indent=1)
