# Referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026, 73 pages.

**Version reviewed:** the supplied PDF, identified in the review request by SHA-256 `5b31879ad16bec0031f664700270960849df38e02947073ca0877f584ecbcddd`.

**Recommendation:** major revision and further specialist review before acceptance. The finite height calculation has a substantial mathematical contribution, and the conditional numerical comparison is striking. The manuscript distinguishes its remaining geometric hypotheses from its numerical certificates, but the exceptional-model and frame identification remains a substantial part of the mathematical problem. I would not regard this version as an unconditional evaluation of the named height determinant or as a proof of the proposed leading-term identity.

## Scope of this review

I read the complete PDF, including the references, in consecutive bounded passages. I used no other project material, previous reviews, supplementary records, or external literature, and performed no mathematical computations or program replays. The checksum above identifies the version supplied in the request; I did not independently recompute it. This is a mathematical and editorial assessment of the argument presented in the PDF. It does not certify the supplementary computations, the exact content and applicability of the cited theorems, or the manuscript's priority claims. Where the proof depends on a substantial imported result or a retained computer certificate, my assessment is correspondingly limited.

## Summary and contribution

The paper studies two homologically trivial codimension-three cycles on the fifth power of the elliptic curve 176c2. They are obtained from marked Fano surfaces, transported through elliptic quotient maps, traced, and projected to the symmetric-fifth summand. The principal finite-place result is Theorem 1.1: with an explicitly specified rational-function normalization, the finite contribution to their absolute height matrix is zero except for the second diagonal entry, which is `(496/45) log 11`. In particular, the contribution at two vanishes. The result is computer-assisted, with the geometric construction of the tropical cells separated from the finite enumeration on those cells.

The archimedean calculation continues two normal functions on a parameter line. The manuscript derives marked source derivatives, a polynomial degree and denominator bound, and a monodromy compatibility argument. Under the separately stated hypotheses G2 and G3, it identifies the resulting potentials with the arithmetic frames of the named cycles and obtains the absolute height determinant

`R = 128422088.586074980635318793783315941915482021260578917411262`,

with the stated small interval radius. An independent analytic calculation encloses `κ = L''(3)/(2Ω)`. Conditional on the height identification, the quotient `κ/R` agrees numerically with `1/(2^13 11^3)` to the precision stated in Proposition 6.1.

The arithmetic part gives small-prime divisibility of the cycle index, the local factor `c11 = 1620/1331`, torsion and dual-lattice information, and a normalized criterion for the leading-term conjecture. Under the realization and finiteness assumptions of Proposition 7.3, that criterion is

`q I^2 = (810/1331) 2^k2 J s`.

The manuscript leaves the dyadic absolute volume, the remaining global indices and group orders, and the exact identity for the real quotient unresolved. It also provides a separate source-Jacobian diagonal formula, whose numerical implementation remains incomplete, and two further fibres with independent seven-adic cycle classes.

The strongest prospective contribution is the combination of an explicit higher-codimension finite height computation with a rank-two numerical comparison for a motive that does not reduce to the usual height pairing on an abelian variety. The finite calculation is already interesting on its own. The arithmetic deductions also explain why the observed denominator is structured rather than merely a convenient rational approximation.

## Significance and appropriate scope

A successful, fully identified calculation of this kind would be important to specialists in arithmetic cycles and special values. The paper supplies substantially more than numerical evidence: it attempts to account for the polarization, projector denominator, marking trace, local multiplicities, period convention, dual lattice, and regulator index in a single example. Those are precisely the places where a high-precision match can otherwise conceal a normalization error.

The paper is nevertheless a study of one principal fibre and one family, not a general height algorithm with an established applicability theorem. Section 3 does not yet provide a completed independent numerical verification of the diagonal heights. The other fibres in Section 9 give arithmetic independence, not additional certified height comparisons. These limitations are stated in the text and should remain prominent.

The title foregrounds the finite theorem, while much of the length and much of the excitement concern the conditional archimedean comparison. This is a defensible arrangement, but the introduction should make the publication's central claim still easier to locate: an unconditional finite theorem relative to specified imported results and computer-assisted steps, followed by a conditional full-height computation and a separate arithmetic criterion. The conditional result has value without proving every outstanding Bloch–Kato prediction. Its value should be assessed as that result, rather than as a completed leading-term verification.

## Correctness and the principal proof chains

### Finite heights

Sections 2.1–2.2 give a reasonably explicit normalization chain. The reduction from Gu's pairing to one signed projector, the symmetrization by inversion, and the factor `1/(2N)` are explained rather than left implicit. The dyadic argument uses specialization of rational traces, inversion, a good twist, and tame descent of the valuation. This is a substantive argument for vanishing in the chosen frame; it is not inferred from a small numerical value.

The fixed-radius degree lemma is a useful feature. Its proof addresses freeness under a strictly small analytic perturbation, lattice indices, pushforward lengths, and multiple initial roots. The discussion following it explains how lower-dimensional strata are excluded from a generic probe and how coincident sheets contribute. Lemma 2.5 then supplies directions, scales, and translations, while Proposition 2.7 converts their signed intersections into the finite mean. The worked marked-plane lift and wall crossing help make the conventions inspectable.

I found no direct contradiction in this chain on the basis of the PDF. Its computational acceptance still requires checking the marked offsets and the full counting data, which I have not done. The two counters share the geometric cells. Agreement between them supports the enumeration, but cannot establish that those cells are the correct marked cycles. Table 3 appropriately records that distinction.

### Source identification and monodromy

Proposition 5.1 contains substantial local calculations at the chordal and cusp branches. The argument for differentiating through the singular fibre is notably more careful than simply integrating a limiting velocity: it uses stationary complex structures, bounded masses, cutoff primitives, and the smooth graphs away from the singular locus. The principal-limit and multiplicity arguments are essential here and deserve review against the cited degeneration results.

Comparison 1 does not merely fit an arbitrary forcing polynomial numerically. It gives a degree bound for the geometric source, an integral denominator bound, two marked branch values, and an exact Betti-class existence argument for the monodromy equations. The interval fit is then used to isolate coefficients in a discrete lattice. This order of logic matters. The manuscript also correctly says that the small residual of the fixed-source solve alone would not prove exact compatibility.

The filtered integral construction on pages 34–36 is a substantial mathematical assertion in its own right. Its use of an integral truncated cycle class, the relative edge quotient, the tensor-to-symmetric quotient, and the gauge eliminations must all preserve the stated lattice. I can follow the intended mechanism in the PDF, but this is one of the points at which a specialist should check the exact cited comparison theorem and its normalization. It should not be treated as a routine consequence of the later numerical fit.

### Exceptional geometry and the local-to-global identification

The manuscript makes several distinct passages in Comparison 2, and their separation is a strength.

1. Proposition 5.2 identifies ordinary first Leray classes of horizontal specializations on the smooth exceptional open.
2. Lemma 5.4 uses weights to select compactly supported Frobenius eigenlifts. The absence of the cycle eigenvalue in the local kernel and cokernel is the stated reason that the lift is determined.
3. Proposition 5.3 and Lemmas 5.5–5.6 compare closure intersections with the compact cup pairing. At the Tate ends the proof needs the actual weighted tropical cycle and componentwise restrictions, not just a rational cohomology class on the open.
4. G2.2 identifies that geometric closure pairing with the arithmetic horizontal incidence degree, including local lengths, residue degrees, and descent from the root cover.
5. Lemma 5.7 bounds the order of the primitive horizontal quotient, so a residue congruence can identify an integer order.
6. Lemma 5.8 and G2.3 compare that quotient with the norm of the continued mixed frame and finally with its scalar relative to the normalized target function.

I do not see a justified basis for collapsing these steps into a claim that the residue calculation alone computes the arithmetic mixed height. The manuscript does not do so: pages 25–26 and 42–43 explicitly retain the missing incidence and base-factor assumptions. Conversely, I do not identify a demonstrated failure of the formal cohomological comparison merely because these arithmetic assumptions remain. Conditional on the common model, the stated boundary restrictions, and the incidence identification, the intended route from compact cup to closure intersection is coherent.

The remaining issue is substantial. The base function

`hbase = Nm_a(F)/G^2`

has information that the horizontal divisor and deck norm-one identity do not determine. The example of multiplying `F` by `b(u)/b(-u)` on page 43 makes this explicit. The conclusion `hbase = ±1` uses the support statement in G2.3; the correction `144 log 11` also uses the separate restriction on the prime support of the specialized scalar. These are geometric and arithmetic normalization conditions. A more precise residue or a more precise real continuation cannot replace them.

The diagonal comparison has the same general distinction. The proof at the chordal anchor at eleven and the common Tate-profile argument are developed at length. G3 still requires uniform information about the actual marked quotient, translations, and transports on the dyadic disk and through the ternary node. Endpoint agreement alone would not supply this. The manuscript explicitly recognizes that issue on page 52. The exponent separation certificate is meaningful only after the rational constant has the asserted support and after its logarithm has been identified with the continued height.

### Analytic and arithmetic conclusions

The analytic enclosure is appropriately separate from the height hypotheses. Section 6 states the local factors, completion, quadrature bounds, period convention, and interval division. The stronger enclosure additionally imports central vanishing. I have not replayed either calculation or independently checked the imported analytic continuation theorem.

Section 7 keeps the primal and dual lattices distinct and accounts for their index in the regulator. It also states the rational realization, rank, nondegeneracy, and finiteness assumptions needed for its criterion. The local dual index at two is expressly distinguished from the undetermined absolute exponential volume. The residual arguments at three and five, and the ordinary determinant comparison at the small primes, are intricate enough to warrant a separate arithmetic specialist's verification. They are not consequences of the numerical match.

Section 8 correctly treats its coverage estimate as a property of a specified finite search under a specified logarithmic model, not as a probability that the conjecture is true. Its removal of parity assumptions at two and five is useful. The assertion that the interval contains the proposed value is also correctly distinguished from rational recognition: no denominator bound for the real quotient is supplied. These qualifications are mathematically necessary and should be preserved.

## Major comments and requested revisions

### 1. Make the exceptional-model hypothesis a fully specified mathematical object

G2.1 is an existence hypothesis for a common splitting cover and compactification with several compatibility properties. Later arguments use closure classes, adapted strata, embedded vertex stars, proper pushforwards, and degree-normalized traces on this object. Please collect the exact object and the maps in one diagram and state which choices are harmless. In particular, explain how the pairing and its normalization behave under a further ramified cover or refinement of the model. The existing statements describe the desired behavior, but a reader must assemble the model's role from several pages.

This request does not presume that G2.1 is false. It asks for a formulation strong and precise enough that another geometer could verify the hypothesis without first reverse-engineering the computation.

### 2. State the arithmetic incidence comparison independently of the residue computation

G2.2 is the principal arithmetic bridge. Its conclusion should be a standalone conditional proposition, with the source closures, probe, intersection scheme, multiplicities, excluded boundary loci, and exceptional self-intersection all named before the residue is introduced. State explicitly which parts are proved in the PDF and which are assumed. In particular, the sentence asserting that there is no additional puncture or chart contribution contains genuine mathematical content.

The present argument gives useful reasons for generic avoidance on the chosen model. It should be unmistakable that transferring this avoidance and the intersection lengths to every relevant arithmetic trait is the extra input. The congruence and degree bound that isolate `m = 17,694,720` do not independently verify that input.

### 3. Separate existence and normalization of the mixed rational frame

Please formulate explicitly the existence of a rational family function whose complex potential is the continued mixed potential in the chosen convention. Then distinguish its deck normalization, its specialization at `u = 7`, the smooth-parameter support of `hbase`, and the rational-prime support of `λAB`.

Proposition 4.1 constructs a norm-one family function with useful specializations, while Section 5.2 identifies a canonical potential using curvature, local logarithms, and an anchor. The precise passage between these constructions should be stated as a theorem or as an additional explicit clause of the hypotheses. G2.3 currently refers to “the rational deck norm-one family frame of the continued mixed potential”; this phrase should not be allowed to hide an existence or identification requirement. The manuscript's own rescaling example shows why the distinction matters.

### 4. Turn G3 into a finite list of verifiable geometric assertions

The present prose mixes proved chart arguments with assumptions about remaining charts. Please give a table indexed by prime or region, listing the source model, target model, marked transport, required uniform trait statement, and status. In the dyadic and ternary rows, specify precisely the fixed finite collection of supports and why the marked translations and polarized quotient belong to that collection on every trait under consideration.

For a conditional paper, a precise assumption may remain an assumption. It should nevertheless be possible to tell exactly what would have to be proved to remove it. The present detailed discussion is valuable, but its alternating explanatory and conditional modes make the boundary harder to audit than necessary.

### 5. Make the potential-to-frame uniqueness argument easier to verify

The source polynomial, Betti affine compatibility, Green curvature, puncture logarithms, and arithmetic scalar are different data. Please provide a compact normalization table for all punctures and both diagonals, with the cover coordinate, regular gauge, allowed logarithmic term, and additive anchor. State the extension or removability argument used when the difference of two potentials is declared harmonic on the compact base.

The manuscript gives much of this information, especially in Section 5.2, but it is scattered across the source calculations and the arithmetic comparisons. A table would make sign, cover-degree, and additive-constant mistakes substantially easier to detect. It would also show explicitly which uniqueness assertion is independent of G2/G3 and which assertion requires those hypotheses.

### 6. Arrange independent verification at the correct levels

Before acceptance, I would seek three distinct checks: the finite marked-cell computation; the exceptional and diagonal frame geometry; and the small-prime arithmetic normalization. A successful replay of `verification/check.py` is not a substitute for the latter two. The manuscript already explains the shared inputs in Table 3; the editorial verification should follow that division.

For reproducibility, keep the archived evidence version and lightweight/full regeneration distinction, and ensure that each asserted computer-assisted lemma has an unambiguous input/output specification in the published package. I have not inspected that package, so I cannot assess whether it presently meets this requirement.

## Exposition and minor comments

The paper is serious and unusually explicit about what numerical certificates establish. Tables 1–3 are helpful, as are the worked crossing, the statement that the direct theta fit is not yet identified with its algebraic section, and the warning that the zero arc does not determine the target value.

The density is nevertheless high. A reader reaches the full conditional height theorem only on page 58. An introductory dependency diagram or a short roadmap distinguishing the finite theorem, source identification, frame identification, analytic enclosure, and arithmetic criterion would materially improve the paper.

Specific suggestions are as follows.

- Give a small notation table for the several parameter coordinates, their branch covers, and the source/target elliptic models. The reuse of `W`, `G`, and `S`, together with several label orders, imposes a substantial reading cost despite the existing warnings.
- Distinguish the normalized rational-trace function, the primitive abscissa quotient, the individual diagonal frame, and a rational tensor-power frame each time a comparison begins. These objects have different scalar ambiguities.
- Explain near Theorem 1.1 that the vanishing of selected local entries is attached to the stated scalar convention; the global pairing is invariant under rational rescaling. This is explained later, but it belongs close to the theorem's first interpretation.
- In Proposition 5.13, state explicitly that the height matrix is negative definite in this convention, while its determinant is positive. The absolute determinant notation otherwise invites an unnecessary sign question.
- Move the unfinished numerical implementation of Section 3, or at least its pilot details, to a clearly marked secondary discussion. Its formula is mathematically interesting, but it is not a completed cross-check of Proposition 5.13.
- In Section 8, retain the fixed search cutoff and null-model qualifications and avoid letting the coverage number carry evidential weight beyond that stated model.
- Replace references such as “[37, §3, Proposition The three rows]” with stable proposition numbers or explicit titled statements. Several manuscript-only references also need complete version and location information for publication.
- The bibliography and novelty comparisons require an external check before publication. I have not assessed priority from the PDF alone.

## Editorial assessment

There is enough substantive mathematics here to justify continued consideration. The finite-place theorem, its explicit multiplicity accounting, the source identification strategy, and the arithmetic criterion are potentially valuable contributions. The separation of exact identities, computer-assisted isolation, conditional geometry, and open arithmetic questions is considerably better than a presentation that treats a long decimal match as a theorem.

My recommendation is major revision rather than acceptance. The main reason is not that every conjectural arithmetic group must be computed before a conditional numerical paper can be published. It is that the most consequential identification—the passage from the transported potentials and exceptional cup to the named arithmetic height frames—still rests on broad geometric and support hypotheses whose exact content should be made more modular and independently checkable. In a revised conditional paper, these hypotheses may remain explicit, but the relationship between the rational frame and the canonical continued potential must be unambiguous, and the published claim must remain conditional throughout.

If the author intends an unconditional numerical evaluation of the named height determinant, G2 and G3 must instead be proved, including the arithmetic incidence and base-factor statements. No amount of additional numerical precision would remove that requirement. The exact leading-term equality would still remain a further arithmetic problem after that geometric work. Subject to these revisions and successful specialist and computational verification, I would regard the manuscript as a plausible publication candidate in a journal receptive to detailed arithmetic geometry and computer-assisted explicit examples.
