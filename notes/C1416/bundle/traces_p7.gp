\\ traces_p7.gp -- prior audit ADDENDUM.md sections 6.2-6.3, traces at p = 7.
\\
\\ Family R^(5) reduced mod 7: punctures 0, 5, 1 = -27, oo.  The node at 0 has
\\ tangent squareclass 81*5 = 6 mod 7 (nonsplit), the node at oo squareclass 9
\\ (split), so for q = 7^d
\\   Tr(F^d | M_7) = - sum_{t good} h_7(a_t, q) - (-1)^d - 1.
\\ d = 1..7 are the traces used by the ADDENDUM.  d = 8 is also counted in full
\\ here; the ADDENDUM instead fixed the reciprocity sign from Tr(F^8) mod 3 only.
\\
\\ Mod-3 ingredients of ADDENDUM 6.3, checked at every good parameter of every
\\ field counted (q = 7^d = 1 mod 3): with lambda_t = chi_q((t-5)(t+27)) the
\\ action on the rational 3-isogeny kernel line,
\\   a_t = 2*lambda_t (mod 3)   and   h_7(a_t, q) = a_t (mod 3).
\\ The per-field sums of lambda_t over good t are recorded, together with the
\\ resulting mod-3 prediction  -(2*sum lambda) - boundary  for the trace.
\\
\\ Output: traces_p7.json.
\\   rows = [d, q, good params, good orbits, trace, sum lambda, predicted trace mod 3].
read("common.gp");
default(nbthreads, 20);

p7term(t, g, q) =
{
  my(E = goodcurve(famA(t, 5), famB(t, 5), g), at = fftrace(E, q, g), h = symtrace(7, at, q),
     lam = if (issquare((t-5)*(t+27)), 1, -1));
  if ((at - 2*lam) % 3, error("a_t != 2 lambda mod 3"));
  if ((h - at) % 3, error("h_7 != a_t mod 3"));
  [h, lam];
}
export(p7term);
mkp7term(g, q) = (t) -> p7term(t, g, q);

{
  my(rows = List(), excl = Set([0, 1, 5]), g, q, R, bd, tr, pred);
  for (d = 1, 8,
    g = ffgen(7^d, 'u); q = 7^d;
    R = orbitsum(g, excl, mkp7term(g, q), 2);
    if (R[1] != q - 3, error("parameter count"));
    bd = nodeterm(81*5, 7, d) + nodeterm(9, 7, d);
    tr = -R[3][1] - bd;
    pred = (-2*R[3][2] - bd) % 3;
    if (tr % 3 != pred, error("mod-3 prediction fails at d = ", d));
    listput(rows, [d, q, R[1], R[2], tr, R[3][2], pred]));
  rows = Vec(rows);
  jsonprint([
    kv("boundary", "-nodeterm(81*5) - nodeterm(9) = -(-1)^d - 1"),
    kv("family", "R^(5): A = -27(t-5)^2(t+3)(t+27), B = 54(t-5)^3(t+27)(t^2+18t-27) over F_7"),
    kv("rows", rows),
    kv("traces", vector(#rows, i, rows[i][5])),
    kv("weight", 7)]);
}
