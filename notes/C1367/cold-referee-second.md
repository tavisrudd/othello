**Referee report**

**Manuscript:** *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, Tavis Rudd, December 2026.

**Material reviewed:** The six-page PDF alone. I have not consulted the supplement, verification files, cited papers, or other reviews.

**PDF SHA-256:** `66ff216e871a6726159fef74923031da01dea5c850e1c6491b1b580014e68aad`

### Summary and contribution

The manuscript studies a normalized quadratic Taylor coefficient of the symmetric-cube L-function of the elliptic curve 39a1, using the primitive period and the Beilinson–Bloch height determinant of two projected Ceresa cycles from the Buhler–Schoen–Top construction at parameter \(t=5/2\).

Its principal result is explicitly conditional on geometric height identities, certified transport enclosures, validated derivative sums, and stated analytic assumptions. Under these inputs, the normalized coefficient belongs to a short interval containing exactly one positive rational of height at most \(10^8\), namely
\[
\frac{1}{638976}=\frac{1}{2^{14}\cdot3\cdot13}.
\]
The paper does not prove rational equality or central vanishing. It proves that central vanishing, if established, would have order exactly two.

The main substantive contribution is the proposed determination of absolute height normalizations independently of the L-value. The discussion of degenerating fibres and rational-frame constants addresses a consequential ambiguity in numerical regulator comparisons. The manuscript also reports a failed preregistered square-class prediction and distinguishes its subsequent correction from the original test.

### Significance and scope

This is a focused computational-arithmetic contribution to a classical example, rather than a new general leading-term theorem. Its potential interest lies in controlling cycle, period, and height normalizations sufficiently well to identify a precise rational candidate.

The bounded-rational conclusion alone is elementary once its numerical inputs are granted. Its research significance therefore depends primarily on the geometric normalization and certified computations supporting those inputs. The manuscript recognizes the limitations of the conclusion, particularly in its abstract and closing paragraph.

The unsuccessful square-class test is reported responsibly. Its correction gives useful arithmetic context, but does not constitute an independent successful prediction. The outstanding power of two and integral cycle indices remain important limitations.

### Correctness

**Under the stated numerical and geometric hypotheses, I find the principal theorem sound.** I found no contradiction in its displayed numerical bounds or its final arithmetic deductions.

Using the printed derivative, period, and determinant bounds, I independently obtain scaled quotient bounds approximately
\[
1.56500400641020565886
\quad\text{and}\quad
1.56500400641030657340.
\]
These are contained in the outward-rounded interval stated in Theorem 1.

The uniqueness argument is correct: distinct reduced fractions with denominators at most \(10^8\) differ by at least \(10^{-16}\), whereas the interval for \(q\) has width \(1.01\times10^{-19}\). The candidate lies inside the interval and satisfies the height bound.

The central-order implication is also correct. Evenness of the completed function, together with its regular nonzero completion factor at the centre, gives the required vanishing of the first derivative if the central value vanishes. Positivity of the second derivative then establishes order exactly two.

The integer-isolation argument at the mixed cusp is logically satisfactory given its stated logarithmic enclosure and degree bound. The displayed integers are coprime, and the claimed inequality \(s>2H+3072\) holds.

Proposition 2 consistently accounts for the passage from full differences to half-differences, and its final determinant calculation follows from its input balls. The geometric identities and the certification of those balls are not independently established by my review of this PDF. That is a limitation of the material reviewed, not a counterexample to the conditional theorem.

### Exposition and organization

The manuscript is concise, has a clear overall progression, and generally keeps its conclusions proportionate to the evidence. The distinction between the quadratic coefficient and a leading coefficient is particularly valuable.

Section 3 is disproportionately compressed relative to its mathematical importance. It moves rapidly among divisors, rational frames, finite-place potentials, normal functions, monodromy, regularized integrals, and lattice isolation. An expert reader can understand the proposed architecture, but cannot readily distinguish all established identities from computational inputs and summarized supplementary arguments.

The numerical provenance is also distributed across several places: Table 1 prints low-precision summaries, Proposition 2 invokes higher-precision balls, Section 4 introduces the derivative enclosure, and Section 5 reports substantially greater agreement with a separate numerical calculation. A compact statement of the dependency structure would improve the paper considerably.

### Major comments

1. **State the hypotheses in a more explicit and auditable form.**
   Theorem 1 currently refers collectively to “geometric height identities and transport enclosures” and “validated native sums, local data and analytic hypotheses.” Proposition 2 in turn invokes the full regular-transport enclosures of the supplement. This is enough to understand the conditional structure, but leaves the precise imported data scattered.

   I suggest a compact numbered list identifying the exact geometric identities, numerical enclosures, and analytic assumptions used. Distinguish assumptions from results established within the article. This would strengthen the theorem’s presentation without changing its scope or demanding an unconditional result.

2. **Clarify the role and status of the geometric derivation.**
   Section 3 contains the paper’s most interesting mathematics, but some consequential steps receive only a sentence: the monodromy and denominator-bound determination of the normal-function differential, the six-edge computation giving \(-576\), and the disappearance of finite contributions in the target normalization.

   A journal reader needs a clearer indication of which of these are proved in the supplement and which are independent inputs to the present theorem. The manuscript should also identify the applicable supplementary results precisely, rather than referring collectively to local charts and integration estimates. I am not asking that the supplementary proofs be duplicated.

3. **Make the numerical precision hierarchy unmistakable.**
   The \(10^{-20}\) potential errors printed in Table 1 are not sufficient to recover the \(5.3\times10^{-34}\) determinant error. The text does say that full input balls are used, so this is not an inconsistency. Nevertheless, the reader should be told explicitly that the displayed table is a rounded summary and should be given an unambiguous locator for the higher-precision inputs.

   Likewise, the substantially stronger agreement reported in Section 5 relies on treating the separate PARI value numerically. The existing qualification is good; maintain that distinction prominently.

4. **Explain the advance over the existing numerical example more directly.**
   The introduction notes prior independence results, and Section 4 notes the earlier approximate second derivative and empirical order two. A short statement of what this paper adds would help establish journal-level significance: in particular, which normalization ambiguity is resolved and what new arithmetic comparison becomes possible. This is more important than emphasizing the number of matching digits.

### Minor comments

- The title’s “leading-term” wording is understandable, but the abstract’s central-vanishing qualification is essential and should be retained.
- Give a short explanation of the “integral coefficient denominator bound of 1536,” including what coefficients it bounds and why that bound permits isolation.
- The transition from neutral finite normalization to the nonzero rational-frame corrections could use a sentence explaining that these concern different choices of frame.
- In the mixed-cusp argument, explicitly write \(J=n\log 2+k\log 7\), or its enclosed counterpart, immediately before the integer-isolation step. This would make the deduction easier to follow.
- Explain briefly how the ordinary second derivative is recovered from the smoothed completed moments. The present text reports the procedure without displaying the relationship.
- The registration narrative appropriately discloses knowledge of earlier provisional frames. Avoid interpreting registration as establishing the statistical significance of the match; it primarily documents the stated search rule and chronology.
- Retain the clear statement that neither the denominator-height cutoff nor the final power of two has yet been derived from an integral index theorem.

### Editorial recommendation

**Major revision, with a positive assessment of the conditional theorem.**

I do not identify a mathematical error in the theorem under its stated numerical and geometric hypotheses. The quotient calculation, bounded-rational uniqueness, integer isolation, and conditional order-of-vanishing conclusion withstand examination.

My reservation concerns the presentation of the actual research contribution: the difficult geometric normalization and certified computational inputs are compressed and only partly specified in the PDF. A revision should make the hypothesis and evidence structure easier to audit and state the advance over earlier computations more directly. Independent technical assessment of the supplementary geometric and numerical work would be appropriate before unconditional editorial acceptance of the full computational claim.
