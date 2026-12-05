# Referee report: *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*

## Material reviewed and recommendation

This is an independent review of the 103-page December 2026 manuscript PDF with SHA-256 `641cc479f0099af40934686665d62997b0851e24d38cf2b52e8cc806f4d3cb27`. Page references below are to its printed pages. My sole mathematical source was that PDF. I did not consult the TeX, computational supplement, referenced papers, other reviews, or drafting history. I checked several small exact calculations from the displayed data, as specified below; I did not independently regenerate the large computations.

**Recommendation: minor revision, with a separate computational verification required before final acceptance.** The manuscript presents a substantial finite-height calculation and a carefully qualified numerical comparison. I find no demonstrated mathematical defect in the weighted diagonal specializations or in their conversion to the stated relative Tate means. In particular, I do not find a missing marking factor, an omitted isogeny multiplicity, or an inference of an absolute scalar from tropical walls alone. The remaining diagonal assumptions are substantive, but they are stated as assumptions rather than used covertly as proved results.

This recommendation concerns publication with the present conditional scope. It does not endorse an unconditional evaluation of the diagonal heights, rationality of the leading-term quotient, or the exact leading-term conjecture. Nor does this PDF-only review constitute validation of the archived computer-assisted evidence. If the journal requires that evidence to be independently executed by the mathematical referee, that part of the review remains outstanding.

## Summary and contribution

The paper studies two explicitly described Fano-surface cycles on the fifth power of the elliptic curve (y^2=x^3-x^2-77x+289). A signed permutation projector selects the symmetric fifth power. Theorem 1.1, together with Section 2, expresses the absolute height matrix as normalized complex Haar logarithmic means plus a finite matrix having the single nonzero entry ((496/45)\log 11) in the second diagonal position. The contribution at two vanishes after the specified rational normalization.

The finite calculation combines proper pushforwards of marked surfaces, local Fano-scheme charts, lattice degrees on fixed-radius tori, marked offsets, and a signed wall enumeration. These ingredients matter independently: a set-theoretic tropical image would not determine the answer. The paper gives a local multiplicity argument and enough small examples to make the normalization understandable.

Section 5 develops a second, much larger construction using normal functions and continuation. The mixed height is identified with a primitive rational family frame and receives the explicit correction (144\log 11). The diagonal continuation is linked to the named arithmetic frames only under G3(a)–(c). Under those assumptions, Proposition 5.36 encloses the determinant near (128422088.586074980635\ldots). Section 6 independently encloses the normalized analytic coefficient, and the two calculations agree with the candidate quotient (1/(2^{13}11^3)) to the reported precision.

Section 7 supplies a separate arithmetic criterion, including the cycle-index divisibility (180\mid I), the factor (c_{11}=1620/1331), and the unresolved dyadic volume and global indices. Section 8 distinguishes bounded recognition from rational identification. Section 3 develops a potentially independent source-Jacobian calculation, but its theta normalization and elliptic correction are not yet evaluated. Section 9 gives further Selmer lower bounds and expressly uncertified numerical observations on other fibres.

## Significance and scope

An explicit rank-two calculation involving codimension-three cycles and a symmetric fifth-power motive is of clear interest. The most convincing contribution is the integration of geometric multiplicities and arithmetic normalizations into a computable finite-height formula. The resulting conditional numerical agreement is striking, but its importance should be assessed together with the unproved diagonal comparison, rather than treating the number of matching digits as a substitute for that comparison.

The paper also contains useful methodological points: the fixed-radius degree argument includes inseparability and coincident images; the full marked trace is maintained through specialization; and the arithmetic comparison at eleven separates the shape of a valuation profile from its constant. These are more valuable than the numerical coincidence by itself.

I have not independently verified the priority statements on page 2. Within the manuscript's own account of earlier work, the distinction between cycle heights at the central point, extension heights without exhibited cycles, and higher-Chow regulators at noncentral points is clear. A literature-priority judgment would require a separate review of those references.

## Correctness assessment

### The finite height and full-marking normalization

Proposition 2.1 (pages 4–5) explains the factor (-1/(2|G|)=-1/7680), including the projector, symmetrization, and probability measure. Lemma 2.3 (pages 5–6) derives the factor of two in each projected full trace and explicitly warns that a global equality of projected heights does not identify local scalar frames. That warning is mathematically appropriate and is respected later.

The dyadic argument of Lemma 2.4 (pages 6–7) works with weighted specializations, not merely their supports: inertia makes the special signed cycle vanish; the residue of a vertically normalized principal function is constant; and the tame action forces divisibility of the cover order. Formula (4) then sets the dyadic valuation to zero. This is a different normalization issue from the remaining G3(b) comparison of a family frame on an entire dyadic disk.

At eleven, Lemma 2.5 (pages 7–9) gives a concrete algebraic reason for the lattice multiplicity: a small perturbation of a torus monomial map remains finite free, and a determinant presentation produces the initial divisor with its scheme-theoretic exponent. Its use in the wall calculation retains coincident sheets and the signs of poles. The actual charts and the degree calibration in Lemma 2.6 and Section 2.5 (pages 10–14) provide the connection to the Fano surfaces.

I checked the worked crossing on page 15 directly. The displayed point gives (b+Ay=(-2/3,-2/3,-2/3,0,0)); the signed maximal minors are ((0,-64,-32,32,32)), with greatest common divisor 32; and (\det[A,-v]=96). The normal pairing has absolute value three, so the zero-wall term is (-128), becoming (+128) after the stated character. This is consistent with the paper's sign convention.

I also checked the arithmetic conversion on pages 15–16:

\[
\sum_{k=1}^5 2^kU_k=329121792,
\qquad
\frac{329121792}{4\cdot243}=\frac{1015808}{3}.
\]

The four marking pairs, the two symmetrizing terms, and the degree-32 abscissa norm then give the full symmetrized valuation mean (253952/3). Division by 7680 gives (496/45). The logarithmic sign in Proposition 2.8 agrees with this conversion. These checks verify the arithmetic of the printed aggregate, not the underlying enumeration that produced all five (U_k).

### Multiplicative diagonal specializations and signed walls

Proposition 5.25 (pages 68–69) specifies four different weighted pictures. They should not be conflated:

| Cusp and star | Period (n) | Edge length (q) | Number of squares | Local weight per square |
| --- | ---: | ---: | ---: | ---: |
| (z=0, A) | 6 | 6 | 15 | 36 |
| (z=0, B) | 6 | 2 | 45 | 4 |
| (z=\infty, A) | 2 | 2 | 45 | 4 |
| (z=\infty, B) | 2 | 2 | 15 | 4 |

All four values satisfy the printed calibration (n^2d=q^4\det G_2). The argument also explains why the full-period cases are subtori through zero, whereas the partial reciprocal squares at zero retain their marked offsets. The second marking has the same weighted image because changing the sign of the marking does not change target radii. Products of full traces therefore contain four ordered marking pairs.

Proposition 5.26 (pages 69–70) gives the appropriate multiplicity formula for a box and its period translates. In the full-period case (M=nD), its weight (n^4I_D^2) has two distinct factors: (n^4I_D) is the local monomial degree, while (I_D) counts the wrapping preimages. Thus the square of the index is justified; it is not an accidental double counting. The argument applies signs after counting effective sheets and adds coincident contributions.

The inversion pairing makes the direct diagonal profile constant at both cusps and the reciprocal diagonal constant at infinity. The exceptional reciprocal profile at zero is transported from the finite calculation with all offsets retained. Consequently the identity-relative means in unmarked base units are respectively zero, zero, zero, and (253952/3). These are relative means. The last sentence of the proof correctly says that this calculation leaves the vertical order free.

### Potentially good diagonal specializations

Proposition 5.29 (pages 71–73) addresses arbitrary arithmetic traits at the stated primes, not just the characteristic-zero central fibre. It supplies integral secant charts, a fixed based translation, and an ample-degree exhaustion. The claim of weight one is supported by a separate degree argument: a nontrivial kernel stabilizing (W_2(C)) would stabilize its sum, a principal theta divisor. The treatment of a possible connected kernel at three is necessary and is present. The final Vélu map is shown to be étale at three, so this case is not silently handled by geometric points alone.

Proposition 5.30 (pages 73–75) similarly distinguishes the principal-Jacobian cycle from its root and Vélu images. The principal special cycle consists of ten products with coefficient one; each root-star restriction has degree one; each Vélu restriction has degree nine. Coincident images are explicitly to be added. The support lemma and Chow-form argument provide a reason for the arithmetic limit to agree with specialization along the central divisor on every allowed trait. Thus complex degeneration alone is not being used as an arithmetic specialization theorem.

I checked the small matrix ingredient printed on page 66 and used on pages 74–75. With the prescribed row deletion and column interchange, its Eisenstein matrix satisfies (B^\dagger B=6I-J). The five partner columns in the degree argument are distinct (zero-based indices (4,3,1,0,2)). This verifies the displayed unit-minor mechanism for the root embedding; it does not independently identify the generic geometric kernel with the stated torsion kernel.

Proposition 5.31 (page 75) then cancels the full weighted trace under the order-two good inertia action. Proper pushforward and product specialization retain the weights before the projector is applied. The residue-constant argument gives divisibility of the ordinary function's cover order by the cover index. This supports the construction of the rational finite-order-zero frame and of its rational type-II residue. The prime ranges are significant: the proved type-II statement starts at five, and the unresolved dyadic and ternary comparisons are not covered by it.

### Relative means at both cusps and the remaining absolute constant

Lemmas 5.33–5.34 and Proposition 5.35 (pages 77–81) contain the key comparison. Equal signed tropical walls first make the difference of two profiles affine, and periodicity makes it constant. The identity-vertex avoidance argument is then used to write the function locally as (11^{a_{11}}s^b\) times a unit. This fixes the difference as (2a_{11}) in marking units. The separate chordal argument on pages 75–76 gives (a_{11}=0).

The common node charts, the extension over the smooth open, and the treatment of the intrinsic principal divisor on page 80 are important. They explain why the arithmetic specialization has the same signed divisor with mapping degrees, rather than merely the same set of walls. Lemma 5.34 supplies the dimension bound at the identity torus for arbitrary incident traits. Subject to the cited logarithmic extension results, I find a coherent argument for equality of the relative profiles at both cusps.

The absolute mean at infinity is a separate step. Page 81 invokes G3(a) for the coefficient 82080, and the paragraph immediately following the scalar calculation repeats that dependence. I checked

\[
\frac{2\cdot537477120}{243}=4423680,
\qquad
-7680\left(\frac{82080}{243}+\frac{496}{45}\right)=-2678784.
\]

These are the BB exponents in Proposition 5.24. The first uses the conditional type-II constant and ternary comparison; the second uses the conditional absolute cusp coefficient as well as the proved relative Tate comparison. Neither should be promoted to an unconditional scalar calculation.

### Numerical continuation and arithmetic comparison

The source-isolation argument in Comparison 1 and Section 5.2 (pages 32–36 and 83–84) distinguishes existence of an exact geometric solution from a small residual in a numerical fit. The integral denominator and geometric branch values are supplied before numerical isolation. This avoids an otherwise serious circularity. The interval recurrence and error propagation are described on page 86, but their complete finite execution is outside this review.

Proposition 5.36 (pages 86–87) separates the mixed entry from the conditional diagonal entries. Proposition 6.1 (pages 87–89) likewise separates an analytic enclosure from the conditional division by the regulator. The tighter enclosure additionally imports central vanishing. I have not recomputed the millions of Dirichlet coefficients or the outward-rounded continuation balls.

The arithmetic criterion in Proposition 7.3 (page 95) is not represented as a consequence of real numerical agreement. Its hypotheses include finite realizations, the named motivic bases, nondegeneracy, and finite indices and groups. The text leaves the dyadic volume and global data undetermined. The recognition discussion on pages 96–99 correctly states that proximity to (q_0) does not isolate it without a denominator bound and that the coverage estimate assigns no probability to the conjecture.

## Major comments

These are the principal matters for editorial attention; they are not allegations of disproved statements.

1. **Give the weighted specialization argument a compact, self-contained synopsis.** Comparison 3, especially Propositions 5.25–5.31 and 5.35 (pages 68–81), now contains the needed distinctions, but they are spread over fourteen pages and depend on constructions much earlier in Section 5. A single table should list the principal cycle, root-image degree, Vélu-image degree, marking multiplicity, and resulting relative mean. It should explicitly distinguish a component's coefficient from the generic degree of the map onto its image. This is an exposition request: the present text already supplies arguments for those quantities.

2. **Describe G3(a) as a substantive analytic-geometric comparison.** Table 1 (page 3), G3(a) (page 25), and Proposition 5.24 (page 68) do state the condition. Nevertheless, phrases such as “diagonal frame specializations” can make the remaining work sound like an elementary scalar choice. G3(a) identifies an absolute Haar height with a continued potential and fixes its logarithmic coefficient at infinity. That is a material theorem still needed for the numerical determinant to become unconditional. A short sentence in the abstract or introduction should say this directly. G3(b) and G3(c) should remain separate support assumptions on the entire specified arithmetic regions, including the named endpoints.

3. **Retain the distinction between a relative Tate result and an absolute height result in every summary.** Proposition 5.35 proves the profile comparison; the use of 82080 on page 81 is conditional. Table 2 (page 82) would benefit from explicitly attaching G3(a) to that coefficient and G3(c) to the ternary interpolation. There is no missing constant in the proof as written, but a compressed summary could easily erase this distinction.

4. **Arrange an independent review of the archived calculations at the exact manifest identified on page 97.** The PDF gives a useful division between lightweight checks, regeneration, and shared geometric inputs in Table 3 (page 98). This is good practice. Still, the full offset witnesses, wall tables, selected rank minors, continuation balls, and exponent-separation lattice are not all printed. I could verify the worked crossing and several exact conversions, but not Theorem 1.1's complete enumeration or Proposition 5.36's final enclosure. A second counter on the same marked squares checks the counting implementation; it does not independently verify the geometry that produced those squares. The paper itself acknowledges that distinction, and the final verification record should preserve it.

5. **State the level of explicitness of the diagonal exponent bound more precisely.** Lemma 5.32 (page 76) supplies a numerical degree bound, a coefficient bound, the support set, and the shape of the integer-lattice test. Its graph equations, coefficient-growth calculation, rounded logarithms, and certificate matrices require the supplement. The inputs are mathematically identified, but the full bound and exclusion are not independently executable from that page alone. Add direct, stable pointers for the specific bound calculation and lattice certificate, as is already done for several other calculations. This is a reproducibility issue, not evidence that the bound is false.

## Exposition and organization

The main theorem is stated promptly, and Table 1 is particularly useful. The finite-place discussion is relatively well organized and includes genuinely informative examples. The full paper, however, is unusually demanding to navigate: Section 5 occupies most of the manuscript, contains 36 propositions and lemmas, and combines several different kinds of argument without enough intermediate structure.

I recommend dividing Section 5 into named subsections for the source class, exceptional mixed comparison, primitive mixed frame, diagonal comparisons, and numerical continuation. The existing “Comparison” headings already suggest this organization. A dependency diagram or short proposition map would help readers distinguish mathematical input, finite certification, and remaining assumptions.

Section 3 is substantial and independent of the transport argument. Its opening status table (page 16) usefully says what remains unevaluated. An appendix or a clearly separated secondary section might make the main line easier to follow. Its results should not be advertised as an independent numerical verification of Section 5 until the common theta scale and elliptic correction have actually been evaluated.

The large exact constants are easier to assess when attached to their function: wall degree, scalar order, or height coefficient. Some paragraphs currently require the reader to reconstruct that role from earlier notation. The paper should keep the ordinary rational AA frame and the rational-tensor BB frame visibly distinct, especially when using integrality arguments.

## Minor comments

1. On page 25, the labels G2.1–2 and G2.3 are used within the status description, while the surrounding text mainly uses proposition numbers. Either define these sublabels explicitly or replace them with the proposition references alone.

2. In Proposition 5.26 (pages 69–70), add a one-line reminder that the mean (253952/3) is the valuation mean of the full symmetrized rational function, not the one-pair signed abscissa mean (1015808/3). The distinction is explained in Section 2 but is far away.

3. On page 75, where the type-II degree becomes nine, write the factor as the degree of multiplication by (1-\zeta) on each of two factors. The current argument gives this, but an explicit (3\cdot3) would make the role of inseparable length and specialization easier to track.

4. Section 5.2's diagonal paragraph (pages 85–86) uses “infinity” in the (u)-coordinate for the chordal anchor, while Comparison 3 discusses the Tate cusp (z=\infty). Add the corresponding (z)-values at the first occurrences. Confusing these two infinities would misidentify the remaining normalization.

5. The exponent bounds in Lemma 5.32 (page 76) and the exact finite search in Section 8 serve different purposes. The former isolates a known rational frame constant under G3(a); the latter does not establish rationality of (q). A brief cross-reference would emphasize this useful distinction.

6. The worked numerical claims in Section 9 (page 99) are explicitly uncertified and are not used in the main results. Keep that qualification prominent if the surrounding discussion is shortened.

## Editorial conclusion

The requested weighted diagonal audit is favorable. The text contains substantive arguments for the multiplicative weights and wraps, the chordal and type-II mapping multiplicities, the full-marking specialization, and the identity-relative means at both cusps. The small printed calculations I checked agree with the claimed constants. I found no specific proof defect in these steps.

The remaining diagonal comparison is still conditional, and the manuscript says so. This does not invalidate the finite-height theorem or the independent analytic enclosure, but it limits what the numerical determinant establishes. Publication after the clarifications above would be reasonable provided that the journal accepts this scope and the archived computer-assisted calculations receive the separate verification they require.
