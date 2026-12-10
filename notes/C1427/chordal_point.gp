\\ C1427 extraction candidate: the chordal points (z = 5) of the A5 Shimura curve.
\\ Prediction: the ppav there is the Jacobian of the icosahedral hyperelliptic genus-5 curve
\\   C : y^2 = x (x^10 + 11 x^5 - 1)   (Klein's degree-12 form, affine; one point at infinity),
\\ whose Jacobian should be isogenous to E^5 with E in the isogeny class of the root curve at z = 5,
\\ i.e. the untwisted model R'_5 : y^2 = x^3 - 27 (z+3)(z+27) x + 54 (z+27)(z^2+18z-27) at z = 5
\\ (R_z is the twist of R'_z by d = z - 5, which vanishes at z = 5), up to a quadratic twist delta.
\\ Test: tr(Frob | H^1(C)) = p + 1 - #C(F_p) equals 5 * a_p(R'_5 twisted by delta) for good p = 1 mod 5
\\ (the A5 action on C is defined over Q(zeta_5); a first run over all p had no match, as expected).
\\ Replay (cwd notes/C1427):
\\   taskset -c 0-2,4-14,16-23 nix shell nixpkgs#pari --command gp -q -f chordal_point.gp > chordal_point.out
z = 5;
Rp = ellinit([0, 0, 0, -27*(z+3)*(z+27), 54*(z+27)*(z^2+18*z-27)]);
print("j(R'_5) = ", Rp.j, "  j1(5) = ", (z+27)*(z+3)^3/z);
f = 'x*('x^10 + 11*'x^5 - 1);
print("disc f = ", factor(poldisc(f)));
countC(p) = { my(n = 1); for (x = 0, p-1, n += 1 + kronecker(subst(f, 'x, x), p)); n; }
apE(E, p) = ellap(E, p);
deltas = [1, -1, 2, -2, 3, -3, 5, -5, 6, -6, 10, -10, 15, -15, 30, -30];
{
my(res = vector(#deltas, k, 1), used = 0);
forprime (p = 7, 2000, if (p % 5 != 1, next);
  used++;
  my(tr = p + 1 - countC(p));
  for (k = 1, #deltas,
    my(Et = ellinit([0, 0, 0, Rp.a4 * deltas[k]^2, Rp.a6 * deltas[k]^3]));
    if (tr != 5 * ellap(Et, p), res[k] = 0)));
print("primes tested p = 1 mod 5, p < 2000: ", used);
for (k = 1, #deltas, if (res[k], print("MATCH twist delta = ", deltas[k], " : tr = 5 a_p(R'_5^delta)")));
if (vecsum(res) == 0, print("NO MATCH for any delta in ", deltas));
}
quit;
