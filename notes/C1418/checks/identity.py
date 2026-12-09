# General-n aligned four-set identity: sum_pairs m(xy)^2 = 16 a + n(n-1)(n-2)(6-n)/6 (random two-graphs)
import itertools, random
random.seed(3)
for n in (5,6,7,8,9,10):
  for trial in range(30):
    S=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): S[i][j]=S[j][i]=random.choice((1,-1))
    sig=lambda a,b,c:S[a][b]*S[b][c]*S[c][a]
    al=sum(1 for Q in itertools.combinations(range(n),4) if len({sig(*T) for T in itertools.combinations(Q,3)})==1)
    m2=sum(sum(sig(x,y,z) for z in range(n) if z not in (x,y))**2 for x,y in itertools.combinations(range(n),2))
    assert 6*m2==96*al+n*(n-1)*(n-2)*(6-n), (n,al,m2)
print("identity holds on random two-graphs n=5..10")
