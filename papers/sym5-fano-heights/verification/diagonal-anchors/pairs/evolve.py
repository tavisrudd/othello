"""Bounded native-labeled holdout: original matrix trains, conjugate holds out."""
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[3]).resolve()
root.mkdir(parents=True, exist_ok=True)
data = root / 'data'
data.mkdir()
rows = [list(map(int, s.split())) for s in Path(__file__).with_name('exponents.txt').read_text().splitlines()][1:]
for row in rows:
    row[4], row[5] = row[5], row[4]
partitions = {'train': [], 'holdout': []}
for sign, partition in [(1, 'train'), (2, 'holdout')]:
    denominator = (1 - pow(2, sign, 7)) % 7
    for i, j in itertools.combinations(range(5), 2):
        columns = [next(c for c in range(5) if rows[r][c] == rows[r][5]) for r in (i, j)]
        block = [[(pow(2, sign * rows[r][c], 7) - pow(2, sign * rows[r][5], 7)) * pow(denominator, -1, 7) % 7 for c in columns] for r in (i, j)]
        for control in (False, True):
            trial = [row[:] for row in block]
            if control:
                trial[0] = [0, 0]
            text = ' '.join(str(x) for row in trial for x in row) + '\n'
            label = subprocess.check_output([sys.argv[1], 'label'], input=text, text=True).strip() == '1'
            assert label == (not control)
            partitions[partition].append({'id': len(partitions[partition]), 'values': [sum(not any(row) for row in trial)], 'expected': label})
inputs = {}
for partition, records in partitions.items():
    header = {'schema': 'ergodis-campaign-data-v0', 'presentation': partition, 'problem': 'cusp-pair-rank-control', 'fields': ['zero_row_count'], 'rows': len(records)}
    payload = ''.join(json.dumps(row) + '\n' for row in [header, *records]).encode()
    (data / f'pairs-{partition}.jsonl').write_bytes(payload)
    inputs[partition] = {'bytes': len(payload), 'sha256': hashlib.sha256(payload).hexdigest()}
result = json.loads(subprocess.check_output([sys.argv[2], 'evolve', 'blind-holdout', '--data-dir', str(data), '--run-root', str(root / 'run')], text=True, timeout=30))['corpora'][0]
summary = {key: result[key] for key in ('training_rows', 'holdout_rows', 'holdout_perfect', 'proposed_plan')}
assert summary['holdout_perfect'] == 1
print(json.dumps({'scope': 'Rank-two witnesses versus zeroed-first-row controls; no Eisenstein norm claim', 'inputs': inputs, 'evolve': summary}, sort_keys=True, indent=2))
