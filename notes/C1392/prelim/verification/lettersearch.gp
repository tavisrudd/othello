\\ C1392 lettersearch.gp: bounded search for rational points on the letters curve X_S3 (genus 3),
\\ a quartic cover of X_0(3) (parameter w, j = J_3(w)) through which row 4 of the avoider table factors.
\\ Over w, let h_1, h_2, h_3 be the roots of y(h) = w and u_i = sqrt(P8(h_i)) (P8 as in sheets.gp),
\\ with u_1 u_2 u_3 = rho(w), rho^2 = norm of P8 to Q(w).  The four letters over the line w are the
\\ sign vectors e with e_1 e_2 e_3 = 1, and theta_e = e_1 u_1 + e_2 u_2 + e_3 u_3 is a root of
\\   F_w(X) = X^4 - 2 s1 X^2 - 8 rho X + s1^2 - 4 s2,   s1 = sum u_i^2, s2 = sum_{i<j} u_i^2 u_j^2.
\\ A rational letter over a rational w gives a rational root of F_w (the theta_e are distinct when
\\ the u_i are nonzero and pairwise not +-equal).  Changing the sign of rho maps X to -X.
\\ Searched domain: w = a/b, 1 <= b <= B, |a| <= B, gcd(a, b) = 1, outside the excluded set below.
\\ Run (from this directory): gp -q lettersearch.gp
B = 2000;
q = h^2+9*h+27; yh = h*q;
J3(t) = (t+27)*(t+3)^3/t;
P8 = 25*h^8 + 4320*h^7 + 671436*h^6 + 6135264*h^5 + 36221094*h^4 + 165652128*h^3 + 489476844*h^2 + 85030560*h + 13286025;
cub = w - subst(yh, h, x);   \\ in x; its roots are h_1, h_2, h_3
\\ power sums of P8(h_i) and P8(h_i)^2 over the fibre, as polynomials in w (Newton via resultants)
tr(F) = { my(R = polresultant(subst(cub, x, h), T - F, h)); \\ char poly of F(h) over Q(w), in T
  -polcoef(R, poldegree(R, T) - 1, T) / pollead(R, T) };
NP = polresultant(subst(cub, x, h), P8, h);   \\ norm of P8 (up to sign of the leading term)
NP = NP * sign(pollead(NP));
if(!issquare(NP, &rho), error("norm of P8 is not a square in Q[w]"));
s1 = tr(P8); t2 = tr(P8^2); s2 = (s1^2 - t2) / 2;
F = X^4 - 2*s1*X^2 - 8*rho*X + s1^2 - 4*s2;
\\ numerical check of the quartic at w = 7/3 (random-looking), both signs of rho
{ my(w0 = 7/3, hs = polroots(subst(cub, w, w0)), us = vector(3, i, sqrt(subst(P8, h, hs[i]))),
     pr = prod(i = 1, 3, us[i]), rv = subst(rho, w, w0), Fw = subst(F, w, w0), e, th, bad = 0);
  if(abs(pr - rv) > 1e-20 * abs(rv), us[1] = -us[1]);
  if(abs(prod(i = 1, 3, us[i]) - rv) > 1e-20 * abs(rv), error("rho mismatch"));
  forvec(v = vector(3, i, [0, 1]), if((v[1] + v[2] + v[3]) % 2 == 0,
    e = vector(3, i, (-1)^v[i]); th = sum(i = 1, 3, e[i] * us[i]);
    if(abs(subst(Fw, X, th)) > 1e-15 * (1 + abs(th))^4 * (1 + abs(subst(s1, w, w0)))^2, bad = 1)));
  if(bad, error("quartic check failed")); print("ok quartic F_w vanishes at the four letter sums (w = 7/3, numerically)"); }
\\ excluded w: cusps and j in {0, 1728} on X_0(3), zeros of the norm of P8, and w with a repeated h
excl(w0) = { denominator(w0) == 0 || w0 == 0 || w0 == -27 || w0 == -3 || subst(NP, w, w0) == 0
  || poldisc(subst(cub, w, w0)) == 0 || subst(numerator(J3(w) - 1728), w, w0) == 0 };
cnt = 0; found = List();
{ for(b = 1, B, for(a = -B, B, if(gcd(a, b) != 1, next); my(w0 = a/b, f, r);
    if(excl(w0), next); cnt++;
    f = subst(F, w, w0); r = [-polcoef(g, 0) / pollead(g) | g <- factor(f)[, 1], poldegree(g) == 1];
    if(#r > 0, listput(found, [w0, r, J3(w0)])))); }
print("search bound B = ", B, ": values of w tested ", cnt, "; with a rational letter: ", #found);
{ for(i = 1, #found, print("  w = ", found[i][1], ", roots ", found[i][2], ", j = ", found[i][3])); }
print("done");
quit;
