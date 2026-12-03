Reviewed PDF: `papers/sym5-fano-selmer/sym5_fano_selmer.pdf` at `51de1a25b` (38 pages). SHA-256 `dbdb8ccbf9082d4da57c6000d7c0a3e2bcbbfc42423f4bccd9e5fe1ca1fa6ec2`. Referee: `gpt-6-astra`, fresh context, PDF only.

**Referee report on “Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve”**

**Recommendation: major revision, followed by renewed mathematical and computational review.**

This report is based exclusively on the supplied 38-page PDF, which I read in full. I have not consulted the cited literature, computational repository, external sources, or other reviewers. Consequently, I distinguish arguments and arithmetic that can be checked within the submission from computational results and external theorem applications that the PDF reports but does not independently substantiate.

**Summary, contribution, and significance.** The manuscript constructs two codimension-three cycles on \(E^5\), where
\[
E:y^2=x^3-x^2-77x+289,
\]
using Fano surfaces of two members of an icosahedral pencil of cubic threefolds. Its principal claim, Theorem 1.1, is that their seven-adic Abel–Jacobi classes form a basis of the integral Bloch–Kato Selmer lattice for
\[
T=\operatorname{Sym}^5T_7(E)(-2).
\]
The lower bound uses graph-of-Frobenius functionals evaluated through twisted fixed-line sums. The upper bound embeds the residual representation in an induced module, passes to a Kummer eigenspace over a degree-48 field, imposes two independent equations on four unit directions, and eliminates the class-group contribution through a relative class-number formula and a certified Hecke \(L\)-value.

Theorem 1.2 separately asserts analytic continuation, functional-equation sign \(+1\), and a positive enclosure for \(L''(\operatorname{Sym}^5E,3)\). It concludes that the central order is zero or two, expressly leaving central vanishing unproved.

If established, the integral basis theorem would be a substantial result. Its strength lies both in identifying explicit geometric generators and in proving that they generate the specified integral lattice. The arithmetic-diagonal argument in Lemma 3.5 and the class-number isolation argument in §4.5 also appear potentially useful beyond this example. The scope should nevertheless remain precise: this is a result for one elliptic curve and one coefficient prime; it does not establish analytic rank two or a height formula. The submission itself maintains these distinctions reasonably well. Its historical priority claims cannot be verified from the PDF alone.

**Assessment of correctness and proof structure.** The overall architecture is coherent. Several important deductions can be checked directly:

- The signed projector in Proposition 2.6 correctly accounts for the Koszul sign on five degree-one factors. Its denominator is prime to seven, and the Hochschild–Serre argument explains why the projected cycle class gives the asserted Abel–Jacobi class.
- Lemma 3.5 addresses the essential arithmetic issue: equality of geometric diagonal classes would not suffice. Killing the trivial and \(W\)-isotypic components, then taking diagonal \(A_5\)-invariants, removes the stated Hochschild–Serre ambiguity. Subject to the preceding cohomological identifications, this is a convincing argument.
- Proposition 4.5 gives a concrete residual exact sequence, with an explicit evaluation map and moment map. The dimension count and vanishing of the composite are transparent.
- The local arguments in Proposition 4.1 and the ordinary-filtration argument in Lemma 4.8 explain why the descent conditions are necessary. In particular, the integral lifting statement at seven is appropriately addressed rather than inferred from a rational statement alone.
- All twelve detector products in Table 2 agree with the displayed detector rows. The stated relations among raw logarithms for \(p\equiv2\pmod7\) also hold. The three minors in Proposition 3.9 are indeed \(4,2,6\), and the two proposed unit vectors in Proposition 4.9 lie in the displayed common kernel.
- Given the asserted computations, Corollary 4.18 and the Nakayama argument in §5 correctly yield the integral basis theorem. The rational isolation step uses distance from the particular rational number \(1\), so the relevant separation is \(1/B\), not a general separation bound between arbitrary rationals of denominator at most \(B\).
- The final conversion between the Taylor coefficients of the completed function and \(L''(3)\) on p. 30 is consistent. Evenness of the completed function, together with \(L''(3)\ne0\), gives exactly the stated alternatives zero and two.

These checks establish substantial internal consistency. They do not verify the fixed-line enumerations, the unit computations, the lattice enumeration, or the certified analytic enclosures. Those are indispensable proof inputs.

**Major comment 1: the computational proof needs an accessible and auditable mathematical record (§7, pp. 31–35).**

The manuscript commendably identifies computational dependencies, shared implementations, software versions, hashes, and replay commands. However, the supplied PDF contains neither the underlying artifacts nor a stable retrieval identifier for the repository. Hashes identify files but do not supply their mathematical content. The central assertions in Lemmas 3.7–3.8, Proposition 3.9, Proposition 4.9, Lemmas 4.15–4.16, and Proposition 4.17 therefore remain unverifiable in this submission.

For publication, the author should provide an archived computational supplement and distinguish clearly between an output-producing program and a verifier of a mathematical certificate. Essential documentation should specify:

- the exact number-field models, embeddings, integral bases, units, and character conventions;
- the completeness argument and exceptional-case handling for fixed-line enumeration and incidence evaluation;
- the explicit finite-field witnesses for detector identities and unit independence;
- the certified inequalities underlying lattice enumeration and numerical integration.

The paper need not print millions of records. It should, however, contain enough definitions and compact witnesses to explain exactly what a successful verification proves. Reproducing a JSON file byte for byte is useful reproducibility evidence, but does not itself establish that the program checks the mathematical assertion attached to that file.

This is a limitation of the supplied evidence, not evidence that the reported numbers are false.

**Major comment 2: distinguish actual units from their character projections (§§4.3–4.5, especially pp. 21–23).**

Proposition 4.9 says that four relative units have images forming a basis of \(\mathcal K_u\), which lies in the \(\theta\)-eigenspace. Lemma 4.12 subsequently says that the same units have independent projections to both the \(\theta\)- and \(\theta^{-1}\)-parts. Thus their unprojected classes cannot literally all belong to the \(\theta\)-eigenspace.

The intended interpretation appears to be projection by
\[
e_\theta=\frac16\sum_{j=0}^{5}\theta(\sigma)^{-j}\sigma^j.
\]
That interpretation should be stated explicitly and used consistently in Proposition 4.9, its kernel basis, and Corollary 5.2.

This matters particularly for the local calculation on p. 21. The assertion that \(\operatorname{loc}_7(u)=0\) precisely when \(u\) is a seventh power in \(M_{\mathfrak P}\), equivalently when
\[
u^{342}\equiv1\pmod{\mathfrak P^3},
\]
must be applied to a representative of the projected class. Applied to an arbitrary relative unit, the congruence can test additional character components. The PDF should explain how the projection and the identification of the one-dimensional local target with \(\mathbf F_7\) enter the logarithmic calculation.

I do not conclude that the printed rows are incorrect: the proof already refers to projected residue logarithms. The problem is that the normalization is insufficiently explicit to check whether the local row, moment row, and global unit classes use the same projection.

**Major comment 3: make the calibration and transport steps independently checkable (Lemma 3.3 and Proposition 3.9).**

The geometric part of Lemma 3.3 is informative: the two degree-four maps explain the degree \(16\). The remaining identification with the particular pair \(f_{45},f_{23}\) depends on a calculation at \(s=3\). The PDF reports an isomorphism \(R'\simeq R_9\) and two differences of values, but omits the isomorphism and the lines at which the maps are evaluated.

Please include this compact witness. Explain explicitly why the common cohomological image and the non-CM hypothesis make the two induced homomorphisms rationally proportional, and why the exhibited infinite-order difference determines the proportionality to be \(+1\) or \(-1\). This is a small amount of data relative to its role: it fixes the cup-product scale used throughout Theorem 3.2.

Similarly, Table 2 supplies raw logarithms on the root curves, while Proposition 3.9 supplies logarithms on \(E\). The intervening transports are delegated to certificates. A table specifying the source generators and their images under the relevant isogeny or isomorphism would make this passage directly checkable, including the factor \((\deg\varphi)^2\).

The arithmetic in the printed tables is consistent. What is missing is the short evidence connecting the enumerations, their chosen generators, and the final graph-functional values.

**Major comment 4: expand the regulator normalization and the certification of the class-number isolation (§4.5, pp. 23–26).**

The strategy is mathematically attractive. Lemma 4.13 supplies an integer \(N\) whose seven-adic valuation measures the relevant class-group contribution, and Proposition 4.14 gives
\[
\frac{P}{P_0}=\frac{N}{[C:G']}.
\]
Once the index bound and a sufficiently accurate enclosure are available, the conclusion follows.

Two interfaces require fuller documentation.

First, the regulator factor
\[
\frac{\operatorname{Reg}(\Upsilon_{\rm sub}+G)\operatorname{Reg}_K}
{\operatorname{Reg}_{M_2}\operatorname{Reg}_{M_3}}
=256\cdot12^4|\det\Omega|^2
\]
is assigned to an “exact rational computation” (p. 24). Numerical agreement to 326 decimal places is a useful check, but the normalization needs an exact derivation or explicit matrices. Please display the logarithmic-coordinate conventions, real and complex place weights, and determinant calculation. This is where a normalization error would change the rational number being isolated.

Second, Lemma 4.16 needs a more explicit certification specification. In particular, give the rational lower Gram bound used for enumeration, explain how it guarantees inclusion of every relevant algebraic integer, identify the necessary unit tests, and state the directed inequalities used in the volume calculation. The packing argument itself is sound once its asserted inputs are granted.

Finally, print a rigorous interval for \(P_0\), rather than only a decimal expansion with an ellipsis. Using the displayed approximation, the bounds for \(P\) give a relative deviation of about \(7.9452\cdot10^{-9}\), while
\[
1/22{,}776{,}299\approx4.3905\cdot10^{-8}.
\]
The margin is adequate, but certification requires an enclosure for both quantities in the ratio.

**Major comment 5: qualify the contour formula and expose the numerical error budgets (Proposition 4.17 and §6.3).**

There is an identifiable overstatement on p. 25. The text introduces \(g_c\) for every integer \(c\ge1\) and then justifies the contour displacement between \(\Re w=7\) and \(\Re w=-6\) by vanishing horizontal integrals. That justification is not valid for the whole stated range.

On \(\Re w=7\), Stirling’s formula gives
\[
|\Gamma(w)^4g_c(w)|\asymp |t|^{26-4c},
\]
so, after the denominator, the available absolute bound behaves as \(|t|^{25-4c}\). The displayed absolute-convergence and contour argument is available for \(c\ge7\), not for arbitrary \(c\ge1\). Restrict the assertion appropriately, or formulate the relation between the integration line and the smoothing parameter. This correction does not threaten the reported certified computations with \(c=10,11\).

For Proposition 4.17, the three error categories are described, but the PDF does not provide a complete numerical budget for discretization, truncation, Taylor approximation, and rounding, nor the resulting enclosure for the complex \(L\)-value before taking its squared modulus. Those quantities should be tabulated. The same applies to the enclosures of \(\Phi(0)\) and \([z^2]\Phi\) and the separate error contributions in §6.3.

The analytic framework is plausible and substantially explained; the numerical theorem remains dependent on unavailable computational output. A second numerical approximation, even a close one, cannot replace the stated rigorous enclosure.

**Major comment 6: narrow the claims made for control K2 (§7.2, p. 33).**

Fitting a \(2\times2\) matrix at two primes and correctly predicting a third row is useful evidence of compatibility across primes. However, it cannot independently verify all the normalizations listed in the discussion.

A fixed invertible change of the cycle basis, including multiplication of either cycle by a nonzero scalar modulo seven, can be absorbed into the fitted matrix. Consequently, this test cannot by itself detect an incorrect universal scale, a fixed half-trace factor, or a fixed transport multiplier. It principally tests compatibility beyond the fitting primes and can detect errors that vary with the prime.

Please revise the claim that K2 tests “the scale, the half-traces and the transport” to state precisely which aspects are constrained. Likewise, the probability \(1/49\) requires a specified random model and independence assumptions; it should be presented as a heuristic, if retained.

The description of K4 is appropriately candid: it has not obtained the direct graph-functional value. Completing K4 would strengthen the evidence, but its incompleteness is not itself a gap in the stated proof, since the paper does not use it as a proof input.

**Exposition, organization, and minor comments.**

The organization is generally effective. The introductory separation of the two bounds, the seven-step proof of Theorem 3.2, and the distinction between rigorous computations and controls help the reader navigate a technically broad paper. The largest expositional imbalance is the space devoted to internal verification history compared with the space devoted to compact mathematical witnesses.

Specific corrections and improvements follow:

- **Domain of the elliptic models, p. 6.** The opening restriction \(z\ne5\) is insufficient if \(R_z,E_z\) are being called elliptic curves. The equations are singular also at \(z=0\) and \(z=-27\). State the nonsingularity exclusions explicitly. The parameters used in the main theorem are unaffected.
- **Residue class \(4\), Remark 3.12, p. 17.** The remark includes \(p\equiv4\pmod7\), whereas Lemma 3.8 establishes detector rows only for residues \(2\) and \(6\). Supply the corresponding argument or qualify the remark.
- **Idempotents away from six, Lemma 4.13, p. 23.** For general \(\ell\nmid6\), the faithful characters need not split individually over \(\mathbf Z_\ell\). Describe the faithful summand over \(\mathbf Z_\ell\), or extend scalars before discussing the two eigenspaces. The intended integrality argument can be expressed without assuming splitting.
- **Geometric independence, Proposition 5.3, p. 27.** The argument appears to need the lower-bound independence and freeness, rather than the full upper bound. Making this dependency explicit would show that geometric independence does not rest on the expensive Hecke-value computation.
- **External theorem applications.** State the precise hypotheses needed from the cited regulator theorem in Corollary 4.2 and from the automorphy/local-compatibility results in Lemma 6.2. The PDF gives a reasonable outline, but their exact applicability cannot be checked here against the cited sources.
- **Conditional discussion, Remark 6.3.** This also uses a modulo-29 nonvanishing computation expressly excluded from the paper’s certificates. If the remark is retained, list that computation among the additional inputs to the conditional conclusion. The three numbered theoretical assumptions are not its only unverified ingredients.
- **Editorial cleanup.** Remove the “Pending” production note in K4, resolve the bibliography’s “UNVERIFIED” locators, and replace internal repository-history language with stable statements about the submitted artifacts. The explicit distinction between analytic order “zero or two” and “exactly two” should be preserved.

**Editorial judgment.** I would not recommend acceptance in the present form. The manuscript contains a coherent and potentially important argument, and the deductions that can be checked from its displayed data are largely consistent. I have not identified a contradiction that disproves either main theorem. The definite errors noted above appear locally repairable.

The principal obstacle is that decisive computational claims are not yet auditable from the supplied submission, while several normalization interfaces require clarification. A revision supplying archived artifacts, compact exact witnesses, explicit character projections, regulator matrices, and complete numerical error budgets would make a substantially stronger case. Given the significance of the claimed integral basis theorem, that revised submission would merit further review.