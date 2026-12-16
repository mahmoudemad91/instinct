"""Injection power experiment on the real F1 sweep, with the whole selection repeated in every replicate.

Design, fixed before running:
- The search is the family's actual 540 configurations, not a generic calculation, and every cell is re-tested in
  every replicate from per-day aggregates, so the selection problem is inside the simulation rather than assumed away.
- Resampling preserves the empirical distribution and its temporal structure: a moving-block bootstrap over the
  calendar of entry days (block length 2, the data-chosen length from dependence.py), with the same day selections
  reused across scenarios so scenarios differ only by the injected effect.
- The effect is injected into net R per trade of the planted configuration: sums shift by delta x count, sums of
  squares by 2 x delta x sum + delta^2 x count. Costs are untouched, so a "positive gross wiped out by cost"
  scenario is an injection of gross edge minus that cell's measured mean cost.
- Decision thresholds: 4.899 (the programme-wide bar that accounts for 3,780 configurations) and 3.052 (nominal).
- Reported separately: probability of detecting anything (max t above the threshold), and probability of selecting
  the correct configuration (argmax is the planted cell).
"""
import sys, os, csv, math, json
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3/impl'); sys.path.insert(0,'/workspace/rebuild/stage5')
import numpy as np
OUT='/workspace/rebuild/stage3/out'
BAR_PROG=4.899; BAR_NOM=3.052

def rows(p): return list(csv.DictReader([l for l in open(p) if not l.startswith('#')]))

def main():
    fam=sys.argv[1] if len(sys.argv)>1 else 'F1'
    B=int(sys.argv[2]) if len(sys.argv)>2 else 2000
    d=np.load(os.path.join(OUT,'DEP_%s.npz'%fam),allow_pickle=True)
    cnt=d['count'].astype(np.float64); sm=d['sum'].astype(np.float64); sq=d['sumsq'].astype(np.float64)
    days=d['days']; N=len(days); C=cnt.shape[0]
    rng=np.random.default_rng(777)
    L=2; nb=math.ceil(N/L)
    # common day selections, reused by every scenario
    W=np.zeros((B,N),dtype=np.float32)
    for b in range(B):
        starts=rng.integers(0,N,size=nb)
        sel=np.concatenate([(s+np.arange(L))%N for s in starts])[:N]
        np.add.at(W[b],sel,1.0)
    # raw day counts: the resample has the same number of days as the original, so sums are on the same scale
    # Null world: centre every cell's net R at zero, so the simulated world contains no edge anywhere. Without this
    # the resample reproduces the observed positive cell and the false-positive rate measures the data, not the null.
    mu=sm.sum(1)/np.maximum(cnt.sum(1),1)
    sm=sm-mu[:,None]*cnt
    sq=sq-2*mu[:,None]*sm-mu[:,None]*mu[:,None]*cnt
    pc=rows(os.path.join(OUT,'PERCELL_%s.csv'%fam))
    cost=np.array([float(x['mean_cost_r']) for x in pc])
    planted=int(np.argmax([float(x['t']) for x in pc]))
    # base per-replicate sums
    n_all=np.empty((B,C)); s_all=np.empty((B,C)); q_all=np.empty((B,C))
    for b in range(B):
        w=W[b]
        n_all[b]=cnt@w; s_all[b]=sm@w; q_all[b]=sq@w
    def tvec(n,s,q):
        m=s/np.maximum(n,1e-12)
        var=(q-s*s/np.maximum(n,1e-12))/np.maximum(n-1,1)
        sd=np.sqrt(np.maximum(var,0))
        with np.errstate(divide='ignore',invalid='ignore'):
            t=m/(sd/np.sqrt(np.maximum(n,1e-12)))
        return np.nan_to_num(t)
    scen=[('null: no edge anywhere',dict(kind='none',delta=0.0))]
    for delta in (0.02,0.03,0.05,0.06,0.07,0.075,0.10,0.15):
        scen.append(('uniform %.3f'%delta,dict(kind='uniform',delta=delta)))
    for delta in (0.02,0.04,0.06,0.08,0.10,0.15,0.20,0.25):
        scen.append(('sparse %.3f one planted cell'%delta,dict(kind='sparse',delta=delta)))
    scen.append(('planted gross 0.15 minus its cost',dict(kind='sparse',delta=0.15,costwipe=True)))
    scen.append(('planted gross -0.15 with cost added',dict(kind='sparse',delta=-0.15)))
    out={}
    for name,cfg in scen:
        det_p=0; det_n=0; correct=0
        for b in range(B):
            n=n_all[b].copy(); s=s_all[b].copy(); q=q_all[b].copy()
            if cfg['kind']=='none':
                pass
            elif cfg['kind']=='uniform':
                dl=cfg['delta']; s=s+dl*n; q=q+2*dl*s_all[b]+dl*dl*n
            else:
                dl=cfg['delta']
                if cfg.get('costwipe'): dl=dl-cost[planted]
                n_p=n[planted]; s_p=s[planted]; q_p=q[planted]
                s[planted]=s_p+dl*n_p; q[planted]=q_p+2*dl*s_p+dl*dl*n_p
            t=tvec(n,s,q)
            mx=np.nanmax(t)
            if mx>=BAR_PROG: det_p+=1
            if mx>=BAR_NOM: det_n+=1
            if int(np.nanargmax(t))==planted: correct+=1
        out[name]=dict(detect_prog=det_p/B, detect_nom=det_n/B, select_planted=correct/B, delta=cfg['delta'],
                       kind=cfg['kind'])
        print('%-38s P(max>=4.899) %.3f | P(max>=3.052) %.3f | P(argmax=planted) %.3f'%(
            name,out[name]['detect_prog'],out[name]['detect_nom'],out[name]['select_planted']))
    json.dump(dict(family=fam,B=B,block=L,cells=C,scenarios=out),open(os.path.join(OUT,'POWER_%s.json'%fam),'w'),indent=1)
    print('written out/POWER_%s.json'%fam)

main()
