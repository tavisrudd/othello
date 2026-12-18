\\ Independent unconditional verifier for BST l=5 ordinary-row witnesses.
\\ Reads witnesses.txt; does NOT call bnfinit or assume ERH.

{
default(breakloop, 0);
data = read("witnesses.txt");

for(idx = 1, #data,
  entry = data[idx];
  name = entry[1];
  a = entry[2];
  Evec = entry[3];
  f = entry[4];
  sig = entry[5];
  wits = entry[6];

  \\ 1. Independently verify curve, a_5=2, psi_5 irreducibility, and local conditions
  E = ellminimalmodel(ellinit([0, 2*a*(a-2), 0, (a-2)^2*(a+2)^2, 0]));
  if([E.a1, E.a2, E.a3, E.a4, E.a6] != Evec, error("E model mismatch"));
  if(ellap(E, 5) != 2, error("a5 != 2"));
  psi5 = elldivpol(E, 5, x);
  if(poldegree(psi5) != 12 || !polisirreducible(psi5), error("psi5 check failed"));
  if(elllocalred(E, 3)[1] != 1 || valuation(E.disc, 3) != 1, error("p=3 Tate check failed"));
  \\ Verify Condition 2 at every bad prime p != 5:
  \\ either multiplicative with 5 not dividing v_p(disc), or potential good (v_p(j) >= 0)
  \\ with Kodaira type III* (kod=-3) or I0* (kod=-1), where -I lies in I_p so H^0(I_p, W) = 0.
  fa = factor(abs(E.disc));
  for(j = 1, #fa[,1],
    p = fa[j,1];
    if(p == 5, next);
    lr = elllocalred(E, p);
    if(lr[1] == 1,
      if(fa[j,2] % 5 == 0, error("5 divides mult disc valuation")),
      if(valuation(E.j, p) < 0 || (lr[2] != -1 && lr[2] != -3), error("unexpected additive type"));
    );
  );

  \\ 2. Independently verify f defines the exact degree-24 character field of E
  b2 = E.b2; b4 = E.b4; b6 = E.b6; b8 = E.b8;
  D = 4*x^3 + b2*x^2 + 2*b4*x + b6;
  x2 = (x^4 - b4*x^2 - 2*b6*x - b8) / D;
  t = -1 + deriv(D, x) * (x - x2) / (2 * D);
  A = -5 * D * (1 + t^2) / 2;
  B = D * (-1 + t^2 + 4*t) / 2;
  R = polresultant(psi5, numerator((y^2 - A)^2 - 5 * B^2), x);
  F = factor(R);
  if(#F[,1] != 1 || poldegree(F[1,1]) != 24, error("resultant not irred deg 24"));
  if(!nfisisom(f, F[1,1]), error("f not isomorphic to character field"));

  \\ 3. Build nf only (no bnfinit), check signature (4,10) and order-4 automorphism
  nf = nfinit(f);
  if(nf.sign != [4, 10], error("signature != (4,10)"));
  if(subst(f, y, Mod(sig, f)) != 0, error("sig is not a field automorphism of M"));
  s2 = nfgaloisapply(nf, sig, sig);
  s4 = nfgaloisapply(nf, sig, nfgaloisapply(nf, sig, s2));
  if(s2 == y || s4 != y, error("sig not order 4"));

  \\ 4. Verify exact 5-splitting type and unique (e=2, f=2) prime P above 5
  pr5 = idealprimedec(nf, 5);
  ef5 = vecsort(apply(pr -> [pr.e, pr.f], pr5));
  ef_exp = if(name == "t4-3", [[2, 2], [4, 1], [4, 4]], [[2, 2], [20, 1]]);
  if(ef5 != ef_exp, error("unexpected 5-splitting type"));
  P = 0; cnt22 = 0;
  for(i = 1, #pr5, if(pr5[i].e == 2 && pr5[i].f == 2, P = pr5[i]; cnt22++));
  if(cnt22 != 1, error("not unique (2,2) prime above 5"));
  P3 = idealpow(nf, P, 3);

  \\ 5. Verify both faithful eigenspace witnesses k=2,3 unconditionally
  for(m = 1, 2,
    k = wits[m][1];
    uk = wits[m][2];
    zk = wits[m][3];
    if(k != m + 1, error("bad k"));
    \\ Integrality and unit check (norm +/- 1)
    if(denominator(nfalgtobasis(nf, uk)) != 1 || denominator(nfalgtobasis(nf, zk)) != 1, error("not integral"));
    if(abs(nfeltnorm(nf, uk)) != 1, error("uk not a unit"));
    if(abs(nfeltnorm(nf, zk)) != 1, error("zk not a unit"));
    \\ Exact algebraic identity sigma(uk) = uk^k * zk^5
    lhs = nfgaloisapply(nf, sig, uk);
    rhs = Mod(lift(uk), f)^k * Mod(lift(zk), f)^5;
    if(lhs != rhs, error("eigenspace identity failed"));
    \\ Local non-5th-power check via idealval and non-membership in P^3
    diff = Mod(lift(uk), f)^24 - 1;
    v = idealval(nf, diff, P);
    if(v != 1, error("v_P(uk^24 - 1) != 1"));
    \\ Second check: ideal membership in P^3 via idealdiv (must not be integral)
    q = idealdiv(nf, idealhnf(nf, diff), P3);
    if(denominator(q) == 1, error("uk^24 - 1 unexpectedly in P^3"));
  );
  print(name, ": PASS (unconditional full GL2(F5), deg-24 iso, order-4 aut, k=2,3 unit witnesses v_P=1)");
);
}
quit
