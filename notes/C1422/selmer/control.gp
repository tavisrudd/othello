\\ C1422 Selmer test, control.  For each member X_h (h = a/b, 1 <= a, b <= 7) with rank data:
\\   M   = number of cubic fields (S3, or C3 when D is a square) with quadratic resolvent F and
\\         disc = disc(F) * 3^(2e), e = 0..4: the nonzero classes (up to sign) unramified outside 3;
\\   Im  = number of distinct cubic fields among delta(P), P in R(Q) (up to sign);
\\   Im3 = how many of those are unramified outside 3.
\\ Kummer-image classes may ramify at bad primes, so Im is not bounded by M.  The presentation class
\\ K_h is unramified outside 3 (selmer.gp); when M = 1 it is the only such class, and then the Kummer
\\ hit of selmer.gp is equivalent to Im3 >= 1.
\\ Replay (cwd notes/C1422/selmer):
\\   taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f control.gp > control.out
default(parisize, 512000000);
default(parisizemax, 4000000000);
read("selmer_funcs.gp");

unram3(pol, dF) = {
  my(q = nfdisc(pol) / dF);
  denominator(q) == 1 && issquare(q) && (q == 1 || (#factor(q)~ == 1 && factor(q)[1, 1] == 3));
}

{
my(m1 = 0, im3pos = 0, rows = 0);
for (a = 1, 7, for (b = 1, 7, if (gcd(a, b) == 1,
  my(h = a/b, z = h^2, pc = 3*a*'x^3 + 27*b*'x^2 + 9*a*'x - 15*b, R, D, dF, M = 0, imset = List(),
     rk, iso, phix, basis, Sv, Im3 = 0, inIm);
  if (#factor(pc)~ > 1, next);
  rows++;
  R = curveR(z, b); D = -3*(z-5)*(z+27);
  dF = if (issquare(D), 1, coredisc(numerator(D)*denominator(D)));
  for (e = 0, 4, my(L = nflist(if (dF == 1, "C3", "S3"), abs(dF) * 3^(2*e)));
    for (i = 1, #L, if (nfdisc(L[i]) == dF * 3^(2*e), M++)));
  rk = ellrank(R); iso = kernelpoly(R, z); phix = iso[2][1] / iso[2][3]^2;
  basis = concat(rk[4], elltors(R)[3]);
  forvec(c = vector(#basis, i, [0, 2]), if (c != vector(#basis),
    my(P = [0], fa);
    for (i = 1, #basis, P = elladd(R, P, ellmul(R, basis[i], c[i])));
    if (P != [0], fa = factor(deltacubic(R, phix, P));
      for (j = 1, #fa~, if (poldegree(fa[j, 1]) == 3, listput(imset, polredabs(fa[j, 1])))))));
  Sv = Set(imset);
  for (i = 1, #Sv, if (unram3(Sv[i], dF), Im3++));
  inIm = setsearch(Sv, polredabs(pc)) > 0;
  if (M == 1, m1++); if (Im3 >= 1, im3pos++);
  print("{\"h\": \"", h, "\", \"disc F\": ", dF, ", \"rank\": ", rk[1], ", \"M\": ", M,
        ", \"Im\": ", #Sv, ", \"Im3\": ", Im3, ", \"K_h in image\": ", inIm, "}");
)));
print("{\"summary\": {\"members\": ", rows, ", \"M = 1\": ", m1, ", \"Im3 >= 1\": ", im3pos, "}}");
}
quit;
