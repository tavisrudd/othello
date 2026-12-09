\\ traces_p11.gp -- FOLLOWUP.md section 3, ordinary traces A_d at p = 11.
\\
\\ Family R^(5) (original branch a = 5) reduced mod 11.  For q = 11^d,
\\   A_d = Tr(F^d | M_7) = - sum_{t good in F_q} h_7(a_t, q) - 2,
\\ the -2 being the two split cusps (tangent squareclasses 81*5 = 9 mod 11 at
\\ t = 0 and 9 at t = oo; see identities.json).  Parameters are enumerated by
\\ Frobenius orbits; a_t = q + 1 - #R_t(F_q) is PARI's ellcard (checked against
\\ a direct character sum for q <= 121).  d = 1..4 feed the reconstruction;
\\ d = 5 is the holdout trace.
\\
\\ Output: traces_p11.json.  rows = [d, q, good parameters, good orbits, trace].
read("common.gp");
default(nbthreads, 20);
{
  my(R = familytraces(11, 5, 5, [7]));
  jsonprint([
    kv("boundary", "-nodeterm(81*5) - nodeterm(9) = -2"),
    kv("family", "R^(5): A = -27(t-5)^2(t+3)(t+27), B = 54(t-5)^3(t+27)(t^2+18t-27) over F_11"),
    kv("rows", vector(#R, i, [R[i][1], R[i][2], R[i][3], R[i][4], R[i][6]])),
    kv("traces", vector(#R, i, R[i][6])),
    kv("weight", 7)]);
}
