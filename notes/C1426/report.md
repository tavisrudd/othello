# C1426: rational lines on the A5 pencil members through the base line

Date: 2026-12-09. Lane: `clebsch`. Card: notes/C1426/index.org.

## Summary of results

Model: `sym5-fano-family` sec. "The rational cycles" and `sym5-fano-selmer` sec. 2.3. The member is
X_h: (h-1) sum x_q^3 + 6 sum_O x_i x_j x_k = 0 in the sum-zero hyperplane H of Q^{P^1(F_5)}, with
t = 6/(h-1) and z = h^2. Coordinates (a,b,c,y,w) on H as in `sym5-fano-selmer`:
(x_inf,x_0,x_1,x_4,x_2,x_3) = (a+c, a-c, b+y, b-y, -a-b+w, -a-b-w). The base line l0 is a=b=c=0.

1. **f_h, written out (exact over Q(h)).** The cubic is
   f_h(v) = K_h g_h(v), with K_h = -(h-1)^2 (h^2-5) / (36 (h^2+3)^3) and
   g_h(v) = 16h v^3 - (h^4+18h^2-24h-27) v^2 - (h^4+18h^2+24h-27) v - 16h.
   Its discriminant is a constant times (h-1)^8 (h^2-5)^4 (h^2+27)^2 / (h^2+3)^6, so D_h: y^2 = f_h(x^2)
   has genus two for every rational h other than 0 and 1. The quotient r^2 = f_h(v) has
   j = (z+27)(z+3)^3/z. The map rho(u,r) = (k^2(alpha u^2 + beta/3), k^3 alpha r) with
   k = 18(z+3)/(h-1) carries it onto the paper's Weierstrass model of R_{h^2}; this is an exact
   identity, with f_h = alpha v^3 + beta v^2 + gamma v + delta.
2. **The second quotient is the same curve.** E'_h: Y^2 = v f_h(v) has exactly the same c4 and c6 as
   r^2 = f_h(v) over Q(h). The two Weierstrass models differ by the translation
   X' -> X' + (gamma-beta)/3. So E'_h = R_{h^2} over Q(h), and Jac(D_h) is isogenous to R_{h^2}^2.
   The card's two-quotient strategy therefore collapses to one condition: D_h(Q) is controlled by
   torsion only if rank R_{h^2}(Q) = 0. Numerically, the reduced automorphism group of D_h is only
   {x -> +-x} at six sampled members. The isomorphism of the two quotients is therefore not induced
   by an extra automorphism of D_h.
3. **Generic rational points (exact over Q(h)).** D_h contains the 8 points
   (+-(h+1)/2, +-(h-1)(h^2-5)/24) and (+-2/(h-1), +-(h^2-5)/(3(h-1)^2)) for every h. They give
   8 Q(h)-lines of X_h meeting l0. Each is spanned by
   (a(v), b(v), u/t, 0, r) and (0,0,0,1,-u), where v = u^2, a = (-3v-t-3)/m, b = ((t+3)v+t)/m and
   m = t^2+3t+9. The output lists all of them explicitly.
4. **The card premise misses a second family.** The residual conic of a plane through l0 degenerates
   over the conic Q0 and also over the cubic C_h: P(a,b) + (3a-tb)c^2 = 0. Over C_h the conic is a
   pair of lines through the vertex (a,b,c,0,0). These lines are parametrized by a genus-4 double
   cover G_h of C_h, given by s^2 = t^2c^2 - L_y L_w. The quotients of G_h are C_h, a curve E3 that
   is Q(h)-isomorphic to R_{h^2} (verified exactly), and a genus-2 curve H_h. We have
   j(C_h) = 16(z+3)^3(z+27)/(z(z-5)^2). G_h has generic points over the C-points [a:b:c] = [-2 : h+1 : +-2], which give 4
   Q(h)-lines. The vertex [0:0:1] gives the 2 lines of the A5-orbit of l0 that meet l0.
5. **A5 structure (exact over Q(h)).** The A5-orbit of l0 consists of 15 lines, one (-1)-eigenline
   for each involution. All 15 are defined over Q and lie on every X_h. The stabilizer of l0 has
   order 4, and exactly 2 orbit lines meet l0. The 14 generic lines meeting l0 (8 from D_h, 4 from
   G_h, 2 from the orbit of l0) fall into the orbit of l0 plus two A5-orbits of size 30. All generic
   lines outside the orbit of l0 have stabilizer of order 2. Each of the two size-30 orbits contains
   4 D-lines and 2 G-lines. So every rational member contains at least 75 Q-lines in three A5-orbits.
6. **Symmetry h -> -h.** sigma: q -> 2q is the odd element of PGL_2(F_5) that swaps O with its
   complement, and it carries X_h to X_{-h}. Also g_{-h}(v) = v^3 g_h(1/v), so D_{-h} = D_h via
   x -> 1/x. Everything therefore depends only on z = h^2. In particular X_{-1} = X_1 = {g_3 = 0},
   the member that the t-parametrization excludes.
7. **The quotient method never applies to a rational member (exact).** Division polynomials
   psi_n, n in {2..10, 12}, evaluated at the 4 generic images on R_{h^2} give a common torsion locus
   among rational h of {0} only. Image 1 is torsion only at h = -3, image 4 only at h = 3, and the
   others only at the degenerate values h = 0, 1. So **rank R_{h^2}(Q) >= 1 for every rational h
   other than 0 and 1**, and both quotients of D_h have positive rank. The Jacobian has rank 2r >= 2,
   which is at least the genus, so Chabauty-Coleman does not apply either. At h = 2, 1/11 and -1/2
   the four generic images have a height matrix of numerical rank 2. So the Q(h)-rank of R_{h^2} is
   at least 2, by injectivity of specialization; this step is numerical (height pairing). At z = 9
   (h = +-3) and z = 1 (h = -1) the rank is exactly 1.
8. **Box result.** h = a/b with 1 <= a,b <= 7, gcd 1 and h != 1 gives 34 members. None of them has
   D_h(Q) determined, and all are **open** with rank R_{h^2}(Q) in {1,2,3,4}, given exactly in the
   table: lower bound from explicit points, upper bound from 2-Selmer. The extension to
   h = +-a/b, 1 <= a,b <= 10 (125 members) gives the same verdict. Q-lines meeting l0 beyond the
   generic 14 occur at h = 3 (2 lines, from the points x = 0 of D_3), h = 7/3 (8 D-lines, two
   A5-orbits of size 60), and h = 4 (8 D-lines in two orbits of size 60, plus 8 G-lines in four
   orbits of size 30). In the extended box they also occur at the negatives of these values, at
   h = +-1/9 (the same pattern as h = 4), and at h = -1, where the generic G-lines have stabilizer
   of order 6 and A5-orbit of size 10. Point searches have naive height < 10^4, so the counts are
   lower bounds.

## Table over the card box (h > 0; members h and -h are isomorphic)

Column notes: "#D_h(Q) found" gives the point count, then in parentheses the number of classes
{+-x} that are generic plus the number that are extra, with "+inf" when the points at infinity are
rational. rank Jac(C_h) is the rank of the genus-1 quotient of the cubic-component curve G_h. The
A5-orbit sizes are those of all Q-lines found meeting l0, so they include the orbit of l0 itself.
All ranks are exact (lower bound = upper bound).

| h   | rank R_{h^2}(Q) | tors    | #D_h(Q) found | rank Jac(C_h) | Q-lines meeting l0 found | A5-orbit sizes                       | status |
|-----|-----------------|---------|---------------|---------------|--------------------------|--------------------------------------|--------|
| 1/7 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 1/6 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 1/5 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 1/4 | 3               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 2/7 | 3               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 1/3 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 2/5 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 3/7 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 1/2 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 4/7 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 3/5 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 2/3 | 3               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 5/7 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 3/4 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 4/5 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 5/6 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 6/7 | 4               | trivial | 8 (2+0)       | 3             | 14                       | [30, 30, 15]                         | open   |
| 7/6 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 6/5 | 4               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 5/4 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 4/3 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 7/5 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 3/2 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 5/3 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 7/4 | 3               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 2   | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 7/3 | 3               | trivial | 16 (2+2)      | 2             | 22                       | [30, 30, 60, 60, 15]                 | open   |
| 5/2 | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 3   | 1               | [3]     | 10 (2+1)      | 1             | 16                       | [30, 30, 15]                         | open   |
| 7/2 | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 4   | 3               | trivial | 16 (2+2)      | 2             | 30                       | [60, 30, 30, 60, 15, 30, 30, 30, 30] | open   |
| 5   | 2               | trivial | 8 (2+0)       | 1             | 14                       | [30, 30, 15]                         | open   |
| 6   | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |
| 7   | 2               | trivial | 8 (2+0)       | 2             | 14                       | [30, 30, 15]                         | open   |

The rows for the 91 members outside the card box, and the explicit spanning points of all 84
non-generic lines with their stabilizer orders, are in c1426-output.txt.

## Proved versus open

- Exact (symbolic over Q(h), or exact over Q per member): items 1 through 6, item 7 apart from the
  generic-rank-2 statement, every listed line lying on X_h and meeting l0, and every stabilizer and
  orbit size. Ranks are unconditional: the lower bound comes from explicit independent points and
  the upper bound from the 2-Selmer bound of PARI's ellrank.
- Numerical: the generic Q(h)-rank of R_{h^2} is at least 2 (height-matrix eigenvalues at 38
  digits), and the reduced automorphism group of D_h is {x -> +-x} at h = 2, 1/3, 7/3, 4, -1, 3
  (60 digits).
- Open: D_h(Q) for every member, and also G_h(Q) (rank C_h >= 1 at every member of the box, and
  E3 = R_{h^2}). The lists of rational points are search results to naive height 10^4, not
  determinations. Bielliptic quadratic Chabauty (rank Jac = g = 2) applies at the rank-one members
  z = 1 and z = 9 (h = -1 and h = +-3). It is not available in PARI, and no tool was built.
- Not done: the comparison with the twisted-Frobenius line counts of `sym5-fano-selmer`, which are
  counts over finite fields and do not directly bound Q-lines. Elliptic Chabauty was also not tried,
  because no tool is available.

## Methods

- PARI/GP 2.17.3 (`nix shell nixpkgs#pari`). Ergodis has no elliptic-curve or number-field kernels,
  so it was not usable. Sage was not needed.
- The A5 group is built as PSL_2(F_5) acting on P^1(F_5). The decomposition identity of
  `sym5-fano-selmer` (eq. for (p3+t g3)/2) is re-verified exactly. Then: f_h comes from the
  residual-conic formula, the j-invariants and c4/c6 identities are checked over Q(h), the generic
  points are found from the member search pattern and verified symbolically, and lines are checked
  by vanishing of F_h(X1 + lambda X2) in Q(h)[lambda].
- Per member: ellrank on the minimal model of r^2 = f_h(v), seeded with the D_h(Q) images under both
  quotients; elltors; hyperellratpoints on D_h and on the quartic model of C_h (height < 10^4);
  vertex lines from s^2 = t^2c^2 - L_yL_w; A5-orbits by Pluecker coordinates under all 60
  permutations.

## Certificates

| File                 | Bytes | SHA-256 (prefix) | Role                                                     |
|----------------------|-------|------------------|----------------------------------------------------------|
| c1426.gp             | 17065 | be28d59ae6ec0d07 | generator and exact checks; exits 1 on any failed check  |
| c1426-output.txt     | 22805 | 908a5d1de8263772 | canonical output (deterministic, setrand(1); ends DONE)  |
| check_c1426.py       | 8418  | 19ac419b096976b5 | independent pure-Python replay over exact rationals      |
| c1426-aut.gp         | 1018  | 8e481e06c1428efe | numerical automorphism count of D_h                      |
| c1426-aut-output.txt | 250   | 7884ece785dd847c | its output                                               |

Full hashes are in SHA256SUMS. Replay from the repository root:

```
nix shell nixpkgs#pari --command gp -q -D parisize=2000000000 notes/C1426/c1426.gp < /dev/null > /tmp/c1426-output.txt   # about 90 s
cmp /tmp/c1426-output.txt notes/C1426/c1426-output.txt
nix shell nixpkgs#python3 --command python3 notes/C1426/check_c1426.py notes/C1426/c1426-output.txt   # prints CHECK OK
nix shell nixpkgs#pari --command gp -q notes/C1426/c1426-aut.gp < /dev/null | cmp - notes/C1426/c1426-aut-output.txt
(cd notes/C1426 && sha256sum -c SHA256SUMS)
```

Independent check: check_c1426.py shares no code with the GP script. It builds A5 as the closure of
q -> q+1 and q -> -1/q, recomputes f_h at each member directly from the conic formula (not from
K_h g_h), and rebuilds the generic D-lines, G-lines and orbit lines. For every member it checks:
each line lies on X_h and meets l0; the stabilizer order and A5-orbit size of each of the 84
non-generic lines; the multiset of orbit sizes and the line count of the table; and rank >= 1,
shown by a generic image P on r^2 = f_h(v) with nP != O for n <= 12 (Mazur). Result: 125 members,
1832 distinct lines, CHECK OK. Trusted boundary: PARI's ellrank, elltors, hyperellratpoints, nfroots
and elldivpol for the rank values, the torsion locus and the completeness of the point searches up
to the height bound. The Python check certifies only the rank >= 1 part of the rank claims.

## Mystery ledger

| Item                                                                       | Status after the ej+tt pass                                                                                                                |
|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Both quotients of D_h are the same curve, though Aut(D_h) has no swap      | Open. The gluing of R x R along the 2-torsion is not the diagonal one. Why the conic-bundle geometry forces equal quotients is unexplained |
| Third quotient E3 of G_h is again R_{h^2}; C_h is a new curve              | Open. j(C_h) = 16(z+3)^3(z+27)/(z(z-5)^2) appears nowhere in either paper; its relation to E_z or R_{729/z} has not been checked           |
| Generic Q(h)-rank of R_{h^2} is at least 2 (numerical); exact value        | Open. Needs a Shioda-Tate or Picard bound for the K3 elliptic surface over the h-line; z = 1 and z = 9 are rank-1 specializations          |
| Sporadic extra lines at z = 16, 49/9, 1/81 (and the x = 0 points at z = 9) | Open. The only map tried, h -> (h+3)/(h-1), swaps 4 and 7/3 but sends 1/9 to -7/2, which has no extra lines; no pattern found              |
| Stabilizer of order 6 at h = -1 (X_1 = {g_3 = 0})                          | Open. X_{-1} = X_1 = {g_3 = 0}; the order-6 stabilizer is exact, but its origin was not analysed                                           |
| Are the generic images the edge-map values f_ij of the orbit of l0?        | Open. A natural successor check, which would tie item 3 to Proposition 2.4 of `sym5-fano-selmer`                                           |

## Next

The card's acceptance (a certified table, determined or open with ranks) is met: every member is
open, for a structural reason that is proved for all rational h. Determining D_h(Q) for any member
needs a non-Chabauty-Coleman method. The cheapest targets are bielliptic quadratic Chabauty at z = 9
and z = 1, where rank R = 1. That needs Sage or Magma code that is not on this machine.
