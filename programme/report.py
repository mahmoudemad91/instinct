"""Turn the study's emitted JSON into an offline HTML report, including every grid row."""
import argparse
import html
import json
from pathlib import Path
from collections.abc import Iterable

esc=lambda x:html.escape(str(x))

def atom(v):
    if v is None: return 'N/A'
    if isinstance(v,bool): return 'Yes' if v else 'No'
    if isinstance(v,float): return f'{v:.6g}'
    return str(v)

def flatten(item,prefix=''):
    out={}
    for k,v in item.items():
        k=f'{prefix}{k}'
        if isinstance(v,dict): out.update(flatten(v,k+' / '))
        else: out[k]=v
    return out

def table(rows):
    fs=[flatten(x) for x in rows]; cols=list(dict.fromkeys(k for x in fs for k in x));
    body=''.join('<tr>'+''.join('<td>'+esc(atom(r.get(k)))+'</td>' for k in cols)+'</tr>' for r in fs)
    return '<div class="scroll"><table><thead><tr>'+''.join('<th scope="col">'+esc(k)+'</th>' for k in cols)+'</tr></thead><tbody>'+body+'</tbody></table></div>'

def section(key,value,depth=0):
    label=esc(key)
    if isinstance(value,list) and value and all(isinstance(x,dict) for x in value):
        if key=='results' and any('variant' in x for x in value):
            return ''.join(section(x['variant'],{**x,'detection ladder':[{'Daily k (bp)':k,'5-session injected gross (bp)':g[0],'Detection rate':p} for k,g,p in zip(x['k'],x['effects'],x['powers'][2])]},depth) for x in value)
        return f'<details open><summary>{label} ({len(value)} rows)</summary>{table(value)}</details>'
    if isinstance(value,dict): return f'<details {"open" if depth<1 else ""}><summary>{label}</summary>'+''.join(section(k,v,depth+1) for k,v in value.items())+'</details>'
    if isinstance(value,list) and len(value)>20: return f'<details><summary>{label} ({len(value)} items)</summary><pre>'+esc(json.dumps(value,indent=2))+'</pre></details>'
    return f'<p><strong>{label}:</strong> {esc(atom(value))}</p>'

p=argparse.ArgumentParser(description=__doc__); p.add_argument('result',type=Path); p.add_argument('--out',type=Path,required=True); a=p.parse_args(); d=json.loads(a.result.read_text()); title=f'{a.result.parent.name}: {a.result.stem}'; parts=[]
if isinstance(d,dict) and 'ladder' in d:
    parts.append('<h2>Detection curve, 1.95 bp round trip, 25% cushion</h2>'+table([{'Daily k (bp)':k,'Selection 5-session effect (bp)':e[0],'Validation 5-session effect (bp)':e[1],'Selected (%)':100*z[0][0][3],'Validated (%)':100*z[0][0][5],'With timing (%)':100*z[0][0][6]} for k,e,z in d['ladder']]))
body=''.join(parts)+section('Result data',d)
style='body{max-width:1220px;margin:0 auto;padding:24px;font:15px/1.5 system-ui;color:#242424}h1{line-height:1.15}summary{cursor:pointer;font-weight:650}details{margin:1em 0}.scroll{overflow:auto}table{border-collapse:collapse;min-width:100%;font-size:13px}td,th{text-align:left;padding:8px;border-bottom:1px solid #ddd}th{white-space:nowrap;background:#f5f5f5}pre{overflow:auto}'
a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{style}</style><main><h1>{esc(title)}</h1>{body}</main></html>',encoding='utf-8')
