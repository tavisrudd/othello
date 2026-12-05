"""Independent standard-library replay of the finite quadratic-field ranks."""

def field(p):
    def add(x, y):
        return (x % p + y % p) % p + p*((x//p+y//p) % p)
    def neg(x):
        return (-x % p) + p*((-(x//p)) % p)
    def mul(x, y):
        a,b,c,d=x%p,x//p,y%p,y//p
        return (a*c+b*d) % p + p*((a*d+b*c+b*d) % p)
    def power(x, n):
        out=1
        while n:
            if n & 1: out=mul(out,x)
            x=mul(x,x); n//=2
        return out
    def inv(x):
        assert x
        answer=power(x,p*p-2)
        assert mul(x,answer)==1
        return answer
    def rank(matrix):
        a=[r[:] for r in matrix]
        pivot=0
        for col in range(len(a[0])):
            row=next((r for r in range(pivot,len(a)) if a[r][col]),None)
            if row is None: continue
            a[pivot],a[row]=a[row],a[pivot]
            scale=inv(a[pivot][col])
            a[pivot]=[mul(v,scale) for v in a[pivot]]
            for r in range(pivot+1,len(a)):
                factor=a[r][col]
                a[r]=[add(x,neg(mul(factor,y))) for x,y in zip(a[r],a[pivot],strict=True)]
            pivot+=1
            if pivot==len(a): break
        return pivot
    def sylvester(poly):
        n=len(poly)-1
        size=2*n-1
        a=[[0]*size for _ in range(size)]
        for j in range(n-1): a[j][j:j+n+1]=poly
        for j in range(n):
            for k in range(1,n+1): a[n-1+j][j+k-1]=mul(k%p,poly[k])
        return rank(a)
    return add,neg,mul,inv,rank,sylvester

for p in (3,7):
    add,neg,mul,inv,rank,sylvester=field(p)
    for mark,k in enumerate((p,add(1,neg(p)))):
        linear=lambda a,b:add(a%p,mul(b%p,k))
        divide=lambda a,b:mul(a,inv(b))
        d=linear(2,2)
        i=linear(-1,2) if p==3 else linear(-2,4)
        assert mul(i,i)==(-1)%p
        matrix=[]
        slots=[(1,-1),(0,0),(2,2),(0,0),(1,-1)]
        matrix.append([divide(linear(-u-l,-l),d) for l,u in slots])
        matrix.append([divide(linear(u,u+l),d) for l,u in slots])
        ik=divide(i,k); twoik=add(ik,ik); twok=divide(2%p,k)
        matrix.extend([[ik,0,0,0,neg(ik)],[0,twoik,0,twoik,0],[0,twok,0,neg(twok),0]])
        branch=[linear(1,-2),0,(-22)%p,0,linear(-33,66),0,44%p,0,linear(-33,66),0,(-22)%p,0,linear(1,-2)]
        incidence=[linear(-4,3),linear(5,-1),linear(17,-10),linear(4,-3)]
        triple=rank(matrix),sylvester(branch),sylvester(incidence)
        assert triple==(5,23,5)
        print(f'p={p} mark={mark} frame={triple[0]} branch={triple[1]} incidence={triple[2]}')
        for kind,poly in enumerate((branch,incidence)):
            for repeated in (False,True):
                trial=([0,0]+poly) if repeated else poly
                dimension=2*len(trial)-3
                actual=sylvester(trial)
                assert (actual==dimension)==(not repeated)
                print(f'test {p} {mark} {kind} {int(repeated)} {actual} {dimension}')
