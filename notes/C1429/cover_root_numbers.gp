\\ C1429 viability test: global root numbers over K = Q(2^(1/3)) of the two elliptic covers
\\   F_e : y^2 = x (x^2 + 150 e x + 225 e^2 (25 - 12 g^2)),  e in {1, delta},
\\ of papers/sym5-griffiths-level3 (eq:Fe; g = 9a^2 - 6a - 8, delta = -7 + 26a - 8a^2, a^3 = 2).
\\ Both curves have the K-rational 2-torsion point (0,0), so the 2-parity theorem for curves with
\\ a rational 2-isogeny applies: corank of the 2-primary Selmer group = (1 - w)/2 mod 2.
\\ The paper proves rank F_1(K) <= 2 and rank F_delta(K) <= 3 (2-isogeny Selmer bounds).
\\ Replay: nix shell nixpkgs#pari --command gp -q notes/C1429/cover_root_numbers.gp
default(parisize, 512000000);
K = nfinit(a^3 - 2);
g = Mod(9*a^2 - 6*a - 8, K.pol);
dl = Mod(-7 + 26*a - 8*a^2, K.pol);
print("N(delta) = ", norm(dl), "  (paper: 155^2 = ", 155^2, ")");
F(e) = ellinit([0, 150*e, 0, 225*e^2*(25 - 12*g^2), 0], K);
{
  my(E, N, w);
  foreach([[1, "F_1"], [dl, "F_delta"]], c,
    E = F(c[1]);
    N = ellglobalred(E)[1];
    w = ellrootno(E);
    print(c[2], ": disc != 0: ", E.disc != 0, "  conductor norm = ", idealnorm(K, N),
          " = ", factor(idealnorm(K, N)), "  root number w = ", w,
          "  => 2-Selmer corank is ", if(w == 1, "even", "odd")));
}
quit;
