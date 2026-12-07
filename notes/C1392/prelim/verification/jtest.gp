\\ C1392 jtest.gp: for a rational j, look for a prime p with a Frobenius element in the certificate set C,
\\ in the form of sheets.gp: a root w of P_j(X) = (X+27)(X+3)^3 - jX in F_p over which the cubic
\\ y(h) = h^3 + 9h^2 + 27h = w has exactly one root h_0 in F_p, with (P8(h_0)/p) = -1.
\\ (Then Frob_p fixes the line w, fixes exactly one C_9 over it, exchanges its two sheets and swaps the
\\ other two C_9: an element of C.)  Also prints the factorization pattern of P_j over Q and the
\\ number of rational cyclic subgroups of order 9 (rational roots of J_3(y(h)) = j).
\\ Run (from this directory): gp -q jtest.gp
P8 = 25*h^8 + 4320*h^7 + 671436*h^6 + 6135264*h^5 + 36221094*h^4 + 165652128*h^3 + 489476844*h^2 + 85030560*h + 13286025;
yh = h^3 + 9*h^2 + 27*h;
J3(t) = (t+27)*(t+3)^3/t;
test(j0, pmax) = {
  my(Pj = (X+27)*(X+3)^3 - j0*X, Pn = numerator(Pj), Jh = numerator(J3(yh) - j0), hits = 0, first = 0, tested = 0);
  print("j = ", j0, ": P_j factors over Q with degrees ", apply(poldegree, factor(Pn)[, 1]~),
        "; rational C_9 (rational roots of J_3(y(h)) = j): ", #[g | g <- factor(Jh)[, 1], poldegree(g) == 1]);
  forprime(p = 5, pmax,
    if(denominator(j0) % p == 0 || numerator(j0) % p == 0 || (numerator(j0) - 1728*denominator(j0)) % p == 0, next);
    if(poldisc(Pn) % p == 0 || polresultant(Jh, P8) % p == 0 || pollead(Pn) % p == 0, next);
    tested++;
    my(ws = polrootsmod(Pn, p), found = 0);
    for(i = 1, #ws, my(hs = polrootsmod(yh - lift(ws[i]), p));
      if(#hs == 1 && kronecker(lift(subst(P8, h, hs[1])), p) == -1, found = 1));
    if(found, hits++; if(!first, first = p)));
  print("   good primes 5 <= p <= ", pmax, " tested: ", tested, "; with Frobenius in C: ", hits, "; first: ", first);
};
test(71991296/42875, 20000);
\\ controls: a generic j and the CM value -12288000
test(1/7, 20000);
print("done");
quit;
