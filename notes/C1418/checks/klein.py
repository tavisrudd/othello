import itertools
p=11
def grad(z):  # Klein cubic sum z_i^2 z_{i+1}
    return [(2*z[i]*z[(i+1)%5]+z[(i-1)%5]**2)%p for i in range(5)]
cnt=0
for lead in range(5):
    for rest in itertools.product(range(p),repeat=4-lead):
        z=(0,)*lead+(1,)+rest
        if not any(grad(z)): cnt+=1
print("Klein cubic: singular F_11-points:",cnt)
