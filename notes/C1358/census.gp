\\ C1358: global root number of L(Sym^5 E_u, s) over the reciprocal Fano family
\\ z = (5u^2-729)/(u^2-5), E_u as in papers/sym5-fano-family.
\\ Globals set by the driver: HLO, HHI.  For every u = a/b with a > 0, b > 0, gcd(a,b) = 1
\\ and HLO < max(a,b) <= HHI, prints   a b w5 F   where
\\   w5 = sign of the functional equation of L(Sym^5 E_u, s)  (PARI lfunsympow, imported),
\\   F  = the explicit local-sign formula of report.org (computed from a, b only).
\\ The sign is even in u (z is even in u), so u < 0 is the mirror of u > 0.

parameter(u) = (5*u^2-729)/(u^2-5);
curve(z) = my(d = z-5); ellinit([-27*d^2*(z+27)*(z+243),54*d^3*(z+27)*(z^2-486*z-19683)]);

\\ Explicit formula.  N, D, P are the binary forms of report.org.
formula(a,b) = {
  my(N = 5*a^2-729*b^2, D = a^2-5*b^2, P = a^2-27*b^2, s = 1, f);
  \\ 2-adic and 3-adic factor (numerically fitted, checked on every fibre)
  if((a*b)%2 == 0, s = -s);
  if(!(valuation(a,3) == 1 || valuation(a,3) == 2), s = -s);
  \\ 11-adic factor (numerically fitted, checked on every fibre)
  if(!(((a-4*b)%11 == 0 || (a+4*b)%11 == 0) && valuation(N,11) == 1
       && valuation(D,11) == 1 && valuation(P,11)%2 == 1), s = -s);
  \\ p >= 5, p != 11: -1 for each prime dividing N*D (proved, report.org)
  f = factor(abs(N*D))[,1];
  for(i = 1, #f, if(f[i] >= 5 && f[i] != 11, s = -s));
  \\ p >= 5, p != 11 dividing P: (-1/p)^{v_p(P)} (proved; 5 never divides P)
  f = factor(abs(P));
  for(i = 1, #f[,1], my(p = f[i,1]); if(p >= 5 && p != 11, s *= kronecker(-1,p)^f[i,2]));
  s
};

row(a,b) = {
  my(u = a/b, z = parameter(u), E = curve(z), M = ellminimalmodel(E));
  if(E.disc != 2^12*3^12*z^3*(z+27)^2*(z-5)^6, error("discriminant identity failed"));
  print(a, " ", b, " ", lfunsympow(M,5)[6], " ", formula(a,b));
};

{
  for(h = HLO+1, HHI,
    for(b = 1, h, if(gcd(h,b) == 1, row(h,b)));
    for(a = 1, h-1, if(gcd(a,h) == 1, row(a,h))));
}
