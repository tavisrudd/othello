from pathlib import Path
base = Path(__file__).resolve().parent
rows = [list(map(int, line.split())) for line in (base / 'orbits.txt').read_text().splitlines()]
assert len(rows) == 48
assert all(len(row) == 51 and sum((i+1)*x for i,x in enumerate(row[3:])) == 48 for row in rows)
assert len({tuple(r[:3]) for r in rows}) == 48
table = 'table=[' + ','.join('[' + ','.join(map(str,row)) + ']' for row in rows) + '];'
for name in ('good.gp', 'check.gp'):
    assert (base/name).read_text().splitlines()[0] == table
print('orbit tables match both PARI programs')
