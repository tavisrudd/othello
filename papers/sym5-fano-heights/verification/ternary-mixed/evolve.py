#!/usr/bin/env python3
"""Blind holdout on native rank labels, with pure-cube negative controls."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

native_ranks = {}
for line in Path(sys.argv[2]).read_text().splitlines():
    name, rank, slash, columns = line.split()
    if slash != '/' or int(columns) != 210 or name in native_ranks:
        raise ValueError('invalid native rank transcript')
    native_ranks[name] = int(rank)
features = {'A+':1, 'A-':1, 'B+':1, 'B-':1,
            'C0':0, 'C1':0, 'C2':0, 'C3':0}
if native_ranks.keys() != features.keys():
    raise ValueError('missing or unexpected native rank labels')
partitions = {'train':['A+','A-','C0','C1'],
              'holdout':['B+','B-','C2','C3']}
with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    data = root / 'data'
    data.mkdir()
    for stage, names in partitions.items():
        header = {'schema':'ergodis-campaign-data-v0', 'presentation':stage,
                  'problem':'ternary-mixed-rank', 'fields':['source_model'], 'rows':len(names)}
        rows = [{'id':list(features).index(name), 'values':[features[name]],
                 'expected':native_ranks[name] == 210} for name in names]
        (data / ('rank-'+stage+'.jsonl')).write_text(''.join(json.dumps(r)+'\n' for r in [header,*rows]))
    attempt = subprocess.run([sys.argv[1], 'evolve', 'blind-holdout',
                              '--data-dir', str(data), '--run-root', str(root/'run')],
                             text=True, capture_output=True, timeout=30)
    if attempt.returncode:
        print('Evolve:', attempt.stderr.strip())
        sys.exit(attempt.returncode)
    corpus = json.loads(attempt.stdout)['corpora'][0]
    print(json.dumps({k:corpus[k] for k in ('training_rows','holdout_rows','holdout_perfect','proposed_plan')}, sort_keys=True))
