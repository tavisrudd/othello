\\ C1429 viability scan: is t -> (geometric isogeny class of J(X_t)) injective on positive rationals?
\\ Pencil of papers/cubic-stabilization-irrationality (Theorem "Separated first stabilizations"):
\\   J(X_t) ~ E_0 x E_1 x E_2 x E_+ x E_-,  s = 4t/(3 sqrt 3),
\\   j(E_0)=0, j(E_1)=432/(s^2(1-s^2)), j(E_2)=-6912 s^2/(s^2-1)^2, j(E_pm)=pm 6912 s/(s pm 1)^2.
\\ Part A re-derives j(E_2), j(E_pm) from the quartic models printed in the paper (j(E_1) is taken
\\ from the paper's table).  Part B: for t=a/b, 1<=a,b<=N coprime, and primes p = +-1 mod 12 (so
\\ sqrt 3 in F_p), the multiset {a_p(E_i)^2 : i=1,2,+,-} is an invariant of the geometric isogeny
\\ class of J(X_t) whenever all four factors are non-CM (non-CM curves over K=Q(sqrt 3) that are
\\ isogenous over Qbar are K-isogenous up to a quadratic twist).  Primes where t is not p-integral,
\\ a factor degenerates, or some j is 0 or 1728 mod p are skipped.  Two parameters are reported as
\\ "unseparated" when they agree at every common usable prime.
\\ Replay: nix shell nixpkgs#pari --command gp -q notes/C1429/pencil_isogeny_scan.gp
default(parisize, 512000000);
N = 60;

\\ ---- Part A: symbolic j-invariants of the quartic models
{
  my(s = 's, U = 'x, Y = 'y, E, j, t2);
  \\ (ellfromeqn wants the curve in the variables x, y; the parameter s has lower priority)
  \\ E_pm : V^2 = (U pm 2)(U^3 - 8 s)
  E = ellinit(ellfromeqn(Y^2 - (U + 2)*(U^3 - 8*s))); j = E.j;
  print("A1 j(E_+) - 6912 s/(s+1)^2 = ", simplify(j - 6912*s/(s+1)^2));
  E = ellinit(ellfromeqn(Y^2 - (U - 2)*(U^3 - 8*s))); j = E.j;
  print("A2 j(E_-) + 6912 s/(s-1)^2 = ", simplify(j + 6912*s/(s-1)^2));
  \\ E_2 : Y^2 = U(16 t^2 - (U+3)^3), with 16 t^2 = 27 s^2
  t2 = 27*s^2/16;
  E = ellinit(ellfromeqn(Y^2 - U*(16*t2 - (U + 3)^3))); j = E.j;
  print("A3 j(E_2) + 6912 s^2/(s^2-1)^2 = ", simplify(j + 6912*s^2/(s^2-1)^2));
}

\\ ---- Part B: finite-field signatures
P = select(p -> (p % 12 == 1 || p % 12 == 11), primes([11, 400]));
ap2(j, p) = { my(E = ellinit(ellfromj(Mod(j, p)))); ellap(E)^2; }
sig(t, p) =
{ my(r, s, s2, js, v);
  if (denominator(t) % p == 0 || numerator(t) % p == 0, return(0));
  r = sqrt(Mod(3, p)); s = Mod(4*t, p)/(3*r); s2 = s^2;
  if (s2 == 1, return(0));
  js = [432/(s2*(1 - s2)), -6912*s2/(s2 - 1)^2, 6912*s/(s + 1)^2, -6912*s/(s - 1)^2];
  for (i = 1, 4, if (js[i] == 0 || js[i] == 1728, return(0)));
  v = vector(4, i, ap2(lift(js[i]), p));
  vecsort(v);
}
T = List();
for (a = 1, N, for (b = 1, N, if (gcd(a, b) == 1, listput(T, a/b))));
T = vecsort(Vec(T)); n = #T;
S = matrix(n, #P, i, k, sig(T[i], P[k]));
print("B parameters: ", n, "  primes: ", #P, " (", P[1], "..", P[#P], ")  height bound N = ", N);
minc = #P; cnt = 0;
{
  for (i = 1, n, for (k = i + 1, n,
    my(ok = 1, c = 0);
    for (m = 1, #P,
      if (S[i, m] != 0 && S[k, m] != 0,
        c++; if (S[i, m] != S[k, m], ok = 0; break)));
    if (ok, cnt++; print("UNSEPARATED t=", T[i], " t'=", T[k], " common usable primes=", c));
  ));
}
\\ fewest usable primes over all single parameters (how much evidence each separation had available)
mu = vecmin(vector(n, i, sum(m = 1, #P, S[i, m] != 0)));
print("B unseparated pairs: ", cnt, "  min usable primes per parameter: ", mu);

\\ ---- Part C: CM guard.  The invariant of Part B is valid when no factor E_1, E_2, E_+, E_- has
\\ complex multiplication.  A CM factor has a_p = 0 at every usable prime inert in its CM field
\\ (about half of them), so the signature would contain 0 at >= 1/3 of the usable primes.
{
  my(bad = 0);
  for (i = 1, n,
    my(u = 0, z = 0);
    for (m = 1, #P, if (S[i, m] != 0, u++; if (S[i, m][1] == 0, z++)));
    if (3*z >= u, bad++; print("C possible CM factor at t=", T[i], " zeros=", z, "/", u)));
  print("C parameters with a possible CM factor: ", bad);
}
quit;
