\\ Symbolic checks of the Section 2 formulas used by the incidence recipe.
forsubset_list() = my(L = List()); forsubset([6,3], v, listput(L, Vec(v) - [1,1,1])); Vec(L);
read("a5_setup.gp");
{
print("A5 order ", #A5, "; h2,h5,h5',h3 in A5: ", [inA5(H2), inA5(H5), inA5(H5P), inA5(H3)],
      " orders ", [pord(H2), pord(H5), pord(H5P), pord(H3)], " fixed pts ", [nfix(H2), nfix(H5), nfix(H5P), nfix(H3)]);
print("h5' == h5^2: ", H5P == pcomp(H5, H5), "  h5' == h5^-1: ", H5P == pinv(H5));
print("conj classes: h5 ~ h5' in A5? ", #select(g -> pcomp(pcomp(g, H5), pinv(g)) == H5P, A5) > 0);
print("|orbit O| = ", #ORB, " (", ORB[1..3], ",...)");
iota = vector(6, i, pt2lbl(if(LBL[i] == 5, 5, (-LBL[i]) % 5)));
kap = vector(6, i, pt2lbl(if(LBL[i] == 5, 0, if(LBL[i] == 0, 5, lift(1/Mod(LBL[i],5))))));
print("iota = ", iota, " kappa = ", kap, " in A5: ", [inA5(iota), inA5(kap)]);
}
\\ 1/2(p3 + t g3) in (a,b,x,y,w) coordinates
{
  my(X = ['a+'x, 'a-'x, 'b+'y, 'b-'y, -'a-'b+'w, -'a-'b-'w], t = 't);
  my(lhs = (p3f(X) + t*g3f(X))/2, Ly = t*'a + (t+3)*'b, Lw = -(t+3)*'a - 3*'b);
  my(rhs = Pab(t,'a,'b) + (3*'a - t*'b)*'x^2 + Ly*'y^2 + 2*t*'x*'y*'w + Lw*'w^2);
  print("1/2(p3+t g3) identity: ", lhs == rhs);
  \\ trilinear form consistency
  my(U = vector(6, i, eval(Str("u", i))));
  print("trif(U,U,U) == p3+t g3: ", trif(t, U, U, U) == p3f(U) + t*g3f(U));
  \\ independence on H example: entries (1,1,-2) on a triple
  my(oth = select(T -> !setsearch(ORB, T), [vecsort(x) | x <- forsubset_list()])); print("p3,g3 at (1,1,-2) on {0,1,2}: ", [p3f([1,1,-2,0,0,0]), g3f([1,1,-2,0,0,0])], "; g3 at (1,1,-2) on triple ", oth[1], " outside O: ", g3f(vector(6, i, if(i-1 == oth[1][1] || i-1 == oth[1][2], 1, if(i-1 == oth[1][3], -2, 0)))));
  \\ invariance of g3 under A5 and swap under odd PGL element
  print("g3 A5-invariant: ", #select(g -> g3f(gact(g, U)) != g3f(U), A5) == 0);
  \\ conic Q0 normalized: on L_w=1, u = t x, L_y = u^2 gives a,b of the text
  my(m = t^2 + 3*t + 9, v = 'v, a = (-3*v - t - 3)/m, b = ((t+3)*v + t)/m);
  print("L_w(a(v),b(v)) = 1: ", -(t+3)*a - 3*b == 1, "  L_y = v: ", t*a + (t+3)*b == v);
  \\ residual conic splits over Q0 as w+uy = +-r lambda with r^2 = f(u^2)
  my(u = 'u, A = subst(a, 'v, u^2), B = subst(b, 'v, u^2), xx = u/t, lam = 'l);
  my(con = lam^2*(Pab(t, A, B) + (3*A - t*B)*xx^2) + u^2*'y^2 + 2*t*xx*'y*'w + 1*'w^2);
  print("residual conic = (w+uy)^2 - lambda^2 f(u^2): ", con == ('w + u*'y)^2 - lam^2*subst(fcub(t, 'v), 'v, u^2));
  \\ Weierstrass model of r^2 = f(v) against R_z scaled by k = 18(z+3)/(s-1)
  my(s = 's, tt = 6/(s-1), W = wmodel(tt), z = s^2, k = 18*(z+3)/(s-1), R = Rzc(z));
  print("model of r^2=f(v) via X=alpha v+beta/3, Y=alpha r: k^4 A'/A_R = ", W[1]*k^4/R[1], "   k^6 B'/B_R = ", W[2]*k^6/R[2], "  (so rho(u,r) = (k^2 X, k^3 Y))");
  print("leading coeff alpha of f(v) = ", factor(numerator(W[3]))[,1]~, " / ", factor(denominator(W[3]))~);
}
quit
