# Independent referee report

**Manuscript:** Tavis Rudd, *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, December 2026, nine-page PDF.

**Material reviewed:** The complete supplied PDF and its accompanying README only. I did not consult the cited literature, the linked supplement, software, certificates, repository, or other reports. Page references below are to the printed PDF pages. My assessment of the literature concerns the manuscript's stated positioning and bibliographic apparatus; it does not authenticate the external sources or their quoted theorem statements.

**PDF SHA-256:** `af732dfed677bdb0a6ce22d377dd7e3bcd277c3410bb7231b6eaaab7acfe0f3e`

**Recommendation:** Major revision before a decision on publication. The stated interval comparison is internally consistent and potentially interesting, but the submitted pair of documents does not make the principal original height calculation and derivative certification assessable. A stronger numerical precision claim also needs correction or explicitly different inputs.

## 1. Summary and contribution

The paper studies the symmetric cube of the elliptic curve

\[
E:y^2+xy=x^3+x^2+x
\]

at the Buhler–Schoen–Top parameter \(t=5/2\). It defines two projected algebraic cycles on \(E^3\), carefully distinguishing their half-difference normalization from the normalization of the older correspondence. It proposes an independent absolute height calculation, using transported complex potentials and finite-place corrections fixed at degenerating fibres. The resulting positive height matrix has determinant approximately \(28850.69503841322385966\). With a primitive period approximately \(50.33566216074022234079\), the paper combines this with an asserted certified enclosure for \(L''(\operatorname{Sym}^3 E,2)\).

The main result is a finite-precision statement: the interval for

\[
q=\frac{L''(2)}{2\Omega R}
\]

contains \(1/638976\), and contains no other positive rational whose reduced numerator and denominator are at most \(10^8\). The certified relative discrepancy is at most about \(3.3\times10^{-14}\). The manuscript additionally reports much closer agreement with a separate numerical PARI derivative and notes a conditional compatibility with a Bloch–Kato square-class constraint away from 2 and 3.

The potentially substantial contribution is the absolute height computation and, particularly, the independent determination of rational-frame corrections. The small rational found afterwards is an attractive consequence. Neither exact rational equality, central vanishing, nor the leading-term conjecture is proved. The paper mostly acknowledges these limits correctly. The bounded-rational conclusion is an elementary consequence of the enclosures, not an independent arithmetic explanation of the denominator.

## 2. Significance, scope, and literature

An independently normalized height determinant for two explicit cycles in a proposed rank-two symmetric-cube example would be a useful contribution to computational arithmetic geometry. This is more informative than re-evaluating the already known approximate second derivative. The paragraph after Theorem 1, explaining why normalizing a rational function at a complex fibre does not determine its orders at finite places, identifies a real mathematical obstacle and gives the reader a credible reason to care about the cusp calculation.

The significance depends strongly on the status of that calculation. If the geometric identities and interval integrations are established in an integral, refereed supplement, the work could merit publication as a focused computer-assisted comparison. If they remain assumptions or unaudited numerical inputs, the present theorem is essentially a conditional interval-arithmetic observation. The editorial decision should turn on this distinction.

The related-work paragraph on page 2 is broad and generally careful in the distinctions it draws. It separates the original cycle constructions and numerical order estimates, rank-one diagonal-cycle formulas, Selmer results, height computations, and another rank-two regulator comparison. The bibliography includes precise theorem references at several important points and identifies preprints by version. These are strengths. I would not infer a missing citation merely from the closed set of review materials.

There are nevertheless two positioning issues:

1. The paragraph is a compressed catalogue. It should end with an explicit statement of the precise new result relative to Buhler–Schoen–Top and the other numerical comparisons: which absolute height computation, normalization, and certification are new, and what is not being proved about the conjecture.
2. Section 1 correctly describes the Dummigan–Watkins formula as a nonzero-central-value formula, whereas Section 5 invokes a rank-two version “in the normalization of” that reference. The extension and the integral-lattice conventions must be written down, rather than left to the reader to reconstruct from a rank-zero reference.

The bibliography is adequate in thematic breadth, but its crucial original reference [22] is an accompanying document rather than an independent published theorem. Its contents are part of the mathematical submission required for review. Likewise, the software name Ergodis on page 6 is not accompanied by a versioned implementation reference or a mathematical specification of its certificate. The README's links are useful discovery aids, but the present review cannot establish what they contain or whether their contents are fixed by the cited DOI.

## 3. Correctness and evidence boundaries

### Parts that check internally

Several important calculations are sound on the stated inputs.

- The quartic quotient equation in Section 2 is consistent with the substitution given there. At \(a=10/3\), the scaling to the completed-square form of the stated minimal model also checks.
- Scaling each of two cycles by six scales every height-matrix entry by 36 and its determinant by \(36^2=6^4\). The manuscript and README use this consistently.
- Substitution of the displayed potentials and logarithmic corrections into Proposition 2 reproduces the reported approximate matrix entries and determinant. The division by four for two half-differences is consistent across the displayed formulas. The geometric justification of the reciprocal isogeny factor is a separate issue from this arithmetic check.
- The period calculation through the two-isogenous curve is coherent: the quotient cubic has roots \(13/4,0,-3/4\), and the indicated connected-real-locus lattice gives the displayed real and imaginary eigenperiods. Independent numerical evaluation of the elliptic integrals reproduces the stated period enclosure.
- The mixed-cusp integer-isolation argument on page 5 is valid provided its degree bound, integrality statements, and enclosed logarithm are available. With the printed integers, \(H=29,686,813,949,952\), \(2H+3072=59,373,627,902,976<s\), and \(\gcd(p,s)=1\). The first term in the displayed separation inequality is approximately 0.009461933, consistent with the claimed bound 0.010. The remaining term is not provided numerically in the paper. Once the inequality holds, the integer has absolute value below one, and coprimality together with \(|k-3072|<s\) does force \(n=0,k=3072\).
- Dividing the stated derivative interval by the stated positive period and determinant intervals gives, before outward rounding,
  \[
  1.5650040064102056588\ldots\le 10^6q
  \le1.5650040064103065734\ldots.
  \]
  These lie inside the printed endpoints. The relative discrepancy from \(1/638976\) is bounded by approximately \(3.243\times10^{-14}\).
- The rational-isolation proof is correct. Distinct reduced fractions with denominators at most \(10^8\) differ by at least \(10^{-16}\), while the interval width is about \(1.01\times10^{-19}\). Containment of the proposed rational then proves uniqueness. No exhaustive enumeration is required.
- The final conditional assertion of Theorem 1 is correct: if \(L(2)=0\), evenness of the completed function gives \(L'(2)=0\), since the completion factor is regular and nonzero at 2. The strictly positive second derivative then gives exact order two. It would be incorrect to infer central vanishing from this, and the paper does not do so.
- The arithmetic identity in Section 5 is correct: dividing \(1/638976\) by \(12/(9\cdot13)\) gives \(2^{-16}\).

These checks validate the internal arithmetic and several structural steps. They do not certify the height identities, numerical input balls, or derivative enclosure.

### The principal mathematical work is not supplied in an assessable form

Section 3 explicitly treats the geometric identities and full transport balls of [22] as inputs. Proposition 2 then proves an arithmetic consequence of them. Theorem 1 similarly takes the “validated native sums, local data and analytic hypotheses” as inputs. This conditional architecture is legitimate, but it matters that the abstract and README lede read as completed certification of both the height and derivative.

The supplied PDF does not contain the local charts, rational functions or adequate defining data, integration kernels and error bounds, or a proof of the lattice restriction used to recover the normal-function differential. It gives a useful overview of those ingredients. An overview cannot establish the numerical height result that supplies the novelty of the paper. This is a request for the underlying proof and certificates, not a finding that the asserted height is false.

The analytic side has the same limitation. Page 6 states a conductor, gamma factors, local factors, cutoff, moment conversion, and independent trace check. These are useful specifications. It does not state the smoothed-sum formula, smoothing parameters, explicit tail inequalities, coefficient bounds, interval precision, or a certificate-checking theorem. The correctness of the product-rule conversion does not validate the moments to which it is applied.

### A demonstrable precision mismatch in the secondary comparison

Section 5, pages 6–7, says that substituting the “printed 100-digit PARI derivative” and propagating the height and period intervals gives absolute agreement within \(2.3\times10^{-44}\). The README repeats this figure. That precision does not follow from the intervals printed in the paper.

The displayed period interval has width \(10^{-23}\). Even with the derivative and determinant fixed exactly, propagation of that period interval alone produces a \(q\)-interval of width approximately

\[
\frac{q}{\Omega}\,10^{-23}=3.1091\times10^{-31}.
\]

Thus those interval inputs cannot imply the stated \(10^{-44}\)-scale bound. In addition, the radius \(5.3\times10^{-34}\) in Proposition 2 alone propagates to a ratio radius of approximately \(2.875\times10^{-44}\), already larger than the claimed absolute bound.

The displayed PARI value itself has 35 significant digits followed by an ellipsis, not 100 printed digits. If the displayed finite decimal is treated as the numerical input, using the elliptic-integral period and the center of the determinant enclosure gives discrepancy approximately \(2.349\times10^{-42}\). The ellipsis may conceal the additional digits needed for the intended comparison, so this is not a disproof of agreement for the full numerical output. It demonstrates that the stated conclusion uses more information than is printed.

The correction is concrete: provide the actual derivative digits, the tighter period and determinant balls used for this separate calculation, and the resulting interval for the discrepancy. Alternatively, reduce or remove the precision claim. A 100-digit working precision is not itself an accuracy guarantee. The paper already distinguishes this numerical experiment from its certified theorem; that distinction should remain after the numerical inputs are repaired.

## 4. Exposition and organization

The manuscript is compact and readable for its intended audience. The introduction reaches the central comparison promptly. The choice to define \(q\), the period convention, and rational height before stating the theorem is effective. The explicit discussion of the Taylor coefficient without presupposing central vanishing is particularly good. Section 3's division into geometric, integration, and analytic inputs is also valuable and should become the organizing principle of the proof package.

The strongest explanatory passages are the account of the normalization obstacle after Theorem 1, the separation of conditional vanishing from the second-derivative bound, and the honest statement in Section 5 that the search-height cutoff is a choice rather than an integral-index theorem. Table 1 and the three matrix-entry formulas offer a useful compact overview of the calculation.

The main friction is that the exposition becomes most compressed precisely where the new mathematics begins. Page 4 moves from algebraic triviality to a global rational function, a Fourier height identity, finite tropical cancellation, a normal-function differential, a coefficient lattice, a residue normalization, and a pairing sign in little more than a page. The explanation is suggestive, but the reader cannot tell which steps are established lemmas, which are applications of cited results, and which depend on computer-assisted checks.

The abstract and README lede are effective statements of the intended outcome, but should qualify the status of the external inputs as clearly as Theorem 1 does. If the supplement is incorporated and verified as part of the article, unconditional wording can be retained. Otherwise “from certified enclosures of both, we prove” overstates what the present self-contained document establishes. Also, “rank-two parameter” could be misunderstood as a theorem about analytic rank; “the parameter at which Buhler–Schoen–Top construct two independent cycles” is longer but unambiguous.

The README is helpful about reproduction entry points and unusually useful in saying that the geometric identifications and validated derivative computation are inputs to the comparison. It should place this evidence boundary closer to the lede. The reproduction section should also explain what each advertised command verifies: arithmetic on supplied enclosures, validation of those enclosures, or regeneration of the geometric input data. A byte-identical PDF rebuild has a different purpose from a mathematical certificate check.

## 5. Major comments requiring revision

1. **Make the original height calculation part of the refereed mathematical submission.** Sections 3 and Proposition 2, pages 3–5, require [22] for their substantive content. Supply an immutable supplement with numbered statements, or move the essential lemmas into the paper. In particular, establish the projected-cycle pairing constant and sign; the finite-place cancellations and rational-frame corrections; the degree and denominator bounds underlying recovery of \(g(a)\); and the cusp separation bounds. Give pinpoint theorem or lemma references instead of references to a range of prose headings. Full transport-ball centers and radii are necessary to reproduce Proposition 2 at its claimed precision.

2. **Specify and justify the derivative certification.** Section 4, page 6, needs a precise mathematical statement describing what the native verifier certifies, with the smoothed formula, truncation and rounding bounds, and the relationship of the local-data check to the resulting interval. Separate the established analytic theorems from computational assumptions. An independent PARI approximation is valuable corroboration but does not establish a rigorous enclosure. Include a fixed software/certificate identifier in the submission.

3. **Repair the \(2.3\times10^{-44}\) claim and its input references.** The explicit numerical mismatch above affects Section 5 and the README. It does not affect the thirteen-digit theorem. State the actual full numerical input and sufficiently narrow height and period enclosures, or weaken the claim to what the published data support. Replace the inaccurate reference to a “printed 100-digit” derivative.

4. **State the exact conjectural square-class argument.** Section 5, page 7, should display the rank-two leading-term formula being used and explain how the rationally defined cycle basis relates to an integral lattice. Identify the hypotheses that make the remaining factors squares away from 2 and 3. Explain the factor \(12/3^2\), not merely the valuation at 13. The off-\(\{2,3\}\) criterion needs less normalization information than the displayed residual \(2^{-16}\); distinguish those claims. The current discussion proves the elementary quotient identity but does not expose enough of the conjectural framework to assess its arithmetic meaning.

5. **Align the advertised result with the status of its inputs.** Theorem 1 is explicitly conditional on geometric and computational input statements; the abstract and README should reflect the same status until those statements are proved in the refereed submission. Explain exactly which parts of the height construction are independent of \(L''(2)\), including the selection of the family frames and integer lattice candidates. The present account suggests independence but does not supply the underlying reconstruction evidence.

These are requests for justification and presentation except for the demonstrated mismatch between the printed precision inputs and the stronger agreement claim. I have not established a contradiction in the main geometric construction or the principal interval theorem.

## 6. Minor comments

- **Page 1, definition of the cycle group:** Specify the intended equivalence relation and coefficient field when stating the rank prediction for homologically trivial cycles. The subsequent use of rational Chow groups makes the likely meaning clear, but the opening assertion should stand on its own.
- **Page 3, correspondence comparison:** The argument that the geometric symmetric cube of the odd elliptic motive vanishes needs a precise reference or a short explanation of the sign convention. This is an important normalization step, not merely notation.
- **Page 4, “all finite entries vanish”:** Say explicitly that this refers to the target normalization and not to the final global height contributions. Table 1 contains nonzero logarithmic corrections, so a reader can otherwise take the earlier assertion too literally.
- **Page 4, coefficient reconstruction:** State the actual coefficient enclosures, or refer to a numbered certificate statement, alongside the denominator lattice \(1536^{-1}\mathbb Z\). Ratios, an allowed denominator, and a residue normalization play different roles.
- **Page 5, mixed-cusp separation:** Include an explicit bound for \(|J-3072\log7|\). This would make the impressive integer-isolation step independently checkable once the integral enclosure is accepted.
- **Page 6, period enclosure:** The positive-series tail explanation is useful. Give the truncation lengths and the enclosure used for \(\pi\), or point to an exact proposition containing them.
- **Page 6, derivative conversion:** The displayed product rule is correct. It would help to mention briefly that evenness applies to \(\Lambda\), so it does not by itself permit setting the ordinary \(L'(2)\) to zero without knowing \(L(2)=0\).
- **README, “The search covered every reduced positive fraction”:** Prefer “The interval contains exactly one such fraction.” The paper proves coverage analytically through a separation bound; the present language can suggest exhaustive numerical enumeration.
- **Page 7, negative Tamagawa exponent:** Explain that this is the normalized motivic local factor in the cited convention. A reader accustomed to integer elliptic-curve Tamagawa numbers may otherwise regard a negative exponent as an error.
- **Reference [24]:** Capitalize “Fano.” More generally, identify the archival version of [22] with the same care used for the versioned arXiv references.

## 7. Editorial recommendation

I recommend **major revision**, with the mathematical supplement and computational certification included in the next submission and reviewed as substantive parts of the work. The paper has a focused target, a potentially valuable independent height computation, sensible normalization bookkeeping, and a correct conditional interval-arithmetic conclusion. Its explicit refusal to claim exact equality or established central vanishing is appropriate.

I cannot recommend acceptance on the supplied PDF and README because the main original mathematics is represented by a sketch and references to unavailable accompanying material, while the derivative certification is asserted without an assessable error analysis. The separate forty-fourth-decimal agreement claim also exceeds the information in the printed input intervals. None of these observations disproves the principal proposed comparison. They identify exactly what must be supplied or corrected for a journal to judge its strongest claim: that both sides have been independently and rigorously enclosed in the stated arithmetic normalization.
