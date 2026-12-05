\\ C1350: the reciprocal CM pair z=-3 / z=-243 (u^2 = 93, resp. 7533/961): curves, ranks and total
\\ analytic orders of L(Sym^5 E, s) at s=3 for the target curve and its twist by Q(sqrt 93) (B lies in the
\\ sigma=-1 part over Q(sqrt 93), and Sym^5(E^chi) = Sym^5(E) (x) chi). Numerical orders (lfunorderzero).
\\\ Sym^5 orders are computed only for z=-3 untwisted: the 31^2-conductor cases overflowed a 2 GiB PARI stack (task cap 2 GiB).
default(realprecision,30);
Ez(z) = my(d=z-5); ellinit([0,0,0,-27*d^2*(z+27)*(z+243), 54*d^3*(z+27)*(z^2-486*z-19683)]);
{
foreach([-3,-243], z,
  E = ellminimalmodel(Ez(z)); N = ellglobalred(E)[1];
  print("z=",z,": minimal ", E[1..5], " conductor ", factor(N), " j ", E.j, " rank ", ellrank(E)[1..2], " rootno ", ellrootno(E));
  Et = ellminimalmodel(ellinit(elltwist(E,93)));
  print("   twist by 93: conductor ", factor(ellglobalred(Et)[1]), " rank ", ellrank(Et)[1..2], " rootno ", ellrootno(Et));
  if(z==-3, C=E; L = lfunsympow(C,5); print("   Sym^5: conductor ", factor(L[5]), " rootno ", lfunrootres(L)[3], " ord at s=3: ", lfunorderzero(L,3))));
}
