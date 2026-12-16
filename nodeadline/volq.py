"""The volatility question with no deadline: at the same per-component Sharpe and the same 1 per cent risk per trade,
does a higher-dispersion strategy pass more or less often eventually?

vol is the ACCOUNT's annual volatility at 1 per cent risk per trade: account annual vol = risk * k * sqrt(250), with k
the scale on the standardised per-trade series. 15.8 per cent is the construction every other table uses.
"""
import sys
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3')
import json
from nodeadline3 import cell
out={}
for vol in [0.10,0.20,0.40]:
    for s in [0.6,0.8,1.0,1.5]:
        for n in [1,2]:
            c=cell(s,n,0.2,'normal',vol)
            out['%.2f|%.1f|%d'%(vol,s,n)]=c
            print('vol %.0f%% s %.1f n %d | pass5y %.1f%% (sd %.1f) breach %.1f%% unres %.1f%% | median %s d q90 %s'%(
                100*vol,s,n,100*c['pass_mean'],100*c['pass_sd'],100*c['breach_mean'],100*c['unres_mean'],c['med'],c['q90']),flush=True)
json.dump(out,open('/workspace/rebuild/stage3/out/VOLQ.json','w'),indent=1)
