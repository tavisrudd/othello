\\ lettermodel.gp: exact model of the letters curve X_{S_3} over X_0(3) (parameter w, j = J_3(w)).
\\ (1) Polynomial identity in Z[u1,u2,u3,X]: the product of X - (e1 u1 + e2 u2 + e3 u3) over the four
\\     sign vectors with e1 e2 e3 = 1 equals X^4 - 2 p1 X^2 - 8 u1 u2 u3 X + p1^2 - 4 p2, where
\\     p1 = u1^2 + u2^2 + u3^2 and p2 = u1^2 u2^2 + u1^2 u3^2 + u2^2 u3^2.
\\ (2) With u_i^2 = P8(h_i), h_1, h_2, h_3 the roots of h^3 + 9h^2 + 27h = w: s1 = sum P8(h_i) and
\\     s2 = sum_{i<j} P8(h_i) P8(h_j) are computed exactly in Q[w] (characteristic polynomial of
\\     P8(h) over Q(w), by a resultant), and the norm N(w) = prod P8(h_i) is checked to be a square
\\     rho(w)^2 in Q[w].  F(w, X) = X^4 - 2 s1 X^2 - 8 rho X + s1^2 - 4 s2 is printed.
\\ (3) F is irreducible in Q(w)[X]: it is monic in X and its specialization at w = 1 is irreducible over Q.
\\ (4) The rational roots of F(-729/35, X) (the point found by lettersearch.gp; rho there may differ in sign).
\\ Run from this directory:  gp -q lettermodel.gp
P8 = 25*h^8 + 4320*h^7 + 671436*h^6 + 6135264*h^5 + 36221094*h^4 + 165652128*h^3 + 489476844*h^2 + 85030560*h + 13286025;
cub = h^3 + 9*h^2 + 27*h - w;
\\ (1)
lhs = 1; forvec(v = vector(3, i, [0, 1]), if((v[1] + v[2] + v[3]) % 2 == 0, lhs *= X - ((-1)^v[1]*u1 + (-1)^v[2]*u2 + (-1)^v[3]*u3)));
p1 = u1^2 + u2^2 + u3^2; p2 = u1^2*u2^2 + u1^2*u3^2 + u2^2*u3^2;
print("(1) identity: ", lhs == X^4 - 2*p1*X^2 - 8*u1*u2*u3*X + p1^2 - 4*p2);
\\ (2) characteristic polynomial chi(T) = prod (T - P8(h_i)) = Res_h(cub, T - P8(h)) (cub monic in h)
chi = polresultant(cub, T - P8, h);
if(pollead(chi, T) != 1 || poldegree(chi, T) != 3, error("unexpected characteristic polynomial"));
s1 = -polcoef(chi, 2, T); s2 = polcoef(chi, 1, T); N = -polcoef(chi, 0, T);
if(!issquare(N, &rho), error("norm of P8 is not a square in Q[w]"));
F = X^4 - 2*s1*X^2 - 8*rho*X + s1^2 - 4*s2;
print("(2) s1 = ", s1);
print("    s2 = ", s2);
print("    rho = ", factor(rho));
print("    F(w, X) = ", F);
\\ (3)
F1 = subst(F, w, 1);
print("(3) F(1, X) irreducible over Q: ", polisirreducible(F1), "; F monic in X: ", pollead(F, X) == 1);
\\ (4) tie to lettersearch.txt: at w = -729/35 the rational roots of F(w, X), up to the sign of rho
print("(4) rational roots of F(-729/35, X): ", [-polcoef(g, 0) / pollead(g) | g <- factor(subst(F, w, -729/35))[, 1], poldegree(g) == 1]);
print("done");
quit;
