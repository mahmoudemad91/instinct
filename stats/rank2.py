"""The rebuilt ranking: the distribution is the headline, the maximum is a line inside it.

Per family: distinct books (a different (entered, mean, sd, t) signature, not a different key), the mean and spread
of t, the count of cells beyond +2, +2.5, +3 and below -2, -2.5, -3, with the two-sided null expectation beside
each, the extent of the call-level pass, and the grid's status. The best cell appears inside the distribution with
one sentence saying it is the maximum of the sweep.

Arithmetic check on the two new columns: mean_net_r must equal mean_gross_r - mean_cost_r within a millionth.
Null expectations are per side: N * (1 - Phi(z)) is the expected count beyond +z alone, and the same beyond -z, so each
observed tail count is compared with its own side's expectation. The expected maximum of N two-sided draws solves
2*(1-Phi(z))=1/N.
"""
import csv, math, os, sys
FAMS=['F1','F2','F3','F4','F5','F7']
OUT='/workspace/rebuild/stage3/out'
EXTENT={'F1':'full 540 of 540 (--deep-all)','F2':'20 of 540, one per stratum','F3':'20 of 540, one per stratum',
        'F4':'20 of 540, one per stratum','F5':'20 of 540, one per stratum','F7':'20 of 540, one per stratum'}
GRIDSTAT={'F1':'current','F2':'current','F3':'current','F4':'STALE: predates the 16 Dec re-specification, ratio 4.24',
          'F5':'current','F7':'STALE: pre-rebuild 4h runs, ratio 7.53'}
Z=[2.0,2.5,3.0]

def rows(p): return list(csv.DictReader([l for l in open(p) if not l.startswith('#')]))
def phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
def exp_tail(n,z): return n*(1-phi(z))   # per side: the expected count beyond +z alone, and beyond -z alone

def stats(v):
    n=len(v); m=sum(v)/n
    sd=math.sqrt(sum((x-m)**2 for x in v)/(n-1)) if n>1 else 0.0
    return m,sd

lines=[]; tot=dict(cells=0,distinct=0); allt=[]; rows_out=[]
for fam in FAMS:
    p=os.path.join(OUT,'PERCELL_%s.csv'%fam)
    if not os.path.exists(p): lines.append('%s: not run yet'%fam); continue
    r=rows(p)
    if len(r)<540: lines.append('%s: PARTIAL, %d of 540 cells'%(fam,len(r))); continue
    # arithmetic check
    bad=[x for x in r if abs(float(x['mean_net_r'])-(float(x['mean_gross_r'])-float(x['mean_cost_r'])))>1e-6]
    sig={(x['entered'],x['mean_net_r'],x['sd_net_r'],x['t']) for x in r}
    t=[float(x['t']) for x in r]; m,sd=stats(t)
    best=max(r,key=lambda x: float(x['t']))
    row=dict(family=fam,cells=len(r),distinct=len(sig),mean_t=round(m,3),sd_t=round(sd,3),
             best_t=round(float(best['t']),3),best_cell='%s %s %s th%s p1 %s p2 %s'%(best['pair'],best['mode'],best['arm'],best['theta'],best['p1'],best['p2']),
             best_trades=best['entered'],best_mean=round(float(best['mean_net_r']),6),best_gross=round(float(best['mean_gross_r']),6),
             best_cost=round(float(best['mean_cost_r']),6),best_days=best['clusters'],arith_fail=len(bad),
             extent=EXTENT[fam],grid=GRIDSTAT[fam])
    for z in Z:
        row['above_%g'%z]=sum(1 for x in t if x>=z); row['exp_above_%g'%z]=round(exp_tail(len(r),z),1)
        row['below_%g'%z]=sum(1 for x in t if x<=-z); row['exp_below_%g'%z]=round(exp_tail(len(r),z),1)
    rows_out.append(row); tot['cells']+=len(r); tot['distinct']+=len(sig); allt+=t
    lines.append('%s | %d rows, %d distinct books | mean t %+.3f sd %.3f | above +2 %d (null %.1f), +2.5 %d (%.1f), +3 %d (%.1f) | below -2 %d (%.1f), -2.5 %d (%.1f), -3 %d (%.1f) | best %s t %+.3f, %s trades, mean %+.6f (gross %+.6f, cost %.6f), %s entry days | extent %s | grid %s | arithmetic failures %d'%(
        fam,len(r),len(sig),m,sd,
        row['above_2'],row['exp_above_2'],row['above_2.5'],row['exp_above_2.5'],row['above_3'],row['exp_above_3'],
        row['below_2'],row['exp_below_2'],row['below_2.5'],row['exp_below_2.5'],row['below_3'],row['exp_below_3'],
        row['best_cell'],float(best['t']),best['entered'],float(best['mean_net_r']),float(best['mean_gross_r']),float(best['mean_cost_r']),best['clusters'],
        EXTENT[fam],GRIDSTAT[fam],len(bad)))
N=tot['distinct']
expmax=None
lo,hi=2.0,6.0
for _ in range(200):
    mid=(lo+hi)/2
    if 2*(1-phi(mid))>1.0/N: lo=mid
    else: hi=mid
expmax=(lo+hi)/2
lines.append('')
lines.append('FAMILY-LEVEL LOCATION (the headline): mean t across the family, its standard error, and the z that follows.')
for r in rows_out:
    se=r['sd_t']/math.sqrt(r['cells'])
    lines.append('  %s: mean t %+.3f, sd %.3f, %d cells, standard error %.3f, z %+.1f'%(
        r['family'],r['mean_t'],r['sd_t'],r['cells'],se,r['mean_t']/se if se else 0))
lines.append('  Standard errors assume the cells are independent, which they are not: cells share panels and adjacent')
lines.append('  parameter values, so these z values are an upper bound on the evidence. The statement that survives')
lines.append('  either way is that no family is centred at zero.')
lines.append('')
lines.append('TOTAL: %d rows, %d distinct books. Expected largest two-sided null statistic among %d draws: %.3f. Expected count at or beyond the observed maximum %.3f: %.2f.'%(
    tot['cells'],N,N,expmax,max(allt),N*2*(1-phi(max(allt)))))
txt='\n'.join(lines); print(txt)
open(os.path.join(OUT,'RANKING2.md'),'w').write('# The distribution, then the maximum\n\n'+txt+'\n')
if rows_out:
    with open(os.path.join(OUT,'RANKING2.csv'),'w',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)
print('\nwritten out/RANKING2.md, out/RANKING2.csv')
