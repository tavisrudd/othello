# C1365 Stage 2 cold referee report

Reader: a fresh general-purpose sub-agent (Claude), given only notes/C1365/proof.md at
commit f1150c411, the cited sources ([B] sections, [F], tower23.py/json, the cached
[SS] text) and no drafting context, report or earlier review. The lane rule names
`gpt-6-astra` for cold reads; that model is not reachable from this session's agent
tool, so a fresh Claude sub-agent was used instead. The report below is the referee's
text as returned, lightly reformatted; the author's response is in report.org,
section "Stage 2".

## Checks performed by the referee

Re-ran tower23.py (tower23.json rewritten byte-identically). Wrote an independent
check with a different model of F_529 and its own X_0(3)-neighbour and point-count
code (kept as independent_replay.py), confirming: the chain 9 → 1 → 13 → 9; four
distinct quartic roots at each step (backtrack, one F_23 root, two conjugate F_529
roots); #R_{t'}(F_529) = 493 at both siblings; j(R_9) ≡ j(E) ≡ 12 mod 23 and
#R_9(F_23) = #E(F_23) = 21; #R_w(F_p) = #E(F_p) for p = 29..47.

## (1) Summary

The note proves that B and cycles β_N (N ≡ 0 mod 3, N ≥ N_0) are linearly independent
in ΠGriff³(E^5) ⊗ Q over Q̄ and over C, each β_N over a solvable field of degree at most
2·3^N. Method: a non-backtracking 3-isogeny tower on X_0(3) from w = −729/11, steered
mod 23 along the period-three crater so every third member reduces at a degree-one
prime to B's marked cubics and inherits B's nonzero local class; independence from
sibling primes (completion Q_{23²}) where the twisted 493-point root model kills all
local H¹, so a Galois element fixing earlier fields and carrying the sibling prime to
the degree-one prime moves β_N; torsion-freeness over solvable fields from the full
mod-7 image; Abel–Jacobi vanishing of algebraically trivial classes by the Hodge-type
argument of [B]. The new idea is the sibling-prime device.

## (2) Significance and scope

An explicit, unconditional infinite-dimensional Griffiths group on E^5 for a specific
non-CM curve over Q, with a short exact computation and the [B] certificate. The device
is clean and plausibly general; a remark stating the generality would help. Every
nonvanishing statement rests on the single certificate Λ_23(cl B) ≠ 0 of [B] and
[B, lem:smoothness]; the introduction should say so.

## (3) Correctness

No fatal or serious gap. Graded items:

- §1, formula (1): correct. The isogeny compatibility of [B, prop:reciprocal-pair]
  needs the kernel points to sum to O as cycles; true for odd degree 3^{N+2}. Minor:
  state it, or define β_N with Π applied.
- lem:local-h1: correct; the in-line proof is what is used and is valid for any finite
  L/Q_p. Minor: say "reproved" rather than "imported".
- lem:torsion-free: correct. Minor: the character χ is unused.
- §3 moduli: correct; implicit are (a) t ↦ (E_t, C_t) is an isomorphism onto Y_0(3)
  (J_1 has degree 4 = deg X_0(3) → X(1)), (b) Fricke is t ↦ 729/t (birationality plus
  J_1(729/t) = J_3(t)), and j ∉ {0, 1728} by non-CM. Minor: add them.
- lem:crater, tower23.json: all claims match. Minor: the "multiplicity check via
  derivative" comment describes code that does not exist; assert four roots.
- lem:sibling: correct (eigenvalues {3,5,6} twice, no 1). The group-law replay is a
  valid check only because the order must be 493 or 567; say so; the points are fixed
  samples, not random. Minor.
- §4 construction: correct. Minor: when g is reducible (small N), choose t_N as a root
  of the global factor containing X − a; write Q_{23²}.
- Chain-to-cyclic-subgroup bijection: correct.
- lem:transitive: correct; name E′ = E_w in the theorem; an explicit k is optional.
- lem:smooth-locus: conclusion right, but the "openness over Z_(23), verbatim"
  justification is loose (2-dimensional local rings; fibre connectedness unstated).
  Minor to moderate. Fix: argue directly over O_v, as [F] does at u = 7.
- lem:local-23: correct. Step 7 of [B] localizes; A_w = D_w; cl(D̄) ≠ 0 follows from
  Λ_23(cl B) ≠ 0 through κ̄_* (unit scales 24, −21/11). State that Π commutes with
  specialization. Minor: hypothesis should say completion Q_23.
- prop:nonvanishing: correct.
- Transport: correct (ι unique up to ±1; [−1] acts by −1 on Π-classes).
- Multiquadratic step and prop:moving: correct, including the canonical factor
  correspondence over Q_23, the choice of σ, formula (1), torsion-freeness routing.
- lem:aj-alg: correct and faithful to [B, prop:griffiths].
- §7 over Q̄: valid. Over C: valid; minor: say only finitely many β_n occur and that the
  specialization of β_n is τβ_n.

## (4) Exposition

Well organized. Notation collisions: t (Hauptmodul and recipe scalar), k (field and
level), N (index and image subgroup), P (prime and point), F (number field and [F]),
D (curve, cycles), E′ (differs from [B] Step 7). Restate imported facts at point of
use. The [SS] comparison should mention Nori's eigenspace lemma and the degree-one
primes (Lemma 13.4) accurately.

## (5) Major comments

1. Replace the Z_(23) openness argument of lem:smooth-locus by the direct O_v argument,
   or cite smoothness of relative Fano schemes over 2-dimensional bases and fibre
   connectedness.
2. Write out the moduli identification of P¹_t with X_0(3) (degree one, Fricke,
   Galois-equivariance, non-CM).
3. State in the introduction that infinite-dimensionality rests on the single
   certificate Λ_23(cl B) ≠ 0 and on [B, lem:smoothness].

## (6) Minor comments

1. β_N with Π applied, or odd degree noted. 2. Drop χ. 3. Completion Q_23 in
lem:local-23. 4. Choice of t_N when g is reducible. 5. Reason the replay determines the
count; "fixed sample points". 6. Fix the script comment; assert four roots. 7. Name
E′ = E_w; consider computing k. 8. Finitely many β_n over C. 9. Coefficients Z_(7).

## (7) Recommendation

Minor revision. The argument is complete and correct as structured; the computational
claims match and are confirmed by an independent replay. Confidence about 90% that the
main theorem is correct as proved, conditional on the imported results of [B]
(prop:independence, lem:smoothness, Steps 1 and 7, prop:image, prop:griffiths); the
residual risk is in those imported certificates, not in the new arguments.
