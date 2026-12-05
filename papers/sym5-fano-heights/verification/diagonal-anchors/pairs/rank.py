"""Independent finite-field replay; exact Eisenstein norms live in check.py."""
from itertools import combinations
from pathlib import Path

def rank(a):
    a=[r[:] for r in a]
    pivot=0
    for col in range(len(a[0])):
        row=next((r for r in range(pivot,len(a)) if a[r][col] % 7),None)
        if row is None: continue
        a[pivot],a[row]=a[row],a[pivot]
        inverse=pow(a[pivot][col],-1,7)
        a[pivot]=[x*inverse % 7 for x in a[pivot]]
        for r in range(pivot+1,len(a)):
            factor=a[r][col]
            a[r]=[(x-factor*y)%7 for x,y in zip(a[r],a[pivot],strict=True)]
        pivot+=1
        if pivot==len(a): break
    return pivot
rows=[list(map(int,s.split())) for s in Path(__file__).with_name('exponents.txt').read_text().splitlines()]
assert rows.pop(0)==[0]*6
for row in rows: row[4],row[5]=row[5],row[4]
z=lambda e:pow(2,e % 3,7)
assert rank([[z(e) for e in r] for r in rows])==5
for i in range(5):
    for j in range(5):
        assert sum(z(rows[i][k]-rows[j][k]) for k in range(6))%7==(6 if i==j else 0)
        assert sum(z(rows[k][j]-rows[k][i]) for k in range(5))%7==(5 if i==j else 6)
print('F7 zeta=2: five-by-six rank=5; row Hermitian Gram=6I; first-five-column Gram=6I-J')
for sign in (1,2):
    denominator=(1-z(sign))%7
    for i,j in combinations(range(5),2):
        partners=[]
        for r in (i,j):
            matches=[c for c in range(5) if rows[r][c]==rows[r][5]]
            assert len(matches)==1
            partners.extend(matches)
        assert len(set(partners))==2
        block=[[(z(sign*rows[r][c])-z(sign*rows[r][5]))*pow(denominator,-1,7)%7 for c in partners] for r in (i,j)]
        assert rank(block)==2
print('F7 normalized partner minors: 10 row pairs x 2 conjugations have rank=2')
assert rank([[0,0],[0,1]])==1
print('failure control: singular block rank=1')
