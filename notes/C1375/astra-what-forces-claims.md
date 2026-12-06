# gpt-6-astra (chat) on "what forces the value at 23", 2026-12-06 — claims under red team

Recorded by the supervisor (condensed). Unverified until red-teamed. Data cited
from sym5-fano-selmer verification (k2_descent_rows.json, source_orbits.py).

1. Correction: dim_{F_7} H^1(F_23, T/7T) = 2, not 1. Frobenius on R_9[7] has
   eigenvalues 1, 2 (X^2-3X+23 ≡ (X-1)(X-2) mod 7); on T/7T: 2,4,1,2,4,1;
   eigenvalue-1 monomials e^3 f^2 and f^5. The graph detector is one linear
   functional on this plane.
2. Marking involution on raw coordinates S(r) = (r2-r1, r2, -r4, -r3, r5)
   (γ = 320145 in PGL_2(F_5) \ A_5, det -1 on W, edge sign -1);
   h(S - I) = 4(1,3,3,3,0) mod 7, so equal values under the swap imply the row
   relation. Averaged detector: (h + hS)/2 = (0,4,1,-1,1); at 23:
   A: 21 ≡ 0, B: 18 ≡ 4. Edge sign checked on two lines at 23 (translates of
   ℓ_0 by 021435, 031524): images (19,5)/(19,18) swapped.
3. Local detection theorem for 176c2 (conditional on the Selmer upper bound and
   archived Kummer residues, and Λ_653(cl B) ≠ 0): the Kummer plane
   U = [u1 u3^6 u4]_θ, W = [u2 u3^3]_θ (degree-48 field M) localizes at 23 to
   quintics U -> 3X^5 + 3X^2Y^3, W -> 2X^5 + 5X^2Y^3; det [[3,3],[2,5]] = 9 ≡ 2:
   localization at 23 injective on the plane, so every nonzero residual class
   from the integral Sym^5 Selmer lattice is nonzero at 23; with B ≠ 0 mod 7
   (from 653) gives loc_23(AJ_7(B) mod 7) ≠ 0 with no enumeration at 23.
4. Holdout prediction: fit C at 97, 653 (ν_97 = (5,1), ν_653 = (2,2); geometric
   rows A: 3, 5; B: 0, 2): C = [[1,5],[5,3]]; A <-> U W^5, B <-> U^5 W^3;
   (5,6)C = (0,1): predicts Λ_23(A) = O, Λ_23(B) = (0,6). Normalization
   ν_p = (p-1)^2 c_3 / (f u_p), u_p = (#E(F_p)/7)/(p-1) mod 7.
5. Full local classes (norm quintics): 23: A 6X^5, B 2X^2Y^3; 97: A 3X^4Y +
   X^2Y^3 + Y^5, B 4X^4Y; 653: A 2X^2Y^3, B 3X^5 + 5X^2Y^3. So the graph zeros
   (A at 23, B at 97) hide nonzero local classes in the component the graph
   functional does not see.
6. Second seed at 59: ν_59 = (0,5), ν_59 C = (4,1): B nonzero at 59
   (Q_{B,59} = 5X^2Y^3); 59 ≡ 3 mod 7 where the graph method gives no value;
   with the period-5 path and sibling contrast at 59, a second certificate
   candidate (geometric good-specialization checks outstanding).
7. Equidistribution: G = GL_2(F_7), V_0 = Sym^5 E[7](-2) absolutely irreducible,
   -I acts by -1, Sah: H^1(G,V_0) = 0; (a,b)(G_K) = V_0 ⊕ V_0 (A, B independent
   mod 7); extension of degree 7^12 over Q(E[7]); conditional zero densities:
   graph value 1/7; full local class 1/49 (p ≡ 2, 4 mod 7), 1/343 (p ≡ 6);
   disjoint from the mod-49 point-count extension (-I acts trivially there).
8. At 23 the local quintic a X^5 + b X^2 Y^3 evaluated at slope t is a + b t^3,
   t^3 the quadratic character; Q_{B,23}(1,t) = 2 (t/7); A constant on finite
   slopes. Alternative proof: measured rows on kernel units at 23 and 97 are
   (3,5), (4,5), det -5 ≠ 0; B globally nonzero with zero at 97, so nonzero at
   23.
9. Integral local groups: Frobenius roots mod 49: 22, 30; Sym^5 normalized
   eigenvalues (9,39,22,30,32,8); H^1(F_23, T) ≅ (Z/7)^2; 59: Z/7; 97:
   (Z/7)^3; 653: (Z/7)^2.
10. Notation: (0,6) lies on the reduction of E; on R_9 the value is
   4(5,14) = (10,7), transported to (0,6).

Supervisor note: routes 3, 4, 8 avoid the enumeration at 23 but still use the
detector theorem at another prime (653 or 97) and the Selmer upper bound, both
in sym5-fano-selmer; they reduce dependence on one computation, not on that
paper.
