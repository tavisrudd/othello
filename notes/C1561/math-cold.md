# Independent mathematical referee report

**Manuscript:** *Forced Frobenius Ratios in Conjugate-Orthogonal Weil Representations*
**Author:** Tavis Rudd
**Revision:** `a7410686b181cbf5a26902fcacd3b7d35401ea75`
**Review stage:** Cold mathematical assessment
**Recommendation:** **Minor revision**

## 1. Cold assessment of the paper’s identity

**Intended reader.** I infer an audience of researchers in local representation theory, the local Langlands correspondence and the construction of polarized Galois representations with prescribed residual properties. The title and abstract establish the Weil-representation setting. The discussion of Peng on page 2 identifies the motivating automorphic application.

**Question.** Given an unramified quadratic extension \(E/K\), an even dimension \(n\), and finite sets of forbidden residual eigenvalues and eigenvalue ratios, when can one choose an irreducible conjugate-orthogonal representation of \(W_E\) and an arithmetic Frobenius lift \(F\) over \(K\) such that \(\rho(F^2)\) satisfies both exclusions? The opening paragraph of §1 states this question, and equations (1)–(2) specify its conventions.

**Principal result.** Theorem 1.1, on page 2, characterizes the ratio sets \(C\) for which the construction succeeds for every finite entry set \(B\). Writing
\[
n=p^a2^km,\qquad (m,2p)=1,
\]
and setting
\[
t=\max\{0,k+1-v_2(q^2-1)\},\qquad
H_f=\operatorname{lcm}\bigl(2^tf,\operatorname{ord}_{m/f}(q^2)\bigr),
\]
the criterion is
\[
\exists f\mid m\quad C\cap R_\ell(H_f)=\varnothing.
\]
Here \(R_\ell(h)\) consists of the nonidentity \(h\)-th roots of unity in \(\overline{\mathbf F}_\ell\), together with \(1\) when \(\ell\mid h\). In particular, arbitrary simultaneous exclusions are possible exactly when \(2n_{p'}\mid q^2-1\).

**Decisive mechanism.** The elementary observation about cyclically permuted lines on page 1 develops into two complementary arguments. Conjugate duality supplies a square root of the Frobenius permutation on appropriately defined wild-inertia blocks. An affine return calculation forces a single cycle carrying the requisite divisibility. Conversely, induction realizes suitably bounded cycle lengths, and a normal-basis construction permits independent variation of the products associated with paired cycles. The paragraph immediately following Theorem 1.1 gives a useful account of both directions.

**Scope.** The standing hypotheses are a finite extension \(K/\mathbf Q_p\) with \(p\) odd, an unramified quadratic extension, even positive dimension and \(\ell\ne p\). The representation and lift can depend on the exclusions. The necessity assertion has wider hypotheses than the construction. Section 4 separately considers bounded exclusions announced after selecting a list of representations, and prescribed direct sums on a common lift.

**Evidence boundaries.** The principal result is an ordinary mathematical proof. Its construction uses standard local field theory and elementary representation theory. The supercuspidal application additionally uses the complex local Langlands correspondence and the split representation-side parity result. The verification materials explicitly record the absence of formal proof coverage and computational proof dependencies.

No charter or audience calibration was supplied. The assessment below uses this independently inferred scope.

## 2. Source and coverage

I inspected all ten rendered pages of the supplied PDF, the main TeX file, all four included TeX files, `refs.bib`, the README and the verification directory. I compared the stated dependencies and independently matched the twelve normalized statement digests with the TeX.

I consulted the relevant passages of all five supplied primary references, using the PDFs to resolve extracted formulas and conventions. In particular, I checked the following material.

| Reference | Passages examined |
|---|---|
| Bushnell–Henniart, arXiv:1103.5316v2 | §§1.3–1.4 and the Tame Parameter Theorem in §6.3 |
| Peng, arXiv:2509.18615v1 | Proposition 2.1.1, Appendix A.1, Definition A.1.2, Lemma A.1.3, and the construction in Lemma A.2.2 |
| Scholze, arXiv:1010.1540v1 | Theorem 1.2, the Frobenius conventions, Definitions 2.1–2.2 and the trace characterization in §2 |
| Sécherre, arXiv:1807.07482v2 | Proposition 5.14, Lemma 5.15 and Proposition 9.8 |
| Takanashi, arXiv:2204.08830v2 | The parity definitions in §1, Construction 2.10 and Lemmas 4.1 and 4.3 |

I also performed independent, bounded arithmetic checks of the cycle and greatest-common-divisor calculations. These checks are supplementary. The proofs do not depend on them.

I did not rebuild the manuscript, establish byte-for-byte release reproducibility, independently prove the cited local Langlands theorems, or undertake a literature search outside the supplied sources.

## 3. Summary, contribution and significance

The manuscript gives a sharp existence criterion for a residual spectral avoidance problem with a polarization constraint. Its most useful feature is the distinction between excluding entries and excluding their ratios. Entry exclusions can always be achieved in the stated even-dimensional setting. Ratio exclusions detect arithmetic restrictions on the permutations underlying the representation.

The result for an arbitrary finite ratio set is appreciably stronger than a collection of individual-ratio results. The example in dimension ten illustrates why the greatest common divisor governing one ratio cannot govern arbitrary lists.

The other contributions are mathematically coherent extensions of this criterion.

- Corollary 4.1 evaluates the greatest common divisor governing a single ratio.
- Theorem 4.2 determines sufficient and, under explicit size hypotheses, optimal numbers of representations prepared before the exclusions are announced.
- Theorem 4.3 deals with simultaneous exclusions on prescribed summands and one common lift.
- Corollary 4.4 establishes the two-summand bound for one forbidden ratio.
- Corollary 5.1 answers the supercuspidal entry-avoidance question identified in Peng’s Appendix A.

The contribution appears substantial within its specialist setting. In particular, the proof identifies a stronger obstruction than one obtained merely from the order of a permutation, and the construction reaches the resulting bound while preserving absolute irreducibility after reduction.

The supplied literature supports the manuscript’s account of its relationship to prior work. I found no result in those sources already giving the full criterion. Priority beyond that body of literature remains unassessed.

## 4. Correctness and evidence assessment

### 4.1. Necessity in §2

**Assessment — verified from the argument.**

The two-stage isotypic decomposition is important. Distinguishing equal wild types occurring inside different inertia spaces avoids an unwarranted multiplicity-free assertion about restriction directly to wild inertia.

The multiplicity-one arguments work because the relevant stabilizer quotients are cyclic. The eigenline argument on a multiplicity space is valid over the chosen algebraically closed characteristic-zero coefficient field. The resulting factorization
\[
n=gdp^b,\qquad p\nmid d,
\]
has the required properties.

The partner rule \(\tau\mapsto{}^F(\tau^\vee)\) follows from the first pairing identity. Its square is transport by \(F^2\). On inertia spaces, a square root of a transitive \(g\)-cycle commuting with that cycle forces \(g\) odd. The affine multiplier on the tame indices is \(q^g\), consistently with arithmetic Frobenius.

The odd-cycle argument is sound. On an odd partner cycle of length \(j\), successive block spectra for \(T^j\) are reciprocal. Their odd dimension forces a characteristic-zero eigenvalue \(1\) or \(-1\), contradicting the residual exclusion of \(B_*\). This uses neither absolute irreducibility of the reduction nor the positive sign.

I checked the central divisibility argument in Proposition 2.2 particularly closely. If \(t>0\), the prospective fixed point modulo \(2^k\) would give an invariant fibre of odd cardinality. The exclusion of odd cycles therefore forces \(v_2(b_0)<u\). Consequently the two factors in (4) have combined valuation
\[
v_2(b_0)+v_2(q+1)+v_2(r),
\]
giving \(v_2(r)\ge t\).

For the odd primes, the choices between \(0\) and \(1\) provide the required valuation inequalities. The Chinese remainder theorem imposes these choices on one index. This establishes the essential conclusion \(H_f\mid gr\) for an actual cycle.

Finally, the return-matrix argument establishes the characteristic-polynomial factors \(X^h-a\) without requiring diagonalizability. The definition of \(R_\ell(h)\) correctly accounts for repeated roots when \(\ell\mid h\), including characteristic two.

### 4.2. Sufficiency in §3

**Assessment — verified, taking the standard local class field theory and normal basis facts as background.**

The cyclic totally ramified \(p\)-extension exists by the stated principal-unit quotient construction. Its disjointness from the tame splitting extension is justified. The degrees, subgroup \(J\), coset parametrization and \(s\)-fixed uniformizer are consistent, including the case \(w=1\).

In Lemma 3.1 the chosen translation \(b\) forces even partner cycles. The displacement of the square has sufficient \(2\)-adic valuation whenever \(2^t\mid r\). The remaining coordinates return when \(f\mid r\) and \(\operatorname{ord}_{m/f}(q^2)\mid r\). Thus \(H_f\) returns every coset.

Lemma 3.2 is a strong part of the paper. The positive supports of the normal-basis expressions for \(g\beta\) are disjoint in \(H\), while the negative supports lie outside \(H\). This proves the asserted linear independence. The anti-invariance under \(s\) gives the inverse-character relation, and odd order forces \(\xi_N(S^2)=1\). The right-translation calculation then supplies the required positive Weil sign.

The passage through reciprocity in (5) is valid. Restricting to an arbitrary open subgroup of inertia still supplies a sufficiently deep exponential lattice. Nondegeneracy of the trace pairing gives a full-rank joint image, with the loss \(c\) independent of \(N\). Since \(\ell\ne p\), the resulting diagonal subgroup continues to separate the coordinate lines after reduction. Transitivity proves absolute irreducibility even when \(\ell\) divides the permutation-group order.

For Proposition 3.3, the identity
\[
\chi_{Ai}(FxF^{-1})=\chi_i(x)^{-1}
\]
produces the claimed diagonal multiplier. The exclusion count correctly includes both ratio directions. An entry costs at most two choices, a ratio within the paired cycles at most two, and a ratio against an earlier root at most four. The odd-order choice group makes squaring injective. The strict inequality (6) is sufficient.

I find both directions of Theorem 1.1 established.

### 4.3. Consequences and quantifiers in §4

**Assessment — verified.**

The greatest-common-divisor computation correctly treats prime powers separately. For \(s^b\parallel m\), fixing \(v_s(f)=i\) leads to the lower bound \(\max(i,c-i)\), attainable by including the other prime powers in \(f\). Minimization gives the displayed ceiling. The special definition \(e_\ell(1)=\ell\) is necessary and correctly used.

Theorem 4.2 respects the order of choices. Its lower bound is especially effective because the number of inertia constituents is intrinsic to a representation and survives a change of lift. The separating tests indexed by inclusion-minimal ratio sets establish the claimed optimality under the stated bounds. The uniform lower bound follows by choosing a sufficiently large coefficient prime.

The common-lift argument in Theorem 4.3 also works. Adjusting the uniformizer by \(\delta^d\) realizes the separately required tame translations with a single initial lift. Restricting subsequent variations to the compositum inertia and preceding kernels preserves earlier projections. The conjugate-duality identity gives the further kernel stability needed to preserve earlier squared Frobenius operators. Enlarging the entry exclusions handles both directions of each cross-summand ratio and ensures inequivalence.

The arithmetic argument for the partition \(2+(n-2)\) covers the odd-prime and pure \(2\)-power alternatives. Degree two cannot be an exceptional failure.

As supplementary checks, I independently evaluated the gcd formula and the relevant \(n-2\) divisibility consequence for 7,000 combinations of even dimension up to 1,000 and residue cardinalities \(p,p^2\) for seven odd primes. I also checked 47,672 affine return cases with exclusively even partner cycles and 1,592 instances of the chosen tower permutation in a bounded range. These agreed with the proofs.

### 4.4. Literature, normalization and the application in §5

**Assessment — cited results imported, their applicability and the connecting arguments checked locally.**

Peng’s Definition A.1.2 and the paragraph preceding Lemma A.1.3 support the motivating question. His lemma imposes \(\ell\nmid 2pr\), uses a sum of two-dimensional parameters and additionally excludes \(q^2\) from the residual entries and ratios.

The deduction from Peng’s ordinary orthogonal construction is valid. For odd \(r\), the inducing field \(U_rR\) is disjoint from \(E\). A quotient of distinct inducing characters cannot become trivial on the indicated index-two subgroup because it has \(p\)-power order. Reduction preserves the distinction. Squaring the two Frobenius root families gives the stated polynomials, and the \(4r\)-power exclusion controls cross-family ratios. The paper appropriately identifies the limitation for even \(r\).

Bushnell–Henniart §1.4 supplies the admissible-data induction description. Their §6.3 identifies the centralizer field as a tame parameter field. Sécherre’s Lemma 5.15(2) and Proposition 9.8(1) give the two cited oddness results under their respective hypotheses. The manuscript uses these as comparisons and establishes the required cycle statement independently.

Scholze’s Theorem 1.2(b)–(d) supports the use of the ordinary correspondence
\[
\sigma(\Pi)=\operatorname{rec}(\Pi)((1-n)/2)
\]
in his notation. This is consistent with Peng’s use of the ordinary local correspondence. The field-transport argument in §5.2 is a sufficient explanation of equivariance through the deformation problem and trace characterization. Scholze’s use of geometric Frobenius in that characterization introduces no change to the manuscript’s arithmetic spectral test.

Takanashi’s Construction 2.10 and Lemma 4.3(i) apply to the indicated split matrix algebra. Coordinate conjugation realizes the involution with square one. The resulting symmetric twisted form gives the representation-side isomorphism in Peng’s definition. The positive Weil sign has already been established independently in Lemma 3.2.

The necessity direction of Corollary 5.1 correctly uses the wider sign-independent obstruction. The example in degree eight, including the collision at \(\ell=2\), is correct.

### 4.5. Evidence and remaining uncertainties

The verification directory accurately describes a statement-consistency and dependency-checking mechanism. Its graph is consistent with the mathematical structure of the supplied text. The empty computational evidence registry is appropriate.

There is no essential finite search, proof certificate or computational reduction whose completeness needs to be assumed. The mathematical conclusions rest on the arguments in the manuscript and the identified imported theorems.

My residual uncertainties concern the completeness of the wider novelty comparison and independent verification of the foundational imported theorems. Neither produces a specific mathematical objection on the supplied evidence.

## 5. Prioritized findings

### Major comments

**No blocking or substantive finding.**

I found no necessary claim for which the supplied argument or an applicable cited theorem is missing. In particular, the single-cycle divisibility, the simultaneous diagonal variation and the common-lift construction withstand the relevant exceptional-case checks.

### Minor comments

**M1 — Identity ratio in the dimension-ten example**
**Location:** Page 2, paragraph following Corollary 1.2, `frobenius_avoidance.tex`, lines 148–153.

**Claim.** Avoiding \(-1\) requires allowing “the fifth roots” when \(B=B_*\).

**Issue.** Read literally, this includes the fifth root \(1\). In characteristic seven,
\[
R_7(5)=\mu_5\setminus\{1\}.
\]
The criterion with \(f=5\) therefore permits \(C=\{-1,1\}\), even for \(B=B_*\).

**Consequence.** The wording can suggest that a repeated residual eigenvalue is forced in this example. The theorem correctly gives the contrary distinction.

**Smallest sufficient remedy.** Replace “the fifth roots” in this paragraph by “the nonidentity fifth roots of unity” or “the primitive fifth roots.” No change to the proof is required.

### Preference

**P1 — Pinpoint for the tame parameter terminology**
**Location:** Page 2, final paragraph of §1.

The induction description is correctly located in Bushnell–Henniart §1.4. The precise identification of the centralizer field with a tame parameter field is made in their §6.3. Adding that second pinpoint would make the terminology easier to trace. This is optional and has no effect on the argument.

## 6. Exposition and organization

The manuscript is unusually economical for the number of conclusions it establishes. The rendered PDF is legible, the displayed formulas are well placed, and the progression from obstruction to construction to applications is effective.

Several passages deserve particular credit.

- **The definition of blocks at the beginning of §2** prevents a genuine confusion about repeated wild types.
- **The Chinese remainder argument in Proposition 2.2** makes the difference between a permutation order and an individual cycle length explicit.
- **The open-subgroup formulation of Lemma 3.2** anticipates the later common-lift problem and avoids a second construction.
- **The separation of the two questions in §§4.2–4.3** makes materially different quantifier orders easy to follow.
- **The treatment of the two signs in §5.2** avoids an unjustified identification of conjugate orthogonality on the Weil and representation sides.

The organization is suitable for a specialist journal. I would retain the present proof structure.

## 7. Editorial recommendation

**Minor revision.**

The principal criterion is supported by a complete and convincing argument. Its construction attains a sharp obstruction with strong residual irreducibility properties, and its consequences provide a meaningful answer to the motivating local question. The attribution and normalization checks support the application.

The only required correction I identify is the local distinction between primitive fifth roots and the identity in the dimension-ten example. It affects the explanatory wording and leaves all labelled mathematical results intact. I see no reason to require another substantive round of mathematical revision.

---

*Signed off by ChatGPT, independent mathematical referee*
*Cold assessment completed 14 December 2026*
