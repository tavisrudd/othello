# Red team: claim B (family theorem)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). Scratch replay: /tmp/claude-1000/s/765354275704/scratchpad/chk.py (not
committed; re-derive in a committed bundle before paper use).

Verdict: holds with repairs, conditional on claim A. No broken step.

1. lem:return for general t: holds as written. Only w-specific input is
   cl(X̄_9) ≠ 0 over F_23 (companion: B = κ_* D_w, detector on reduced Z̄_s at
   s = ±3 on R_9). Admissibility derived in the lemma (hypothesis redundant).
   Optional strengthening: only residue field F_23 is used, so ramified K_v
   should work (not rewritten line by line).
2. Tower for general t: holds given non-CM. Residue data replayed (roots of
   g_9: 1, 1±7i; g_1: 13, 9±6i; g_13: 9, 3±7i; #R_9 = #R_1 = 21, #R_13 = 27;
   #E_9 = 21; sibling at 3±7i: 493 pts, trace 37 vs quotient -37). Unique
   rational forward root is structural (disc -83 fundamental: crater-only
   volcano). Sibling sign is a computed fact: siblings of the residue-9 parent
   (1±7i) have trace -37 = quotient, so no separation at depths ≡ 1 mod 3.
3. Serre prefix: holds with repair. Prefix of length c = path to depth c-1
   (C_c of order 3^c, t_{c-1} ≡ 9, 3 | c-1). Extensions C(a) = <e1+3^c a e2>,
   a in Z/3^n, all non-backtracking; u_c regular. Acting group is
   Gal(L/K_{c-1}), M = K_{c-1}(E_t[3^{c+n}]), N = Gal(L/M) elementary 2-abelian;
   pieces are Ind from G_{K_{c-1+n}} to G_{K_{c-1}} of eps. K_{c-1} depends on t
   and the non-effective c. η = Fr^{2·3^{c+n-1}} in N, signs +1 / -1 hold over a
   number-field base.
4. Missing step: rational nonvanishing. lem:torsion-free does not transfer
   (176c2 mod-7 image, solvability). Must cite claim A (checked here: n >= 2).
   No analogue of the Q·B summand for general t.
5. Transport: target R_t itself, psi_n = φ̂_t ∘ q̂ ∘ ι_n, 3-power degree, no κ.
6. Non-CM: holds; better by class number: CM reducing to ordinary R_9 means CM
   by an order of Q(√-83), h = 3 (from memory), so 3 | [Q(j):Q]: automatic for
   t in Q and for 3 ∤ [K:Q]. Not vacuous over number fields (23 splits into
   principal primes; canonical lifts give CM t ≡ 9 with K_v = Q_23).
7. Overstatements/missed: c non-effective, no explicit degrees; pieces only for
   n >= 2 with c-1+n ≡ 0 mod 3. Free extension: t ≡ 1 and t ≡ 13 mod v also
   work (reach residue 9 in 2 or 1 steps). Not t ≡ 12, 16, 3 (Fricke images,
   cycle runs backwards).

| Sub-claim                                    | Verdict                                       |
|----------------------------------------------|-----------------------------------------------|
| lem:return for all t ≡ 9, K_v = Q_23         | holds                                         |
| Moduli lemma, forward cubic, residue cycle   | holds given non-CM                            |
| Root/sibling structure residual              | holds; separation only at depth ≡ 0 mod 3     |
| Serre prefix, regular action                 | holds; state base K_{c-1} and indexing        |
| η in N, signs over number-field base         | holds                                         |
| Rational nonvanishing                        | repair: needs claim A, n >= 2                 |
| Transport degrees prime to 7                 | holds                                         |
| Non-CM for t in Q                            | holds; class-number argument stronger         |
| Infinite-dimensionality over Qbar and C      | holds, conditional on A                       |
