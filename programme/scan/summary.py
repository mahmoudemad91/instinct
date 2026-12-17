from pathlib import Path
import json
x=json.loads((Path(__file__).resolve().parents[1] / 'scan' / 'results.json').read_text())
print('Per-hold leaders by gross/cost (best of 13 fixed cells, not tuned); gross / cost in bp, signal count:')
for src in x['sources']:
 s=src['instrument']
 for h in (1,3,5,15,30):
  rows=[r for r in x['records'] if r['instrument']==s and r['hold_min']==h and r['trades'] is not None]
  if rows:
   r=max(rows,key=lambda r:r['gross_to_cost'])
   print(f'{s} {h}m: {r["gross_bps"]:+.4f} / {r["cost_bps"]:.4f} bp, {r["trades"]:,} ({r["family"].lower()}, {r["k_bars"]} bar lookback).')
  else: print(f'{s} {h}m: not measurable from M15.')
