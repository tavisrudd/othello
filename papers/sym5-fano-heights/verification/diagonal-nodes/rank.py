"""Independent residue-field replay of the small native direction checks."""
from itertools import combinations

def rank(a,p):
    a=[[x%p for x in row] for row in a]
    pivot=0
    for col in range(len(a[0])):
        row=next((r for r in range(pivot,len(a)) if a[r][col]),None)
        if row is None: continue
        a[pivot],a[row]=a[row],a[pivot]
        inverse=pow(a[pivot][col],-1,p)
        a[pivot]=[x*inverse%p for x in a[pivot]]
        for r in range(pivot+1,len(a)):
            f=a[r][col]
            a[r]=[(x-f*y)%p for x,y in zip(a[r],a[pivot],strict=True)]
        pivot+=1
        if pivot==len(a): break
    return pivot
six=[[int(i==j) for i in range(5)] for j in range(5)]+[[-1]*5]
ten=[[int(i in t) for i in range(5)] for t in combinations(range(5),3)]
for name,vs,minor in [('six',six,3),('ten',ten,27)]:
    pairs=list(combinations(vs,2))
    for a,b in pairs:
        for p in (2,3,7): assert rank([[x,y] for x,y in zip(a,b,strict=True)],p)==2
    for i,j in combinations(range(5),2):
        assert sum(v[i]**2 for v in vs)*sum(v[j]**2 for v in vs)-sum(v[i]*v[j] for v in vs)**2==minor
    print(f'{name}: {len(pairs)} distinct pairs rank 2 over F2,F3,F7; ten projected Gram minors={minor}')
assert rank([[1,0]]+[[0,0]]*4,7)==1
print('zero-second-column control: rank 1 over F7; integer saturation not inferred from these fields')
