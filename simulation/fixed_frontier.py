"""The requirement under the owner's own rules: risk fixed at exactly 1 per cent per trade.

For each per-component net Sharpe 0.5 to 5.0 in steps of 0.5, each component count 1 to 6, and average pairwise
correlation 0, 0.2 and 0.4, report the 60-day pass and breach probability at a fixed 1 per cent risk per trade.
No risk is chosen, nothing is optimised: the risk is the owner's cap.

Sharpe convention: the Sharpe grid is the PER-COMPONENT annualised net Sharpe; combined portfolio Sharpe is
s*sqrt(N)/sqrt(1+(N-1)*rho), which is reported beside every cell.
"""
import sys, os, json, math
sys.path.insert(0,'/workspace'); import sim_any
from band import build
OUT='/workspace/rebuild/stage3/out'
S=[0.5,1.0,1.5,2.0,2.5,3.0,3.5,4.0,4.5,5.0]
N=[1,2,3,4,5,6]
RHO=[0.0,0.2,0.4]
def main():
    shape=sys.argv[1]; part=int(sys.argv[2])
    cells=[(s,n,r) for r in RHO for n in N for s in S]
    mine=cells[part*30:(part+1)*30]
    out={}
    for s,n,r in mine:
        p=build(s,n,r,shape)
        st=sim_any.study(p,0.01,'A',paths=2000,seed=11)
        port=s*math.sqrt(n)/math.sqrt(1+(n-1)*r)
        out['%.1f|%d|%.1f'%(s,n,r)]=dict(port=port,p60=st['p60'],b60=st['b60'])
        print('%s s %.1f n %d rho %.1f | port Sharpe %.2f | pass60 %.1f%% breach60 %.1f%%'%(shape,s,n,r,port,100*st['p60'],100*st['b60']),flush=True)
    json.dump(out,open(OUT+'/FIXED1_%s_part%d.json'%(shape,part),'w'),indent=1)
main()
