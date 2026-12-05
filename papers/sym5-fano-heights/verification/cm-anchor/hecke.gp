default(nbthreads,1);
default(realprecision,38);
E = ellinit([0,0,0,-1815,-29282]); LE = lfuncreate(E);
bnf = bnfinit(y^2+3); gc = gcharinit(bnf, 2^2*3*11);
a0 = gcharalgebraic(gc, [[1,0]])[1];
chi1 = [65, 3, 1, -1, -1/2]~;
print("chi1 = ", chi1, "   conductor ideal (HNF) = ", gcharconductor(gc,chi1)[1], "  norm ", idealnorm(bnf, gcharconductor(gc,chi1)[1]));
Lpsi = lfuncreate([gc, chi1]);
print("L(chi1,s) vs L(E,s) at s=2: ", lfun(Lpsi,2) - lfun(LE,2), "   at s = 1.3+i: ", abs(lfun(Lpsi,1.3+I) - lfun(LE,1.3+I)));
{
for(k=1,5, if(k%2==0, next);
  ch = k*chi1; L = lfuncreate([gc, ch]);
  f = gcharconductor(gc, ch)[1];
  c = L[5]; w = L[4]; cen = w/2;
  feq = lfuncheckfeq(L);
  rr = lfunrootres(L)[3];
  oz = lfunorderzero(L);
  der = lfun(L, cen, oz);
  print("k=",k,": cond(Q) = ", c, " = ", factor(c), "  N(f) = ", idealnorm(bnf,f), "  weight param ", w, "  center s=", cen, "  feq check ", feq,
        "  root number ", rr, "  ord at center ", oz, "  L^(ord)(center) = ", der));
}
quit;
