"""Pass probability at the owner's 1 per cent risk cap, across the same band. This is the programme's position column."""
import sys, os, json
sys.path.insert(0,'/workspace'); import sim_any
from band import build, SHARPES, NS, RHOS
OUT='/workspace/rebuild/stage3/out'
shape=sys.argv[1]; part=int(sys.argv[2])
combos=[(s,n,rho) for s in SHARPES for n in NS for rho in RHOS][part*20:(part+1)*20]
out={}
for s,n,rho in combos:
    p=build(s,n,rho,shape)
    st=sim_any.study(p,0.01,'A',paths=1500,seed=11)
    out['%.1f|%d|%.1f'%(s,n,rho)]=dict(p60=st['p60'],b60=st['b60'])
    print('s %.1f n %d rho %.1f | at 1%% cap pass60 %.1f%% breach60 %.1f%%'%(s,n,rho,100*st['p60'],100*st['b60']),flush=True)
json.dump(out,open(os.path.join(OUT,'BAND3_%s_part%d.json'%(shape,part)),'w'),indent=1)
