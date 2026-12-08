#!/usr/bin/env python3
"""Check packet integrity and cross-references; does not verify mathematics."""
import csv
import hashlib
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []
for line in (root / 'SHA256SUMS').read_text().splitlines():
    expected, name = line.split('  ', 1)
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        errors.append(f'missing or invalid file: {name}')
    elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        errors.append(f'hash mismatch: {name}')

def read(name):
    with (root / 'data' / name).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

evidence = read('evidence.tsv')
milestones = read('milestones.tsv')
edges = read('discovery_edges.tsv')
eids = {r['evidence_id'] for r in evidence}
mids = {r['milestone_id'] for r in milestones}
if len(eids) != len(evidence) or len(mids) != len(milestones):
    errors.append('duplicate evidence or milestone ID')
for row in milestones:
    for item in re.split(r'[,; ]+', row['evidence_ids']):
        if item and item not in eids:
            errors.append(f'unknown evidence ID: {item}')
for row in edges:
    if row['source'] not in mids or row['destination'] not in mids:
        errors.append('edge references an unknown milestone')
    for item in re.split(r'[,; ]+', row['evidence_ids']):
        if item and item not in eids:
            errors.append(f'unknown evidence ID: {item}')
for path in root.glob('*.md'):
    for item in re.findall(r'\b(?:CT|PP|PR|RA|RB|[ABTUG])\d{2}\b', path.read_text()):
        if item not in eids:
            errors.append(f'{path.name}: unknown evidence ID {item}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Packet checks passed: {len(evidence)} evidence records, {len(milestones)} milestones, {len(edges)} edges.')
print('Hashes and references checked; source claims and mathematical proofs were not verified.')
