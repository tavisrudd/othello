\\ C1422: is the Theorem P torsor class of a rational member a phi^-dual Selmer / Kummer class of R_z?
\\
\\ Member X_h, h = a/b in Q (z = h^2, t = 3/h).  Torsor = the three equivariant Pfaffian presentations,
\\ as the cubic algebra K_h = Q[rho]/(3a rho^3 + 27b rho^2 + 9a rho - 15b)   (gate 2 fibre cubic).
\\ Theorem P: K_h is the Galois set of a torsor under ker(phi^) in E_z[3], character D = -3(z-5)(z+27).
\\
\\ Test 1 (Selmer ramification).  For an irreducible cubic field K with quadratic resolvent F,
\\ disc K = disc F * f^2, f the conductor of the cyclic cubic L/F (L = Galois closure).  A class in
\\ the Kummer image (or in the Selmer group) is unramified at every prime p not dividing 3 N(R_z);
\\ that is: every prime of f divides 3 N(R_z).  Also check disc F = fundamental disc of D.
\\ Test 2 (Kummer image).  For members with rank R_z(Q) >= 1, compute for P in a basis of
\\ R(Q)/3 (generators and torsion) the cubic algebra of phi^-1... namely phi([3]^{-1}(P)) = phi^^{-1}(P)
\\ through x-coordinates, and test whether K_h is isomorphic to the cubic field of delta(P) for some
\\ combination P = sum c_i P_i (c_i mod 3, up to sign).
\\ Replay (cwd notes/C1422/selmer):
\\   taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f selmer.gp > selmer.out
default(parisize, 512000000);
default(parisizemax, 4000000000);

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

pattern(q) = { my(fa = factor(q)); vecsort(vector(#fa~, i, poldegree(fa[i, 1]))); }

run(H, dorank) = {
  my(nrows = 0, unram_ok = 0, unram_bad = 0, kum_hit = 0, kum_miss = 0, triv = 0, skipped = 0);
  for (a = 1, H, for (b = 1, H, if (gcd(a, b) == 1,
    my(h = a/b, z = h^2, t = 3/h, pc, fac, R, N, badp, D, dF, rec);
    pc = 3*a*'x^3 + 27*b*'x^2 + 9*a*'x - 15*b;
    fac = factor(pc);
    R = curveR(z, b);
    N = ellglobalred(R)[1];
    badp = factor(3*N)[, 1]~;
    D = -3*(z-5)*(z+27);
    nrows++;
    if (#fac~ > 1 || poldegree(fac[1, 1]) < 3,
      triv++;
      print("{\"h\": \"", h, "\", \"z\": \"", z, "\", \"fibre\": \"reducible ", pattern(pc), "\", \"N\": ", N, "}");
      next);
    my(nf = nfinit(polredbest(pc)), dK = nf.disc, dFf, f2, f, fp, ok);
    dFf = if (issquare(D), 1, coredisc(numerator(D)*denominator(D)));
    f2 = dK / dFf;
    if (!issquare(f2), error("disc K / disc F not a square at h = ", h));
    f = sqrtint(f2);
    fp = if (f == 1, [], factor(f)[, 1]~);
    ok = 1; for (i = 1, #fp, if (!setsearch(Set(badp), fp[i]), ok = 0));
    if (ok, unram_ok++, unram_bad++);
    rec = Str("{\"h\": \"", h, "\", \"z\": \"", z, "\", \"disc K\": ", dK, ", \"disc F\": ", dFf,
              ", \"conductor f primes\": ", fp, ", \"bad primes 3N\": ", badp,
              ", \"unramified outside 3N\": ", ok);
    if (dorank,
      my(rk = iferr(alarm(120, ellrank(R)), E, 0));
      if (rk === 0 || type(rk) == "t_ERROR",
        skipped++; rec = Str(rec, ", \"rank\": \"timeout\""),
        my(iso = kernelpoly(R, z), phix = iso[2][1] / iso[2][3]^2, gens = rk[4], tors = elltors(R)[3], basis, hit = 0, tried = 0);
        basis = concat(gens, tors);
        rec = Str(rec, ", \"rank bounds\": [", rk[1], ",", rk[2], "], \"#basis\": ", #basis);
        if (#basis > 0,
          forvec(c = vector(#basis, i, [0, 2]),
            if (c != vector(#basis),
              my(P = [0], cub);
              for (i = 1, #basis, P = elladd(R, P, ellmul(R, basis[i], c[i])));
              if (P != [0],
                tried++;
                cub = deltacubic(R, phix, P);
                if (isofield(nf.pol, cub), hit = 1; break))));
          if (hit, kum_hit++, kum_miss++);
          rec = Str(rec, ", \"combinations tried\": ", tried, ", \"Kummer image hit\": ", hit))));
    print(rec, "}");
  )));
  print("{\"summary\": {\"H\": ", H, ", \"members\": ", nrows, ", \"reducible fibre\": ", triv,
        ", \"unramified outside 3N\": ", unram_ok, ", \"ramified at a good prime\": ", unram_bad,
        ", \"Kummer hit\": ", kum_hit, ", \"Kummer miss\": ", kum_miss, ", \"rank timeouts\": ", skipped, "}}");
}

run(7, 1);
run(25, 0);
quit;
