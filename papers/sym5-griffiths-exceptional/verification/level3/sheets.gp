\\ sheets.gp: the sibling-sign sheets on X_0(9) and their branch data over the w-line and the j-line.
\\ Notation: J_1, J_3, delta (dl) are defined below; X_0(9) with
\\ Hauptmodul h, x = h^3/q, y = h q, q = h^2+9h+27 (step x -> y, J_3(x) = J_1(y)).
\\ For a certificate (p, w) the step is u -> w, so the parameter is w = y(h) and j = J_3(w).
\\ D(h) = 5 J (J - J_1(5)) delta(y) delta(729/x), J = J_1(y): the sibling-sign condition is (D(h_0)/p) = -1
\\ at the Frobenius-fixed h_0 over w. Output: one line per check.
\\ Run: gp -q sheets.gp

q = h^2+9*h+27; xh = h^3/q; yh = h*q;
J1(t) = (t+27)*(t+243)^3/t^3;
J3(t) = (t+27)*(t+3)^3/t;
dl(t) = -2*(t-5)*(t^2-486*t-19683)/(t+243);
J15 = 2^14*31^3/5^3;
JJ = J1(yh);
D = 5*JJ*(JJ-J15)*dl(yh)*dl(729/xh);
chk(name, b) = if(!b, error("FAILED: ", name)); print("ok ", name);

chk("J_3(x) = J_1(y)", J3(xh) == J1(yh));
chk("y != 729/x", yh != 729/xh);

\\ squarefree part of D over Q(h): D = c * P8 * square, c a rational square
sqf(F) = { my(n = numerator(F)*denominator(F), f = factor(n), r = 1, s = 1);
  for(i = 1, matsize(f)[1], if(poldegree(f[i,1]) > 0, if(f[i,2] % 2, r *= f[i,1]), s *= f[i,1]^f[i,2]));
  [r, s] };
v = sqf(D); P8 = v[1];
P8 = P8 / content(P8); if(pollead(P8) < 0, P8 = -P8);
cst = D / P8; \\ must be a square in Q(h)
chk("D / P8 is a square in Q(h)", issquare(cst));
print("P8 = ", P8);
chk("P8 squarefree of degree 8", poldegree(P8) == 8 && poldegree(gcd(P8, P8')) == 0);
fp8 = factor(P8); print("P8 factors over Q: ", fp8);
chk("P8 = quadratic times sextic", matsize(fp8)[1] == 2 && Set([poldegree(fp8[1,1]), poldegree(fp8[2,1])]) == Set([2, 6]));

\\ Norm of D from Q(h) to Q(w): product over the three h with y(h) = w. Square <=> per-fibre relation.
NP = polresultant(w - yh, P8, h);
chk("norm of P8 to Q(w) has degree 8", poldegree(NP, w) == 8);
f = factor(NP); print("norm of P8 factors: ", f);
Q4 = 1; ok = 1; for(i = 1, matsize(f)[1], if(f[i,2] % 2, ok = 0); Q4 *= f[i,1]^(f[i,2]\2));
chk("norm of P8 is (const) times a square in Q[w]", ok && issquare(NP / Q4^2));
\\ full D, numerator and denominator separately
ND = polresultant(w - yh, numerator(D), h) / polresultant(w - yh, denominator(D), h);
chk("norm of D to Q(w) is a square in Q(w)", issquare(ND));
print("Q4 (w-values of the branch pairs) = ", Q4);
chk("Q4 squarefree quartic", poldegree(Q4) == 4 && poldegree(gcd(Q4, Q4')) == 0);

\\ coprimality with the modular ramification loci on the h-line
Jn = numerator(J3(yh)); Jd = denominator(J3(yh));
chk("P8 prime to the cusps (j = oo)", poldegree(gcd(P8, Jd)) == 0);
chk("P8 prime to j = 0", poldegree(gcd(P8, Jn)) == 0);
chk("P8 prime to j = 1728", poldegree(gcd(P8, Jn - 1728*Jd)) == 0);
chk("P8 prime to the h-ramification of y (h = -3)", subst(P8, h, -3) != 0);
chk("P8 has even degree (no branch at h = oo)", poldegree(P8) % 2 == 0);

\\ j-values of the branch points: one pair of P8-roots over each of four distinct j_e
Rj = polresultant(P8, Jn - j*Jd, h);
fr = factor(Rj); print("j-resultant factors: ", fr);
F4 = 1; ok = 1; for(i = 1, matsize(fr)[1], if(poldegree(fr[i,1]) > 0, if(fr[i,2] != 2, ok = 0); F4 *= fr[i,1]));
chk("each j_e carries exactly two P8-roots, four distinct j_e", ok && poldegree(F4) == 4);
print("F4 (j-values of the branch points) = ", F4);
chk("j_e not in {0, 1728, J_3(5)}", subst(F4, j, 0) != 0 && subst(F4, j, 1728) != 0 && subst(F4, j, J3(5)) != 0);
\\ the two P8-roots over j_e lie over one w (same fibre): compare with the w-quartic
Rjw = polresultant(Q4, numerator(J3(w)) - j*denominator(J3(w)), w);
chk("the four w_e map to the four j_e", poldegree(Rjw) == 4 && poldegree(gcd(Rjw, F4)) == 4);

\\ local data on the w-line: h -> w is ramified only over w = -27 (h = -3) and w = oo
chk("dy/dh = 3 (h+3)^2", deriv(yh, h) == 3*(h+3)^2);
chk("y + 27 = (h+3)^3", yh + 27 == (h+3)^3);
chk("w_e not -27", subst(Q4, w, -27) != 0);
chk("one branch pair over w = -243, j = J_3(-243) = -12288000 (complex multiplication)", subst(Q4, w, -243) == 0 && J3(-243) == -12288000);
chk("the other three w_e: an irreducible cubic", polisirreducible(Q4 / (w + 243)) && poldegree(Q4/(w+243)) == 3);

\\ Cross-check against the certificates of the paper: Frobenius-fixed h over w, predecessor u = x(h),
\\ and the sign (D(h)/p). Expected: (23, 9): u = 13, sign -1; (23, 1): u = 9, +1; (23, 13): u = 1, -1;
\\ (47, 40): u = 23, -1.
test(p, wb) = { my(r = polrootsmod(yh - wb, p), out = []);
  for(i = 1, #r, my(hh = lift(r[i])); out = concat(out, [[hh, lift(Mod(subst(xh, h, hh), p)),
     kronecker(lift(Mod(subst(P8, h, hh), p)), p)]]));
  out };
print("(23,9) fixed h, u, sign: ", test(23, 9));
print("(23,1) fixed h, u, sign: ", test(23, 1));
print("(23,13) fixed h, u, sign: ", test(23, 13));
print("(47,40) fixed h, u, sign: ", test(47, 40));
chk("(23,9): one fixed h, u = 13, sign -1", #test(23,9) == 1 && test(23,9)[1][2] == 13 && test(23,9)[1][3] == -1);
chk("(23,1): u = 9, sign +1", #test(23,1) == 1 && test(23,1)[1][2] == 9 && test(23,1)[1][3] == 1);
chk("(23,13): u = 1, sign -1", #test(23,13) == 1 && test(23,13)[1][2] == 1 && test(23,13)[1][3] == -1);
chk("(47,40): u = 23, sign -1", #test(47,40) == 1 && test(47,40)[1][2] == 23 && test(47,40)[1][3] == -1);
\\ the witness point of the paper: w0 = -729/11, j0 = j(176c2), not on the branch locus of the j-line
w0 = -729/11; j0 = J3(w0);
chk("J_3(-729/11) = j(176c2)", j0 == ellinit([0,-1,0,-77,289]).j);
chk("j0 not in {0, 1728, J_3(5)} and not a root of F4", j0 != 0 && j0 != 1728 && j0 != J3(5) && subst(F4, j, j0) != 0);
chk("w0 not a root of Q4 and not in {0, 5, -27}", subst(Q4, w, w0) != 0 && w0 != 5 && w0 != -27);
\\ constant factor of D: c = D/P8 is a rational square times a square in Q(h); sign check on a sample
\\ Lemma lem:level-nine (1)-(2): factorizations, x y = h^4, J_1(y) - 1728, the resultant identity
chk("x+27 = (h+9)^3/q", xh+27 == (h+9)^3/q);
chk("x+3 = (h+3)(h^2+27)/q", xh+3 == (h+3)*(h^2+27)/q);
chk("y+27 = (h+3)^3 and y+243 = (h+9)(h^2+27)", yh+27 == (h+3)^3 && yh+243 == (h+9)*(h^2+27));
chk("x y = h^4", xh*yh == h^4);
chk("J_3(x) = J_1(y) = (h+3)^3(h+9)^3(h^2+27)^3/(h^3 q^3)", J3(xh) == J1(yh) && J1(yh) == (h+3)^3*(h+9)^3*(h^2+27)^3/(h^3*q^3));
chk("numerator of J_1(y)-1728 = (h^2-27)^2 (h^4+18h^3+162h^2+486h+729)^2", numerator(J1(yh)-1728) == (h^2-27)^2*(h^4+18*h^3+162*h^2+486*h+729)^2);
QW = w^3*(X+27)*(X+243)^3 - (w+27)*(w+243)^3*X^3;
chk("Res_h(y(h)-w, X h^4-729 w) = w * w^3 Q_{J_1(w)}(X)/(X-w)", polresultant(h^3+9*h^2+27*h-w, X*h^4-729*w, h) == w*(QW/(X-w)));
print("done");
quit;
