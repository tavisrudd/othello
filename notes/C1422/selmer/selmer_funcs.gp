curveR(z, b) = {
  my(d = z - 5, A = -27*d^2*(z+3)*(z+27), B = 54*d^3*(z+27)*(z^2+18*z-27));
  ellinit([0, 0, 0, A*b^4, B*b^6]);
}

\\ cubic field of delta(P): x-coordinates on E of phi^{-1}-hat(P) = phi([3]^{-1} P)
deltacubic(R, phix, P) = {
  my(A = R.a4, B = R.a6, f3 = elldivpol(R, 3, 'X), f4 = elldivpol(R, 4, 'X), g, nu, de, res, fa, out = 1);
  g = ('X - P[1]) * f3^2 - f4;   \\ PARI's f4 includes the (2y)^2 factor: x(3S) = x - f4/f3^2
  nu = numerator(subst(phix, 'x, 'X)); de = denominator(subst(phix, 'x, 'X));
  res = polresultant(g, nu - 'Y*de, 'X);
  fa = factor(res);
  for (i = 1, #fa~, out *= fa[i, 1]);   \\ squarefree part: product of distinct irreducible factors
  subst(out, 'Y, 'x);
}

kernelpoly(R, z) = {
  \\ degree-one factor of the 3-division polynomial whose isogeny has codomain j = j2(z)
  my(fa = factor(elldivpol(R, 3)), j2 = (z+27)*(z+243)^3/z^3);
  for (i = 1, #fa~, if (poldegree(fa[i, 1]) == 1,
    my(iso = ellisogeny(R, fa[i, 1]));
    if (ellinit(iso[1]).j == j2, return(iso))));
  error("no kernel");
}

isofield(p, q) = {
  \\ p irreducible cubic; q a product of factors; true if q has an irreducible cubic factor defining
  \\ the same field as p
  my(fa = factor(q));
  for (i = 1, #fa~, if (poldegree(fa[i, 1]) == 3, if (nfisisom(p, fa[i, 1]), return(1))));
  0;
}

