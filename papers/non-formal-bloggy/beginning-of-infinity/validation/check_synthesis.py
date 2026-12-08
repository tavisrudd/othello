from pathlib import Path
from collections import Counter
from hashlib import sha256
import csv
import re
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'evidence'/'cubic-research-archaeology'

def table(name):
    with (SOURCE/'data'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

subprocess.run([sys.executable, str(SOURCE/'scripts'/'verify_packet.py')], check=True)
with tarfile.open(ROOT/'evidence'/'original-terra-packet.tar.gz') as archive:
    for member in archive.getmembers():
        if member.isfile():
            name = member.name.split('/',1)[1]
            assert archive.extractfile(member).read() == (SOURCE/name).read_bytes(), name
print('Original archive and extracted packet: byte-identical file contents')
cards = table('cards.tsv')
assert len(cards) == len({c['card_id'] for c in cards}) == 126
statuses = Counter(c['status'] for c in cards)
assert tuple(statuses[s] for s in ('DONE','WAITING','TODO','CANCELLED')) == (75,9,17,1)
assert sum(statuses[s] for s in ('DONE','WAITING','TODO','CANCELLED')) == 102
assert len([c for c in cards if c['membership']=='direct external predecessor']) == 1
print('Card inventory: 126 distinct IDs; current-lifecycle counts 75 / 9 / 17 / 1')
a = table('post_doi_case_a.tsv')
start = next(i for i,r in enumerate(a) if r['commit'].startswith('f42dc28'))
post = a[start+1:]
assert len(post)==280 and sum(r['main_tex_bib']=='yes' for r in post)==94
b = table('post_doi_case_b.tsv')
assert sum(r['record']=='mirror_tag' for r in b)==6
print('Release-era table: 280 later rows, 94 primary TeX/Bib touches; six Selmer mirror tags')
assert (0*0-1*3)%7==4
print('Quoted two-row determinant: 4 modulo 7 (arithmetic only)')
ids = {r['evidence_id'] for r in table('evidence.tsv')}
text=(ROOT/'main.tex').read_text()
refs=set(re.findall(r'\b(?:CT|PP|PR|RA|RB|[ABTUG])\d{2}\b',text))
assert refs <= ids, sorted(refs-ids)
print(f'All {len(refs)} explicit evidence-ID tokens in the TeX resolve; range shorthand checked at endpoints.')
print('No mathematical proof, original Git extraction, underlying transcript, or external literature was verified.')
