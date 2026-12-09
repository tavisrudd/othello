\\ reconstruct_p13.gp -- C1425: rank-14 characteristic polynomial of geometric
\\ Frobenius at 13 on M_7 for the redesigned branch, from traces T_1..T_7.
\\
\\ P(X) = X^14 + c_1 X^13 + ... + c_14.  Newton: c_k = -(1/k) sum_{i=1}^k c_{k-i} T_i.
\\ M_7 is pure of weight 8 with a nondegenerate symmetric pairing, so the roots
\\ are stable under alpha -> q^8/alpha and c_{14-i} = eps q^(8(7-i)) c_i with
\\ eps = det(F)/q^56 = +-1.  At i = 7 this reads c_7 = eps c_7, so c_7 != 0
\\ forces eps = +1 with no eighth trace.  C1423 predicts eps = (a/13) = +1.
\\
\\ Checks: c_7 != 0; integrality; all roots of the normalized polynomial
\\ Q(X) = P(q^4 X)/q^56 on the unit circle (Weil); exact division by every
\\ cyclotomic polynomial Phi_n with phi(n) <= 14 (n <= 392 suffices since
\\ phi(n)^2 >= n/2).  The question of C1425 is whether Phi_1 = X - 1 divides Q.
read("../C1416/bundle/common.gp");
{
  my(q = 13, T = jsonfield("traces_p13.json", "traces"), c = vector(15), Q, P, R, cyc = List(), eps, mult, rts, maxdev);
  if (#T != 7, error("need seven traces"));
  c[1] = 1;
  for (k = 1, 7, c[k+1] = -sum(i = 1, k, c[k-i+1]*T[i])/k);
  for (k = 1, 8, if (type(c[k]) != "t_INT", error("non-integral coefficient c_", k-1)));
  if (c[8] == 0, error("c_7 = 0: reciprocity sign needs an eighth trace"));
  eps = 1;
  for (i = 0, 6, c[15-i] = eps * q^(8*(7-i)) * c[i+1]);
  P = Pol(c, 'X);
  Q = subst(P, 'X, q^4*'X)/q^56;
  if (pollead(Q) != 1, error("normalization"));
  rts = polroots(Q);
  maxdev = vecmax(vector(#rts, i, abs(abs(rts[i]) - 1)));
  if (maxdev > 1e-20, error("Weil bound violated: ", maxdev));
  R = Q;
  for (n = 1, 392,
    if (eulerphi(n) > 14, next);
    mult = 0;
    while (R % polcyclo(n, 'X) == 0, R = R / polcyclo(n, 'X); mult++);
    if (mult, listput(cyc, [n, mult])));
  jsonprint([
    kv("characteristic_polynomial_descending", Vec(P)),
    kv("cyclotomic_factors_normalized", Vec(cyc)),
    kv("det_normalized", eps),
    kv("det_predicted_legendre_a_13", kronecker(9, 13)),
    kv("remaining_factor_degree", poldegree(R)),
    kv("tate_eigenvalue_plus_one_multiplicity", if (#cyc && cyc[1][1] == 1, cyc[1][2], 0)),
    kv("traces", T),
    kv("weil_max_deviation_below_1e-20", 1)]);
}
