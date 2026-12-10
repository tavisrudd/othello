\\ C1428: is the Theorem P torsor the descent image of a universal section of R over Q(h)?
\\
\\ Universal sections (notes/C1426/report.md items 1 and 3): D_h : y^2 = f_h(x^2), f_h = K_h g_h,
\\ K_h = -(h-1)^2 (h^2-5) / (36 (h^2+3)^3),
\\ g_h(v) = 16h v^3 - (h^4+18h^2-24h-27) v^2 - (h^4+18h^2+24h-27) v - 16h,
\\ points x0 = (h+1)/2 and x0 = 2/(h-1); the map to R_{h^2} (paper model) is
\\ (u, r) -> (k^2 (alpha u^2 + beta/3), k^3 alpha r), k = 18 (z+3)/(h-1), f_h = alpha v^3 + beta v^2 + ...
\\ This gives two sections P1, P2 of R over Q(h) (the sign of y and of x0 give -P and the same P).
\\ For each rational member h = a/b (1 <= a, b <= 7, h != 1, irreducible presentation cubic) the script
\\ computes the Kummer fields delta(c1 P1 + c2 P2), (c1:c2) in P^1(F_3), and records which of them is
\\ isomorphic to the presentation field K_h = Q[rho]/(3a rho^3 + 27b rho^2 + 9a rho - 15b).
\\ A single (c1:c2) for all h is evidence for xi = delta(c1 P1 + c2 P2) over Q(h).
\\ Replay (cwd notes/C1428):
\\   taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f universal.gp > universal.out
default(parisize, 512000000);
default(parisizemax, 4000000000);
read("../C1422/selmer/selmer_funcs.gp");

sections(h, b) = {
  my(z = h^2, K = -(h-1)^2*(h^2-5)/(36*(h^2+3)^3), g, f, al, be, k, out = List());
  g = 16*h*'v^3 - (h^4+18*h^2-24*h-27)*'v^2 - (h^4+18*h^2+24*h-27)*'v - 16*h;
  f = K*g; al = polcoef(f, 3, 'v); be = polcoef(f, 2, 'v);
  k = 18*(z+3)/(h-1);
  foreach([(h+1)/2, 2/(h-1)], x0,
    my(v0 = x0^2, r2 = subst(f, 'v, v0), r);
    if (!issquare(r2, &r), error("not a point at h = ", h));
    my(X = k^2*(al*v0 + be/3), Y = k^3*al*r);
    listput(out, [X*b^2, Y*b^3]));   \\ integral model of curveR(z, b): u = b
  Vec(out);
}

{
my(tally = Map(), rows = 0, hits = 0);
for (a = 1, 7, for (b = 1, 7, if (gcd(a, b) == 1 && a != b,
  my(h = a/b, z = h^2, pc = 3*a*'x^3 + 27*b*'x^2 + 9*a*'x - 15*b, R, S, iso, phix, match = List());
  if (#factor(pc)~ > 1, next);
  R = curveR(z, b); S = sections(h, b);
  for (i = 1, 2, if (!ellisoncurve(R, S[i]), error("section ", i, " not on R at h = ", h)));
  iso = kernelpoly(R, z); phix = iso[2][1] / iso[2][3]^2;
  rows++;
  foreach([[1,0],[0,1],[1,1],[1,2]], c,
    my(P = elladd(R, ellmul(R, S[1], c[1]), ellmul(R, S[2], c[2])), fa, hit = 0);
    if (P == [0], next);
    fa = factor(deltacubic(R, phix, P));
    for (j = 1, #fa~, if (poldegree(fa[j, 1]) == 3 && nfisisom(pc, fa[j, 1]), hit = 1));
    if (hit, listput(match, c)));
  my(key = Str(Vec(match)));
  mapput(tally, key, if (mapisdefined(tally, key), mapget(tally, key), 0) + 1);
  if (#match, hits++);
  print("{\"h\": \"", h, "\", \"matching (c1:c2)\": \"", Vec(match), "\"}");
)));
print("{\"summary\": {\"members\": ", rows, ", \"members with a match\": ", hits, ", \"tally\": \"", Mat(tally), "\"}}");
}
quit;
