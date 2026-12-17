"""Run the preserved study entrypoints, one named stage at a time."""
import argparse
from pathlib import Path
import subprocess
import sys
import os

root = Path(__file__).resolve().parent
stages = {
  'spread': ['scan/scan.py', 'scan/book.py'],
  'entry': ['entry/run.py'],
  'broker-long': ['frontier/run.py'],
  'm5': ['frontier-m5/geom.py', 'frontier-m5/run.py', 'frontier-m5/modern-run.py', 'frontier-m5/ratio.py'],
  'daily': ['frontier-d1/run.py'],
  'macro': ['frontier-macro/audit.py', 'frontier-macro/run.py', 'frontier-macro/verify.py'],
  'frozen-holdout': ['breakeven-holdout/support.py', 'breakeven-holdout/primary.py'],
  'training-diagnostics': ['breakeven-holdout/support.py'],
  'calibrate': ['gold-calibration/calibration.py', 'gold-calibration/summarize.py'],
  'rebuild': ['gold-power-rebuild/rebuild.py'],
}
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('stage', choices=stages)
p.add_argument('--allow-frozen-holdout', action='store_true', help='Authorize a standalone reproduction of the frozen historical result; this does not create new evidence')
a = p.parse_args()
if a.stage == 'frozen-holdout' and not a.allow_frozen_holdout:
    p.error('explicit --allow-frozen-holdout required; use fresh forward data for new validation')
for f in stages[a.stage]:
    args = [sys.executable, str(root/f)]
    if a.stage == 'daily':
        args.extend(['f5fe5501080363346c3efe1f4648ed684efb52cb960b40fb4a19aa15e1804f4e'])
    subprocess.run(args, cwd=root, check=True, env={**os.environ, 'OPENBLAS_NUM_THREADS': os.environ.get('OPENBLAS_NUM_THREADS','1')})
