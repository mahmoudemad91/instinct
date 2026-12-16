"""Independent control: did each cell actually run the parameters its grid row declares?

Both outside readers named the same hole: two implementations agreeing does not establish that either was given the
right parameters, because a runner that misroutes and records the wrong route's values makes both agree perfectly.
The gate's deep pass cannot close it, because it reads exec_* from the row it is testing.

This script closes it from files already on disk, so it costs no re-runs. For every cell it derives the EXPECTED
tuple from the frozen grid row, never from the results row and never from the runner's own routing output, and
compares it with the exec_* columns the row recorded.

Wiring it encodes, from run_family_v2.py: X1 receives p1 as `a` and leaves `cbuf` at its 0.25 default, so its
exec_c is empty; X2 receives p1 as `cbuf` and leaves `a` at its default, so its exec_a is empty. NOTE: there is no
`c` column in any grid in this programme. The X2 sweep levels live in the grid's p1 slot, so an X2 expected tuple
is derived from p1 and never by looking for a column called c.

F6 is not checked: its runner writes no exec_* columns at all, which is the defect that excludes it from the
ranking, and a check that cannot read the columns would report a false pass.

This script reads each family's own rows and reports a count for every family, matched and mismatched, so a check
that did not run cannot be mistaken for a check that found nothing.
"""
import csv, os, sys
OUT='/workspace/rebuild/stage3/out'
FAM={'F1':dict(gate='F1v5_GATE.csv',panel='4h',modecol='entry'),
     'F2':dict(gate='F2v5_GATE.csv',panel='4h',modecol='mode'),
     'F3':dict(gate='F3v5_GATE.csv',panel='4h',modecol='mode'),
     'F4':dict(gate='F4v5_GATE.csv',panel='4h',modecol='mode'),
     'F5':dict(gate='F5v5_GATE.csv',panel='4h',modecol='mode'),
     'F7':dict(gate='F7v5_GATE.csv',panel='30min',modecol='mode')}

def rows(p): return list(csv.DictReader([l for l in open(p) if not l.startswith('#')]))

def p2of(g):
    """The grid's second parameter is called p2 in some families and b in others; both mean the same slot."""
    return str(g['p2'] if 'p2' in g else g['b'])

def expected(g, arm, panel):
    """The tuple the grid row declares, given the arm's wiring. Nothing here is read from the results row."""
    p1=str(g['p1']); p2=p2of(g)
    e=dict(exec_theta=str(g['theta']), exec_b=p2, exec_panel=panel)
    if arm=='X1': e.update(exec_a=p1, exec_c='')
    else:         e.update(exec_a='', exec_c=p1)
    return e

total=dict(fams=0, cells=0, ok=0, bad=0)
lines=[]
for fam,d in FAM.items():
    gpath='/workspace/results/%s_grid.csv'%fam.lower()
    if not (os.path.exists(gpath) and os.path.exists(os.path.join(OUT,d['gate']))):
        lines.append('%s: NOT CHECKED (missing grid or gate file)'%fam); continue
    grid=rows(gpath); gate=rows(os.path.join(OUT,d['gate']))
    gmap={}
    for g in grid:
        k=(g['pair'],g.get(d['modecol'],''),g['arm'],str(g['theta']),str(g['p1']),p2of(g))
        gmap[k]=g
    ok=0; bad=[]
    for x in gate:
        k=(x['pair'],x.get('mode',x.get('entry','')),x['arm'],str(x['theta']),str(x['p1']),str(x['p2']))
        g=gmap.get(k)
        if g is None:
            bad.append((k,'no grid row with this key')); continue
        exp=expected(g,x['arm'],d['panel'])
        # exec_reading carries the declared reading/mode; compare where the family declares one
        if 'exec_reading' in x and x['exec_reading'] not in ('','None'):
            exp['exec_reading']=str(g.get(d['modecol'],''))
        diff=[f for f,v in exp.items() if str(x.get(f,''))!=str(v)]
        if diff: bad.append((k,'%s: row %s != grid %s'%(diff[0],x.get(diff[0],''),exp[diff[0]])))
        else: ok+=1
    lines.append('%s: %d cells checked, %d match the grid, %d differ%s'%(fam,len(gate),ok,len(bad),
                 (' | first: %s'%bad[0][1]) if bad else ''))
    for b in bad[:3]: lines.append('    mismatch %s -> %s'%(b[0],b[1]))
    total['fams']+=1; total['cells']+=len(gate); total['ok']+=ok; total['bad']+=len(bad)

lines.append('TOTAL: %d families, %d cells, %d match, %d differ'%(total['fams'],total['cells'],total['ok'],total['bad']))
txt='\n'.join(lines); print(txt)
open(os.path.join(OUT,'ROUTING-VERIFICATION.md'),'w').write('# Routing verification\n\n'+txt+'\n')
sys.exit(0 if total['bad']==0 else 1)
