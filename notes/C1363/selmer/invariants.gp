\\ C1363: M = Sym^5 E[7](-2) has no G_Q-invariants if det(1 - Frob_l | M) != 0 mod 7 at one
\\ good prime l != 7 (Lemma integral hypothesis; Frobenius eigenvalues alpha, beta on T_7(E),
\\ alpha + beta = a_l, alpha*beta = l, (-2) twist multiplies by l^-2).
detM(l, E = ellinit([0,0,0,-72,-36])) = {
  my(a = ellap(E,l), f = Mod(1,7)*(x^2 - a*x + l), al = Mod(x, f), be = a - al, c = Mod(l,7)^-2, P = 1);
  for(k = 0, 5, P *= 1 - al^(5-k)*be^k*c);
  P = lift(P); if(poldegree(P) > 0, error("not symmetric")); [l, a, P]
};
\\ controls against the family paper: u = 3/2 at 11 gives 6, u = 7 (176c2) at 5 gives 1
if(detM(11, ellinit([0,0,0,-3024,-26136]))[3] != Mod(6,7), error("control 3/2"));
if(detM(5, ellinit([0,-1,0,3,1]))[3] != Mod(1,7), error("control 176"));
print("controls OK (u = 3/2 at 11: 6; 176c2 at 5: 1)");
forprime(l = 11, 60, if(6480 % l, print(detM(l))));
quit;
