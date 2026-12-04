\\ Small side checks: index of Z[x] in O_K (the p = 41 exception of hecke_prime_stream.c),
\\ and the exact-prime-count tail check of hecke_ray_character.py (2.1441e-54).
f8 = x^8-2*x^7-14*x^6+70*x^5-63*x^4-154*x^3+56*x^2+496*x-313;
nf = nfinit(f8);
idx = sqrtint(abs(poldisc(f8)) / abs(nf.disc));
print("index [O_K : Z[x]] = ", factor(idx), ";  primes above 41: ", #idealprimedec(nf, 41), " (e,f) ", [[P.e, P.f] | P <- idealprimedec(nf, 41)]);
E = ellinit([0,-1,0,-77,289]);
print("p=41: a_p mod 7 = ", ellap(E,41)%7, ", p mod 7 = ", 41%7, ", disc of char poly mod 7 = ", ((ellap(E,41)%7)^2-4*(41%7))%7);
default(realprecision, 40);
X = 4*10^8; st = X/64; lo = X; cnt = primepi(X); s = 0.;
t0 = getabstime();
while (lo < 4*X, my(hi = lo + st, nc = primepi(hi)); s += (nc - cnt) / lo^7; lo = hi; cnt = nc);
s += lo^(-6)/6;
printf("sum over exact prime counts: %.6e (archive 21441e-58 upper)   [%d ms]\n", s, getabstime()-t0);
