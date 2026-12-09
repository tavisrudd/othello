\\ traces_p5_collision.gp -- FOLLOWUP.md section 4, main limiting family at 5.
\\
\\ At p = 5 the branch a = 5 collides with the cusp t = 0, and R^(5) reduces to
\\ the twist of S_t by t:  A = -27 t^2 (t+3)(t+27), B = 54 t^3 (t+27)(t^2+18t-27)
\\ mod 5, with fibres I_1^* at 0, II at -27 = 3, I_3 at oo.  For q = 5^d and odd m,
\\   T_m(d) = - sum_{t good} h_m(a_t, q) - 1,
\\ the -1 being the split cusp at oo; t = 0 is additive (nodeterm gives 0).
\\ Weights m = 1, 3, 5, 7 for d = 1..4 (the external packet's range).
\\
\\ Output: traces_p5_collision.json.  rows = [m, d, q, good params, good orbits, trace].
read("common.gp");
default(nbthreads, 20);
{
  my(W = [1, 3, 5, 7], R = familytraces(5, 5, 4, W), byw);
  byw = vector(#W, j, my(v = List()); for (i = 1, #R, if (R[i][5] == W[j], listput(v, R[i][6]))); Vec(v));
  jsonprint([
    kv("boundary", "-nodeterm(81*5 = 0 mod 5) - nodeterm(9) = -1"),
    kv("family", "R^(5) mod 5 = twist of S_t by t: A = -27t^2(t+3)(t+27), B = 54t^3(t+27)(t^2+18t-27) over F_5"),
    kv("rows", vecsort(vector(#R, i, [R[i][5], R[i][1], R[i][2], R[i][3], R[i][4], R[i][6]]))),
    kv("traces_m1", byw[1]),
    kv("traces_m3", byw[2]),
    kv("traces_m5", byw[3]),
    kv("traces_m7", byw[4])]);
}
