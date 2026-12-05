#!/usr/bin/env python3
"""Bounded Evolve holdout on the four native rank results."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    data = root / 'data'
    data.mkdir()
    for stage, values in [('train', [0,1]), ('holdout', [2,3])]:
        header = {'schema':'ergodis-campaign-data-v0', 'presentation':stage,
                  'problem':'ternary-mixed-rank', 'fields':['model'], 'rows':len(values)}
        rows = [{'id':i, 'values':[i], 'expected':True} for i in values]
        (data / ('rank-'+stage+'.jsonl')).write_text(''.join(json.dumps(r)+'\n' for r in [header,*rows]))
    attempt = subprocess.run([sys.argv[1], 'evolve', 'blind-holdout',
                              '--data-dir', str(data), '--run-root', str(root/'run')],
                             text=True, capture_output=True, timeout=30)
    if attempt.returncode:
        print('Evolve:', attempt.stderr.strip())
    else:
        corpus = json.loads(attempt.stdout)['corpora'][0]
        print(json.dumps({k:corpus[k] for k in ('training_rows','holdout_rows','holdout_perfect','proposed_plan')}, sort_keys=True))
