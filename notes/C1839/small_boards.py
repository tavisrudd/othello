"""Solve the projective cap game completely at sizes 3, 5, 7 and 9.

Any four legal opening moves form a projective frame, so one frame is enough.
Plain Python, because Ergodis has no cap-game command for a non-prime field.
"""
import sys
from itertools import product
sys.setrecursionlimit(10000)
def field(q):
    if q in (3,5,7,11): return [[(a+b)%q for b in range(q)] for a in range(q)],[[a*b%q for b in range(q)] for a in range(q)]
    assert q==9  # F3[i], i^2=-1, element a+3b = a+bi
    d=lambda n:(n%3,n//3); e=lambda a,b:a%3+3*(b%3)
    add=[[e(d(x)[0]+d(y)[0],d(x)[1]+d(y)[1]) for y in range(9)] for x in range(9)]
    mul=[[e(d(x)[0]*d(y)[0]-d(x)[1]*d(y)[1],d(x)[0]*d(y)[1]+d(x)[1]*d(y)[0]) for y in range(9)] for x in range(9)]
    return add,mul
for q in (3,5,7,9):
    A,M=field(q)
    P=[(1,y,z) for y in range(q) for z in range(q)]+[(0,1,z) for z in range(q)]+[(0,0,1)]
    dot=lambda l,p:A[A[M[l[0]][p[0]]][M[l[1]][p[1]]]][M[l[2]][p[2]]]
    lines=[sum(1<<i for i,p in enumerate(P) if dot(l,p)==0) for l in P]
    assert all(L.bit_count()==q+1 for L in lines)
    n=len(P); through=[[0]*n for _ in range(n)]
    for L in lines:
        b=[i for i in range(n) if L>>i&1]
        for i in b:
            for j in b:
                if i!=j: through[i][j]=L
    assert all(through[i][j] for i in range(n) for j in range(n) if i!=j)
    memo={}; ends=set()
    def loses(S,L):
        if S in memo: return memo[S]
        if not L: ends.add(S.bit_count())
        r=True; m=L
        while m:
            b=m&-m; m-=b; x=b.bit_length()-1; N=L&~b; s=S
            while s:
                c=s&-s; s-=c; N&=~through[x][c.bit_length()-1]
            if loses(S|b,N): r=False  # no early exit, so every ending is seen
        memo[S]=r; return r
    S=0; L=(1<<n)-1
    for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]:
        x=P.index(v); assert L>>x&1; s=S; L&=~(1<<x)
        while s:
            c=s&-s; s-=c; L&=~through[x][c.bit_length()-1]
        S|=1<<x
    r=loses(S,L); print(q,'legal fifths',L.bit_count(),'second player wins' if r else 'first player wins','positions',len(memo),'game lengths',sorted(ends))
