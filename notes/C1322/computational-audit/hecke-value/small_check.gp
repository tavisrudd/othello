\\ Cross-check of euler_nodes.c (code stream + orbit table) against PARI's ray class character:
\\ log of prod_{p <= 1000} prod_{P | p, P prime to f} (1 - psi(P) N(P)^{-w})^{-1} at w = 3/2 + i t,
\\ t in {-25, 0, 25}, computed from chareval on the prime ideals of K.
default(parisize, 10^9);
default(realprecision, 40);
f8 = x^8-2*x^7-14*x^6+70*x^5-63*x^4-154*x^3+56*x^2+496*x-313;
bnf = bnfinit(f8, 1);
[cond, chi] = eval(readstr(getenv("HECKE_CHAR"))[1]);
bnr = bnrinit(bnf, cond, 1);
\\ re-verify the character: conv:psi values at the primes above 11 (xi^0 at e = 1, xi^2 at e = 7)
if ([6*chareval(bnr, chi, P) % 6 | P <- idealprimedec(bnf, 11)] != [if (P.e == 1, 0, 2) | P <- idealprimedec(bnf, 11)], error("psi"));
nodes = readvec(getenv("HECKE_NODES"));
f = bnr.mod[1];
direct(w) = {
  my(s = 0.);
  forprime (p = 2, 1000, foreach(idealprimedec(bnf, p), P,
    if (idealval(bnf, f, P) > 0, next);
    s -= log(1 - exp(2*Pi*I*chareval(bnr, chi, P)) * (p^P.f)^(-w))));
  s;
}
worst = 0;
{
  foreach([-625, 0, 625], j,
    my(v = select(z -> z[2] == j, nodes)[1], a = v[3] + I*v[4], b = direct(3/2 + I*j/25));
    worst = max(worst, abs(a - b));
    printf("t=%6.2f  euler_nodes %.15f %+.15f i   chareval %.15f %+.15f i\n", j/25., real(a), imag(a), real(b), imag(b)));
}
printf("max |difference| = %.2e\n", worst);
