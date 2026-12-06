# Referee report

**Manuscript:** Tavis Rudd, *An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve*, December 2026, 13 pages.

**Material reviewed:** The complete supplied PDF and its accompanying README. I did not consult the companion manuscripts, the verification package, linked repositories, other reports, or external sources. References below are to the manuscript's printed page numbers, section and theorem numbers, or README headings. Statements about the cited literature are assessments of the positioning presented here, not independent verification of the cited publications or their bibliographic metadata.

**PDF SHA-256:** `fe4c5c75fb421601f67c99b357a69cf5329a4551817ac698e7fbb3c092aa0fcf`.

**Recommendation:** Revision and further specialist review of the essential imported input before acceptance. The new tower and independence argument appears sound, conditional on that input. I found no demonstrated counterexample or fatal mathematical error in it. The main reservation is that the submitted pair of files does not permit an independent assessment of the geometric detector on which nonvanishing rests. This is a request to establish the foundation of the theorem, not a finding that the foundation is false.

## 1. Summary and contribution

The paper fixes the non-CM elliptic curve

\[
E:y^2=x^3-x^2-77x+289
\]

and claims infinite dimensionality of the symmetric-fifth summand of the rational codimension-three Griffiths group of its fifth power, both over the algebraic closure of the rationals and over the complex numbers. Theorem 1.1 gives an explicit sequence consisting of an initial Fano cycle and cycles at depths divisible by three in a non-backtracking tower of 3-isogenies. The cycle at depth N is defined over a field of degree at most twice 3 to the power N, with solvable Galois closure.

The construction combines four ingredients. A marked family of cubic threefolds supplies projected Fano surface cycles on fifth powers of elliptic curves. A finite-field detector at 23 supplies a nonzero initial integral Abel–Jacobi localization. An exact determination of a 3-adic Galois image supplies enough independence between successive branches of an isogeny tower. Finally, two primes over 23 distinguish a new class from a conjugate that fixes the earlier cycles: one prime returns to the nonzero Fano specialization, whereas the other has zero integral local cohomology.

The most interesting feature is the order of the cohomological argument. The local classes are torsion and vanish after tensoring with the 7-adic rationals. The paper therefore first separates integral global classes locally, and only afterward invokes global torsion-freeness over solvable extensions to obtain rational nonvanishing. The Hodge-theoretic argument in Lemma 5.1 then excludes algebraic equivalence. This is a substantive mechanism, not merely a repeated nonvanishing calculation.

## 2. Significance, scope, and literature

Conditional on the imported geometric input, the result is significant for a specialist journal in algebraic geometry or arithmetic geometry. It concerns a single explicitly specified elliptic fivefold rather than only a generic member of a family, gives independent cycles in a specified motivic summand, and controls their fields of definition. The degree and solvability information makes the construction more concrete than an abstract infinite-dimensionality assertion.

The paper is appropriately careful about the distinction from existing elliptic-threefold constructions. The discussion of Shnidman–Sweeting on page 2 acknowledges the isogeny-tower idea and specifies what changes: the curve, dimension, codimension, symmetric-power summand, isogeny degree, and separation mechanism. This is preferable to claiming novelty merely from the use of an isogeny tower. The product-with-a-divisor observation also identifies a meaningful limitation of obtaining the new classes from lower-dimensional examples. It is correctly phrased in terms of the Abel–Jacobi image in the selected summand; it should continue to be phrased this narrowly.

The historical discussion covers the classical Griffiths and Clemens results, Ceresa and generic abelian varieties, arithmetic nonvanishing, Heegner cycles, and recent work on modified diagonals and Ceresa normal functions. On the evidence available, the bibliography is broad and pertinent. The long paragraph on heights and torsion loci is useful context, although it is less directly connected to the proof than the comparisons with Schoen, Lilienfeldt, and Shnidman–Sweeting. No specific missing reference is established by this review.

The principal bibliographic issue concerns the status and precise versions of references [22] and [23], both recent works by the same author. Reference [22] is not just background: it supplies the existence and properties of the cycle, the detector identity, its nonzero value, and the full mod-seven image. The present paper does identify these dependencies in Sections 2 and 3 and in the README. Nevertheless, acceptance of the principal theorem requires an expert assessment of the relevant portions of [22], or equivalent proofs and certificates supplied with the submission. A DOI and a restatement are not themselves that assessment. I have not checked those external materials and do not claim they are defective.

The conjectural discussion at the end of page 2 needs a small logical refinement. Finite rank over each fixed number field does not, by itself, imply that an infinite independent collection must have unbounded minimal degrees of definition: there are infinitely many number fields of bounded degree. The constructed fields here do have unbounded degree, since they contain the fields K_n of degree 3^n. The text should distinguish this construction fact from what the cited conjectures predict over one fixed field.

## 3. Correctness and evidence boundaries

### Arithmetic checked directly

I independently recomputed the elementary finite arithmetic from the displayed equations, without using the linked verification files. The checks agree with the manuscript:

- The forward roots over the quadratic extension of the field with 23 elements are, starting at 9, the triples {1, 1 + 7i, 1 − 7i}, {13, 9 + 6i, 9 − 6i}, and {9, 3 + 7i, 3 − 7i}, where i squared is −1. Thus the rational return cycle is 9, 1, 13, 9, as in Lemma 3.4.
- The root models at 9, 1, and 13 have respectively 21, 21, and 27 points over the field with 23 elements.
- Each sibling root 3 ± 7i gives 493 points over the field with 529 elements, as asserted in Lemma 3.5.
- The model y² = x³ − x² + 3x + 1 in Proposition 4.1 has respectively 10 and 18 points at 7 and 13. The displayed 3-division quartic has roots 0, 5, 6, and 12 modulo 13.
- Substituting each of the two stated raw logarithm rows into equation (17) gives 4 modulo seven.

The last check verifies the arithmetic of the stated detector formula; it does not verify the formula itself or independently enumerate the raw Fano data. This distinction is essential.

### Local and global cohomology

Lemma 3.1, page 7, is convincing. The chosen twist makes the representation self-dual up to a Tate twist, and its Frobenius eigenvalues have absolute value q to the power one half. Invariants and the dual invariants consequently vanish. Local duality and the local Euler characteristic give rational H¹ equal to zero. The connecting map identifies integral H¹ with invariants in the torsion quotient, so restriction is inclusion of invariants and is injective even under ramified finite extension. This last fact is exactly what the later argument needs; the proof does not incorrectly rely on prime-to-seven extension degrees.

In Lemma 3.5, the trace 37 and residue cardinality 529 give eigenvalues 3 and 6 modulo seven. The symmetric-fifth twist has eigenvalues 3, 5, and 6, each twice. Therefore it has no invariants and its integral H¹ vanishes. The paper correctly performs this computation on the root model rather than silently transferring it across a quadratic twist. The explanation immediately before the lemma is useful and materially relevant.

Lemma 3.2 is also sound, assuming equation (14). A normal subgroup with solvable quotient must contain the perfect subgroup SL₂ over the field with seven elements, hence contains −I. The odd symmetric power has no invariants under that element. The resulting absence of seven-torsion in global H¹ supplies the required torsion-freeness. This is a global statement and is not confused with the local torsion in Lemma 3.1.

### The geometric input and specialization

Section 2 provides a substantial restatement of the imported construction: the cubic family, elliptic models, incidence recipe, projector, trace, transport, and the detector normalization. This is much more useful than a bare citation. The distinction between a proper image cycle with multiplicity and its underlying image is handled carefully.

The proof of Lemma 3.6, page 8, is a strong passage. It explains extension of the maps using the Néron mapping property, agreement with the reduced recipe on a dense incidence open, and compatibility of specialization with proper pushforward. It addresses a real potential difficulty: specialization of the actual cycle rather than of an informally chosen geometric image. Assuming the finite smoothness and incidence assertions imported from [22], I see no defect in this argument.

What remains outside the reviewable evidence is substantial: the asserted edge-map identities and descent, the detector identity (17), the enumeration yielding the two raw rows, the smoothness and incidence checks at the two markings, and the full mod-seven Galois image. Some of these are standard geometric consequences once the construction is verified; others are specific calculations or theorems. The manuscript should make their status individually explicit. I am not treating ordinary use of cited results as an error, but these particular results are central, recent, and concentrated in an unexamined companion work.

### The tower and independence

Proposition 4.1, page 9, contains a useful self-contained group-theoretic argument. The Frobenius at 7 yields a residual unipotent and −I; complex conjugation completes the diagonal quotient. At 13, the scalar residual Frobenius gives a first congruence-layer matrix with nonzero trace and irreducible characteristic polynomial. Conjugation by the residual Borel then generates the full matrix space. The cubing argument and closedness give the entire principal congruence subgroup. The numerical inputs checked above support this proof.

Lemma 4.2 correctly relates a non-backtracking chain to a cyclic subgroup of increasing 3-power order. The congruence subgroup fixes all preceding cyclic subgroups and acts transitively on the three lifts. Thus irreducibility persists over the normal closure of the previous stage, and over its extensions of degree prime to three. This is the strength needed in Proposition 5.2, rather than irreducibility over K_n alone. The use of non-CM curves removes exceptional automorphisms that could otherwise complicate the coarse-moduli identification.

The construction on page 10 also keeps the quadratic transport separate from the root-model calculation. This is correct: zero local cohomology is used before transport; the zero class then remains zero after restriction, while the nonzero class survives restriction by Lemma 3.1. It would be incorrect simply to assert that both transported curves retain the same local cohomology groups over every extension, and the paper does not do that.

Proposition 5.2, page 11, is persuasive. The compositum D contains the preceding definition fields and their conjugates, but only adds a power-of-two extension to the preceding division-field closure. Consequently the next cubic remains irreducible. The two local factors give primes over a common prime of D; passing to a normal closure supplies the conjugating element fixing D. The difference is nonzero integrally, and solvability permits application of Lemma 3.2 before passage to rational cohomology. The largest-index argument then proves linear independence.

Lemma 5.1 correctly uses the irreducibility of the symmetric-fifth Hodge structure of a non-CM elliptic curve. A correspondence from a curve, shifted to weight five, has only Hodge types (3,2) and (2,3); it cannot map nontrivially into this irreducible target containing a (5,0) part. The explanation of the induced map on Abel–Jacobi classes and the restriction–corestriction argument is sufficient for a specialist. The final spreading argument from complex algebraic equivalence back to a number field is standard and plausible as stated. A reference for this base-change invariance would improve accessibility but is not a missing new theorem.

## 4. Exposition and organization

The abstract and README lede state the exact outcome promptly: the fixed curve, selected summand, two algebraically closed base fields, and controlled fields of definition. They are effective and do not substitute computational claims for the mathematical conclusion. The abstract's explanation of the two localizations is unusually informative for its length. The README likewise explains why the point count 493 matters and why the result is not a simple product construction from E³.

The strongest passages are the integral-before-rational explanation opening Section 5, the careful specialization argument in Lemma 3.6, and the compact proof of the exact 3-adic image. These carry the principal conceptual work clearly.

The main friction is the density of Section 2. A reader moves through the cubic coordinates, incidence double cover, five maps, projector, half trace, reciprocal model, and graph detector before seeing a compact statement of exactly what the tower proof assumes from this machinery. A short proposition collecting the imported input would improve the logical organization substantially. The current detailed recipes should be retained, possibly after that proposition or in an appendix.

The notation is workable but crowded. In particular, the cubic X_s and cycle X_z are very different objects with nearly identical notation; f_s denotes a polynomial while the nearby f_{ij} are maps; the sequence of K_n, its normal closure, F_n, D, and L arrives rapidly. A small notation table or schematic of these fields would reduce rereading. The use of an alternating permutation projector to obtain a symmetric power is mathematically correct because of the graded sign in degree one, but one sentence explaining this would help a broad algebraic-geometric readership.

The README's verification paragraph is welcome, including its admission that important inputs are imported. Its claims about replay and byte-for-byte reconstruction could not be tested from the two supplied files. It should distinguish finite arithmetic replay, source or statement consistency checks, PDF reconstruction, and verification of imported mathematical theorems. These are different assurances, even when all succeed.

## 5. Major comments

1. **Arrange review of the indispensable imported foundation.** Section 2, especially equations (14), (17), and (18), and Lemma 3.6 are the relevant locations. The editor should obtain the precise version of [22] and an assessment of the Fano construction, the graph detector identity and raw data, and the residual image. The author could instead include the needed proofs and certificates in an appendix. I do not require duplication of every companion result. I do require that the principal theorem's essential inputs receive mathematical scrutiny rather than being counted as established merely because their numerical outputs are restated.

2. **Make the theorem's dependency boundary explicit.** Add a compact imported-input statement before the geometric formulas. It should separate geometric existence and functoriality, finite smoothness and incidence assertions, the detector theorem, the detector values, and the mod-seven image. Identify the exact source/version for each and indicate which are independently replayed by the present package. This is an exposition and evidence request, not an allegation that any listed input is false.

3. **Clarify the field-degree claim and its relation to conjectures.** At the end of page 2 and in the discussion surrounding Theorem 1.1, distinguish the explicitly constructed fields F_n from minimal fields of definition of the cycles or their Griffiths classes. The proof gives [K_n:Q] = 3^n and [F_n:K_n] at most two. The sentence beginning “Accordingly” should not suggest that finite rank over each fixed number field alone proves unbounded minimal degrees. No change to the theorem's upper bound is required.

4. **Give an explicit verification scope in the README.** The “Arithmetic verification” paragraph should say which numerical assertions can be regenerated from this package and which remain imported. In particular, reproducing equation (17) from supplied rows is different from re-enumerating those rows, and both are different from proving the detector identity. This distinction matters more than the byte identity of the PDF. The supplied README is already candid about imports; a short table would make that candor operational for readers and referees.

## 6. Minor comments

- Page 1: define Z_(7) at first use for readers unfamiliar with localization notation. The choice matters because denominators are allowed while the detector remains integral at seven.
- Page 4, equation (8): explain in one sentence why the signed permutation projector selects the symmetric fifth power on cohomology.
- Page 5, equation (12): the two scaling isomorphisms are central to normalization; keep the powers in their denominators visually unambiguous in future typesetting.
- Page 6, the paragraph preceding equation (17): distinguish explicitly the order-21 generator G_R, its seven-primary projection, and the point T_1 of logarithm one. The normalization can be understood, but it currently requires careful reconstruction.
- Page 6, equation (18): adding the short arithmetic “4 times 2 equals 1 modulo seven” would make the transport from the raw detector value to the stated point transparent.
- Page 8, Lemma 3.4: displaying the three cubic factorizations would make this small, central finite calculation immediately inspectable. The values listed in this report show that this would take little space.
- Page 9, Lemma 4.2: specify the direction of the geometric identification used to read the quotient chain before discussing its quadratic descent. The present statement is correct but compressed.
- Page 11, Proposition 5.2: a brief sentence that D is normal over Q and contains every earlier F_j would make the claim about fixing every earlier conjugate easier to check.
- Page 11, final paragraph: a reference for spreading algebraic equivalence, or a sentence identifying the parameter spaces and specialization of the relevant rational equivalences, would help nonspecialists.
- References [22], [23], and [27]: provide stable version identifiers or dates sufficient to fix the cited theorem numbering. I have not independently verified bibliographic metadata.
- The AI-assistance disclosure is clear about authorial responsibility. It should not substitute for the usual mathematical and computational verification, and the manuscript does not claim that it does.

## 7. Editorial recommendation

I recommend revision with the possibility of publication after the essential companion input is assessed. If the journal requires a binary decision at this stage, I would request major revision rather than accept now. The reason is the centrality of the unreviewed geometric foundation, not a demonstrated failure of the new mathematics.

There is a promising and apparently correct paper here. The arithmetic governing the return and sibling branches checks directly. The exact 3-adic image argument is substantial, the local/global torsion distinction is handled correctly, and the conjugation argument appears to deliver the stated independent sequence once the imported input is granted. The literature discussion gives appropriate credit for the tower method and identifies the actual added scope.

If a specialist referee confirms the relevant results of [22], the remaining revisions to this manuscript are focused: clarify dependencies and verification scope, correct the field-degree inference, and ease a few compressed passages. I do not presently see a need to replace the main tower argument or weaken Theorem 1.1. Until that foundational assessment is available, however, the evidence supplied to this referee supports a conditional validation of the new argument rather than an unconditional recommendation to publish the theorem.
