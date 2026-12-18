exec(open('beta_transfer.py').read())
z=next(d for d in range(40) if nullity([sh(m0,i) for i in range(3)],d));d=z
R=nmod_mat([[pow(k,e,P)*m0[k+i]%P for i in range(3) for e in range(d+1)] for k in range(len(m0)-2)],P)
X,_=R.nullspace();u=[int(X[i,0]) for i in range(R.ncols())];l=inv(u[3*(d+1)-1])
print([a,b]+[x*l%P for x in u]+[m0[1]])
