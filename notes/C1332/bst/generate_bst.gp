\\ Generate degree-24 character fields and explicit ordinary-row witnesses
\\ for the three Buhler-Schoen-Top rank-2 Sym^3 curves t = 5/2, 4/3, 2 at l = 5.

{
cases = [
  ["t5-2", 10/3, 39],
  ["t4-3", 11,   312],
  ["t2",   13/3, 2793]
];

out = vector(#cases);

for(idx = 1, #cases,
  name = cases[idx][1];
  a = cases[idx][2];
  Nexp = cases[idx][3];
  E = ellminimalmodel(ellinit([0, 2*a*(a-2), 0, (a-2)^2*(a+2)^2, 0]));
  if(ellglobalred(E)[1] != Nexp, error("conductor mismatch"));
  if(ellap(E, 5) != 2, error("a5 != 2"));
  psi5 = elldivpol(E, 5, x);
  if(!polisirreducible(psi5), error("psi5 reducible"));

  b2 = E.b2; b4 = E.b4; b6 = E.b6; b8 = E.b8;
  D = 4*x^3 + b2*x^2 + 2*b4*x + b6;
  x2 = (x^4 - b4*x^2 - 2*b6*x - b8) / D;
  t = -1 + deriv(D, x) * (x - x2) / (2 * D);
  if(simplify(t^2 * D - subst(D, x, x2)) != 0, error("t identity failed"));
  A = -5 * D * (1 + t^2) / 2;
  B = D * (-1 + t^2 + 4*t) / 2;
  R = polresultant(psi5, numerator((y^2 - A)^2 - 5 * B^2), x);
  F = factor(R);
  if(#F[,1] != 1 || poldegree(F[1,1]) != 24, error("resultant not irred deg 24"));
  f = polredbest(F[1,1]);

  bnf = bnfinit(f, 1);
  if(bnf.cyc != [2] || bnf.no != 2, error("unexpected ERH class group"));
  aut = nfgaloisconj(bnf.nf);
  if(#aut != 4, error("aut group not order 4"));
  sig = 0;
  for(i = 1, #aut,
    g = aut[i];
    if(nfgaloisapply(bnf.nf, g, g) != y, sig = g; break);
  );
  if(sig == 0, error("no order-4 automorphism"));

  pr5 = idealprimedec(bnf.nf, 5);
  P = 0;
  for(i = 1, #pr5, if(pr5[i].e == 2 && pr5[i].f == 2, P = pr5[i]));
  if(P == 0, error("no (2,2) prime above 5"));

  fu = bnf.fu;
  wits = vector(2);
  for(k = 2, 3,
    \\ Exact algebraic identity:
    \\ Let u_k = prod_{j=0}^3 sigma^j(u)^{c_j} where c_j = k^{-j} mod 5 (in {1,2,3,4}).
    \\ Then sigma(u_k) / u_k^k = prod_{j=0}^3 sigma^j(u)^{c_{j-1} - k c_j}, and every
    \\ exponent c_{j-1} - k c_j is divisible by 5! So z_k = prod sigma^j(u)^{(c_{j-1}-k c_j)/5}.
    c = if(k == 2, [1, 3, 4, 2], [1, 2, 4, 3]);
    found = 0;
    for(i = 1, #fu,
      u = vector(4);
      u[1] = fu[i];
      for(j = 2, 4, u[j] = nfgaloisapply(bnf.nf, sig, u[j-1]));
      uk = nfeltpow(bnf.nf, u[1], c[1]);
      for(j = 2, 4, uk = nfeltmul(bnf.nf, uk, nfeltpow(bnf.nf, u[j], c[j])));
      val = idealval(bnf.nf, nfeltadd(bnf.nf, nfeltpow(bnf.nf, uk, 24), -1), P);
      if(val == 1,
        \\ Construct exact 5th root z_k of sigma(uk)/uk^k
        zk = 1;
        for(j = 1, 4,
          prev = if(j == 1, 4, j - 1);
          e = (c[prev] - k * c[j]) / 5;
          zk = nfeltmul(bnf.nf, zk, nfeltpow(bnf.nf, u[j], e));
        );
        \\ Sanity check
        lhs = nfgaloisapply(bnf.nf, sig, uk);
        rhs = nfeltmul(bnf.nf, nfeltpow(bnf.nf, uk, k), nfeltpow(bnf.nf, zk, 5));
        if(lhs != rhs, error("5th-power witness identity failed"));
        wits[k - 1] = [k, nfbasistoalg(bnf.nf, uk), nfbasistoalg(bnf.nf, zk)];
        found = 1;
        break;
      );
    );
    if(!found, error("no witness found"));
  );

  out[idx] = [name, a, [E.a1, E.a2, E.a3, E.a4, E.a6], f, sig, wits];
  print(name, ": N=", Nexp, " disc=", factor(abs(bnf.disc)), " sign=", bnf.sign, " cyc=", bnf.cyc);
);

write("notes/C1332/bst/witnesses.txt", out);
}
quit
