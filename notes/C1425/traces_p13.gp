\\ traces_p13.gp -- C1425: rank-14 parabolic Sym^7 traces at p = 13 for the
\\ redesigned branch a = -367470340996483/10923150590361 (C1416 FOLLOWUP section 5).
\\
\\ a = 9 mod 13 (a^2 = 3 != 729 = 1 mod 13: no Atkin-Lehner self-correspondence),
\\ so R^(a) mod 13 is the a = 9 member of the family with four distinct
\\ punctures 0, 9, 12 = -27, oo.  Both nodes are split: tangent squareclass
\\ 81*9 = 1 mod 13 at t = 0 and 9 at t = oo, so the boundary term is -2:
\\   T(d) = - sum_{t good} h_7(a_t, 13^d) - 2,   d = 1..7.
\\
\\ Helpers (orbit enumeration, PARI ellcard point counts, h_n) are the C1416
\\ bundle's common.gp, cross-checked there against an independent C++ count.
\\ Output: traces_p13.json.  rows = [d, q, good params, good orbits, trace].
read("../C1416/bundle/common.gp");
default(nbthreads, 22);
{
  my(a = -367470340996483/10923150590361, r = lift(Mod(numerator(a), 13)/denominator(a)), R);
  if (r != 9, error("a mod 13"));
  if (kronecker(81*r, 13) != 1, error("node at 0 not split"));
  R = familytraces(13, 9, 7, [7]);
  jsonprint([
    kv("boundary", "-nodeterm(81*9) - nodeterm(9) = -2"),
    kv("family", "R^(a), a = 9 mod 13: A = -27(t-9)^2(t+3)(t+27), B = 54(t-9)^3(t+27)(t^2+18t-27) over F_13"),
    kv("rows", vector(#R, i, [R[i][1], R[i][2], R[i][3], R[i][4], R[i][6]])),
    kv("traces", vector(#R, i, R[i][6])),
    kv("weight", 7)]);
}
