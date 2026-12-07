\\ identities.gp: exact identities in Q(s)[v] for the root model R_t and the cubic Phi_s attached
\\ to the Fano lines: Phi_s is a cubic in v, its leading and constant coefficients, the identity
\\ rho_s: k^6 alpha^2 Phi_s(v) = F_t(k^2 (alpha v + beta/3)) carrying Phi_s onto R_t, the
\\ discriminant of R_t and j(R_t) = J_3(t).  Phi_s is defined as follows:
\\   theta = 6/(s-1), mu = theta^2+3theta+9, a = (-3v-theta-3)/mu, b = ((theta+3)v+theta)/mu,
\\   P = theta(a^3+a^2b-2ab^2-b^3) - 3ab(a+b),  Phi = -P - (3a - theta b) v/theta^2.
\\ R_t: y^2 = x^3 + A x + B, t = s^2, d = t-5,
\\   A = -27 d^2 (t+3)(t+27),  B = 54 d^3 (t+27)(t^2+18t-27);  k_s = 18(t+3)/(s-1).
\\ Run: gp -q identities.gp   (PARI/GP; deterministic output, one line per identity).
th = 6/(s-1); t = s^2; mu = th^2 + 3*th + 9;
a = (-3*v - th - 3)/mu; b = ((th+3)*v + th)/mu;
P = th*(a^3 + a^2*b - 2*a*b^2 - b^3) - 3*a*b*(a+b);
Phi = -P - (3*a - th*b)*v/th^2;
Phin = numerator(Phi); Phid = denominator(Phi);
print("I0 Phi is a polynomial of degree 3 in v over Q(s): ", poldegree(Phid, v) == 0 && poldegree(Phin, v) == 3);
al = polcoef(Phi, 3, v); be = polcoef(Phi, 2, v); de = polcoef(Phi, 0, v);
print("I1 alpha = theta(theta^3+3theta^2-27theta-54)/mu^3: ", al == th*(th^3+3*th^2-27*th-54)/mu^3);
print("I2 alpha = 54 theta s (5-t)/(mu^3 (s-1)^3): ", al == 54*th*s*(5-t)/(mu^3*(s-1)^3));
print("I3 constant term of Phi = -alpha: ", de == -al);
d = t - 5; A = -27*d^2*(t+3)*(t+27); B = 54*d^3*(t+27)*(t^2+18*t-27);
k = 18*(t+3)/(s-1); x = k^2*(al*v + be/3);
print("I4 rho_s identity k^6 alpha^2 Phi(v) = F_t(k^2(alpha v + beta/3)): ", k^6*al^2*Phi == x^3 + A*x + B);
print("I5 mu = 9(s^2+3)/(s-1)^2: ", mu == 9*(s^2+3)/(s-1)^2);
print("I6 4A^3+27B^2 = -2^8 3^12 (t-5)^6 t (t+27)^2: ", 4*A^3 + 27*B^2 == -2^8*3^12*(t-5)^6*t*(t+27)^2);
J3(w) = (w+27)*(w+3)^3/w;
print("I7 j(R_t) = J_3(t): ", 1728*4*A^3/(4*A^3+27*B^2) == J3(t));
print("I8 J_3(1), J_3(-3), J_3(5): ", [J3(1), J3(-3), J3(5)]);
quit;
