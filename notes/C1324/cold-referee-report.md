# Cold referee report on Paper A, version 2

Reviewed by a fresh `gpt-6-astra` instance. The sole source was the 37-page submission at manuscript revision `34c89fbb8`, unchanged at the review snapshot `d9b76e1d5`. PDF SHA-256: `47ab92edacb0c29a00e93efb52eb7b5f25b931ecf8bfb04378448c6b59245d2a`.

**Editorial recommendation: accept after revision, subject to satisfactory verification of the computational appendix.** The principal theorems appear to be supported by the arguments given. I found one definite, readily repairable defect in a stated lemma: Lemma 7.1(3) lacks an even-cardinality hypothesis. I did not find an error invalidating Theorems 1.1 or 1.2, the four-lattice index formula, or Proposition 7.11. Several explanations should nevertheless be strengthened, and Proposition A.1 remains dependent on computational evidence unavailable in the permitted source.

I assessed all 37 printed pages, including the appendix, coda, evidence statement, and references. This report uses only the supplied submission. References and claims of priority have consequently not been externally verified. I distinguish below between mathematical checks made for this report and computations merely reported by the author.

**Summary, contribution, and significance.** The paper proves the integral Hodge conjecture in codimensions and dimensions two and three for arbitrary products of complex elliptic curves. It also proves the conjecture in every degree when each non-CM isogeny class occurs at most seven times, and on arbitrary powers of a product of four elliptic curves.

The important feature is that these are statements about the integral lattices of the actual products. Rational generation by divisors, or passage to an isogenous product, does not establish these conclusions. The paper addresses this distinction through its class formula and balancing lemma: a rational line obtained from a multiplicity matrix has a primitive integral generator represented by the Künneth projection of an abelian subvariety.

The four-slot realization and six-slot separation arguments then supply enough such primitive classes. Further contributions include the CM argument with unequal conductors, the explicit description for four local lattice types, the three-leaf criterion for divisor generation, and cyclic quotients of unbounded order modulo products of lower-degree classes.

These results would constitute a substantial contribution. The main theorem and the later generation results also have reasonably independent mathematical interest. The manuscript correctly leaves the general eight-slot problem open; the parameter count is presented as motivation rather than as an obstruction to algebraicity. The detailed priority claims on pp. 3–4 should be understood as the author’s documented literature assessment, not as something independently certified by this report.

The principal mathematical comments follow.

1. **The main proof, including balancing and separation, is convincing (pp. 4–14).**

   Proposition 2.1 correctly separates the rational Hodge-group input from the integral lattice argument. The use of saturated sublattices and extended integral bases justifies the tensor-product equality integrally.

   In Lemma 2.2, the identification of the covering degree with the covolume of the pullback lattice is essential and is correctly established through the surjectivity of restriction to an abelian subvariety. The subsequent distinction between primitivity of a subvariety class and primitivity of its multilinear projection is also correct.

   I checked the potentially delicate cancellation argument in Lemma 3.2. Choosing a negative cycle of minimal mean and then minimal length ensures that its principal minor has a unique term of least valuation. Another tight permutation either decomposes into shorter tight cycles or supplies a tight chord producing such a cycle. Thus cancellation cannot invalidate the contradiction. The row rescaling in Lemma 3.1 then has the correct direction, and the prime-by-prime construction preserves primitivity at the other primes.

   Lemma 4.3 also withstands scrutiny at \(p=2\). Evaluation at
   \[
   (1,0),\qquad (0,1),\qquad (1,1)
   \]
   determines a binary quadratic form in every characteristic. The passage to the algebraic closure and the dense-open argument in Step 3 avoid the problem that intermediate evaluations may vanish. Theorem 4.4 correctly distinguishes rational non-proportionality between slots from the three distinct probe directions within each slot modulo every prime.

   Lemma 5.2 supplies a credible integral proof for unequal CM conductors. In particular, the normal-form argument includes the split quadratic algebra, and the unit-leading-word argument avoids an unjustified integral eigenbasis. I found no exceptional failure at ramified primes or at two.

2. **Generation by abelian subvarieties and the answer to Question 5.3 are justified (Lemma 5.4, Proposition 5.5, and Remarks 8.7–8.8; pp. 14–15 and 30).**

   Lemma 5.4(2) has the correct graph formula:
   \[
   \pi[\Gamma_f]
   =
   [\Gamma_f]-\deg(f)[\{0\}\times E_j]-[E_i\times\{0\}].
   \]
   The coefficients are not reversed. Pairing with \(1\times[\mathrm{pt}]\) gives \(\deg(f)\), while pairing with \([\mathrm{pt}]\times1\) gives one. The correspondence with integral Hodge morphisms also justifies representing each mixed class by a single homomorphism, including signed classes through the additive structure on \(\operatorname{Hom}\).

   Part (3) is a valid induction, rather than an assumption that Künneth projection automatically preserves the span of abelian subvarieties. Every other block of \([Y]\) has fewer singleton slots; its component can therefore be subtracted using the induction hypothesis, point classes, units, and exterior products. Proposition 5.5 applies this mechanism correctly.

   The intersection argument on p. 20 is also sound at the level of cohomology classes. If the sum of two abelian subvarieties is proper, general translates are disjoint. Otherwise their tangent spaces span the ambient tangent space and their translates meet transversally, in components that are translates of abelian subvarieties. This gives integral combinations without division.

   Remark 8.7 deserves particular emphasis. If \(Y\) projects isogenously onto a selected product of \(r\) factors and \(Z\) is the complementary coordinate product, addition gives an isogeny
   \[
   f:Y\times Z\longrightarrow A.
   \]
   Its restriction to \(Y\times\{0\}\) is an isomorphism onto \(Y\), so
   \[
   f_*[Y\times\{0\}]=[Y].
   \]
   The coefficient is one, regardless of the degree of \(f\). Moreover, \([Y\times\{0\}]\) is indeed a product of divisors pulled back from the elliptic factors of \(Z\). Thus Remark 8.8 follows for precisely the classes listed there. There is no omitted isogeny-degree division in this argument.

3. **The four-type calculation supports Theorem 1.2 (pp. 15–20).**

   The second equality in Lemma 6.3 is the crucial integral assertion. Polynomial divisibility alone would not prove it. The manuscript supplies the needed additional argument: noncrossing matching images form bases, and the merge map kills exactly the basis vectors containing the adjacent internal pair. This establishes the statement for the divisor-product lattice.

   In Step 1 of Proposition 6.1, the reduction argument for
   \[
   BF^{h-j}G^j
   \]
   is valid. Saturation makes \(\bar F,\bar G\) linearly independent; their ratio is a nonconstant rational function and hence transcendental over the finite constant field. The forced bracket product \(\bar B\) is nonzero because each primitive bracket remains a nonzero polynomial and the polynomial ring is a domain. These observations justify saturation of the proposed basis even at small primes.

   The lifting argument through the merge map and the ballot-path multiplicities are coherent. The exact exponent \(D^{\min_i n_i}\) in Theorem 1.2 follows from an actual summand in the balanced multidegree, rather than merely from the number of available generators.

   These arguments are dense. A brief explanation of the nonconstant-ratio assertion and one small example of the ballot-path counting would improve accessibility. These are requests for exposition, not identified gaps in the theorem.

4. **Lemma 7.1(3) is defective as stated and needs a parity hypothesis (pp. 21–22).**

   The lemma allows \(n\geq3\), but part (3) requires \(n\) even. For example, take three distinct neighbours of a vertex of the Bruhat–Tits tree. Then every \(\rho_i=1\), whereas the invariant space in three slots is zero: the central element \(-I\) acts as \(-1\). Thus \(h=0\), and the asserted target
   \[
   (\mathbb Z_p/p^r\mathbb Z_p)^{h-1}
   \]
   is not defined. The proof likewise invokes a matching product that does not exist for odd \(n\).

   **Repair:** state the lemma for even \(n\geq4\), or impose this restriction specifically in part (3). This is an erroneous formulation, not merely an omitted explanation. All substantive applications in the paper have even cardinality, so the repair does not affect the subsequent results.

   With this correction, the proof works. Successive inward movements shrink the hull of the other vertices and therefore do not decrease the remaining pruning distances. The equality of \(P\) follows from the simultaneous changes in \(c\) and \(d(M)\). Finally, a product of primitive brackets on disjoint slots is primitive because its unit coordinates can be selected independently. This justifies the existence of \(F_0\) and the claimed quotient.

5. **The three-leaf criterion, four-lattice index, and degree formula check out (pp. 22–24).**

   In Theorem 7.3, the leading-word argument remains valid for slots at the tripod centre. With the prescribed order \(x_i<y_i\), a cross-arm bracket has leading word \(y_i y_j\), while a same-arm bracket has leading word \(x_i y_j\). Noncrossing determines the internal pairs and then the external pairs from the leading word. The restriction to three arms is used substantively in determining the external pair counts.

   Proposition 7.5 correctly combines two independent bounds. A primitive matching product makes the rank-two quotient cyclic. Pruning all four leaves gives the lower bound \(p^\rho\); pruning a single leaf of minimal length gives \(P=H'\), and
   \[
   p^\rho H\subset H'
   \]
   supplies the upper bound. Thus the exact order is \(p^{\min_i\rho_i}\).

   Remark 7.6 also has the correct normalization. A generator of the non-CM homomorphism group has cyclic kernel: otherwise it kills \(E_i[q]\) and is divisible by \(q\). Under the cohomological marking used in the paper,
   \[
   \lambda L_j=\phi_i^*\psi^*H^1(E_j,\mathbb Z)\subset L_i
   \]
   has cyclic quotient of order \(N_{ij}\). Consequently \(d_{ij}=v_p(N_{ij})\), and the factor \(1/2\) in the formula for \(\rho_p\) is correct.

   I independently reproduced the sixteen-word vectors \(F,G,\alpha(v)\) in Example 7.7 and obtained covolume four by taking the gcd of all maximal minors. The printed integrality conditions yield
   \[
   H=\left\langle \tfrac12F,\tfrac14F+\tfrac12G\right\rangle,
   \qquad
   P=\left\langle\tfrac12F,G\right\rangle,
   \]
   so the quotient has order two and the stated projected surface class generates it.

6. **The depth-gap construction and exact-order proof are valid, but the local normalization should be made explicit (pp. 24–27).**

   The contraction in Theorem 7.8 gives the asserted vanishing for \(|J|<r-1\). At \(|J|=r-1\), the determinant splits into the two Vandermonde factors displayed in Step 1. The depth inequalities then select a unique coordinate of least valuation. The selector construction supplies the required Catalan number of independent reductions.

   Corollary 7.9 uses more than cyclicity: comparison with shortened depths shows that every proper product has its full-block coefficient divisible by \(p^e\). That comparison is correctly organized by the number of blocks.

   I also checked the additional argument in Proposition 7.11. After shortening to \(b_1=a\), blocks of size at least four still have a unique least coordinate. A pair containing slot \(1\) may acquire the extra coordinate described in the proof. These extra coordinates have larger selector size, so the selected reductions remain triangular with unit diagonal.

   The two-block witness works, including for \(m=2\). The interval
   \[
   [m-1,2m-1]
   \]
   contains indices giving different residues \(u_j\): when \(a=0\), the inverses are distinct; when \(a>0\), the interval contains both a multiple and a nonmultiple of \(p^a\), and no positive integer in it is divisible by \(p^{a+1}\). The resulting difference detects a unit full-block coefficient. This supplies the missing upper bound and establishes the exact order
   \[
   p^{T+1+e-a}.
   \]

   **Clarification requested:** before the witness calculation, explicitly allow multiplication of the local primitive generators by \(p\)-adic units so that their least coordinates are one. This is legitimate for computing the local lattices and quotients. It explains the displayed reductions and their subtraction; it is an omitted normalization convention, not a false formula.

7. **The mixed local proposition correctly handles changing hypotheses and local types (pp. 27–28).**

   Proposition 7.12 does not require one global choice of the four types or one depth ordering. The proof defines a global subgroup generated by products of projected abelian-subvariety classes and proves equality after tensoring with every \(\mathbb Z_p\).

   The hypotheses pass to subsets. In case (c), the determinant-valuation sum can only decrease, while deleting slots preserves sufficiently large depth gaps. In case (b), a locally chosen four-slot class need not itself be rational: the equality
   \[
   H(B)\otimes\mathbb Z_p=\operatorname{Ab}(B)\otimes\mathbb Z_p
   \]
   suffices to express it in the required local span. Lemma 5.4 then converts the resulting global generation property into generation by full abelian-subvariety classes. I found no local-to-global gap.

8. **The correspondence argument and expansion of \(\alpha\) are correct (pp. 28–30).**

   Lemma 8.1 properly reduces pushforward to integration along one curve. Only a point component or two mixed \(H^1\)-components survive, and the contraction of two mixed components is an integral divisor class on the remaining product. The graph construction in Corollary 8.2 then covers morphisms between products of curves. The divided-power argument is specifically justified for elliptic factors, as the manuscript notes.

   Remark 8.5 has the correct permanent, matching sign, and normalization. A nonzero term in the determinant expansion assigns exactly two slots to each multiplicity coordinate. Swapping two such blocks is an even permutation, so assignments contribute with a common matching sign and sum to a permanent. There is no additional factor \(k!\).

   I independently checked this identity in exact arithmetic on five deterministic instances for each \(k=1,2,3,4\), as well as checking the full Example 7.7 calculation described above. These are finite checks supporting the algebraic derivation; they do not replace it.

9. **The appendix and coda require a carefully delimited evidential status (pp. 30–37).**

   The proof of Proposition A.1 is a valid deduction from acceptance criteria (1)–(3). In particular, for \(N\geq3\), the competing minima give \(N-2\) as the least valuation. However, the actual certificates and rank calculations are not contained in the supplied text. I have therefore **not independently verified Proposition A.1**. The statements about regeneration, independent elimination, and the 262 rank instances are author-reported computations.

   An editor should obtain a checkable archival supplement and arrange verification of this proposition. If that is impractical, its removal or explicit presentation as computational evidence would not affect Sections 2–8.

   Proposition A.2 has a separate textual proof. The weighted-leading-monomial argument establishes a nonzero determinant, and the bound of four on each variable gives the stated interpolation threshold \(p\geq5\). The manuscript correctly refrains from inferring algebraicity of the resulting kernels.

   Remark 10.3 separates its imported invariant-theoretic description from the consequences drawn here. The printed numerical example does give \(F_4=-16\), but I have not verified the cited presentation against its external source.

   The coda is appropriately separated from the main results. Remark 10.5 gives a coherent correspondence argument conditional on its hypotheses and cited input. Remark 10.6 depends on the companion paper’s gluing and minimal-class assertions; it should not be counted as an independently established application of this submission alone. The bibliography and disclosure were reviewed as part of the manuscript, but external bibliographic accuracy and the cited theorems were not checked.

**Exposition and organization.** The paper generally explains its integral mechanisms well. The distinction between an algebraic class, a divisor product, and a primitive projected subvariety class is sustained throughout. The discussion of evidence is unusually explicit and useful. The principal organizational weakness is the density of Section 6 and its forward dependence on Section 7.1 and Proposition 7.5. Moving the basic local notation earlier, or adding a short dependency guide at the start of Section 6, would make the proof easier to navigate.

The following minor revisions are recommended:

- **Page 20, opening of Section 7:** “Every class in this section is algebraic” is too broad. The section also introduces \(H\) for unrestricted lattice configurations, whose algebraicity is not established in general. Restrict the sentence to the specific classes and families proved algebraic. This is a scope overstatement; it is not evidence of a counterexample to the conjecture.

- **Page 21, dependence of \(P\) on distances:** qualify “depends only on the distances.” As an actual lattice of forms, \(P\) also changes under homothetic rescaling. Formula 7.1(1) records the common dependence through \(c=\sum_i c_i\). State the assertion up to the corresponding overall scalar.

- **Pages 14–15:** explicitly adopt the empty-product convention for the zero-slot case in Lemma 5.4 and Proposition 5.5.

- **Pages 18–19 and 25–26:** add one worked example of the grouping recursion and one selector partition. These would illuminate the two most compressed combinatorial arguments.

- **Pages 3–4:** shorten the repeated literature-search qualifications and retain one precise statement of its scope. The priority claims should remain appropriately qualified.

- **Pages 31–32:** provide an immutable identifier for the computational supplement in the publication version, clearly distinguishing the computational dependency of Proposition A.1 from cross-checks of textual proofs.

The requested changes concern a repairable statement defect, precision of scope, and verification of a separate computational result. The central arguments provide a strong basis for publication.