# Independent mathematical referee report

**Manuscript:** *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*
**Paper ID:** `sym5-fano-selmer`
**Source revision:** `e7c922d86623d41f2c0209a6dd8889990112a0b8`
**Review stage:** Independent cold assessment
**Recommendation:** **Minor revision**

## 1. Inferred identity of the paper

I record my reading of the paper's mathematical purpose before assessing the individual arguments.

| Aspect | My assessment | First visible |
|---|---|---|
| Intended reader | Arithmetic geometers interested in algebraic cycles, Galois representations and Bloch–Kato Selmer groups, with a second readership in computational arithmetic and automorphic forms | Title, abstract and opening of §1, p. 1 |
| Question | Can two explicitly constructed algebraic cycles account for an entire integral Selmer lattice of rank greater than one for a higher symmetric power of a non-CM elliptic curve? | Opening construction and Theorem 1.1, pp. 1–2 |
| Principal result | A basis over \(\mathbf Z_7\) of the Bloch–Kato lattice for \(\operatorname{Sym}^5T_7(E)(-2)\), consisting of the Abel–Jacobi classes of two Fano cycles | Theorem 1.1, p. 2 |
| Decisive mechanism | A geometric lower bound obtained by evaluating Frobenius graphs through twisted fixed-line sums, combined with a residual Kummer descent whose class-group obstruction is eliminated by an explicit Hecke-value argument | Abstract and the two proof summaries, pp. 1–2 |
| Scope | A particular curve of conductor \(176\), two particular members of an icosahedral pencil, and a specified integral lattice. A separate argument concerns analytic order through a class at \(29\) | §§1, 2.5 and 6 |
| Evidence boundaries | The algebraic theorem is computer-assisted and assumes no Riemann hypothesis. The derivative estimate is independent of central vanishing. Exact analytic order two uses either (P) or (D). The leading-term comparison has further conjectural inputs | Abstract, Theorems 1.1–1.2 and Table 1, pp. 1–3 |

This is a coherent mathematical identity. The paper's principal achievement is the integral basis theorem. The analytic argument is a substantial second contribution with a different chain of dependencies.

No editorial charter or audience calibration was supplied for this phase. I have assessed the manuscript against the mathematical claims it actually makes.

## 2. Source and coverage

I inspected the supplied manuscript first, including the actual 84-page PDF, its rendered pages and mathematical displays, the main TeX file and the included section sources. I examined the bibliography selectively in connection with the mathematical imports. I subsequently read the supplied computational descriptions and inspected relevant programs and archived outputs.

My review included the following work.

- Reading the proofs in §§2–5, the long analytic argument in §6, including the separate files implementing §§6.6–6.8, and the computational explanations and qualifications in §§7–8.
- Comparing selected critical statements with the supplied primary sources, particularly Peng, Liu–Tian–Xiao–Zhang–Zhu and their deformation paper, Yang–Zhu, Chen–Zou, Gan–Ichino, the supplied papers on spectral compatibility, Newton–Thorne's adjoint result, Tong Liu, Saito, and Nekovář–Nizioł.
- Inspecting the fixed-line enumeration and evaluation methods, detector calculations, residue markings, relative-unit verification, directed enumeration, Hecke-character calculation, prime stream, moment collection, quadrature, central derivative and twist calculations.
- Performing independent, bounded calculations in memory to check several of the finite and numerical assertions. I describe these below.

I checked that the supplied manifest has the digest printed in §7. This identifies the manifest used for my inspection. I did not independently establish a complete file-by-file provenance chain from the stated source revision.

I did not conduct a full replay of the computational supplement, independently enumerate all fixed lines, regenerate the large prime stream, prove the correctness of the underlying arithmetic libraries, or perform a complete independent calculation of the number-field units and regulator. I also did not undertake an independent height calculation or a comprehensive literature search establishing priority.

These limitations matter to the strength of my conclusions, particularly for the largest computations and the upstream inputs of (D).

## 3. Summary, contribution and significance

The paper considers
\[
 E\colon y^2=x^3-x^2-77x+289
\]
and the self-dual-up-to-twist representation
\[
 T=\operatorname{Sym}^5T_7(E)(-2),\qquad V=T[1/7].
\]

Starting from two members of a pencil of cubic threefolds, it constructs cycles \(A,B\) in codimension three on \(E^5\). Its principal theorem is
\[
 \operatorname{Sel}(T)
   =\mathbf Z_7\operatorname{cl}(A)
      \oplus\mathbf Z_7\operatorname{cl}(B).
\]
The geometric independence result and the vanishing of the specified discrete seven-primary Selmer quotient are consequential additional results.

The paper also establishes, subject to its stated analytic and computational inputs,
\[
 40.146611<L''(\operatorname{Sym}^5E,3)<40.146971.
\]
Together with the functional equation this leaves central order zero or two. Two conditional arguments eliminate order zero.

### Significance

The integral conclusion is particularly valuable. Producing geometrically defined classes of infinite order, finding two independent rational classes, and identifying an entire specified integral lattice are progressively stronger achievements. The paper reaches the last of these by combining two substantially different methods.

I regard the following as the most significant contributions.

1. **An explicit geometric realization of a rank-two integral Selmer lattice.** The construction connects the geometry of cubic threefolds with a concrete Bloch–Kato calculation in a way that is unusual and potentially reusable.

2. **An arithmetic evaluation of the Fano-cycle classes.** The treatment of the arithmetic diagonal addresses a genuine difficulty in extracting Abel–Jacobi information from geometric intersection calculations.

3. **An effective descent through a comparatively small subfield of a division field.** The induced-module argument, faithful unit components and rational isolation of the class-number contribution form a substantial arithmetic calculation.

4. **The conditional reciprocity argument in §6.** Its attempt to obtain the required contradiction through a single detected boundary class, with controlled integral losses, is independently interesting.

The related-work discussion gives appropriate prominence to the earlier symmetric-cube construction, the geometry of the Fano cycle, the relevant Selmer-group results and numerical symmetric-power investigations. The novelty claimed for the complete higher-symmetric-power basis appears plausible and proportionate to the demonstrated result. I cannot establish a comprehensive priority claim from the available library. I found no affirmative evidence that the principal construction or basis theorem had already appeared.

## 4. Correctness and assessment of evidence

### 4.1. The cycles and the lower bound

The geometry in §§2–3 is convincing.

The five-dimensional representation arising from the hyperplane in the permutation representation of \(A_5\) is the correct one for the proposed construction. The incidence description, the involutions on the genus-two curve, and the ordered-edge transformation laws explain why the five based maps have the required common elliptic factor.

The projector deserves particular attention. The permutation signs on the five odd cohomological factors give the symmetric fifth power in the stated convention. The denominator \(5!\), the group-average denominator and the half-trace denominator are units at the coefficient primes where they are used. The identification with the covariant Tate module gives the claimed twist.

I checked the logic of the degree-16 calibration. The four common transversals remaining after removal of the base line give the degree-four correspondence with the symmetric square, and the two complementary elliptic quotients give the degree-four norm map. The proportionality argument at \(s=3\), followed by constancy of intersection number, supplies the scale needed for the cup pairing. In particular,
\[
 16=4\gamma^2,\qquad \gamma^2=4,
\]
and the determinant \((6\gamma^5)^2\) is a unit at both \(7\) and \(29\).

The arithmetic diagonal in Lemma 3.5 is a decisive step. Applying the projector that removes the trivial and \(W\)-components eliminates the relevant ambiguity in the arithmetic lift. The paper is consequently justified in using a geometric coevaluation to determine this particular arithmetic correspondence. The subsequent fixed-point calculation uses the vanishing differential of Frobenius correctly.

#### Independent finite checks

I reconstructed the cubic forms from the permutation action and computed the degree-six part of the ideal generated by the five partial derivatives. Its rank is 210, the full dimension of that homogeneous component, at every one of the fourteen marked reductions used at \(23,97,653,71\). This verifies smoothness of those cubics independently of their archived smoothness outputs.

I also reconstructed the invariant exterior-power calculation from the group action, using the inverse Gram matrix and the signed minor contraction. I obtained the following dimensions.

| Calculation | Invariant dimension | Rank of projected measurements |
|---|---:|---:|
| \(p\equiv2\pmod7\) | 3 | 2 |
| \(p\equiv6\pmod7\) | 3 | 3 |
| \(p=71\), coefficients modulo \(29\) | 3 | 3 |

The printed detector combinations satisfy the required linear identities. I recovered the additional raw-log relation at residue two. I separately checked the two-measurement identity at \(71\) after projection to invariant tensors.

Using the archived marked raw logarithms, I independently performed the elliptic-curve group operations, isogeny transport and half-traces. They give
\[
 \begin{pmatrix}
 0&1\\
 3&0\\
 5&2
 \end{pmatrix}
\]
for the three rows of Proposition 3.9. The three two-by-two minors are \(4,2,6\) modulo seven.

The lower bound therefore has genuine computational redundancy. My independent calculation establishes the tensor and transport portions from the indicated inputs. The complete generation and evaluation of the fixed-line lists remain producer-dependent. The completeness arguments through the enumerator charts and Lefschetz counts are meaningful safeguards, and I found no demonstrated omission in them.

### 4.2. The local conditions and residual descent

Proposition 4.1 handles correctly the distinction between rational and integral local cohomology.

Away from seven, the weight argument and the split multiplicative inertia line eliminate rational invariants. The self-duality and local Euler characteristic then give the vanishing of rational \(H^1\). At eleven, saturation of the unipotent image is essential. The single residual Jordan block, together with
\[
 11^3-1=7\cdot190,
\]
gives the asserted integral group of order seven and the unramified condition. At two, the wild inertia argument using the central involution is valid.

At seven, the ordinary filtration gives three positive cyclotomic directions in the convention used. The absence of invariants in the residual quotient provides the extra argument required to lift the rational finite condition to the integral positive part.

For the finite condition on cycle classes, I could not inspect the original Nizioł theorem in the supplied primary-source collection. I did check the relevant regulator construction in Nekovář–Nizioł, including the degree convention in the final diagram of Theorem 5.9 and Remark 5.10. The de Rham conclusion, combined with the crystalline setting and absence of the relevant Frobenius invariants, also supports the use made here. I regard the original good-reduction regulator theorem as an imported dependency.

The induced-module construction in Proposition 4.5 is especially effective. The moment of a quintic vanishes by summing degree-six monomials over \(\mathbf F_7^2\). Surjectivity and dimensions give the exact sequence, while the absence of invariants in the quotient gives the cohomological injection. The resulting character
\[
 \theta=\eta^{-1}\varepsilon^{-2}
\]
is consistent with the Kummer twist.

I checked the valuation argument, including the role of the scalar \(-1\) in the decomposition groups above seven, and the count of four faithful unit directions. The local seventh-power test is consistent with the ramification index two and residue degree three.

Using the archived residues at all 48 marked places over \(65731\), I recomputed the projected line logarithms and the moments. The two faithful-character independence minors have values \(3\) and \(4\) modulo seven. The displayed ordinary and second-moment rows have a minor equal to \(6\), and their common kernel has the two asserted generators. There is a local sign issue in the general description of the moment, recorded below. It does not affect this kernel calculation.

### 4.3. Eliminating the class-group obstruction

This is the most demanding computational component of the algebraic theorem. I examined it as a chain of separate assertions.

The faithful-component argument away from \(2,3\) is sound. The treatment of the exceptional primes through capitulation and \(H^1\) of units explains the factor \(12^4\). This step is essential because an uncontrolled denominator would invalidate the subsequent rational isolation. The regulator calculation gives the required normalization, including the archimedean weights and orbit factors.

I checked the distinction between the two order-six Hecke characters and their induced complex representations. I also checked the conductor normalization and the treatment of the repeated-eigenvalue Frobenius classes in the Euler-factor algorithm.

For the geometric bound on the remaining unit index, I examined both the mathematical recursion and its implementation. The shift of 25 in the rounded Gram matrix is justified by \(48(0.51)<25\). The directed recursion uses a lower bound on the quadratic cost, which is the correct direction for an exhaustive search. The sign reduction and the integer-width checks are important here.

Two additional independent calculations gave

\[
 \det(\text{overgroup exponent matrix})=-290709
\]
and
\[
 \operatorname{vol}(\mathcal B)\ \ge\
 \frac{145541563595939920671}{2000000000000000}.
\]

For the second calculation I used rational upper bounds for the hyperbolic cosines and an independent summation of the weighted radial cells. This reproduces the volume printed in Lemma 4.17. The resulting index bound is consistent with \(22,776,299\).

The assertion that the enumeration visits all required vectors and has precisely the two surviving units \(\pm1\) still depends on the supplied enumeration and number-field calculations. I did not independently regenerate those \(41,368,797\) signed candidates.

For Proposition 4.20, I checked the contour displacement, reflected integral, prime tail, discretization and the two error bounds on the compressed logarithm. Independent partial fractions gave exactly the two stated rational weight integrals,
\[
 \frac{7848090412646400}{86822723},
 \qquad
 \frac{45524312064000}{392863}.
\]
The distinction between the prime cutoff on the original contour and evaluation of the finite product on the displaced contour is mathematically important and is correctly implemented.

I inspected the separate treatment of the exceptional Euler factors, the generation and accumulation of exact integer moments, and their conversion into complex-ball sums. The two quadratures share the prime data, so their agreement alone cannot validate those data.

The final rational separation is particularly clear. The supplied enclosures imply
\[
 \left|\frac{\mathcal H}{H_0}-1\right|<8.4\cdot10^{-9},
 \qquad
 \frac1{22776299}>4.3\cdot10^{-8}.
\]
Consequently the normalized rational must equal one. The prime-to-seven index and the integrality lemma then eliminate both faithful components of the seven-primary class group.

I found no unresolved mathematical defect in this chain. Its largest producer-dependent assertions remain outside my independent recomputation.

### 4.4. The integral basis and geometric independence

Section 5 draws the correct integral conclusion. Saturation gives the injection on reduction, the graph functionals give independence there, and the descent gives dimension at most two. Nakayama's lemma then excludes a proper overlattice.

The argument for geometric independence in Proposition 5.3 also works. The Hodge types of the curve contribution cannot support a nonzero morphism onto the irreducible symmetric fifth Hodge structure. The subsequent use of comparison, restriction–corestriction, torsion-freeness and specialization from \(\mathbf C\) supplies the rational and geometric conclusions.

The proof of Theorem 6.14 concerning the discrete quotient deserves separate credit. It revisits the local conditions for seven-torsion and establishes the necessary bound for those classes. Divisibility of the image of the rational Selmer group then gives the asserted vanishing.

### 4.5. Analytic continuation, functional equation and derivative

The local calculation in Lemma 6.1 gives the appropriate conductor and signs. I checked the effect of the quadratic twist at two, the order-three tame representation and its symmetric fifth, and the monodromy calculation at eleven. They yield
\[
 N_5=2^{12}11^5=659664896,\qquad w=+1.
\]
The global continuation uses deep automorphy and local compatibility results. I checked the normalization and consequences required in this manuscript. I did not independently verify every original automorphy and local Langlands reference.

The central derivative argument correctly allows for possible nonvanishing of \(L(3)\). With the paper's definition of \(\Phi\), the elimination of \(L'(3)\) gives
\[
 L''(3)=[z^2]\Phi+(\beta^2-\beta')L(3).
\]
The correction term is essential at this stage.

My independent evaluation of the principal Dirichlet-tail bounds gave approximately \(1.34205\cdot10^{-5}\) and \(6.84720\cdot10^{-8}\) for the two integrals. The corresponding discretization bounds are approximately \(1.33688\cdot10^{-8}\) and \(1.48552\cdot10^{-9}\). These agree with the reported error budget.

I also carried out a separate floating-point calculation using elliptic point counts, independently generated symmetric-fifth coefficients, the local factors and a different integration line and mesh. The resulting approximate values were

| Quantity | Independent numerical check |
|---|---:|
| \([z^2]\Phi\) | \(40.14679123\) |
| \(L(\operatorname{Sym}^5E^{(3)},3)\) | \(0.9462816\) |
| \(L(\operatorname{Sym}^5E^{(-11)},3)\) | \(5.3906388\) |
| \(L(\operatorname{Sym}^5E^{(-33)},3)\) | \(0.3842329\) |

These calculations agree with the manuscript and were stable at the displayed scale under changes of cutoff and mesh. They are independent numerical checks with ordinary floating-point arithmetic. The rigorous enclosures continue to depend on the manuscript's ball calculations and explicit analytic bounds.

In particular, numerical smallness of the untwisted central value supplies no proof of its vanishing. The paper observes this distinction consistently.

### 4.6. The class at \(29\) and route (P)

I checked the signed tensor calculation at \(71\), including the contraction factor
\[
 \frac{(1-71)^2}{10}\equiv26\pmod{29}.
\]
The two indicated trace logarithms give
\[
 -8(81+63)\equiv8\pmod{29}.
\]
The projection to the 29-primary component, isogeny transport and half-trace recover \((20,32)\), of order 29. The independent invariant calculation described above supports the conversion from the two trace measurements.

At \(5\), the determinant
\[
 \det(1-\operatorname{Frob}_5\mid T_{29})
   =10044/125\equiv14\pmod{29}
\]
eliminates global residual invariants. This is the appropriate argument for obtaining a nonzero rational global class from the integral detection. The restriction to the biquadratic field preserves it.

I checked Peng's actual fixed-prime formulation, including the admissibility conditions in Definition 5.1.6, the inert-element test, the rigidity condition and the quantifiers in cohomological genericity. In the supplied version, Theorem 5.1.8 prints a twist denoted \(n\), while the introductory theorem uses the twist appropriate to \(r\). The paper explicitly identifies the interpretation it assumes.

The transvection argument, residual image, residue orders at the exceptional places, split test at \(23\), and squared Frobenius spectrum at \(13\) support the claimed admissibility at \(29\). In particular the squared eigenvalues
\[
 24,7,25,23,20,1
\]
have a simple fixed root and omit \(-13\). The use of Chebotarev to escape arbitrary finite enlargements of the omitted set is necessary and is present.

The qualification attached to (P) is justified by the source itself. Peng's Proposition 3.2.4 refers forward to a sequel for the relevant higher-rank comparison. The present paper expressly assumes the needed fixed-prime implication, including the comparison. I would retain this qualification.

### 4.7. Route (D) and the integral reciprocity argument

I examined this argument separately from (P). The distinction is important because (D) retains substantial classification, theta, cohomological and geometric assumptions while undertaking the reciprocity argument itself.

**The period construction.** The requirement of equal rank in the first theta lift is correctly isolated. The paper identifies the dimensional issue in the printed Peng statement and specifies its equal-rank input separately. I checked the relevant scope of the supplied Li and Gan–Ichino results, the support computation at split places, and the logic of the local choices at \(13\).

The order-thirteen wild characters and order-seven scalar twist serve different purposes. Their use is mathematically intelligible. The additional split supercuspidal type gives a reason to exclude nontrivial Arthur strings before invoking generic parameter results. The globalization argument addresses the spherical requirement at the coefficient place through actual local vectors and an evaluation argument.

I checked the distinction between weak transfer and the generic multiplicity formula in Chen–Zou, and the generic scope of the supplied KMSW local theorem. Some remaining classification and theta inputs are explicitly assumed. I have not established their unconditional availability.

**Cohomological comparison.** Theorem 5.5.10 of the supplied spectral-compatibility source provides containment of irreducible local Weil subquotients. It does not supply the full global representation with its multiplicities. The manuscript respects this limitation.

Lemma 6.7 makes a meaningful contribution by combining spectral containment with distinct Hodge–Tate weights, connected monodromy and the residual symmetric-power image. The argument killing a possible component-group character through the highest weight line is particularly useful. The odd argument in Theorem 6.8 correctly exploits the central scalar of order seven and the six wild characters. It avoids imposing an irreducibility hypothesis on the whole odd residual system.

I also checked the cited product and parabolic-induction compatibilities in Fargues–Scholze, the relevant normalization of the regular algebraic realizations, the split-prime concentration argument, and the use of the rank-one determinant twists to distinguish the spectral orientation.

**Fixed denominators and moving level.** The use of a fixed odd lattice, the actual image \(B_*=u_1B\), and the separate inclusion and surjection are important. The rational image need not supply a saturated integral direct summand.

For the even deformation argument I checked the role of Tong Liu's bounded-weight crystalline criterion and the adjoint vanishing theorem of Newton–Thorne. The Steinberg place provides the required enormous-image input in the cited example. The determinant construction of the annihilator from a torsion cotangent module is valid. The fixed denominator is obtained before the choice of moving prime.

The projected cocycle argument at the common place also addresses the needed affine condition. The unsquared sign on the distinguished line is positive, so the projected cocycle value on the square can be varied by the kernel of the joint linear action.

**Vertices and boundary.** I compared Lemma 6.12 with the relevant incidence formulas, primitive contribution and spherical identities in the supplied LTXZZ source. I found one incorrect local justification of invertibility, described in M1 below. The hypotheses needed to correct it have already been established.

The treatment of the exceptional components in the blowup is useful. In particular, the proof uses integration along the projective-line bundle and the actual sections. Equality of the two section classes would require additional justification and is unnecessary here.

For Lemma 6.13, I checked the indicated Saito filtration statements and followed the supported-class construction, the lift comparison and the quotient by the two sources of ambiguity. The use of a submodule carrying a scalar functional is sufficient for the proposed subsequent application. The proof does not require the full potential-cokernel identification that would be considerably stronger.

The comparison with the nearby-cycle and supported-cohomology machinery is the technically most difficult part of the paper. I followed the maps and degree shifts against the supplied statements. I did not independently reconstruct the full integral-model and nearby-cycle theory underlying them.

**Extraction of the global coordinate.** The rank-one tame monodromy conclusion uses a more specific local input than semisimplified Weil compatibility. The manuscript identifies this input. The two untwisted Frobenius roots \(p^{-6},p^{-4}\), followed by twisting by three, give the required \(1,p^2\) pair. The identity
\[
 \theta(d_p)=p^{-42}\phi_0(g)
\]
matches the precision losses in the vertex calculation.

I checked that extending the functional by divisibility does not require equivariance of the extension itself. The annihilator, primary projection and actual odd image restore the properties used in the argument. Passing through the cyclic factors of the quotient and choosing a coordinate retaining the exponent supplies the required global coefficient map. This resolves a genuine issue that would arise from trying to extend an arbitrary local functional directly to a global map.

Finally, the local finite condition at the coefficient places uses the regulator and the bounded crystalline interval, together with the finite-coefficient duality results. The interval and numerical bound are compatible with \(29\). At the distinguished place, the simple fixed line and the cancelling tame and Tate twists give the claimed nonzero local pairing.

I found no fatal defect in the conditional reciprocity argument. My conclusion is conditional on the specified upstream inputs and the integral-model compatibilities. The argument should continue to be presented with that status.

### 4.8. The rational factor and leading term

Artin formalism gives the four factors indexed by \(1,3,-11,-33\). The symmetric fifth commutes with the quadratic twist in precisely the needed way. The three nonzero twist values then isolate the vanishing of the rational factor under either of the two assumptions. The derivative bound rules out order four or higher.

The leading-term discussion correctly introduces further motivic comparison and height assumptions. The local integral calculations at seven and eleven are relevant to the predicted valuation. The reported numerical height agreement does not establish rationality of the quotient. I have not independently assessed the separate height computation.

## 5. Prioritized findings

I found no blocking defect and no substantive gap requiring reconstruction of a principal argument. The following are localized mathematical or evidentiary corrections.

### M1 — Minor. Incorrect invertibility criterion for the odd spherical operator

**Location:** §6.8.3, Lemma 6.12, final paragraph, p. 66.

**Claim.** The second spherical eigenvalue in the specialized diagonal calculation is a unit by the exclusion of \(-p^{\pm1}\).

**Defect and evidence.** The supplied LTXZZ Proposition B.4.3 distinguishes two operators. In rank seven its second formula gives
\[
 \phi_1(T^\circ)
  =p^{12}\prod_{i=1}^3
      (\alpha_i+\alpha_i^{-1}-2)
  =p^{12}\prod_{i=1}^3\frac{(\alpha_i-1)^2}{\alpha_i}.
\]
Thus invertibility here requires that none of the three reciprocal pairs acquire the root \(+1\) modulo the maximal ideal. The exclusion of \(-p^{\pm1}\) is the criterion for the first operator \(I^\circ\). An additional pair with \(\alpha_i=1\) illustrates the logical distinction.

**Consequence.** The stated reason for the valuation assertion is incorrect. The required hypothesis is already available in the common-place construction, where the central \(+1\) is simple and the other six odd roots lie outside \(\mathbf F_{29}\).

**Smallest sufficient remedy.** Replace the last exclusion for \(T^\circ\) by the established simple-central-root condition (PI4). This repairs the argument without strengthening (D).

### M2 — Minor. Sign convention for the projected moment

**Location:** §4.4, pp. 24–25, paragraph defining the moment and Proposition 4.9.

**Claim.** For \(x\in\mathcal K_0\), the displayed residue formula computes \(\mathrm m_*(x)(\operatorname{Frob}_{q_0})\) using the representative formed with weights \(3^j\).

**Defect and evidence.** The weights form the operator
\[
 \sum_{j=0}^5 3^j\sigma^j=6e_\theta=-e_\theta
 \quad\text{over }\mathbf F_7.
\]
Consequently an already projected class is negated by the stated operation. The preceding local calculation and Proposition 4.9 recognize this sign, but the general formula for \(\mathrm{mom}(x)\) uses the class and its negatively projected representative interchangeably.

**Consequence.** The kernel and rank calculations are unaffected. The literal identification of the displayed logarithmic vector with the chosen cohomological moment is ambiguous, which matters for comparisons across primes or with independently normalized classes.

**Smallest sufficient remedy.** Define \(x_L\) using a representative of the projected class itself, or state that the weighted computation evaluates the moment on \(-[u]_\theta\). Use that convention consistently for the local line coordinate and the moment.

### M3 — Minor. Distinguish complex induction and equality of Hecke \(L\)-functions

**Location:** Convention 4.11, p. 26, and control K3 in §7.2, p. 78.

**Claim.** The two induced representations are isomorphic, and the sign of the imaginary part in K3 confirms that the same character is used.

**Defect and evidence.** The induction assertion is correct for the complex characters obtained using \(\iota\). Its literal analogue over \(\mathbf F_7\) need not hold. For example, writing \(U\) for the natural two-dimensional representation of \(\mathrm{GL}_2(\mathbf F_7)\), Frobenius reciprocity distinguishes
\[
 \operatorname{Hom}_{B_0}(U,\eta)
 \quad\text{and}\quad
 \operatorname{Hom}_{B_0}(U,\eta').
\]
The latter has dimension one through the quotient \(U/\ell\), whereas the former is zero. Twisting by the same determinant character preserves this distinction.

Moreover, K3 explicitly selects \(\psi'\), while the certified calculation selects \(\psi\). Their induced complex characters and \(L\)-functions agree even though their values at the marked primes above eleven differ.

**Consequence.** The equality of \(L\)-functions used in the proof is sound. The present wording could incorrectly transfer a characteristic-zero isomorphism to the residual setting or suggest that the two computations identify the same individual Hecke character.

**Smallest sufficient remedy.** Specify induction over \(\mathbf C\) after application of \(\iota\). In K3 describe the agreement as agreement with the same complex \(L\)-function and its chosen conjugation convention.

### M4 — Minor. Separate the quadrature and Taylor indices

**Location:** Proposition 4.20, error analysis (iii), p. 34.

**Claim.** The moment sums used for the evaluation of the compressed Euler product have the stated form.

**Defect and evidence.** The text uses \(j\) both for the grid node in \(w=3+ijh\) and for the Taylor order in the moments. The implementation keeps these indices independent. At node \(b\) the intended finite expression is
\[
 \sum_{j=0}^{20}\binom{-w_b}{j}
 \sum_m m^{-3-ibh}\frac{\mu_{m,j}}{\nu m^j},
 \qquad w_b=3+ibh .
\]
The local polynomial \(\prod_r(1-\alpha_rp^{-s})\) should also be explicitly identified as the reciprocal Euler factor when introducing the positive logarithmic expansion.

**Consequence.** The displayed implementation description can be read as evaluating only a diagonal subset of the required moment array. Inspection of the supplied code resolves the ambiguity.

**Smallest sufficient remedy.** Use different dummy indices for the nodes and Taylor degrees and identify the reciprocal local polynomial explicitly.

### M5 — Minor. Precision recorded in the archived octic output

**Location:** §7.1, “The octic value,” p. 76.

**Claim.** The numerical output records the unrounded balls.

**Defect and evidence.** The inspected `hecke_value_integral.py` exports the finite values and final enclosures through directed floor and ceiling operations at specified decimal scales. The archived JSON contains these outward-rounded integer bounds. I did not find the original 192-bit ball representations in that output.

**Consequence.** The archived bounds are sufficient for the rational separation argument. The statement overstates the precision available to a reader inspecting the archived values without regenerating them.

**Smallest sufficient remedy.** Describe the recorded quantities as outward-rounded bounds for the finite balls and final enclosures.

## 6. Exposition and organization

The manuscript is unusually long for a paper with a single explicit arithmetic example, but the length is largely accounted for by the combination of geometry, arithmetic descent, rigorous computation and the second conditional analytic proof.

Several passages work particularly well.

- **The opening two pages and Table 1** establish the main contribution, the separation of lower and upper bounds, and the role of the computational supplement early enough for a reader to choose an appropriate route through the paper.
- **The seven-step proof of Theorem 3.2** makes the arithmetic-diagonal problem visible before introducing the more intricate linear algebra.
- **The transition from Proposition 4.14 through Corollary 4.21** explains why an analytic enclosure can decide an exact algebraic question. The denominator bound gives an intelligible target for the numerical work.
- **Section 5** is appropriately short. Once the two bounds have been established, the integral conclusion follows transparently.
- **Section 6.5** identifies the fixed-prime issue explicitly and permits readers adopting (P) to proceed directly to §6.9.
- **Sections 6.7–6.8** explain why the even and odd cohomological comparisons have different requirements. The accounting of the four fixed losses \(a,h_0,h_1,c\) provides a useful organizing principle for a difficult argument.
- **Section 7.4** is valuable. The distinctions between shared input, independent evaluation, consistency tests and exact verification are mathematically consequential.

The rendered displays and tables I inspected are generally readable. The density increases substantially in §§6.6–6.8, but the division into intermediate statements and named calculations is effective.

I would preserve the explicit qualifications around (P), (D), the computational producers and the leading-term assumptions. They communicate real boundaries of the results.

## 7. Overall assessment and editorial recommendation

**Recommendation: Minor revision.**

The principal algebraic result is significant for the intended mathematical community. Its argument combines an effective geometric detector with an independent descent and a carefully quantified class-group calculation. The integral saturation statement is supported by the structure of the proof.

The long analytic section merits serious consideration on its own terms. The derivative calculation, fixed-prime detection, conditional vanishing arguments and factor isolation are logically distinguishable. My examination of the critical imports and the integral reciprocity argument found a local error in the final spherical invertibility justification, with the necessary replacement hypothesis already proved. The remaining findings concern normalization and precise descriptions of the evidence.

I do not recommend requiring a new principal proof or a broad reorganization. The corrections above are sufficient for the mathematical and expository issues identified in this assessment.

The limits of my review remain material. The large arithmetic producers, their complete software dependencies and some deep upstream comparison and integral-model inputs have not been independently established end to end. The successful independent checks reported here increase confidence in the results while leaving those dependencies explicit.

---

**Signed off by the independent mathematical referee**
*Cold-pass assessment of the supplied revision*
14 December 2026
