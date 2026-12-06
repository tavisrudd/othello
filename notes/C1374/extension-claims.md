# C1374 extension claims (second gpt-6-astra brainstorm, 2026-12-06) — under red team

Builds on notes/C1374/verified-argument.md (exact Galois-module structure).
Supervisor spot checks so far: claims A–C look right at sketch level; the
F_23 trace count was replayed (506 nonsingular (A,B), 33 with trace +3, 33
with trace -3). Nothing here is accepted yet. Notation as in
papers/sym5-griffiths-tower/.

## A. Uniform torsion bound replaces torsion-freeness
T = Sym^5 T_7(E)(-2), rank d = 6, V = T ⊗ Q_7. For any number field L,
H^0(L,V) = 0, so H^1(L,T)_tors ≅ H^0(L,V/T) ⊂ (Q_7/Z_7)^6 and
dim_{F_7} H^1(L,T)[7] <= 6, uniformly in L.
Integral amplification: let x be a nonzero integral class whose Galois orbit
lies in m eigenlines for pairwise distinct characters of N (order prime to 7;
here ±1). If x were torsion, 7^k x (k maximal with 7^k x ≠ 0) and its
conjugates give m nonzero 7-torsion classes in distinct N-eigenspaces, hence
independent, contradiction once m > 6. So the rational class is nonzero and
the rational span has dimension m. Claimed consequence: Lemma residual-image
and Lemma torsion-free (solvable closure, GL_2(F_7) image) become unnecessary;
the technique extends to isogeny towers with nonsolvable division fields.

## B. Family theorem
For every t (in Q, or in a number field K with a place v, K_v = Q_23) with
t ≡ 9 mod v, t a v-unit, admissible, R_t non-CM: Pi_{Sym^5} Griff^3(R_t^5)
over Qbar and C is infinite-dimensional, with absolutely irreducible
3^n-dimensional Galois-module pieces after a finite base extension.
Sketch: Lemma return already gives loc_v cl(X_t) ≠ 0 for all such t. Serre's
open image gives c >= 1 with 1+3^c M_2(Z_3) in the 3-adic image; fix a prefix
of length c on the returning branch at 23 ending at residue 9 (lengthen to a
multiple of 3 as needed); extensions by n steps are C(a) = <e1 + 3^c a e2>,
a in Z/3^n, and u_c = [[1,0],[3^c,1]] acts regularly. The residue cycle
9 -> 1 -> 13 -> 9, return trace 3 and sibling trace 37 (vs quotient -37 over
F_529) depend only on residues, so the sign separation and Step 4 go through
with eta = F^{2·3^{c+n-1}}. Non-CM: for t in Q with t ≡ 9 mod 23, integral j
forces t | 729 integer and then t = 9, j = 6912, not CM.

## C. Reduction-isogeny theorem (proposed new headline)
Every non-CM E/Q with good reduction at 23 and a_23(E) = ±3 has
dim_Q Pi_{Sym^5} Griff^3(E^5_Qbar)_Q = infinity (also over C), with no rational
3-isogeny needed. Sketch: twist so a_23 = 3 (same over Qbar). The trace-3
isogeny class over F_23 has disc 9 - 92 = -83, fundamental, so every member
has End = O_{Q(sqrt -83)} and there is an isogeny Ebar -> R_9 of degree prime
to 23. Its étale kernel lifts to E over Q_23, giving E_1 over a number field
embedded in Q_23 with E_1 reducing to R_9. Lift the order-3 subgroup (dual
route: R_t is the quotient side of the pair at t) to get t ≡ 9 mod v with
R_t ≅ E_1 over Qbar. Apply B; transfer by isogeny (an isomorphism on rational
Sym^5 realizations and on Pi Griff ⊗ Q); the lower-powers statement transfers.

## D. Density
Congruence density of (A,B) mod 23 with a_23 = ±3: 66/529 ≈ 12.5%; claimed
"≈ 1/8 of elliptic curves over Q by naive height" (minimal-model adjustment
claimed negligible). Proposed: combine certificates at several primes,
1 - prod(1 - delta_i), toward density one (direction only, not a claim).

## E. Character-free amplification (direction)
tau of order p^n acting on integral H^1, x integral with tau^{p^{n-1}} x ≠ x.
e_n = 1 - (1/p) sum_j tau^{j p^{n-1}}. Then e_n x ≠ 0, Phi_{p^n}(tau) e_n x = 0,
and if f_n = ord_{p^n}(ell) > d, dim Q_ell[tau] e_n x >= f_n; for rational
cycles the bound is phi(p^n). Separates new classes from earlier ones fixed by
the order-p subgroup.

## F. Programme (direction only)
Database of finite-field amplification certificates (symmetric power,
reduction prime, trace, isogeny prime, regulator prime); target: for every odd
r >= 3, primitive Sym^r Griffiths group infinite-dimensional for a density-one
set of elliptic curves.
