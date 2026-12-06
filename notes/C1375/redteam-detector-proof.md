# Red team: sym5-fano-selmer Theorem 3.2 (graph functional), proof side

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). Did not rerun detector_rows or enumerators (span/rank, h_p, raw logs
taken as given); signs, twists, normalizations checked by hand.

Verdict: could not break it. Cohomological argument (parts 1–3, Steps 1–7,
both lemmas) holds with small repairs and citation gaps.

1. λ_p definition: holds (uses 7 || #R(F_p)).
2. Step 1: holds; t_ij invisible (log_G kills prime-to-7; H^1(F_p,k(1)) = 0 for
   p ≢ 1 mod 7). Part (3) true with f_{i5} = Néron specialization, but the
   statement never says so.
3. Step 2: holds (c central, c^* same idempotent).
4. Step 3: holds; conventions consistent.
5. Calibration (degree 16): holds conditional on the frobenius-intersection
   witness. Load-bearing content: γ a 7-adic unit, i.e. 7 ∤ deg(Alb(S) → R^5)
   = 6γ^5 = 192; a factor of 7 would destroy Lemma (1) and Step 4.
6. Fano cohomology mod 7: holds with repair — H^1(S,Z_7) basis gives a k-basis
   only if H^2(S,Z_7) has no 7-torsion (Collino torsion-freeness of H_1; move
   the citation into (1)). I_0 nondegenerate mod 7 by direct algebra (value 20 on
   dual bivector); Beauville index-two not needed.
7. Arithmetic diagonal: holds (Schur; twist bookkeeping right).
8. Step 5 fixed lines: holds (transversality, multiplicity one); cite cycle
   class vs pullback along non-flat (1, gF).
9. Step 6: holds; re-derived signs and factor (p-1)^2/10; base point
   independent; factor 8 = 4·2.
10. Step 7 part (1): holds; Λ_p a homomorphism through H^1(F_p, T'/7), factors
    through H^1(Q,T') ⊗ k. Gaps: define reduction as Fulton specialization;
    Leray/Hochschild–Serre vs inflation and Π needs a sentence; Π^2 = Π and
    ΠY = Y in the Chow group.
11. Step 7 part (2) transport: holds (needs 7 ∤ deg φ).
12. Application arithmetic: all twelve raw-table rows, transport values, minors
    rechecked.

Hypotheses on p: p ≢ 1 mod 7 (essential); 7 || #R(F_p) (definitions); residue
field F_p (essential); p ≡ 2, 4, 6 mod 7 only in computer span condition.

## Can a nonzero output fail to mean a nonzero class?
Not through the theory (Λ_p a homomorphism). Computational exposure:
1. Edge recipe indeterminacy at fixed lines: lines meeting gℓ_0 rebuilt by the
   triangle relation (t_ij = 0, fine); treatment of lines through the node of a
   degenerate residual conic (r ↦ -r ambiguity) not documented; such positions
   will occur among ~p^2 lines.
2. Agreement of the two markings is NOT independent evidence: raw logs of ±s
   are related by r ↦ (-r1+r2, r2, -r4, -r3, r5) in all six pairs, and h_p·r is
   invariant under it (identically for p ≡ 6, modulo the relation for p ≡ 2):
   forced by the outer-automorphism symmetry (Lemma marking-swap) — prove it.
3. The 300 equations in 3 unknowns are a strong pipeline check; one relation
   recorded for p ≡ 2, none for p ≡ 6; at p = 97, r1 = r2 = 0 in all four rows
   unexplained.

## Referee requests for sym5-fano-selmer
1 Collino citation into Lemma (1); calibration's essential output is
7 ∤ deg(Alb(S) → R^5). 2 Direct nondegeneracy of I_0 mod 7. 3 Define f_{i5} on
the special fibre as Néron specialization; list unit conditions. 4 References:
cycle class vs Gysin pullback (Step 5); specialization and Hochschild–Serre /
inflation (Step 7); Π^2 = Π in CH. 5 Prove cl(Z_{-s}) = cl(Z_s) (or the r-symmetry)
from Lemma marking-swap. 6 State all predicted relations per residue class and
report that the data satisfy them. 7 Explain r1 = r2 = 0 at 97. 8 Describe every
non-generic incidence and its count. 9 F^*y = p·y via μ_7 under absolute Frobenius.

Implication for sym5-griffiths-density / sym5-griffiths-tower: do not cite the
±s agreement as independent corroboration.
