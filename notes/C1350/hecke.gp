\\ C1350: Hecke-character decomposition of L(Sym^5 E_27, s), E_27: y^2 = x^3 - 1815x - 29282 (conductor 4356, j = 54000).
\\ PARI/GP used because Ergodis (a combinatorial/exact-solver engine) has no Hecke-character L-function machinery.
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
  oz = lfunorderzero(L, cen);
  der = lfun(L, cen, oz);
  print("k=",k,": cond(Q) = ", c, " = ", factor(c), "  N(f) = ", idealnorm(bnf,f), "  weight param ", w, "  center s=", cen, "  feq check ", feq,
        "  root number ", rr, "  ord at center ", oz, "  L^(ord)(center) = ", der));
}
\\ product check against the Sym^5 L-function: L(Sym5 E,s) = L(chi1^5,s) L(chi1^3,s-1) L(chi1,s-2)
L5 = lfunsympow(E,5);
s0 = 3.7 + 0.4*I;
pr0 = lfun(lfuncreate([gc,5*chi1]), s0) * lfun(lfuncreate([gc,3*chi1]), s0-1) * lfun(Lpsi, s0-2);
print("Sym^5 product identity at s=3.7+0.4i: |L(Sym5) - product| = ", abs(lfun(L5,s0) - pr0));
print("Sym^5: conductor ", L5[5], " root number ", lfunrootres(L5)[3], " ord at s=3: ", lfunorderzero(L5,3));
