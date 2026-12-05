\\ C1350: Zhang (1997) / Gross-Zagier auxiliary-field check for the three CM pieces at z=27.
\\ (a) trivial nebentypus of the CM newforms f_k attached to psi^k (k=1,3,5): eps(p) = -a(p^2)/p^k at inert p.
\\ (b) smallest |D| (fundamental, D<0, D != -3) with every prime of N_k split in Q(sqrt D) and L(f_k (x) chi_D, center) != 0.
default(realprecision,30);
bnf = bnfinit(y^2+3); gc = gcharinit(bnf, 2^2*3*11); chi1 = [65, 3, 1, -1, -1/2]~;
{
for(k=1,5, if(k%2==0,next);
  L = lfuncreate([gc, k*chi1]); N = L[5]; an = lfunan(L, 2000);
  eps = List(); forprime(p=5,44, if(N%p==0 || kronecker(-3,p)!=-1, next); listput(eps, -an[p^2]/p^k));
  print("k=",k,": N_k = ", N, "  a_n integral: ", #select(x->denominator(round(real(x)*10^6)/10^6)!=1 || abs(x-round(real(x)))>1e-6, an)==0,
        "  eps(p) at inert p<44: ", Vec(eps));
  found = List();
  forstep(D=-4,-400,-1, if(!isfundamental(D) || D==-3, next);
     if(#select(p-> kronecker(D,p)!=1, factor(N)[,1]~) > 0, next);
     Lt = lfuntwist(L, D); c = lfun(Lt, L[4]/2);
     if(abs(c) > 1e-8, listput(found, [D, real(c)]); if(#found>=2, break)));
  print("   first Heegner discriminants with nonzero twisted central value: ", Vec(found)));
}
