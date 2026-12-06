# C1374 cold referee read 2 (Fable, fresh context), 2026-12-06

Manuscript at f959d6fd5 (paper dd9212426). Recorded by the supervisor (condensed;
all major and minor comments kept). Reader did not read notes/ or git history.
Replays: verification/replay.sh passes (0.2 s); check-claims passes (24
statements, 13 imports); independent recount of Lemmas 3.5/3.6 with a different
F_529 model (chain 9→1→13→9; Fricke 12, 16, 3; siblings 567 at t=9, 493 at t=1
and t=13); companion programs (k1_marked_sums at ±3, detector_rows,
reciprocal_pair, frobenius-intersection, twist_target, twist_fixed_lines,
rational_pair_97, transport_table) byte-identical. Imports checked against
companion text (local mirror HEAD 3dbbb37; cited 0fb7435d is an ancestor
differing only in README/PROVENANCE/export-manifest; no local tag v0.6.0).

Recommendation: major revision, acceptance conditional on the companion. No
error found in the manuscript's own arguments.

## Major
M1 Title/headline: retitle to name the Sym^5 summand and structural result (e.g.
   "Induced Galois modules in the symmetric-fifth part of the Griffiths group of
   E^5"); "Griffiths Group on" -> "of"; move the Griff^2(E^3) ⊂ Griff^3(E^5)
   comparison to page one.
M2 Companion dependence: state which results are unconditional (Prop 4.1, 4.3,
   Lemmas 4.4–4.6, 5.2, Cor 5.7, and "β_n ≠ 0 ⇒ span ≅ U_n"); reformulate
   Thm 1.1 as "if loc_23 cl(B) ≠ 0 then …; and it is ≠ 0 by [companion]"; record
   existing corroboration (two markings, row relation, second enumerator) and
   that a wrong mod-7 value is nonzero 6 times in 7; pin the companion
   unambiguously (tag absent, HEAD later).
M3 Prop 5.8 at places over 7: F_{n,w} may be ramified over Q_7; quote Nizioł's
   statement used; add a ramification-independent route: cycle classes are
   de Rham / potentially semistable (Nekovář–Nizioł Thm B, in bib but uncited),
   and H^1_g = H^1_f for V ≅ V^∨(1) with D_cris(V)^{φ=1} = 0 by weights
   (Bloch–Kato 3.8.4).
M4 Lemma 3.8 edge maps over Z_23: add k_s = 18(s^2+3)/(s-1) ≡ 16 at s = 3, the
   conic Q_0, and a sentence that the incidence conditions define an open
   subscheme of 𝒮 on which the recipe is given by the same formulas; precise
   references for Gysin class vs cycle class of proper pushforward and base
   change (Fulton 20.3 + SGA 4½ Cycle 2.3, or Buhler–Schoen–Top Prop 3.1).
M5 Framing: β_n are values, on a 3-power Hecke orbit of a non-CM point, of one
   family of cycles over marked X_0(3); compare with Heegner/generalized Heegner
   cycles and normal functions (complex AJ nonzero off finitely many parameters
   but torsion on a countable orbit not excluded, hence arithmetic). Discuss
   other primes (Λ_653(cl B) ≠ 0; separation needs no detector).

## Minor
1 Abstract: define or drop "computer-assisted calibration"; "for n divisible by
  three". 2 Notation clashes (w, X_t vs companion, D_s/D_w, τ, α, δ, K/𝒦/k,
  E_t/E/E'/R', σ, η, κ): add a notation table. 3 §1 Dependencies paragraph
  reorder; "It rests on …". 4 §1: "F_3 of degree 54": give or say computable K_3,
  Δ_3. 5 eq. detector-23-input: display dot products 46, 25 and the row relation.
  6 Lemma 3.4: t = 5 noncuspidal, only models degenerate; g_t separable when
  J_3 ≠ 0, 1728; why tower parameters avoid 5. 7 Lemma 3.1: last equivalence
  needs no good reduction. 8 Lemma 3.5: 3 splits in Q(√-83), h(-83) = 3.
  9 Prop 4.1: which basis vector spans C_w (lower-triangular u after "upper
  triangular"); cite LMFDB/RSZB 3-adic image as check. 10 Lemma 4.2: remove
  unused prime-to-3 clause. 11 Prop 3.7: SGA4 XVIII §2 is for smooth morphisms;
  spell out f^!Λ = Λ(-3)[-6] or cite. 12 §4.1: [F_n:K_n] = 2 proved only for
  n ≢ 1 mod 3 plus n = 1. 13 Lemma 4.6: say ψ(Fr_q) = ±1 is read off as the sign.
  14 Lemma 5.2: reorder finiteness of [G:H]. 15 Proof Thm 1.1 "spans": name the
  modules W. 16 "Base change to C": k_0-embedding, conjugate unnecessary;
  multiple Nγ. 17 §5.1: "Theorem 13.2 as stated over Q does not apply"; S–S
  number-field remark. 18 Cor 5.7: dim X = Σ deg Φ_{3^k}; k = 0 iff norm of Δ_n
  non-square. 19 Prop 5.8: β'_n may have additive reduction above 7, hence via
  F_n. 20 Remark 5.9: analytic continuation unknown; expected root number.
  21 Related work: recheck Buhler–Schoen–Top attribution; cite Lilienfeldt's
  main theorem (Kuga–Sato itself). 22 Appendix A: which claims each program
  certifies. 23 verification/README: independent_replay covers only 3±7i;
  extend to 9±6i and 1±7i. 24 README: "four kinds of check" mismatch; version
  and concept DOI of companion. 25 "Griffiths Group on" -> "of".
