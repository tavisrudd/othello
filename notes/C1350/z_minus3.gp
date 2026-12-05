\\ C1350: Hecke decomposition of L(Sym^5 E_{-3}, s), E_{-3} = minimal [0,0,1,-30,63] (conductor 27, j = -12288000).
default(realprecision,30);
E = ellinit([0,0,1,-30,63]); bnf = bnfinit(y^2+3);
{
foreach([9,27,54], m, gc = gcharinit(bnf, m); cyc = gc.cyc;
 foreach([[[1,0]],[[0,1]]], typ, al = gcharalgebraic(gc, typ);
  for(a=1,#al, forvec(v = [[0,cyc[1]-1],[0,max(cyc[2],1)-1]],
     chi = al[a]; chi[1]+=v[1]; if(#cyc>=2 && cyc[2]>0, chi[2]+=v[2]); ok=1;
     forprime(p=5,100, if(kronecker(-3,p)!=1, next); pr = idealprimedec(bnf,p);
        if(abs(gchareval(gc,chi,pr[1],1)+gchareval(gc,chi,pr[2],1) - ellap(E,p)) > 1e-10, ok=0; break));
     if(ok, print("modulus ",m," type ",typ," psi = ",chi);
        for(k=1,5, if(k%2==0,next); L = lfuncreate([gc,k*chi]); cen=L[4]/2; oz=lfunorderzero(L,cen);
           print("  k=",k," cond ",factor(L[5])," rootno ",lfunrootres(L)[3]," ord at center: ",oz," L^(oz)(center) = ",real(lfun(L,cen,oz))));
        quit)))));
print("no match");
}
