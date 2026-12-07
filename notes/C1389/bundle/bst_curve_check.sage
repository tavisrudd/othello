# C1389 stage 0: compare E_t (C1388: y^2 = x(x+t-4)(x-t^2+5t-4), t = a+2) with the elliptic
# curve of Schoen 2000 (1.1) / Buhler-Schoen-Top: y^2 = (a^2-4)x^3 + (2a^2-4a)x^2 + (a^2-4)x,
# rescaled (X = (a^2-4)x, Y = (a^2-4)y) to Y^2 = X^3 + (2a^2-4a)X^2 + (a^2-4)^2 X.
# Prints, for the five BST/Schoen parameters a and two extra values, whether the curves are
# isomorphic over Q and the minimal isogeny degree. Sampled values only; not a proof over Q(a).
for av in [5, 1, 2/7, 5/2, 47, 3, 7]:
    A = QQ(av); T = A + 2; C = A^2 - 4
    E1 = EllipticCurve([0, (T-4) - (T^2-5*T+4), 0, -(T-4)*(T^2-5*T+4), 0])
    E2 = EllipticCurve([0, 2*A^2 - 4*A, 0, C*C, 0])
    print(A, T, E1.is_isomorphic(E2), E1.isogeny_degree(E2))
