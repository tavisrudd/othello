# Dependency and verification audit

**Scope:** proof extraction and new arithmetic computation, not a referee report on the entire manuscript series. All source manuscript claims remain subject to independent verification. The new deductions are proved in the accompanying note with the following explicit dependencies.

| Item | Status | Evidence / restriction |
|---|---|---|
| Finite-extension Selmer descent | Proved from standard cohomological facts | Averaging on finite groups over Q_l, including the inertia and B_cris local kernels |
| Artin-twist Hom formula | Proved | Descend from a field trivializing W; applies to arbitrary finite-image coefficient representations |
| All-reduction local comparison | Proved using standard results | Tate local duality; semistable comparison, good reduction weights, Tate curve monodromy; Bloch–Kato §3.8; Faltings' de Rham Abel–Jacobi result as cited in Raskind–Xarles |
| Rational local H^1 away from l | Proved; generalizes a source lemma | Must not confuse with integral torsion localization; rational group vanishes even though integral detector can be nonzero |
| Full 3-adic Borel for 176c1 | Imported structural statement, arithmetic checks independently replayed | At 7,13,23 both curve counts verified; all six possible matrices (F13-I)/3 modulo 3 have full four-dimensional Borel-conjugation span; congruence lifting proof in source |
| Identification of K_n with stabilizer field of path | Imported | Source `tower.tex`, `lem:transitive`; crucial for exact normal-closure formula and splitting argument |
| [S_n:Q] = 2*3^(3n-2) | Proved from path and image inputs | Exact kernel count; enumerated 6,162,4374,118098 permutations at depths 1–4, with reduction kernels of order 27 |
| Quadratic character separation | Imported structural statement, local arithmetic checked | Source `tower.tex`, `lem:regular`, `lem:separation`; sibling traces and roots independently enumerated; geometric transport interpretation imported |
| Transport squareclass product | Imported explicit formula | Source `tower.tex`, `prop:twist-product`; products verified at 1627 by two independent finite-field implementations; no global rederivation of the isomorphisms |
| Exact depth-three Kummer rank 27 | Proved from structural inputs plus executed witness | At 1627 all 13 modular quartics have four distinct roots; all 27 paths lift, all transport products units. Evaluation is nonzero on each simple component of the cyclic binary permutation module. Both implementations agree. Independence is over S_3, not asserted over the larger full division field M_3. |
| Full signed-permutation Galois group at depth 3 | Proved | Full diagonal kernel and faithful permutation quotient imply full inverse image in signed-permutation group |
| All-depth Kummer degree bounds | Proved from structural inputs | Primitive factors for every selected depth; exact depth-three block contributes 9 extra dimensions; no assertion of exact larger-depth ranks |
| Simultaneous twist nonvanishing / rank bounds | Conditional on imported geometric inputs | Actual Selmer classes descend by proved local comparison and Artin-twist formula; no direct Selmer computation or analytic rank proof |
| Seed localization at 23 | NOT independently verified | Actual Fano cycle class must be nonzero in the local group. Determinant valuation and nullity establish the group is (Z/7)^2 at trace 3, not that the cycle is nonzero. |
| Fixed-prime cofinite rank growth | Conditional | Requires density `thm:certificate` and exceptional-set `thm:cofinite-ell`; fixed eligible prime exists as claimed there, but not computed here. The auxiliary base field K^+ can vary by curve. |
| General odd-weight application | Conditional framework | Requires new nonzero rational Abel–Jacobi classes and independent Artin modules. Infinite Griffiths rank alone is insufficient. |
| Literature novelty | Not established | Local comparison and descent use classical tools. No claim that all deductions are new to the literature. |

## Source map

Consulted public main-branch sources; pin revisions before publication:

- [Tower main TeX](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-tower/main/sym5_griffiths_tower.tex): `thm:tower`, seed hypothesis, curves and coefficient conventions.
- [Tower arithmetic](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-tower/main/tower.tex): `prop:level`, `lem:transitive`, `prop:twist-product`, `lem:regular`, `lem:separation`.
- [Tower local calculations](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-tower/main/local-classes.tex): `lem:local-h1`, `lem:crater`, `lem:sibling`.
- [Tower geometry](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-tower/main/imported-geometry.tex): explicit root models, Fano geometry, input detector.
- [Tower independence](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-tower/main/independence.tex): proof of `thm:tower`, `cor:multiquadratic`, `prop:selmer`, `rem:hg`. The source gives bounds at one depth and leaves intermediate binary cyclotomic components undetermined. The exact depth-three witness in this packet addresses all four components over S_3.
- [Density certificate theorem](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-density/main/certificates.tex): `thm:certificate`; the proof constructs absolutely irreducible Q_l-spans over a fixed K^+ for a given curve/certificate.
- [Exceptional cofinite theorem](https://raw.githubusercontent.com/tavisrudd/sym5-griffiths-exceptional/main/cofinite.tex): `thm:cofinite-ell`, finite exceptional set and eligible-prime conditions.
- [Bloch–Kato, §3.8](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf): Corollary 3.8.4, Proposition 3.8; local exponential/finite/geometric comparison and duality.
- [Raskind–Xarles](https://arxiv.org/abs/math/0601401), published Theorem 13, Trans. AMS 359 (2007), 6057–6077: de Rham property of étale Abel–Jacobi classes; supplies H_g, not H_f directly at bad reduction.

## Review priorities

1. Verify the Fano detector and the geometric projector, transport and specialization statements in the source series, then remove conditional wording only if justified.
2. Independently verify the all-reduction argument, especially the monodromy-invariant line of the covariant Tate curve representation and the application of rational Bloch–Kato duality.
3. Review the local witness proof: all 27 path fields embed compatibly into Q_1627, so their normal closure splits; parity sums detect the four distinct simple factors of the cyclic module. The computation is intentionally small enough to be checked independently from scratch.
4. Pin source commits and independently search for prior literature before submitting. The current packet does not claim resolution of all exceptional j-invariants or any conjectural analytic rank equality. No result from the unreleased Alpöge announcement is used.
