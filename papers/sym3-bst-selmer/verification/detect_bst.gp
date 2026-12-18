\\ Independent mod-5 Frobenius-graph detector for the two Buhler-Schoen-Top
\\ 1-cycles A = P_* Xi_a and B = psi_* P_* Xi_{-3-a} on E_a^3 for
\\ t = 5/2 (39a4), t = 4/3 (N=312), and t = 2 (N=2793).
\\ Completely unconditional: uses only finite-field arithmetic over F_p
\\ and the exact rational degree-4 isogeny phi: E_{-3-a} -> E_a.

default(breakloop, 0);

det_sum(a_rat, Ea, p) = {
  my(a, poly, fa, sumP, Eap, i, g, d, t, s, X1, X2, X3, Y3, c, Xs, Ys, pt, orb, j, denom);
  a = Mod(a_rat, p);
  poly = 'u^(2*p+2) + a*'u^(2*p+1) + 'u^(2*p) + a*'u^(p+1) + a*'u^p + 1;
  fa = factormod(poly, p);
  Eap = ellinit([0, Mod(Ea.a2, p), 0, Mod(Ea.a4, p), 0]);
  sumP = [0];
  c = a^2 - 4;
  if(c == 0, error("p divides num(a^2 - 4)"));
  for(i = 1, #fa[,1],
    if(fa[i,2] != 1, error("multiple root in P(t)"));
    g = fa[i,1];
    d = poldegree(g);
    t = ffgen(g, 'w);
    s = t^(-p);
    \\ Verify conic equation s^2 + t^2 + 1 + a*(s*t + t + s) == 0
    if(s^2 + t^2 + 1 + a*(s*t + t + s) != 0, error("conic check failed"));
    X1 = t; X2 = 1 / s; X3 = s / t;
    if(X2 != X1^p, error("X2 != X1^p"));
    denom = s * t^((p+3)/2) * (2*s + a*t + a)^p;
    if(denom == 0, error("zero denom"));
    Y3 = (2*t + a + a*s) * (2 + a*s + a*t) / denom;
    Xs = c * X3;
    Ys = c * Y3;
    if(Ys^2 != Xs^3 + Mod(Ea.a2, p)*Xs^2 + Mod(Ea.a4, p)*Xs, error("point not on curve"));
    pt = [Xs, Ys];
    orb = [0];
    for(j = 0, d - 1,
      orb = elladd(Eap, orb, pt);
      pt = [pt[1]^p, pt[2]^p];
    );
    if(orb != [0],
      if(orb[1]^p != orb[1] || orb[2]^p != orb[2], error("orbit sum not F_p-rational"));
      orb = [Mod(polcoeff(orb[1].pol, 0), p), Mod(polcoeff(orb[2].pol, 0), p)];
    );
    sumP = elladd(Eap, sumP, orb);
  );
  sumP;
};

{
cases = [
  ["t5-2", 10/3, 39,   [37, 83, 113, 197]],
  ["t4-3", 11,   312,  [37, 113, 167, 347]],
  ["t2",   13/3, 2793, [13, 23, 47, 53]]
];

for(idx = 1, #cases,
  name = cases[idx][1];
  a1 = cases[idx][2];
  N = cases[idx][3];
  ps = cases[idx][4];
  a2 = -3 - a1;

  E1 = ellinit([0, 2*a1*(a1-2), 0, (a1-2)^2*(a1+2)^2, 0]);
  E2 = ellinit([0, 2*a2*(a2-2), 0, (a2-2)^2*(a2+2)^2, 0]);
  E1m = ellminimalmodel(E1);
  if(ellglobalred(E1m)[1] != N, error("conductor mismatch"));
  E2m = ellminimalmodel(E2, &urst2);
  M = ellisomat(E2m);
  match = 0;
  for(i = 1, #M[1],
    if(M[2][1,i] == 4 && ellinit(M[1][i][1]).j == E1.j, match = i; break);
  );
  if(!match, error("no rational deg-4 isogeny found"));
  E3 = ellinit(M[1][match][1]);
  isog_m = M[1][match][2];
  urst31 = ellisisom(E3, E1);

  rows = vector(#ps);
  for(k = 1, #ps,
    p = ps[k];
    if(N % p == 0 || (p % 5 != 2 && p % 5 != 3), error("prime not 5-eligible"));
    np = p + 1 - ellap(E1m, p);
    if(np % 5 != 0 || np % 25 == 0, error("v_5(#E(Fp)) != 1"));
    E1p = ellinit([0, Mod(E1.a2, p), 0, Mod(E1.a4, p), 0]);
    m = np / 5;
    G = [0];
    for(xx = 0, p - 1,
      rhs = Mod(xx, p)^3 + Mod(E1.a2, p)*Mod(xx, p)^2 + Mod(E1.a4, p)*Mod(xx, p);
      if(issquare(rhs, &yy),
        Q = ellmul(E1p, [Mod(xx, p), yy], m);
        if(Q != [0], G = Q; break);
      );
    );
    if(G == [0], error("no 5-torsion generator found"));
    S1 = det_sum(a1, E1, p);
    S2 = det_sum(a2, E2, p);
    S2_on_E1 = if(S2 == [0], [0], ellchangepoint(ellisogenyapply(isog_m, ellchangepoint(S2, urst2)), urst31));
    P1 = ellmul(E1p, S1, m);
    P2 = ellmul(E1p, S2_on_E1, 4 * m);
    d1 = -1; d2 = -1;
    for(r = 0, 4,
      rG = ellmul(E1p, G, r);
      if(rG == P1, d1 = r);
      if(rG == P2, d2 = r);
    );
    if(d1 < 0 || d2 < 0, error("dlog failed"));
    rows[k] = [d1, d2];
  );

  det12 = (rows[1][1]*rows[2][2] - rows[1][2]*rows[2][1]) % 5;
  if(det12 == 0, error("first two primes linearly dependent mod 5"));
  print(name, " (N=", N, "): PASS rank=2 mod 5, ps=", ps, " rows=", rows, " det(p1,p2)=", det12, " mod 5");
);
}
quit
