# Referee report: *Selmer Rank in a Symmetric Fifth-Power Family*

**Author:** Tavis Rudd. **Manuscript date:** December 2026. **Length:** 17 pages, including references.

**Recommendation:** Substantial revision before acceptance. The central argument is promising and, conditional on the explicitly imported graph theorem and computations, persuasive. I do not identify a counterexample to the principal theorems. The revision should complete one stated local lemma, correct the status of the partly empirical root-number proposition, and make the indispensable computational and companion-paper dependencies more readily assessable.

**Materials and scope of review.** I reviewed the complete supplied PDF and the accompanying README, and no other documents, sources, repositories, linked supplements, or reviews. I extracted the PDF text and inspected rendered pages where mathematical typography mattered. I also independently checked several elementary numerical consequences of the displayed equations. I have not reproduced the Fano-surface graph enumerations or verified the cited papers against their originals. Accordingly, agreement with an external theorem's actual hypotheses and the correctness of imported graph values remain explicitly outside this review's verified evidence.

**SHA-256 of the reviewed PDF:**

```text
757d83b53a122e6acc5902f94467b92448a4461a52993b706e33f37749a40a36
```

## 1. Summary and contribution

The manuscript studies an elliptic family parametrized by a double cover of the modular curve X₀(3). Two codimension-three cycles on the fifth power of the elliptic curve arise from Fano surfaces of reciprocal members of an A₅-invariant pencil of cubic threefolds. A symmetric-fifth projector selects their seven-adic Abel–Jacobi classes in the representation Sym⁵ T₇(E)(−2).

The principal arithmetic assertion, Theorem 1.1, has two parts: independence on three specified congruence disks, hence on an explicit arithmetic progression; and independence for all but O(H³ᐟ² log H) rational parameters of height at most H. The first part transports two graph evaluations from the fibre u = 7. The second encodes both residual cocycles and the residual representation in a single finite affine group and applies quantitative Hilbert irreducibility. This second step is an effective and conceptually clean way to preserve the obstruction to a relation.

Theorem 1.2 turns arithmetic independence into independence modulo algebraic equivalence on every relevant non-CM fibre. Theorem 1.3 gives the geometric generic-fibre consequence. Section 6 treats the full z-line: the two cycles initially occupy different quadratic-twist representations, and their nonvanishing produces two independent classes over the corresponding quadratic extension. The manuscript correctly distinguishes this result from rank at least two over Q on the double cover.

Additional results describe the Fricke transport, give independently tested fibres u = 3/2 and u = 9/5, and compare the Selmer lower bounds with functional-equation signs and numerical evidence for a triple central zero. Neither exact Selmer rank nor the predicted analytic order is established, and the text generally says so clearly.

## 2. Significance, scope, and bibliography

If the imported graph theorem and seed evaluations withstand verification, these are worthwhile results for a specialist journal in arithmetic geometry. Explicit rational cycles giving two independent classes in a higher symmetric-power Selmer group across a density-one family are substantial. The simultaneous Griffiths-group conclusion makes the arithmetic statement geometrically meaningful. The result over the full modular curve is more than a change of notation: it separates the two quadratic eigenspaces and requires a local argument beyond good reduction at seven.

The novelty should nevertheless be described precisely. The construction and foundational graph theorem are imported from [13]; the congruence argument deliberately follows an established pattern; and the finite-cover Hilbert-irreducibility mechanism is a standard general tool applied effectively here. The new contribution is the verified family extension and its consequences, rather than an entirely new method of detecting cycles. The present introduction largely respects that distinction.

The related-work discussion on pp. 2–3 is unusually useful. It gives a concrete comparison with Buhler–Schoen–Top, distinguishes the symmetric cube from the symmetric fifth power, explains the difference between good-reduction graph detection and the semistable-reduction approach attributed to Shnidman–Sweeting, and separates special arithmetic Fano members from the general-cubic normal-function result of Collino–Naranjo–Pirola. These comparisons situate both the geometry and the arithmetic rather than merely listing nearby papers. They also avoid claiming that the manuscript proves infinite-dimensionality throughout the family.

The twenty-item bibliography covers the methods actually invoked: cycle regulators, local conditions, elliptic reduction, automorphy, local root numbers, Hilbert irreducibility, and closely related cycle constructions. For this focused paper its breadth appears adequate. Under the review's source restriction, however, I cannot certify the accuracy of the detailed theorem-number comparisons, especially those involving the recent preprints [4], [15], and [16]. Their statements should be checked against the cited versions before publication; this is a request for source verification, not an allegation of misquotation.

References [13] and [14] require particular editorial attention. The former carries indispensable mathematics and computations; the latter supplies the stronger single-fibre assertion in the final paragraph of p. 16. The entry for [14] lacks a persistent identifier or version, unlike [13]. That paragraph should remain clearly identified as a result of another work and should have a stable citation. The bibliography should also support the Hodge-theoretic irreducibility and correspondence-to-Kummer compatibility used in §9, either through precise citations or a little more explanation in the proof.

## 3. Correctness and boundaries of the evidence

### Parts that are convincing internally

The cohomological normalization in §2 is consistent: the signed permutation projector on five odd-degree factors selects the ordinary symmetric fifth power, and H¹(E, Z₇) = T₇(E)(−1) gives the stated twist after applying (3). The denominators 2 and 120 are units at seven. The projector kills the degree-six geometric cycle class, supplying homological triviality.

Lemma 3.1 gives a sound route to the vanishing of rational local H¹ away from seven. The potentially good case uses Frobenius weights, the split multiplicative case identifies the inertia-invariant line, and self-duality plus the local Euler characteristic supplies H¹ = 0. The distinction between vanishing rational local cohomology and nontrivial integral residual detectors is important; the manuscript's subsequent use of graph functionals is compatible with it.

The good-reduction argument in Lemma 3.2 handles denominators divisible by seven rather than silently restricting to integral u. The three quadratic nonresidue checks and the coordinate rescaling are convincing. Lemma 3.3 then correctly uses the absence of residual invariants to rule out torsion in the integral-to-rational passage.

Subject to Theorem 3.4 and the imported marked-reduction checks, Lemma 3.5 explains why the graph values persist. It does not simply assume that arbitrary Abel–Jacobi classes are locally constant: it identifies the reduced cubics, maps, traces, and transports that determine the measurements. The separation into reductions, root-curve values, and transport is particularly effective.

Section 4 is the strongest proof passage. Recording the cocycles as translations, rather than recording only the linear representation, is exactly what is needed. A coboundary relation in the finite quotient would specialize to one at the seed; full specialization preserves nontriviality by injectivity of inflation. Including the Frobenius obstruction to invariants also makes the rational lifting step uniform. The argument accommodates a non-geometrically connected arithmetic cover; it does not assume that geometric monodromy alone carries the arithmetic cocycles.

The proof of Theorem 6.1 correctly retains the quadratic character in the finite group. At the seed it is trivial, allowing the existing measurements to prove nonzero global cocycles in the two modules; full specialization then makes the character nontrivial. Over the quadratic field the two nonzero classes occupy different eigenspaces. The final alternative using the Fricke partner is helpful and makes clear why this part needs nonvanishing of each class rather than same-module independence over Q.

The argument of §9 is also convincing at its stated level. The relevant Hodge-theoretic fact is not merely the presence of a (5,0) component: it is simplicity of Sym⁵ H¹(E) for a non-CM elliptic curve, which excludes a nonzero image of H¹(C)(−2). Restriction-corestriction then converts this vanishing into a contradiction to arithmetic independence. The spreading arguments over C and at the geometric generic point are appropriate, although some details and a reference would improve accessibility.

### Arithmetic checks performed for this report

Using only the equations in the PDF, I obtained z(7) = −11, z(3/2) = 261, and z(9/5) = 405, and recovered the three displayed j-invariants. Dividing the u = 3/2 coordinates by the stated powers of 96 gives the displayed short equation.

Direct finite-field counts for y² = x³ − 3024x − 26136 give 168 and 231 points at 167 and 223, and trace zero at 11. For y² = x³ − 72x − 36 they give 168 and 420 points at 149 and 419, and trace −3 at 11. The corresponding residual determinants det(1−F₁₁ | M) are respectively 6 and 1 modulo seven, as claimed. The graph-row determinants displayed in the paper are also arithmetically correct. The CM-residue exclusion in Lemma 9.1 checks: only −32768 survives the comparison modulo five, and none of the listed CM values survives either the comparison modulo 23 or that modulo 97.

These checks support the elementary arithmetic surrounding the graph calculations. They do **not** independently verify any graph row: knowing the curve order and the determinant of two asserted rows does not establish the rows themselves.

### Issues found

I found an incomplete case in the direct proof of the equality asserted by Lemma 6.3, described in major comment 2 below. I also found an inappropriate theorem-style presentation of an explicitly empirical component in Proposition 8.1. Neither establishes that a main theorem is false. The formal symmetry language in Remark 5.3 needs more precision, but the explicit isogeny identities of Proposition 5.1 are internally consistent.

The main theorem's largest unresolved evidentiary dependency in this review is [13]: both its graph theorem and its u = 7 measurements are imported. The extra fibres similarly rely on supplied but uninspected enumerations. The manuscript is commendably candid about this division of work; an acceptance decision still needs verification of those indispensable inputs.

## 4. Exposition and organization

The paper has a useful progression from construction to local conditions, density, symmetry, descent, examples, and geometric consequences. Definitions of height, the coefficient lattice, the open set, and the role of the CM exclusion are explicit. The introduction explains why a double cover and a third congruence prime occur. The statements over Q and over a quadratic field are kept separate.

Several passages should be preserved substantially as written: the finite affine-group argument in §4; the three-part proof of Lemma 3.5; the warning immediately following Theorem 6.1 that the theorem does not give rank two over Q on the full z-line; and the final numerical disclaimer on p. 15. The proof of Proposition 8.2 also uses the uncomputed entry at 419 responsibly: the displayed determinant does not depend on it.

The principal friction is density of presentation. The abstract and the README's bold lede each put the family, density convention, Selmer statement, CM qualification, algebraic equivalence, and Griffiths group into one long sentence. The claims are meaningful but readers must parse too much before they know which result is primary. A cleaner opening would state the density-one Selmer theorem first, then give the non-CM Griffiths-group consequence in a second sentence, and only then discuss the full modular curve.

The README is generally faithful to the PDF. It defines height, identifies the twist over X₀(3), labels the fitted root-number factors, and says explicitly that the triple-zero prediction is not a theorem. Its description of the compact graph replay as assembly from retained sums is an important qualification. The “Reproducing the results” section should make the consequence of that qualification more prominent: release replay and regeneration of the underlying fixed-line sums are distinct levels of verification.

The placement of §9 after the exploratory root-number section interrupts the proof of the headline geometric theorem. I would move independence modulo algebraic equivalence immediately after the main density argument, or at least before §8, and leave root numbers and analytic numerics last. The separate final paragraph announcing [14] would fit better in the introduction's related-work discussion or a short concluding outlook.

## 5. Major comments

### 1. Make the indispensable imported and computational inputs easy to audit

**Locations:** §2, pp. 3–4; Theorem 3.4 and the progression proof, pp. 6–8; Proposition 7.1, p. 13; Proposition 8.2, p. 14; README, “Reproducing the results.”

The entire density theorem ultimately rests on the graph theorem and two measurements at u = 7. The present restatement names an idempotent and a linear system that remain specified only by reference to [13]. This is a legitimate dependency, but it must be treated as an essential companion result rather than a peripheral citation. The paper should include a compact dependency statement identifying the exact version of [13], the theorem used, the seed-model and transport normalization, and the finite checks needed for each new fibre.

For the newly computed rows, a short appendix or precisely identified, immutable supplementary record should expose the mathematical certificate: the marked sums that are inputs, the linear relations checked, and the resulting row after trace and transport. It should also say which checks regenerate the sums and which only recombine retained values. I do not ask the author to reproduce all of [13] or all enumeration output in the article. I ask for enough specification that an independent referee can identify and verify the exact inputs to the displayed determinant argument.

**Status:** Request for essential evidence and dependency verification. No incorrect graph value has been demonstrated in this review.

### 2. Complete the equality in Lemma 6.3 for potentially good reduction

**Location:** Lemma 6.3 and its proof, pp. 11–12.

The lemma asserts both H¹_g = H¹_f for every elliptic curve over Q₇ and membership in H¹_f of the cycle classes. In the potentially good case, the direct proof establishes only membership of the particular cycle class, explicitly observing, “This case does not use H¹_g.” The dimension-formula proof of equality is then carried out only for potentially multiplicative reduction.

The missing argument is short. Over an extension with good reduction, compute the Frobenius eigenvalues of D_cris,L(V′). With the covariant convention used here their complex absolute values for φᶠ are q^(−1/2), so there is no eigenvalue one. Self-duality and the cited dimension formula then give equality; the preceding restriction argument descends it. Alternatively, make the earlier appeal to Nekovář explicitly prove the equality in this case, rather than presenting the following proof as an independent proof of the whole statement.

The regulator-to-Abel–Jacobi paragraph would also benefit from one explicit sentence identifying the codimension-three component and the homologically trivial edge map; invoking K₀ and the Chern character alone is terse at this crucial point.

**Status:** Demonstrated omission in the advertised direct proof, apparently readily repairable. It is not a demonstrated counterexample to the lemma. The cycle-membership conclusion needed for Theorem 6.1 is already addressed separately in the potentially good case.

### 3. Separate the proved root-number identity from the fitted factors

**Location:** Proposition 8.1, pp. 13–14; README, “Root numbers and the predicted order of vanishing.”

The proposition begins with an unconditional displayed formula for w(u) and defines its small-prime factors, then says that those factors are fitted to computations. A finite census does not prove those factors for all rational u. The explicit qualification is valuable, but an unqualified equality headed “Proposition” still gives the empirical extension the visual and logical status of a theorem.

State as the proposition only the proved product of local signs at p ≥ 5, p ≠ 11. Put the complete formula, including ε₆ and ε₁₁, in a separately labelled conjectural formula or numerical observation. If the author wishes to retain a theorem for the full expression, prove the missing local cases. Keep the census and its exact range as supporting evidence, not as a substitute for those cases.

The sign and conductor at u = 9/5 should likewise be explicitly identified as certified local calculations or as imported software inputs. The paragraph on pp. 14–15 already does this for the numerical L-function evaluation; use the same precision throughout.

**Status:** Demonstrated mismatch between the status of a displayed universal assertion and its supplied justification. The manuscript itself acknowledges that justification is empirical. The Selmer lower bounds do not depend on this formula and should remain visibly independent of it.

### 4. Distinguish formal label matching from geometric actions on a fibre

**Location:** Remark 5.3, pp. 9–10; README, “The Fricke involution.”

The manuscript correctly says that the Fricke involution does not act on the Selmer group of a single rational fibre. It then explicitly constructs F by matching the named classes on two fibres and returning by the dual isogeny. On an independent pair this indeed defines a linear operator with the stated matrix and irreducible characteristic polynomial. What requires care is the ensuing description of the sign symmetry as acting on a single fibre and providing an eigenbasis.

The identity E₋ᵤ = Eᵤ and the relations A₋ᵤ = Aᵤ, B₋ᵤ = −Bᵤ describe how the named family cycles change with the parameter. The identity isomorphism of the elliptic curve induces the identity on its Selmer group; it does not itself act as diag(1,−1). If the intended action is the formal one defined on the named two-dimensional span, say so explicitly. If a geometric correspondence realizing that diagonal action is intended, provide it. Also restrict the “plane” and eigenbasis discussion to fibres where independence has been established.

**Status:** Request for precise interpretation, not a refutation of Proposition 5.1 or of the matrix calculation. The concrete sign-change and isogeny identities should be distinguished from any claim of a canonical endomorphism of the fibre's motive or Selmer group.

## 6. Minor comments

1. **Abstract, p. 1; README lede.** Split the opening theorem sentence and place “for density one of rational parameters, ordered by height” adjacent to the claim it qualifies. Avoid making the reader wait until the next paragraph for the distinction between the u-line and z-line.

2. **Remark 2.1, p. 5.** The finite q-expansion argument would be more transparent if the maximum pole order and the actual number of coefficients checked were stated. “These vanish” and a reference to accompanying files leave a small exact check unnecessarily opaque.

3. **Section 4, p. 8.** State explicitly that the finite quotient gives a finite étale cover of U and distinguish its arithmetic group from geometric monodromy. The proof uses the former correctly, but this sentence would prevent a common misreading.

4. **Section 4, p. 8.** Give the precise specialization of the cited quantitative Hilbert-irreducibility bound: rational points with the stated projective height, versus the separate integral-point count. The distinction is already present; making the applicable hypotheses explicit would ease verification of the exponent.

5. **Section 6, p. 11; README, “The full modular curve.”** “Every reduction type” is stronger and less precise than the argument needs. Specify whether this means good, potentially good additive, and potentially multiplicative cases, rather than every Kodaira symbol. If literally every Kodaira type is intended, the displayed examples do not establish it.

6. **Section 9, p. 15.** Add a reference or a brief explanation that Sym⁵ of the standard representation is irreducible for the non-CM Mumford–Tate group, and explain explicitly that a nonzero morphism into this simple Hodge structure would be surjective, contradicting the source's Hodge types. This would make the key argument accessible without diluting it.

7. **Section 9, pp. 15–16.** In the spreading arguments, name the specialization compatibility of algebraic equivalence and proper pushforward being used, and say that the curves and degree-zero cycles remain suitable after shrinking. These are standard repairs to exposition, not identified obstructions.

8. **References [13] and [14], pp. 16–17.** Supply a stable identifier and version for [14] and remove duplicated year/month wording. Keep the explicit version information for recent arXiv references, since theorem numbering is used extensively.

9. **README, reproduction instructions.** Clarify directly under the two Make commands whether the release check regenerates the graph sums. The preceding text implies it does not; readers should not have to infer the coverage of the default check from another section.

10. **Numerical discussion, p. 15.** Retain the distinction between an interval containing L′(3), an uncontrolled estimate of L‴(3)/3!, and a proof of vanishing or exact order. This is good scientific reporting. A short specification of the interval method's imported local data and tail-error guarantee would make the claim independently interpretable even before opening the supplement.

## 7. Editorial recommendation

I recommend substantial revision and subsequent specialist reconsideration, rather than rejection. The central mathematical architecture is coherent, the distinctions between the two parameter spaces are handled well, and the arithmetic checks available from the PDF agree with the stated surrounding data. The density argument and the passage to algebraic equivalence are particularly attractive.

I would not yet recommend unconditional acceptance. The local lemma should prove exactly what it states; the fitted root-number formula should not retain unconditional proposition status; the symmetry language should distinguish formal operations from induced geometric maps; and the journal should obtain an explicit verification of the indispensable companion theorem and graph computations. The last requirement is a limitation of the present evidence review, not a finding that those inputs are wrong.

If these points are resolved, the paper appears to have the substance for publication as a focused contribution to explicit higher-cycle arithmetic. No claim of exact Selmer rank, analytic triple vanishing, or unconditional half-density of negative root numbers should be added without new arguments.
