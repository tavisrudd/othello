\\ C1358 cross-check input: minimal models and PARI Sym^5 signs for max(a,b) <= HHI, a,b > 0.
\\ Prints  a b [a1,a2,a3,a4,a6] w5   for the sympow comparison in run.py.
parameter(u) = (5*u^2-729)/(u^2-5);
curve(z) = my(d = z-5); ellinit([-27*d^2*(z+27)*(z+243),54*d^3*(z+27)*(z^2-486*z-19683)]);
row(a,b) = {
  my(M = ellminimalmodel(curve(parameter(a/b))));
  print(a, " ", b, " ", M[1..5], " ", lfunsympow(M,5)[6]);
};
{
  for(h = 1, HHI,
    for(b = 1, h, if(gcd(h,b) == 1, row(h,b)));
    for(a = 1, h-1, if(gcd(a,h) == 1, row(a,h))));
}
