# Referee report

**Manuscript:** *Infinite-Dimensional Griffiths Groups of \(E^3\) for Cofinitely Many Bounded-Degree \(j\)-Invariants*  
**Author:** Tavis Rudd  
**Recommendation:** **Ready for the first v0.1.0 DOI release after minor revisions.**

The manuscript makes a substantial claim and supplies a coherent argument for it. I found no unresolved mathematical obstruction to either main theorem. In particular, the proof addresses several points where a superficially similar argument would fail: the precise identification of the imported cycle, the graded signs in the projector, specialization of two classes simultaneously, integral rather than merely rational Frobenius separation, labeled periodicity, descent from algebraic equivalence over \(\overline{\mathbf Q}\), and a torsion bound uniform along the tower.

I do not recommend release entirely unchanged. There is an inaccurate assertion about the integral topological monodromy of the Legendre family, the discussion of Schoen’s printed coordinate formula needs greater precision, and the construction of the global integral Abel–Jacobi classes deserves a short explicit explanation. These are localized corrections and clarifications; they do not appear to require a different proof strategy.

## 1. Scope of this review

I read the complete standalone TeX manuscript, the root README, `.zenodo.json`, and the verification code and documentation. I ran

```sh
UV_OFFLINE=1 bash verification/replay.sh
```

successfully. All three manifest entries passed their SHA-256 checks, and the regenerated JSON agreed byte for byte with the distributed JSON.

For source checking, I consulted the following cached public sources:

- **Buhler–Schoen–Top, *Cycles, \(L\)-functions and triple products of elliptic curves*.** I inspected the scanned original at Lemma 2.2, Example 2.3, Lemmas 2.4–2.6, Proposition 3.1 and its surrounding specialization argument, formulas (4.2)–(4.6), formula (5.5), and the \(a=47\), \(p=73\), \(\ell=17\) entry of Table 9.2.
- **Schoen, *The Chow group modulo \(\ell\) for the triple product of a general elliptic curve*.** I checked Theorem 0.1, the construction in Section 1, the printed formula (1.4), and Proposition 3.1 with its explanation of the imported computation.
- **Cadoret, *Representations of étale fundamental groups and specialization of algebraic cycles*.** I checked the definitions of Lie-perfectness and absence of Lie-coinvariants, Fact 2.5.2.1, and Theorem 2.6.1.2 in the cached text.
- **Shnidman–Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction*.** I checked Theorem 13.2, its surrounding discussion, and the density statement in Remark 13.6.
- **Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*.** I checked Proposition 3.2 and its attribution to BST Lemma 2.2.

I did not independently reproduce BST’s original finite-field intersection computation. I also did not undertake a source-level audit of Nori’s paper, Serre’s open image theorem, Tate uniformization, Dickson’s classification, Heilbronn’s theorem, or the ring-class formula in Cox and Silverman. Their uses were examined mathematically within the manuscript, but their cited original proofs remain unchecked in this review.

I used no web searches, drafting history, prior referee reports, or project notes. I did not inspect the rendered manuscript PDF or a rendered GitHub page, so the typography assessment below concerns the supplied source.

## 2. Summary, contribution, and significance

The first theorem asserts infinite-dimensional rational Griffiths groups of one-cycles on \(E^3_{\overline{\mathbf Q}}\) outside a finite exceptional set of \(j\)-invariants in each bounded degree. The quantifiers are important: the exception set may depend on the degree bound, and the result neither produces an effective exception list nor identifies every individual non-CM elliptic curve.

The second theorem gives a specific rational invariant,

\[
j=\frac{13027640977}{21609}
 =\frac{2353^3}{3^2\,7^4},
\]

for which infinite-dimensionality is proved without Cadoret’s specialization theorem or Serre’s open image theorem.

The main contribution is the combination of sibling cycles with independent quadratic deck characters, bounded-degree specialization, and a periodic labeled isogeny tower. The general proof obtains its local separation from a pro-\(17\) translation extension and its periodicity from a coprime \(2\)-division extension. This removes the need to impose a fixed residual image or local quadratic-character condition on the starting curve. The uniform integral torsion argument then connects the local information to rational Griffiths relations over \(\overline{\mathbf Q}\).

The explicit theorem has a distinct arithmetic mechanism. A single Chebotarev prime provides nonzero localization, an admissible \(2\)-adic action, and a nonsquare norm. Ramification at \(7\) supplies the genuinely quadratic steps that the general proof obtains from open image.

The positioning against the cited literature is substantially accurate. Schoen’s theorem concerns transcendental \(j\) and Chow groups modulo \(\ell\), whereas the present result concerns rational Griffiths rank over \(\overline{\mathbf Q}\). The quoted Shnidman–Sweeting theorem imposes the stated local conditions and full \(2\)-adic image; its rational Legendre parameters give a thin set on the rational \(j\)-line. Cofiniteness in every bounded degree is a materially stronger coverage statement.

The manuscript appropriately credits the isogeny-orbit and twist-character mechanisms. It should retain the distinction between a new conclusion and new ingredients: the seed nonvanishing, the factorization through Griffiths groups, and the broad orbit method are imported. Also, failure of the full-image hypothesis at \(t=49\) establishes that the cited theorem does not apply directly in that presentation; by itself it does not establish that no earlier argument could reach the same curve through another isogenous presentation. The manuscript does not need that stronger novelty claim.

## 3. Correctness: the common geometric foundation

### 3.1. The seed comparison

This is the most sensitive imported bridge, and the manuscript treats it seriously.

The displayed \(\pi_t\) satisfies the target cubic identity, and the basepoint argument excludes simultaneous vanishing of its coordinates on the stated base. The relation

\[
\pi_t=p\circ\delta,\qquad
\delta\sigma=\sigma^2\delta
\]

gives the asserted triple-map identity. Because \(\delta\) is an automorphism of the source curve, its pushforward of the fundamental cycle has multiplicity \(+1\). The subsequent sign comes from the target transposition acting on the projected cohomology, not from a negative multiplicity of a geometric pushforward.

I checked BST (5.5) directly against the manuscript’s \(p\) and the three components of \(\varrho_t^{\mathrm{BST}}\). They agree. Thus the comparison is anchored to the formulas actually used in the intersection computation, rather than merely to a possibly faulty earlier display.

The projector calculation is also correct. The sign-change average isolates the \(H^1\otimes H^1\otimes H^1\) summand of \(H^3\). On that summand, geometric permutations carry the graded sign. Since \(\Lambda^3 H^1=0\), the cyclic average and the signed \(S_3\)-average have the same image and the same action. This establishes equality of endomorphisms, not merely equality of images. The resulting scalar is \(+1\), and composition with \(\sigma_{23}\) gives \(-P_*\).

Schoen’s Proposition 3.1 supplies residual irreducibility and nondivisibility at \((a,\ell)=(47,17)\); Table 9.2 contains the claimed seed entry. The passage from nondivisibility to nonzero rational cohomology is justified by the vanishing of residual invariants, hence of invariants in \(V/T\).

One correction is needed in the source discussion: the printed Schoen formula (1.4) has more trouble than its first coordinate alone. The displayed second coordinate also lacks the coefficient \(a\) on \((y/z)^2\) that occurs in the BST formula used here. The manuscript should state both discrepancies explicitly. This does not undermine the comparison, because BST (5.5) supplies the correct formula.

### 3.2. Global cycles and the integral base

The two twist factors have disjoint simple zero loci in characteristic zero. Their square classes are independent, so the degree-four cover is geometrically connected. Removing characteristics \(2\) and \(3\) makes the stated branch-locus argument valid uniformly. Removing \(17\) then provides the proper setting for the \(17\)-adic specialization statements.

The formulas and unit conditions correctly exclude the singular parameters of the quartics and elliptic curves. The use of \(\mathbf Z[1/102]\) is sufficient for the families and correspondences under discussion.

The Vélu construction of \(\eta_t\) is consistent with its displayed formula and target twist. Since the relevant maps have \(2\)-power degree, they induce integral \(17\)-adic isomorphisms on the coefficient summands. Equivariance is established at the cycle level: changing a twist square root inserts \([-1]\), and the cycle is odd under simultaneous inversion.

The nonzero seed survives finite extension by restriction–corestriction. The two deck characters then give genuine generic linear independence.

The only presentational weakness here is that the assertion

\[
b_i\in H^1(B,T)
\]

and its integral extension over the arithmetic base are compressed into “functoriality.” A short construction using the projected relative cycle class and the Leray filtration would make this bridge explicit. In this particular situation, the projector’s concentration in relative degree \(3\) is the natural explanation. This clarification should also explain why reduction modulo \(17^m\) and specialization are compatible.

## 4. Correctness: the cofinite theorem

### 4.1. Cadoret specialization

The relevant hypotheses are geometric. The manuscript correctly computes the Lie algebra of the geometric monodromy after passing to the finite cover, obtaining \(\mathfrak{sl}_2\) acting through the irreducible \(\operatorname{Sym}^3\) representation. Perfectness and absence of Lie-coinvariants then give the needed application of Cadoret’s theorem to the two-dimensional subspace spanned by \(b_1,b_2\).

There is, however, a localized inaccurate assertion: the integral topological monodromy of the standard Legendre family is not literally all of \(\Gamma(2)\subset\mathrm{SL}_2(\mathbf Z)\). The usual monodromy is the subgroup generated by the two relevant unipotents; the central \(-I\) issue must be distinguished. Its \(17\)-adic closure is nevertheless \(\mathrm{SL}_2(\mathbf Z_{17})\), which is all the argument needs.

I recommend replacing the integral equality by the explicit unipotent generators or directly by the odd-adic closure statement. No change to the application of Cadoret follows from this correction.

The bound \(48d=6\cdot2\cdot4\cdot d\) is correct. Taking all geometric conjugates of the finitely many exceptional closed-point images ensures that the exceptional set is genuinely a finite set of algebraic \(j\)-values. The boundary value and bounded-degree CM invariants are handled separately.

### 4.2. Simultaneous Frobenius selection

The passage to the \(17^r\)-torsion field is essential and is used correctly. Over that field, the linear image is the principal congruence pro-\(17\) group. The central scalar acts on \(\operatorname{Sym}^3 T_{17}E(-1)\) by \(1+17^r\), so Sah’s lemma kills the rational cohomology of the linear image.

The independence of the two classes implies full rational span of the translation image in \(V\oplus V\). Here absolute irreducibility and the scalar endomorphism ring are the crucial representation-theoretic facts. Compactness then gives an integral finite-index lattice, permitting a translation \((17^cv,0)\).

The finite affine extension is a \(17\)-extension, while the \(2\)-division extension is a \(2\)-extension because full rational \(2\)-torsion is already present. Their disjointness is therefore justified. The choice \(m=c+r+1\) supplies exactly the surviving local class after multiplication by \(17^r\).

The discussion of conjugation is adequate: pure translations remain pure translations, the zero second component stays zero, and invertibility preserves the first component’s exact divisibility. Choosing degree-one primes is legitimate because higher residue-degree primes have density zero among primes of the base number field.

### 4.3. Four-torsion, the finite-field permutation, and exact return

The full coordinate formulas in the four-torsion lemma check out. Keeping the \(y\)-coordinates matters for the later cycle equivariance, and the manuscript does so.

The finite-field argument proves more than eventual repetition of a graph walk. It constructs a self-map on parameters with an admissible labeled eigenbasis and proves injectivity by recovering the predecessor’s ordered two-torsion from the dual quotient and its eigenlines. Recovering the branch-point ratio then recovers the Legendre parameter itself. This addresses the distinction between returning to an isomorphism class and returning to the required labeled parameter.

The conjugation of Frobenius to stabilize the chosen \(2\)-adic line is available inside the image supplied by open image. The argument then fixes every chosen square root along the tower, rather than only the quotient subgroup up to conjugacy. Together with unramifiedness at the selected good prime, this gives degree-one primes at every level.

At a return, the chosen square roots of the twist factors can be made to have the specified reductions. Thus the proof really returns to the same point of \(B(\mathbf F_{p_0})\), which is what the localization equality requires. I found no missing labeling or residue-field extension in this step.

### 4.4. Independence, descent, and uniform torsion

The eventual quadratic-step argument is valid. For a non-CM curve, distinct cyclic kernels of the same order cannot give isomorphic targets: the relevant homomorphism group has rank one, so equal-degree maps to a fixed target differ only by sign. The open congruence orbit bound therefore controls the degree of the tower after adjoining the previously used cycle fields. It implies that only finitely many steps can become trivial over that fixed extension.

The automorphism at a new quadratic step fixes all earlier cycle data. The formula

\[
\sigma(\kappa_N)=\epsilon\kappa'_N
\]

is established at the cycle level, including the dual isogeny and the twist isomorphism. The proof consequently avoids an unsupported inference from an isogeny relation alone.

The descent from a Griffiths relation over \(\overline{\mathbf Q}\) to a finite number field is legitimate: the finite algebraic-equivalence data can be defined over a finite extension, after clearing the rational coefficient. BST Lemma 2.2 applies through the irreducible non-CM Hodge structure, and restriction on rational Galois cohomology is injective by corestriction.

Finally, the compositum \(L_0L_N\) is handled correctly. Taking its Galois closure over \(L_0\) prevents an implicit nesting assumption. The \(2\)-group quotient cannot remove the pro-\(17\) congruence subgroup. Its central scalar therefore bounds invariants in \(V/T\), and hence cohomology torsion, uniformly by \(17^r\). This supplies the integral contradiction with the previously selected localizations.

This last argument is a substantial strength of the paper: rational equality alone would not contradict a finite-coefficient localization without the torsion control.

## 5. Correctness: the explicit theorem

The second theorem is not merely an invocation of the first theorem at a parameter that might belong to its exceptional set.

The Kummer lemma follows from the displayed halves of \(T_0\) and \(T_1\). The actions of the square roots of \(-1\), \(t\), and \(1-t\) give the stated mod-\(4\) matrix. At \(t=49\), the imposed quadratic characters yield \(\operatorname{diag}(3,1)\bmod4\), and the stated Hensel argument produces the required integral eigenbasis.

The arithmetic of \(J(49)\), the first two possible Landen targets, and the norm factor \(D(49)\) is correct. The negative \(7\)-adic valuation of \(j\) rules out CM. Tate uniformization gives a nontrivial order-\(17\) unipotent in inertia; if one first passes through potentially multiplicative reduction, the finite quadratic character can be killed without losing this order-\(17\) contribution. Residual irreducibility excludes the Borel case, and the cited subgroup classification supplies \(\mathrm{SL}_2(\mathbf F_{17})\).

The affine splitting field argument is sound. Once the translation image is the full irreducible module, the affine image is the full semidirect product. The subgroup consisting of translations and \(\mathrm{SL}_2\) is perfect, leaving the cyclotomic determinant quotient as the only possible abelian intersection. The multiquadratic field generated by \(\sqrt{-1},\sqrt{-3},\sqrt{715}\) has trivial intersection with \(\mathbf Q(\mu_{17})\), so the single Chebotarev selection can impose all three quadratic conditions and the nonzero translation simultaneously.

The tower-growth proof is particularly clear. After the first rational step,

\[
v_7(t_n)=2^{1-n},\qquad n\ge1,
\]

and the normalized discrete valuation of \(t_n\) is one. Each square-root adjunction is therefore ramified quadratic. This supplies every required nontrivial step without open image.

At periodic levels, the specialization argument gives nonzero residual localization for the same relative cycle \(\mathcal W_t=(\eta_t)^3_*\Xi_t\). The proof then retains the residual \(\mathrm{SL}_2\) image through the quadratic towers, eliminates cohomology torsion, and obtains nonzero rational Griffiths classes.

The final norm calculation rules out the new twist square class being generated by the previous ones. The automorphism fixing the earlier radical field and negating the new square root acts by \(-1\) on the new cycle. This proves independence.

The common use of \(\Xi_t,\eta_t,P\), and the seed-comparison lemma is consistent throughout. I found no hidden use of Cadoret’s specialization theorem or Serre’s open image theorem in this proof. The reference to ordinary smooth-proper specialization is not an invocation of Cadoret’s bounded-degree theorem.

## 6. Verification bundle

The replay is deterministic and succeeded offline. It verifies the code, output, and replay script against the manifest, regenerates its output in a temporary directory, and compares the result exactly. I found the mathematical assertions in the code consistent with the described symbolic scope.

The bundle provides useful protection against coordinate, sign, and arithmetic mistakes. Its strongest checks include the full Landen formulas, both four-torsion constructions, the BST coordinate comparison, and the projector matrices.

Its limitations are appropriately stated:

- The projector check concerns the eight-dimensional tensor summand; the full Künneth argument remains mathematical.
- Substitution into an equation does not establish extension to a morphism, isogeny degree, or pushforward multiplicity.
- The finite-field graph witness does not compute integral eigenlines or \(17\)-adic Abel–Jacobi localizations.
- No script verifies Cadoret’s hypotheses, the seed intersection computation, Chebotarev, or the descent argument.

The SHA-256 manifest establishes consistency of three verification files, not correctness of the mathematics or integrity of the whole release. It does not include the TeX manuscript, README, or metadata. That is acceptable for a verification-directory manifest, but it should not be presented as a checksum manifest for the entire DOI artifact.

The illustrative \(j=1727\) computation is clearly labeled as unused. It could be omitted without weakening either proof.

## 7. Required revisions and minor comments

1. **Correct the Legendre monodromy sentence.** Replace the claimed equality with integral \(\Gamma(2)\) by a correct statement about the standard unipotent generators and their \(17\)-adic closure.

2. **Make the Schoen formula correction precise.** Identify the discrepancy in the second coordinate as well as the first, and retain BST (5.5) as the explicit source of the normalized triple map.

3. **Explain the global integral Abel–Jacobi construction.** Add a short paragraph identifying the projected relative cycle class with an element of \(H^1(B,T)\), including its arithmetic-base version and finite-coefficient specialization compatibility.

4. **Clarify the README and metadata lede.** “All but finitely many elliptic curves” should read “all but finitely many \(\overline{\mathbf Q}\)-isomorphism classes,” or, preferably, use the theorem’s formulation in terms of finitely many \(j\)-invariants. The latter is both more precise and consistent with the title.

5. **Use the actual theorem numbers consistently.** The TeX numbers the main results by section, while the README refers to “Theorems 1 and 2.” Align these references with the rendered manuscript.

6. **Define the arithmetic model notation once.** The notation \(B_{\mathbf Z[1/6]}\) is understandable from the equations, but a sentence explicitly defining that model would remove a small ambiguity.

7. **Improve bibliographic precision.** Give Cadoret’s publication year separately from the preprint date and retain the explanation of which numbering is used. Include titles and identifiers in a form that makes the two Shnidman–Sweeting preprints easy to distinguish.

8. **Correct a verification-code comment.** The comment describing the simple disjoint zeros of \(s^2\pm s+1\) says characteristic different from \(2\). Simplicity also excludes characteristic \(3\). The actual characteristic-zero symbolic calculation and the manuscript’s \(\mathbf Z[1/6]\) base are unaffected.

The abstract states the result and limitations clearly, although its final sentence is dense. The README’s mathematical delimiters are intended for GitHub’s supported math syntax; I found no source-level delimiter problem, but did not test rendering. The strategy paragraph is useful, and the division into geometric construction, arithmetic selection, induction, and explicit example follows the proof’s dependencies.

The manuscript contains no distracting drafting chronology or internal project apparatus. The AI disclosure is separate from the mathematics and assigns responsibility clearly. The final discussion appropriately separates rational Griffiths rank from the stronger integral Chow-group questions.

## 8. Editorial recommendation

**Release after minor revisions.** The theorem is significant, the proof is unusually explicit about its vulnerable transitions, and the verification bundle supports the algebraic calculations without claiming to certify the geometric and arithmetic arguments.

The required changes are finite and local. I would not demand a new experiment, a different tower construction, or an independent reproduction of BST’s computation before this first preprint release. I would require the monodromy correction, precise source-formula discussion, and explicit global Abel–Jacobi construction so that the released version states every essential bridge accurately.
