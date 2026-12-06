\\ C1354 Stage 2c, Task 2: E(Q) rank for E = 39a = [1,1,0,1,0] (BST E_{10/3}).
\\ Reason for PARI: no elliptic-curve layer in Ergodis (native or Evolve).
E = ellinit([1,1,0,1,0]);
print("conductor ", ellglobalred(E)[1]);
print("analytic rank, L^(r)(1) = ", ellanalyticrank(E));
print("torsion ", elltors(E));
\\ BST model at a = 10/3 has the same j-invariant
a = 10/3; Eb = ellinit([0, 2*a*(a-2), 0, (a-2)^2*(a+2)^2, 0]);
print("j(BST a=10/3) == j(39a): ", Eb.j == E.j, "  isomorphic over Q: ", ellisomat(Eb)[1] != 0 && ellisisom(Eb, E) != 0);
