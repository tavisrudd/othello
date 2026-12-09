\\ identities.gp -- exact algebraic identities behind FOLLOWUP.md sections 1, 3,
\\ 4, 5 and prior ADDENDUM.md section 6.3.  Every statement is an equality of
\\ polynomials / rational functions / rationals over Q (or over F_p where said),
\\ checked by PARI; the script stops on the first failure.
\\
\\ Output: identities.json.
read("common.gp");

assert(c, msg) = if (!c, error("identity fails: ", msg));
sgn(x) = sign(x);

\\ ------------------------------------------------ family (section 1)
family() =
{
  my(A = famA('t, 'a), B = famB('t, 'a), disc, j, c0, X);
  disc = -16*(4*A^3 + 27*B^2);
  assert(disc == 2^12*3^12*'t*('t+27)^2*('t-'a)^6, "discriminant");
  j = 1728*4*A^3/(4*A^3 + 27*B^2);
  assert(j == ('t+27)*('t+3)^3/'t, "j-invariant");
  \\ node at t = 0: double root 27a, simple root -54a; slope^2 = 27a - (-54a)
  c0 = 'x^3 + subst(A, 't, 0)*'x + subst(B, 't, 0);
  assert(c0 == ('x - 27*'a)^2*('x + 54*'a), "cubic at t = 0");
  \\ node at oo: minimal model x/t^2, y/t^3; leading coefficients of A, B
  X = 'x^3 + pollead(A, 't)*'x + pollead(B, 't);
  assert(poldegree(A, 't) == 4 && poldegree(B, 't) == 6, "degrees at oo");
  assert(X == ('x - 3)^2*('x + 6), "cubic at oo");
  my(A5 = famA('t, 5), B5 = famB('t, 5));
  [kv("a5_discriminant", Str(-16*(4*A5^3 + 27*B5^2))),
   kv("a5_j_invariant", Str(1728*4*A5^3/(4*A5^3 + 27*B5^2))),
   kv("cubic_at_0", "(x - 27a)^2 (x + 54a)"),
   kv("cubic_at_infinity", "(x - 3)^2 (x + 6)"),
   kv("discriminant", "-16(4A^3+27B^2) = 2^12 3^12 t (t+27)^2 (t-a)^6"),
   kv("j_invariant", "(t+27)(t+3)^3/t"),
   kv("tangent_squareclass_at_0", "81a"),
   kv("tangent_squareclass_at_infinity", 9)];
}

\\ ------------------------------------------------ boundary terms used by the trace scripts
\\ nodeterm(c, p, 1) = Legendre symbol of the tangent squareclass c mod p.
boundary() =
{
  my(L = [[7, 5, "p7"], [11, 5, "p11"], [5, 5, "p5_collision"], [5, 2, "p5_redesign"]]);
  vecsort(vector(#L, i, my(p = L[i][1], a = L[i][2]);
    kv(L[i][3], [kv("a_mod_p", a), kv("chi_81a", kronecker(81*a, p)), kv("chi_9", kronecker(9, p)), kv("p", p)])),
    (u, v) -> lex(keyof(u), keyof(v)));
}

\\ ------------------------------------------------ real trace (section 1.3)
realtrace(a) = -(sgn(81*a) + sgn(9));

\\ ------------------------------------------------ section 3: correspondence at 11
section3() =
{
  my(A = famA('t, 5), B = famB('t, 5), r = 3*('t-5)*('t+27), A1, B1, b = 729/'t, D, Ab, Bb, psi3, num);
  psi3 = 3*r^4 + 6*A*r^2 + 12*B*r - A^2;
  assert(psi3 == 0, "r is a root of the 3-division polynomial");
  assert(r^3 + A*r + B == 11664*('t-5)^3*('t+27) && 11664 == 108^2, "kernel y^2");
  A1 = A - 10*(3*r^2 + A); B1 = B - 14*(5*r^3 + 3*A*r + 2*B);
  Ab = subst(A, 't, b); Bb = subst(B, 't, b);
  D = 't^2*('t-5)/(9*(5*'t-729));
  assert(A1 == D^2*Ab, "A' = D^2 A(b)");
  assert(B1 == D^3*Bb, "B' = D^3 B(b)");
  \\ in characteristic 11, D = t^2
  num = numerator(D - 't^2);
  assert(num * Mod(1, 11) == 0, "D = t^2 mod 11");
  num = numerator(A1 - 't^4*Ab); assert(num * Mod(1, 11) == 0, "A' = t^4 A(b) mod 11");
  num = numerator(B1 - 't^6*Bb); assert(num * Mod(1, 11) == 0, "B' = t^6 B(b) mod 11");
  assert((25 - 729) % 11 == 0, "5^2 = 729 mod 11");
  assert(729 % 11 == 3, "t b(t) = 3 mod 11");
  assert(27^2*3 == 3^7, "(27 sqrt 3)^2 = 3^7");
  [kv("D", Str(D)),
   kv("D_mod_11", "t^2"),
   kv("kernel_abscissa", Str(r)),
   kv("kernel_y_squared", Str(r^3 + A*r + B)),
   kv("t_times_b_mod_11", 3),
   kv("velu_A_prime", "A - 10(3r^2 + A) = D^2 A(729/t)"),
   kv("velu_B_prime", "B - 14(5r^3 + 3Ar + 2B) = D^3 B(729/t)"),
   kv("w_squared", 3^7)];
}

\\ ------------------------------------------------ section 5: redesign
section5() =
{
  my(w = -729/11, A = 17^2*43^2, B = 2*107^2*11^2, k, a, res, vals);
  k = (B - A)/(B + A);
  a = w - (w - 5)*k^2;
  assert(k == 2236297/3305019, "kappa");
  assert(a == -367470340996483/10923150590361, "a");
  assert(a < 0 && a != 0 && a != -27 && a != 5, "a negative and distinct from the punctures");
  assert((w - a)/(w - 5) == k^2, "(w-a)/(w-5) = kappa^2");
  foreach ([5, 7, 11, 17, 43, 107], p, assert(denominator(a) % p != 0, "denominator unit"));
  vals = vector(3, i, my(p = [17, 43, 107][i]); assert(valuation(a - 5, p) >= 2, "a = 5 mod p^2");
    kv(Strprintf("v%03d(a-5)", p), valuation(a - 5, p)));
  res = vector(6, i, my(p = [5, 7, 11, 17, 43, 107][i]); [p, lift(Mod(numerator(a), p)/Mod(denominator(a), p))]);
  assert(res == [[5, 2], [7, 5], [11, 5], [17, 5], [43, 5], [107, 5]], "residues");
  [kv("a", a),
   kv("kappa", k),
   kv("kappa_squared_is_root_ratio", 1),
   kv("real_trace", realtrace(a)),
   kv("residues", res),
   kv("root", w),
   kv("valuations_a_minus_5", vals)];
}

\\ ------------------------------------------------ squareclass statements
squareclasses() =
{
  my(D = [1, -1, 2, -2, 3, -3, 6, -6], S, w = -729/11, tw);
  S = select(d -> kronecker(d, 5) == 1 && kronecker(d, 11) == 1, D);
  assert(S == [1, -6], "split at 5 and 11");
  \\ twisting by t/w: constant factor 1/w = -11/729, squareclass -11 (ramified at 11)
  tw = core(numerator(1/w)*denominator(1/w));
  assert(tw == -11 && valuation(tw, 11) == 1, "t/w squareclass");
  [kv("candidates", D),
   kv("split_at_5_and_11", S),
   kv("t_over_w_constant_squareclass", tw)];
}

\\ ------------------------------------------------ ADDENDUM 6.3 mod-3 ingredients
\\ For q = 1 mod 3 and a = +-1 mod 3, h_7(a, q) = a mod 3 (checked on residues),
\\ and chi_{7^8}(-135) = 1 (F_7 elements are squares in F_{7^8}).
mod3() =
{
  for (u = 1, 2, assert((symtrace(7, u, 1) - u) % 3 == 0, "h_7 = a mod 3"));
  assert(Mod(7, 3)^8 == 1 && kronecker(-135, 7) == -1, "-135 nonsquare mod 7, square in F_{7^8}");
  [kv("chi_7(-135)", kronecker(-135, 7)), kv("h7_equals_a_mod3_for_a_pm1_q1", 1)];
}

{
  jsonprint([
    kv("boundary_terms", boundary()),
    kv("family", family()),
    kv("mod3_sign_argument_p7", mod3()),
    kv("real_trace", [kv("a=5", realtrace(5)), kv("formula", "-1 - sgn(a)")]),
    kv("redesign", section5()),
    kv("section3_correspondence", section3()),
    kv("squareclasses", squareclasses())]);
}
