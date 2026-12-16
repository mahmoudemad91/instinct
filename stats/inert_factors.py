"""Does changing a declared factor change the book? Measured by digest, per family, per factor.

The frozen factor test asks only that exec_<factor> records at least two distinct values. A factor can be recorded,
execute nothing, and still pass. This is the companion check: for each declared factor, group the cells that differ
ONLY in that factor and count the distinct book digests in each group. One digest across distinct values of a factor
means the factor is inert for those cells.

Also reports the effective distinct-cell count per family (distinct digests), and grid n against gate trades per
family, because a grid produced on a different panel is stale for every figure derived from it.
"""
import csv, collections, statistics
FAM={'F1':('F1v5_GATE.csv','entry'),'F2':('F2v5_GATE.csv','mode'),'F3':('F3v5_GATE.csv','mode'),
     'F4':('F4v5_GATE.csv','mode'),'F5':('F5v5_GATE.csv','mode'),'F7':('F7v5_GATE.csv','mode')}
FACTORS=['theta','p1','p2']     # p1 is a in X1 and cbuf in X2; p2 is b

def rows(p): return list(csv.DictReader([l for l in open(p) if not l.startswith('#')]))

out=[]
for fam,(gate,mc) in FAM.items():
    r=rows('out/'+gate)
    dig={ (x['pair'],x.get('mode',x.get('entry','')),x['arm'],x['theta'],x['p1'],x['p2']): x['book_digest'] for x in r }
    distinct=len(set(dig.values()))
    line=['%s: %d rows, %d distinct digests'%(fam,len(r),distinct)]
    for f in FACTORS:
        idx={'theta':3,'p1':4,'p2':5}[f]
        groups=collections.defaultdict(set); cells=collections.Counter()
        for k,v in dig.items():
            key=k[:idx]+k[idx+1:]
            groups[key].add(v); cells[key]+=1
        multi=[g for g in groups.values() if len(g)>1]
        inert=[g for g in multi if len(g)==1]
        inert=[g for g in groups.values() if len(g)>1 and len(g)==1]
        # a group is inert when it has more than one cell but only one digest
        counts=[len(v) for v in groups.values()]
        inert=[k2 for k2,v in groups.items() if cells[k2]>1 and len(v)==1]
        n_inert=len(inert)
        line.append('  %s: %d groups, %d with more than one cell, %d of those inert (one digest across distinct values)'%(
            f,len(groups),sum(1 for k2 in groups if cells[k2]>1),n_inert))
    if n_inert: line.append('    inert groups (one digest across distinct values): %d of %d'%(n_inert,sum(1 for k2 in groups if cells[k2]>1)))
    out.append('\n'.join(line))

# grid vs gate
gv=[]
for fam,(gate,mc) in FAM.items():
    grid=rows('/workspace/results/%s_grid.csv'%fam.lower())
    def p2(g): return g['p2'] if 'p2' in g else g['b']
    gm={}
    for g in grid:
        mv=g.get(mc, g.get('entry', g.get('mode','')))
        gm[(g['pair'],mv,g['arm'],g['theta'],g['p1'],p2(g))]=int(g['n'])
    rs=[]
    for x in rows('out/'+gate):
        g=gm.get((x['pair'],x.get('mode',x.get('entry','')),x['arm'],x['theta'],x['p1'],x['p2']))
        if g: rs.append(int(x['trades_a'])/g)
    rs.sort()
    gv.append('%s: grid rows %d, gate rows 540, median gate/grid trade ratio %.3f (min %.2f, max %.2f)'%(
        fam,len(grid),rs[len(rs)//2],rs[0],rs[-1]))
txt='\n'.join(out)+'\n\nGRID AGAINST GATE\n'+'\n'.join(gv)
print(txt)
open('out/INERT-FACTORS.md','w').write('# Inert-factor check and grid staleness\n\n'+txt+'\n')
