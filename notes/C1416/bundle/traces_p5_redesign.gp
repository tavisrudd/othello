\\ traces_p5_redesign.gp -- FOLLOWUP.md section 5.1, redesigned branch at 5.
\\
\\ The redesigned branch a = -367470340996483/10923150590361 satisfies a = 2 mod 5
\\ (identities.json), so R^(a) mod 5 is the a = 2 member of the family:
\\ four distinct punctures 0, 2, 3 = -27, oo.  The node at 0 has tangent
\\ squareclass 81*2 = 2 mod 5 (nonsplit), the node at oo squareclass 9 (split):
\\   T(d) = - sum_{t good} h_7(a_t, 5^d) - (-1)^d - 1,   d = 1..8.
\\
\\ Output: traces_p5_redesign.json.  rows = [d, q, good params, good orbits, trace].
read("common.gp");
default(nbthreads, 20);
{
  my(R = familytraces(5, 2, 8, [7]));
  jsonprint([
    kv("boundary", "-nodeterm(81*2) - nodeterm(9) = -(-1)^d - 1"),
    kv("family", "R^(a), a = 2 mod 5: A = -27(t-2)^2(t+3)(t+27), B = 54(t-2)^3(t+27)(t^2+18t-27) over F_5"),
    kv("rows", vector(#R, i, [R[i][1], R[i][2], R[i][3], R[i][4], R[i][6]])),
    kv("traces", vector(#R, i, R[i][6])),
    kv("weight", 7)]);
}
