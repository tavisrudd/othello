# Referee report: *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*

## Recommendation and scope

**Provisional recommendation: minor revision on the mathematical arguments examined in detail, followed by a separate audit of the computations before final acceptance.** I found no fatal mathematical error in the diagonal good-reduction and Tate-specialization arguments. In particular, I do not find an omitted marking factor, an omitted square-map degree, or an erroneous period-wrap factor in Propositions 5.24–5.30 and the comparison at eleven. The remaining diagonal assumptions are substantial, but the paper explicitly makes its numerical regulator comparison conditional on them. Their being open is not, by itself, a gap in the conditional propositions.

This is a fresh PDF-only report on the 103-page December 2026 draft with SHA-256

`8a12cdb139634c5faa9035f7861a6a7231dc2989c356da99d82e6af80dd9effb`.

The mathematical input was exclusively that PDF. The original file and the subsequently supplied immutable copy had this same hash. I did not consult TeX, verification files, prior reports, external literature, web sources, or drafting discussions. I read the mathematical development and references in the PDF, with detailed attention to Sections 2 and 5, especially Comparison 3. I independently recalculated several finite identities directly from displayed data, described below. I did **not** regenerate the large wall tables, interval continuations, residue certificates, integer-lattice exclusion, arithmetic rank certificates, or analytic Dirichlet-coefficient computation. Imported results were assessed for their stated role, not checked against their sources. Accordingly, this report is not certification of the full computer-assisted theorem.

Page references below are the printed PDF page numbers.

## Summary and significance

The paper studies two explicitly constructed codimension-three, homologically trivial cycles on the fifth power of the elliptic curve

\[
E: y^2=x^3-x^2-77x+289.
\]

The selected cohomological summand is the symmetric fifth power of elliptic first cohomology. The cycles originate in two marked Fano surfaces and are transported through different elliptic maps before taking full marking traces and the signed permutation projector.

The principal unconditional contribution, subject to the stated imported inputs and computer-assisted calculations, is a precisely normalized finite height matrix. A second substantial contribution identifies the mixed archimedean entry and its arithmetic frame correction. The diagonal archimedean entries, and therefore the exceptionally close numerical comparison with the central second derivative, retain three explicit geometric assumptions. The paper also derives an arithmetic leading-term criterion which keeps global saturation, dual-lattice indices, Bloch–Kato group orders, and a dyadic exponential volume separate from the real numerical evidence.

This is potentially significant work. Explicit higher-codimension height calculations on a rank-two cycle space are difficult, and the paper supplies much more than numerical agreement: it describes the multiplicities, local models, trace conventions, scalar normalization, and arithmetic obstructions needed to give that agreement a precise meaning. The separation between a numerical comparison and a proved leading-term identity is particularly valuable. I cannot independently assess the claimed priority over the literature under the PDF-only restriction; those claims should remain qualified as they currently are.

The main editorial difficulty is scale and organization. The diagonal proof is distributed among a table, several propositions, two unnumbered arguments, and a forward reference to common logarithmic charts. The resulting conditional conclusion is defensible, but unnecessarily hard to audit.

## Principal claims and their hypotheses

1. **Finite height formula: Theorem 1.1, pp. 1–3; Proposition 2.7, pp. 14–16.** With the full traces, the signed group of order 3,840, symmetrized principal divisors, probability Haar measures, and the scalar normalization of (4), the height matrix is

   \[
   H=-\frac1{7680}(r_{ij})+
   \begin{pmatrix}0&0\\0&(496/45)\log11\end{pmatrix}.
   \]

   The dyadic contribution is zero in every entry. This claim does not depend on G3. Its essential nontrivial inputs include the marked maps and polarization calibration imported from [40], the height formula imported from [21], the geometric coverage and local degrees, and the finite wall enumeration.

2. **Mixed archimedean entry: Propositions 5.15, 5.19, 5.23, and the first part of 5.33, pp. 54, 58–60, 67–68, 87.** The primitive deck-norm-one family frame is identified with the continued mixed potential, and its target scalar has absolute value \(11^{1,105,920}\). Thus the frame correction is \(144\log11\). The displayed mixed height near \(-959.7612197231000\) is asserted without G3. This conclusion uses the preceding geometric and computer-assisted source, compact-cup, and arithmetic-support arguments; it is not merely an inference from a small monodromy residual.

3. **Diagonal transport and regulator: G3, p. 25; Comparison 3, pp. 68–82; Proposition 5.33, p. 87.** These statements assume:

   - G3(a): identification of the absolute Haar height of the finite-geometric-order-zero, chordal-residue-one AA frame with the anchored diagonal continuation, including its logarithmic coefficient at infinity;
   - G3(b): the specified fixed special supports on **every** good trait of the entire dyadic disk \(v_2(z+27)\ge4\), including the anchor limits on their covers;
   - G3(c): the specified support and Gauss-order comparisons on the fine ternary chart, including the ordinary endpoints as well as its interior.

   The resulting absolute determinant is enclosed near

   \[
   R=128422088.58607498063531879378331594\ldots.
   \]

   The complete arithmetic BB correction uses \(v_3(\lambda_{BB})=4,423,680\) and \(v_{11}(\lambda_{BB})=-2,678,784\). AA has trivial target scalar in absolute value under these assumptions.

4. **Analytic quantity: Proposition 6.1, pp. 87–89.** The enclosure of \(\kappa=L''(3)/(2\Omega)\), with the stated primitive periods, is independent of height hypotheses. The stronger enclosure additionally uses imported central vanishing. The comparisons with \(Rq_0\), for \(q_0=1/(2^{13}11^3)\), depend on G3 through \(R\). The reported relative bounds are \(5.08\cdot10^{-45}\), or \(3.21\cdot10^{-49}\) with central vanishing.

5. **Arithmetic criterion: Propositions 7.1–7.3, pp. 90–95.** Under the named motivic rank-two bases and dual identification, rational finite realization comparisons, nondegenerate heights, finite index products, and finite total Bloch–Kato order, the normalized leading-term formula is equivalent to

   \[
   qI^2=\frac{810}{1331}2^{k_2}Js.
   \]

   The divisibility \(180\mid I\) has its own realization/finiteness assumptions. Exact \(q=q_0\) is an additional assertion, not a consequence of the numerical enclosure. Under exact equality and the leading-term formula, square order at five would force \(j_5=1\).

## Detailed independent mathematical checks

### 1. Finite normalization and the marking factors

The distinction between full traces and one marking pair is maintained in Section 2. The wall calculation uses one pair, whereas the height cycles use four ordered marking pairs. The abscissa norm has 32 sheets, symmetrization contributes a factor of two, and the height formula has denominator \(2|G|=7,680\). These are different operations and should not be merged conceptually.

Using the five printed values of \(U_k\) on p. 15, I independently obtain

\[
\sum_{k=1}^5 2^kU_k=329,121,792,
\qquad
\frac{329,121,792}{4\cdot243}=\frac{1,015,808}{3}.
\]

Applying the printed trace/norm conversion gives the log-mean \(-(253,952/3)\log11\), and then the height coefficient \(496/45\). There is no discrepancy in these scalar conversions.

The dyadic argument of Lemma 2.4, pp. 6–7, addresses integrality of the Gauss order rather than assuming it from rationality. The reduction-inversion cancellation, descent to the twist, and tame cubic action on a nonzero constant residue provide the missing divisibility by three. This is separate from G3(b), which concerns a family disk and cannot be replaced by a calculation on the single target fibre.

### 2. Positive Tate cycles and the four scale determinations

The table in Proposition 5.24, pp. 68–69, is consistent with the degree calculation

\[
n^2d=q^4\det G_2.
\]

For its four rows the right-hand determination of \(q^4\) is respectively \(1296,16,16,16\), giving \(q=6,2,2,2\). Thus the row weights are \(q^2=36,4,4,4\), with 15, 45, 45, and 15 squares. In particular, the two 45-square rows have different geometric behavior: the row at zero has partial squares in a circle of length six; the row at infinity has full-period squares in a circle of length two. Confusing these would destroy the cancellation argument, but the paper does not confuse them.

The degree formula correctly contains both projected area and initial-map degree. An argument using area alone would produce an incorrect square root. The primitive singleton and triple-direction pairs are saturated: distinct triples have indices in both differences, yielding a unit two-row minor. Hence the weight \(q^2\) agrees with the initial torus degree.

The use of a based smooth line to anchor the common vertex at zero is necessary. Connectedness identifies the vertex values when each edge displacement is a full period; it does not independently set that value to zero. The proof supplies the anchor. The second marking is handled by inertia fixing the target radii, so its contribution is another copy of the same weighted image, rather than a new factor inserted into each square weight.

### 3. Offsets and signs for the reciprocal partial squares

I independently enumerated the 15 matchings using the recursive ordering specified on p. 11. For all 45 unordered pairs of triples in the five-coordinate description:

- exactly two matchings cross both partitions;
- the difference of their printed offsets has a unique expression modulo six as the sum of the two triple indicators with coefficients in \(\{+2,-2\}\).

Thus the entire printed offset list is internally consistent with the matching-plane rule, not merely the example involving planes 11 and 14. This check does not verify the original marked elliptic evaluations producing the offsets; those still require the stated arithmetic computation.

For the worked crossing on p. 15, direct rational arithmetic gives

\[
b+Ay=(-2/3,-2/3,-2/3,0,0),
\]

and the signed maximal minors of the printed matrix are

\[
(0,-64,-32,32,32).
\]

Consequently the index is 32, the primitive normal is \((0,-2,-1,1,1)\), and \(\det[A,-v]=96\). The unsigned zero-wall contribution is \(-128\), and the negative projector character makes it \(+128\). These signs and numbers agree with the text.

### 4. Signed Tate weights, period wraps, and cancellation

Proposition 5.25, pp. 69–70, correctly distinguishes the initial multiplicity from the number of radius preimages. For a full-period matrix \(M=nD\), the real torus map has generic degree \(I_D\), while the local monomial degree is \(n^4I_D\). Their product is \(n^4I_D^2\), not \(n^4I_D\). This explains the square of the lattice index in the full-wall formula.

The partial-box formula retains the individual lattice translates and open-box membership. After multiplication by three on the period-six torus, even offsets vanish, the winding matrix becomes \(M/2\), and its index is \(I_M/16\). Dividing the transverse jump by three yields \(I_M^2/48\), as in Lemma 2.6. The p. 14 example gives index 144, winding count nine, transferred weight 432, and mean correction \(-216\), consistently.

Pairing \(g\) with \([-1]g\) cancels the signed divisor for a full-period inversion-invariant weighted source. This applies to AA at both cusps and to BB at infinity. It does not apply to the partial reciprocal collection at zero. The proof also explicitly records the essential limitation: zero signed tropical divisor forces a constant profile, **not a zero vertical order**. The later arithmetic normalization is therefore indispensable.

### 5. Chordal good limit, including characteristic three

Proposition 5.28, pp. 71–73, supplies more than a complex degeneration statement. Its divided secant equations are integral over the two-dimensional coefficient base before restriction to a trait, so the lifting argument addresses arbitrary contact order. This is the correct form of argument for later exclusion of horizontal divisors through an arithmetic Gauss point.

I independently computed the discriminant of the displayed degree-twelve polynomial over \(\mathbf Q[k_0]/(k_0^2-k_0-1)\). It is exactly

\[
2^{132}5^3,
\]

as stated. The determinant and norm assertions concerning the binary frame are also consistent. This supports the asserted smoothness range at three and at primes at least seven; it does not extend the statement to two or five.

The degree-exhaustion argument is sound in structure. The lifted secants exhibit the fixed central root image; its product-polarization square degree is 240, equal to the generic effective pushforward. Positivity rules out additional components or multiplicities. The separate inseparability discussion at three matters: the root isogeny can have connected kernel of length three. The argument rules out generic inseparability on \(W_2(C)\) by making the corresponding invariant derivation preserve that surface, hence its sum theta divisor, whose stabilizer is trivial. The Vélu map is étale at three by its unit differential multiplier, so the composite does not acquire a new connected kernel. I found no missing factor of three in this passage.

### 6. Type-II good limit and transported weights

Proposition 5.29, pp. 73–74, correctly separates three statements:

- ten coefficient-one translated coordinate products in the principal Jacobian;
- degree one for the root-star restriction on each product;
- degree nine for its Vélu transport.

The last statement must not be replaced by “coefficient one downstairs.” The manuscript explicitly tells the reader to add weights when images coincide.

I reconstructed the matrix from the exponent table on p. 66 using exact arithmetic in \(\mathbf Z[\zeta]\), with \(\zeta^2+\zeta+1=0\). After the indicated row deletion and column interchange, its Hermitian product is exactly

\[
B^\dagger B=6I-J.
\]

The five retained rows have distinct partner columns, in zero-based order \(4,3,1,0,2\). This verifies the combinatorial ingredient used on p. 74: for any two factors, the selected divided difference block has zero diagonal and unit off-diagonal entries. The root restriction therefore has the stated left inverse, while multiplication by the norm-three element in both factors gives kernel length nine after transport.

The all-traits identification is also materially stronger than a cohomological class calculation. Lemma 5.26 gives a finite set of possible supports, using degree one under each pair projection, extension of maps from abelian varieties, the finite automorphism group, and the fixed affine translations. The Chow-form graph argument then forces a unique limit over the regular coefficient surface. This addresses possible changes of support along exceptional directions; it is not merely an invocation of constancy of cycle class.

### 7. Good inertia, arithmetic prime support, and their limits

Proposition 5.30, pp. 74–75, cancels the **full marked trace** under the order-two element acting as inversion on the good fibre. The cancellation is on weighted cycles before the height denominator. For an ordinary rational function the remaining leading residue is constant, and the full inertia action forces divisibility of its order by the cover index. This justifies the descent of finite geometric orders and anchor residues.

The prime-support deduction uses two distinct charts with different ranges. The chordal comparison gives \(a_3=0\) and \(a_p=0\) for \(p\ge7\); the type-II comparison gives \(v_p(c)=a_p\) for \(p\ge5\). Together they give support of \(c=F_A(-27)\) in \(\{2,3,5\}\). They do **not** already determine the exponents at those three primes. The later bounded logarithm exclusion uses G3(a) to identify the analytic logarithm with this rational constant.

I checked the ensuing scalar arithmetic:

\[
7680\cdot69984=537,477,120,
\qquad
\frac{2\cdot537,477,120}{243}=4,423,680,
\]

and

\[
-7680\left(\frac{82080}{243}+\frac{496}{45}\right)
=-2,678,784.
\]

These are conditional identifications of the indicated scalars, not standalone consequences of the arithmetic identities.

### 8. Common chart versus a single trait

Lemmas 5.31–5.32 and the subsequent argument, pp. 78–81, address the principal potential gap in a comparison of geometric and arithmetic Tate profiles. Identical slopes alone would not transport offsets, and identical walls alone would not determine an additive constant. The manuscript instead uses characteristic sections on a common logarithmic base, accounts for rank-four source boxes and their multiplicities, and proves identity-vertex avoidance for all relevant traits.

In the identity-vertex argument, adjoining both signs of each character difference makes the required tropical coordinate a unit. Saturation in the same group preserves the dimension bound. The resulting special source charts have dimension at most four and therefore cannot fill the five-dimensional identity torus. Properness then places every possible specialization trait into one of these charts. This is a substantive avoidance argument, not an unsupported dimension count on just one geometric fibre.

With no horizontal divisor through the generic identity point, the expression \(11^a s^b u\) fixes the difference of the two profiles to \(2a\) in marking units. The chordal argument proves \(a_{11}=0\). Accordingly, the **relative** comparison of the two Tate profiles is proved. The **absolute** coefficient used at infinity remains dependent on G3(a), exactly as the paragraph at the end of p. 81 says. I do not see grounds for adding an unlisted fourth diagonal hypothesis to this argument on the basis of the PDF.

## Substantive revisions requested

These requests concern precision and auditability. Except where expressly stated as a limit of this review, they are not allegations of an incorrect theorem.

1. **Collect the diagonal dependency chain into a numbered result.** Comparison 3 begins with the target orders on p. 68, but the proof is completed only on pp. 77–81. State a proposition giving the conditional values of \(c\), \(\lambda_{AA}\), and \(\lambda_{BB}\), explicitly assigning each use to G3(a), (b), or (c). This would prevent the reader from mistaking Proposition 5.30's unconditional support bound for the complete exponent computation.

2. **Make G3(c) a precise independently assessable hypothesis.** On p. 25 it includes “the stated proper supports and the Gauss orders of Comparison 3.” That is enough to flag conditionality, but it is too indirect for a central hypothesis. Specify whether the assumed inputs are the quotient and translation extensions plus avoidance, from which the interpolation formula is deduced, or whether the endpoint Gauss orders themselves are assumed. Name the endpoint charts and state their required normalization. The derivation on pp. 77–78 should then distinguish assumed facts from consequences line by line. The same principle applies, less urgently, to the phrase “fixed special supports” in G3(b).

3. **State the application of the common-chart lemmas as a proposition.** The hypotheses of Lemma 5.31 are substantial. The verification on pp. 79–81 should end with a numbered conclusion covering both cusps, both markings, the actual signed divisor, equality of offsets and weights, and the constant \(2a_{11}\). Give explicit backward references in Proposition 5.24. This would make the proof's successful treatment of chart-to-trait transport visible rather than leaving the reader to assemble it.

4. **Give explicit conclusions for the computationally isolated statements.** On pp. 76–77 the logarithmic exclusion depends on a very large but finite coefficient-height bound. State together the bound, the exact lattice problem being certified, the precision requirement, and the conclusion under G3(a). The current prose does explain these items, but disperses the distinction between arithmetic proof and numerical certificate. A compact lemma would also make clear that rationality of the cusp constant is proved while rationality of \(\kappa/R\) remains open.

5. **A computational audit is still needed for the paper as a whole.** Table 3, p. 98, is a useful and unusually candid account of shared inputs. Acceptance should include independent regeneration or replay of the relevant wall sums, source isolation, residue and degree comparison, diagonal exponent exclusion, interval transport, and analytic enclosure. My displayed-data checks are not substitutes. This is a verification requirement for this referee recommendation, not a claim that a mathematical hypothesis has been omitted from Table 1.

## Minor corrections and presentation

- **Wrong reference in Proposition 5.25, p. 69.** “By Lemma 2.3” for the gcd-of-minors degree should point to the fixed-radius degree lemma in Section 2.3. Lemma 2.3 is the marking-collapse statement. Numbering the fixed-radius lemma would remove this ambiguity.
- **Ambiguous cross-reference, p. 82.** “Under the third identification above” should be replaced by the exact G3 subitem or named statement. In the current organization the relevant absolute normalization is G3(a).
- **State the four trace terms in the Tate table caption.** The table is for one marked surface. A short reminder that four ordered pairs appear only when forming the product of full traces would help readers use its weights correctly.
- **Keep the surviving open source-Jacobian check prominent.** Section 3 is explicitly independent of the transport, but the reader should not interpret its algebraic section construction as a completed independent diagonal-height verification. The complex section/scale comparison and elliptic correction remain unfinished, as pp. 16 and 23 correctly say.
- **Reduce duplicated chordal material.** The proof following “The chordal anchor at eleven,” pp. 75–76, substantially overlaps Proposition 5.28. Retain the separate calculation only to the extent needed for the particularly explicit eleven-adic normalization; otherwise cross-reference the general argument and isolate what is new.
- **Preserve the distinction between radius and discrepancy bounds.** Proposition 6.1 gives both enclosure radii and bounds relative to the proposed value. Its final division argument should remain attached to the latter; an interval containing the proposed value does not in general turn its radius into a bound on distance from that value.
- **Clarify the dyadic dual-index improvement in summaries.** The general rank-two bound gives \(j_2\le2\), but Proposition 7.2 improves this to \(j_2\le1\). Any consolidated list of remaining arithmetic unknowns should use the stronger result.

## Complete inventory of remaining open matters

The following are open or conditional in this PDF and should remain so in all summaries.

1. **Absolute diagonal Haar identification:** G3(a), including the coefficient at infinity. A normal-function source and a regularized continuation do not by themselves establish this absolute frame identification.
2. **Full dyadic diagonal disk:** G3(b). The proved mixed comparison on the two strict disks in Lemma 5.22 is not the full diagonal disk assertion.
3. **Fine ternary diagonal chart and ordinary endpoints:** G3(c). The proved chordal comparison at three and the separate mixed target lemma do not exhaust this hypothesis.
4. **Exact leading coefficient:** rationality of \(q=\kappa/R\) and exact \(q=q_0\). The finite recognition test and very small numerical discrepancy prove neither. No denominator bound for \(q\) is available.
5. **Motivic realization and finiteness:** the rank-two primal and dual motivic bases, the rational finite realization comparisons, nondegeneracy required in Proposition 7.3, finiteness of the index products, and finiteness of the total Bloch–Kato order are hypotheses of the arithmetic criterion. The seven-primary imported results do not remove them at every coefficient prime.
6. **Arithmetic quantities still to determine:** the absolute dyadic exponential volume \(k_2\), the full saturation factor \(N=I/180\), the actual global dual indices, and the Bloch–Kato orders. The local dyadic index ratio is known; its common absolute volume is not. The bound on the global dyadic index is not its determination.
7. **Five-primary square order:** needed for the stated prediction \(j_5=1\), in addition to exact \(q=q_0\) and the leading-term equality. The paper appropriately does not use this parity assumption to discard recognition candidates.
8. **Independent source-Jacobian diagonal computation:** certified identification of the fitted complex theta section with the algebraic cofactor section in one common scale, and numerical evaluation of the elliptic Néron–Tate correction, remain open (pp. 16–23).
9. **Other fibres and the CM anchor:** exact simplicity of the three numerical central zeros at the CM fibre and its absolute diagonal value are not established (p. 24). For the two fibres of Proposition 9.1, exact central vanishing and exact Selmer dimension remain open, and the reported analytic sums have no certified total error bound (p. 99).

Conversely, the paper does not currently list as open the marked branch derivatives, filtered-source denominator and isolation, mixed arithmetic correction, positive Tate cycles and signed wraps, the chordal and type-II comparisons in their stated prime ranges, or the relative Tate comparison at eleven. I found no specific contradiction requiring one of those assertions to be demoted, although their computational parts were not independently replayed in this review.

## Final assessment

The diagonal specialization arguments now distinguish positive cycles, signed cancellation, vertical orders, and absolute analytic normalization with appropriate care. The printed weights and examples survive independent checks, and the common-chart argument addresses the arithmetic specialization issue rather than silently replacing it with a geometric one. The remaining G3 assumptions are real mathematical obligations, accurately visible in the conditional regulator claim. The manuscript merits further consideration as a paper proving the finite and mixed results and providing a conditional high-precision diagonal comparison. It should not be accepted or advertised as an unconditional verification of the Beilinson–Bloch leading-term formula.

My favorable mathematical assessment is provisional because the essential computation audit and verification of imported theorems lie outside this PDF-only review. The requested textual changes should make that final audit considerably more direct.
