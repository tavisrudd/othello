\\ Independent (non-rigorous) evaluation of L_K(1,psi) from the contour formula eq:hecke-contour,
\\ moved to the line Re w = x0 = 3/2 (strip half-width a = 0.4), step h = 1/25, |t| <= 50,
\\ weights c = 8, 10, 12, Euler products over p <= X for X = 1e8, 2e8, 4e8 (euler_nodes.c).
\\ Root number: PARI bnrrootnumber for the character identified in character_audit.gp.
\\ Run: gp -q value.gp < /dev/null   (env HECKE_NODES = node file converted by run_value.sh,
\\                                      HECKE_CHAR  = char.bin written by character_audit.gp)
default(parisize, 10^9);
default(realprecision, 60);
f8 = x^8-2*x^7-14*x^6+70*x^5-63*x^4-154*x^3+56*x^2+496*x-313;
bnf = bnfinit(f8, 1);
[cond, chi] = eval(readstr(getenv("HECKE_CHAR"))[1]);
bnr = bnrinit(bnf, cond, 1);
\\ re-verify the character: conv:psi values at the primes above 11 (xi^0 at e = 1, xi^2 at e = 7)
if ([6*chareval(bnr, chi, P) % 6 | P <- idealprimedec(bnf, 11)] != [if (P.e == 1, 0, 2) | P <- idealprimedec(bnf, 11)], error("psi"));
W = bnrrootnumber(bnr, chi, 1);
nodes = readvec(getenv("HECKE_NODES"));
x0 = 3/2; hden = 25; h = 1/hden; N = 50*hden;
Xs = [10^8, 2*10^8, 4*10^8];
q = 2^16*7^9*11^6; D = sqrt(q)/(2*Pi)^4;
\\ lp[X index][j + N + 1]
lp = vector(#Xs, s, vector(2*N+1));
{
  for (i = 1, #nodes, my(v = nodes[i], s = select(z -> z == v[1], Xs, 1)[1]);
    lp[s][v[2] + N + 1] = v[3] + I*v[4]);
}
gc(w, c) = exp(2*(lngamma(c) + lngamma(c+1) - lngamma(c+w) - lngamma(c+1-w)));
\\ precompute weights
wts(c) = vector(2*N+1, k, my(w = x0 + I*(k-N-1)*h); D^(w-1)*exp(4*lngamma(w))*gc(w, c));
Lval(s, c, eps, stride) = {
  my(wt = wts(c), tot = 0., P = lp[s]);
  forstep (k = 1, 2*N+1, stride, if ((k-N-1) % stride, next);
    my(w = x0 + I*(k-N-1)*h, j = k-N-1);
    tot += wt[k]*(exp(P[k])/(w-1) + eps*conj(exp(P[2*N+2-k]))/w));
  tot*stride*h/(2*Pi);
}
arch = 0.926538265088 - 0.029297892406*I;
printf("root number W = %.15f %+.15f i\n", real(W), imag(W));
{
  foreach([8, 10, 12], c,
    for (s = 1, #Xs, my(L = Lval(s, c, W, 1));
      printf("c=%2d X=%.0e: L = %.13f %+.13f i   |L|^2 = %.13f   |L-archive ball centre| = %.2e\n",
             c, Xs[s], real(L), imag(L), norm(L), abs(L - arch))));
}
\\ mesh: every other node (h = 2/25)
L1 = Lval(3, 10, W, 1); L2 = Lval(3, 10, W, 2);
printf("mesh check c=10 X=4e8: |L(h=1/25) - L(h=2/25)| = %.2e\n", abs(L1 - L2));
\\ sensitivity to the root number: a wrong eps gives c-dependent values
{
  foreach([["conj(W)", conj(W)], ["-W", -W], ["1", 1]], e,
  my(a = Lval(3, 8, e[2], 1), b = Lval(3, 12, e[2], 1));
  printf("with eps = %s: c=8 gives %.10f %+.10f i, c=12 gives %.10f %+.10f i, |difference| %.2e\n", e[1], real(a), imag(a), real(b), imag(b), abs(a-b)));
}
\\ reference values of the manuscript
printf("H0 = 0.859331523172514..515 ; archive ball |L_h|^2 in [0.859331523172, 0.859331523173]; K3 0.92653826509-0.02929789241i\n");
