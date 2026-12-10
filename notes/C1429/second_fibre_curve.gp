\\ C1429 check for a ruled-out pairing: does the claimed "full BSD from Selmer corank <= 1" (briefing
\\ 2.6, family 002) apply to the elliptic curve of papers/sym5-fano-second-fibre,
\\   E : y^2 = x^3 - 3024 x - 26136 ?
\\ Output: conductor, root number, and PARI ellrank [lower, upper] bounds for rank E(Q).
\\ Replay: nix shell nixpkgs#pari --command gp -q notes/C1429/second_fibre_curve.gp
E = ellinit([-3024, -26136]);
N = ellglobalred(E)[1];
print("conductor = ", N, " = ", factor(N));
print("root number = ", ellrootno(E));
r = ellrank(E);
print("ellrank bounds [lower, upper] = ", r[1..2], "  independent points found: ", #r[4]);
quit;
