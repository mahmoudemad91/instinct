"""Breach-limited realistic band: solve for the risk that puts 60-day breach at 10%, then read pass there.

Sharpe convention: the Sharpe column is the PER-COMPONENT annualised net Sharpe. For N components with average
pairwise correlation rho the combined portfolio Sharpe is s*sqrt(N)/sqrt(1+(N-1)*rho).

Breach is monotone increasing in risk, so the breach-limited risk is found by bisection on log risk, 8 steps at 600
paths, then the point is re-measured at 3000 paths. Report the pass probability at that risk; the pass peak at
higher risk (where breach is 30 to 50 per cent) is not the programme's position and is not reported as one.
"""
import sys, os, json, math
sys.path.insert(0,'/workspace'); import sim_any
import numpy as np
from band import build, SHARPES, NS, RHOS
OUT='/workspace/rebuild/stage3/out'
TARGET=0.10

def bisect_risk(p):
    lo,hi=0.002,0.12
    for _ in range(8):
        mid=math.sqrt(lo*hi)
        b=sim_any.study(p,mid,'A',paths=600,seed=9)['b60']
        if b>TARGET: hi=mid
        else: lo=mid
    return math.sqrt(lo*hi)

def main():
    shape=sys.argv[1]; part=int(sys.argv[2])
    combos=[(s,n,rho) for s in SHARPES for n in NS for rho in RHOS]
    mine=combos[part*20:(part+1)*20]
    out={}
    for s,n,rho in mine:
        p=build(s,n,rho,shape)
        r=bisect_risk(p)
        st=sim_any.study(p,r,'A',paths=3000,seed=11)
        port=s*math.sqrt(n)/math.sqrt(1+(n-1)*rho)
        out['%.1f|%d|%.1f'%(s,n,rho)]=dict(port_sharpe=port,risk=r,p60=st['p60'],b60=st['b60'],p=st['p'])
        print('s %.1f n %d rho %.1f | port Sharpe %.2f | breach-limited r %.3f | pass60 %.1f%% breach60 %.1f%%'%(
            s,n,rho,port,r,100*st['p60'],100*st['b60']),flush=True)
    json.dump(out,open(os.path.join(OUT,'BAND2_%s_part%d.json'%(shape,part)),'w'),indent=1)

main()
