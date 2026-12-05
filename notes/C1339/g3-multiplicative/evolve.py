"""Native-labeled six-node training and ten-node bounded rank/control holdout."""
from itertools import combinations
import hashlib
import json
from pathlib import Path
import subprocess
import sys

six = [[int(i == j) for i in range(5)] for j in range(5)] + [[-1]*5]
ten = [[int(i in triple) for i in range(5)] for triple in combinations(range(5), 3)]
root = Path(sys.argv[3]).resolve()
(root / 'data').mkdir(parents=True)
inputs = {}
for partition, directions in [('train', six), ('holdout', ten)]:
    records = []
    matrices = []
    for a, b in combinations(directions, 2):
        for control in (False, True):
            columns = [a, [0]*5 if control else b]
            matrices.append([columns[j][i] for i in range(5) for j in range(2)])
            records.append({'id': len(records), 'values': [int(control)], 'expected': not control})
    payload = ''.join(' '.join(map(str, a))+'\n' for a in matrices)
    labels = subprocess.check_output([sys.argv[1], 'label'], input=payload, text=True).splitlines()
    assert labels == [str(int(r['expected'])) for r in records]
    header = {'schema': 'ergodis-campaign-data-v0', 'presentation': partition, 'problem': 'multiplicative-pair-rank-control', 'fields': ['zero_column_count'], 'rows': len(records)}
    content = ''.join(json.dumps(row)+'\n' for row in [header, *records]).encode()
    (root / 'data' / f'pairs-{partition}.jsonl').write_bytes(content)
    inputs[partition] = {'rows': len(records), 'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest()}
result = json.loads(subprocess.check_output([sys.argv[2], 'evolve', 'blind-holdout', '--data-dir', str(root/'data'), '--run-root', str(root/'run')], text=True, timeout=30))['corpora'][0]
summary = {k: result[k] for k in ('training_rows', 'holdout_rows', 'holdout_perfect', 'proposed_plan')}
assert summary['holdout_perfect'] == 1
print(json.dumps({'inputs': inputs, 'evolve': summary, 'scope': 'Finite-field rank versus zero-column controls; not integer saturation or geometric coverage'}, sort_keys=True, indent=2))
