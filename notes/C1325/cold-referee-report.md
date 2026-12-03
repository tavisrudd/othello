# Referee report

**Manuscript:** *Ramification and Integral Products of Divisors on Abelian Varieties*, Tavis Rudd, December 2026.

**Recommendation:** Publication after revision, conditional on a complete, checkable computational supplement. I find the principal integral argument convincing and have independently reproduced several of the finite calculations from the formulas in the PDF. I have not found a false theorem or a fatal proof gap. The revisions to the mathematical exposition appear modest; the outstanding verification of the general computational classification is a substantive condition of acceptance.

This report concerns only the supplied eleven-page PDF. Page references below are its printed page numbers. I did not consult manuscript sources, previous reports, supplementary programs, repository research material, or external literature. Where the argument invokes a published theorem, my assessment is conditional on that theorem having the form stated here. The independent calculations described below were reconstructed directly from the PDF; they are not an audit of the author's programs.

## Summary and contribution

The main result is Theorem 1.1 (p. 1): for maximal-order real or complex multiplication with the specified full Hodge group, products of divided powers of integral divisors generate the integral Hodge lattice on one abelian variety. Ordinary divisor products fail to generate at a prime $p$ precisely when the codimension is at least $p$ and some ramification index of the real multiplication field above $p$ is at least $p$.

The mechanism is more informative than the numerical criterion alone. Section 1 identifies the local Hodge lattice with an order acting on an exterior power of the real order, proves that order is already the full integral multiplier ring, and identifies ordinary products with a symmetric-group transfer ideal. The difference between divided and ordinary powers is then detected by stabilizers of residual tuples. Proposition 1.2 and Theorem 1.3 (pp. 3–4) translate the top-degree defect into the content of the polarized field norm and give useful valuation bounds.

The applications separate several levels of strength. Theorem 2.1 determines the defects on a single sextic CM threefold. Lemma 2.2 excludes every prime unramified in the real field on all powers, in every degree. Theorem 2.3 and Proposition 3.1 treat low codimensions on powers of quartic and sextic CM varieties, partly by finite computation. Finally, Corollary 3.3 and Theorem 3.4 establish integral algebraicity in specified ranges on powers of the Jacobian of $y^2=x^7-1$, including every degree on its cube, using integral Fourier correspondences.

These are integral statements. The manuscript correctly does not infer general algebraicity of divided powers from their integral Hodge-theoretic generation. The real-multiplication fourfold question on pp. 9–10 usefully makes that distinction visible.

## Significance and scope

Theorem 1.1 is the strongest conceptual contribution. It gives a simple arithmetic support criterion for an integral index in every codimension, without assuming a principal polarization. The monogenic exterior-power argument explains why no further saturation defect intervenes. This is a satisfactory structural result rather than an isolated intersection-number calculation.

The unramified-prime lemma is also valuable: it works uniformly on powers and includes residue characteristic two and relative quadratic ramification. The Jacobian cube application is concrete and its proof combines the structural results with a small enough finite calculation to permit independent checking.

The scope should remain explicit. Theorem 1.1 concerns a single variety under a full Hodge-group hypothesis. Proposition 3.1 determines odd-prime support and the number of defective invariant factors in the exceptional profile; it does not determine their exponents in general. Remark 3.2 provides field-specific information only. Conjecture 3.5 correctly identifies the remaining general problem on powers.

The bibliography situates the argument among norm formulas, exterior powers, transfer, and integral Fourier transforms. Because this review was confined to the PDF, I cannot independently certify the novelty relative to all cited or uncited literature. Within the manuscript's stated comparison, the contribution appears substantial enough for a research journal in algebraic geometry or arithmetic geometry.

## Correctness of the integral arguments

### The local Hodge lattice and transfer criterion

The proof in Sections 1.1–1.2 (pp. 2–3) is sound in its essential steps.

Choosing a generator of the local trace dual makes $D_1$ unimodular even when the ordinary trace pairing has nonunit discriminant. This is crucial: the integral identification with an endomorphism lattice does not silently assume an unramified trace pairing. Under the full Hodge-group hypothesis, the rational invariants are exactly the determinant-line choices described in the text, and therefore lie in the stated exterior bidegree.

The integral saturation argument also withstands scrutiny. After finite unramified extension, the product of local orders can be made monogenic by choosing shifted uniformizers with distinct residues. The alternant/Vandermonde argument produces a cyclic vector for the image $E_W$. A cyclic faithful module over a commutative ring is its regular module: evaluation at the cyclic vector is surjective, and its kernel annihilates the entire module. Consequently, an integral operator in the commutative rational algebra lies in $E_W$, and faithful flatness gives the asserted equality before extension.

The transfer calculation then has the right integral normalization. Orbit sums correspond to products of divided powers, whereas transfers multiply those orbit sums by the factorials of their multiplicities. The image is an ideal, so equation $1$ really describes the product quotient. Modulo $p$, an admissible residual multiset is characterized by $\mu_i\le e_i$, and its transfer character vanishes exactly when one $\mu_i\ge p$. Together with $k\le g$, this gives precisely the two conditions in Theorem 1.1. In particular, residue degrees do not introduce an extra condition into the support criterion.

I recommend expanding the regular-module and residual-character steps, but this is an expositional request, not a mathematical objection.

### Norm content and the single-threefold calculation

Proposition 1.2 and the proof of Theorem 1.3 (pp. 3–4) correctly use the *mixed* polarized norm. The explanation that contents multiply across product factors avoids an erroneous extra multinomial factor. For a totally ramified degree-$e$ factor, reduction of the generic norm to the $e$-th power of the residue map yields the lower divisibility statement, while evaluation on copies of $1$ gives the factorial upper bound. The equality claim when every $e_v<2p$ follows because each relevant local factorial valuation is then one.

Example 1.4 is consistent with these bounds. The exponent argument accounts for all basis tuples: total exponent zero gives $5!$; total exponent five forces a repetition and hence an additional factor of two; larger nonzero multiples of five contribute at least two powers of two. Together with the displayed value of absolute value $60$, this gives the stated exact valuation.

The adjugate polarization in Theorem 2.1 (p. 5) has the correct formula. The quadratic trace-ideal case and the totally ramified cubic calculation yield the asserted index two at the prime two. In the latter case, reduction gives $\tau(a)b+\tau(b)a$, whose span is exactly $\ker\tau$, while the integral image contains $2R$. The final use of the theta class for a Jacobian is justified by its local unimodularity, which makes its parameter a unit in each local factor.

### Integral generation on powers and Fourier reduction

Lemma 2.2 (pp. 5–6) provides an effective integral straightening argument. The two displayed pair tensors are in the multiplication kernel. Their leading words are as claimed, and matching each $x$ to a later $y$, then pairing the remaining $y$'s, constructs the requisite number of independent invariant tensors with a unit triangular minor. This proves saturation, rather than merely rational spanning. It also explains why relative ramification and characteristic two do not invalidate this lemma.

The reductions in Theorem 2.3 are compatible with the integral lattice. At odd primes, the exterior projection can be split in degree two, and the local unimodular symplectic form handles degrees three and four. The finite tensor calculation is therefore applied to the correct integral objects.

The direct calculation for the cyclotomic Jacobian in Corollary 3.3 (pp. 8–9) likewise has a valid lifting argument: the cokernel of multiplication by $u_1+u_2$ is free, so its kernel reduces correctly. Exterior projection splits at seven because the relevant factorials are units there.

The Fourier argument in Theorem 3.4 (p. 9) is logically correct, taking the stated integral Fourier result as given. On a factor of degree $a\ge4$, the total degree eight becomes $14-2a\le6$. Each transformed Künneth component is thus in the established range. If no factor has degree at least four, the only degree-eight profile on three factors is $(3,3,2)$. Global Fourier duality supplies the complementary codimension after codimension four has been treated. No assertion that arbitrary Künneth projectors are integral algebraic correspondences is needed for this reasoning.

## Audit of the computational evidence

The PDF describes finite exact linear-algebra calculations, not statistical evidence. The mathematical force of each calculation depends on its coefficient ring.

I reconstructed the following matrices directly from the formulas in the PDF:

| Location | Independent check | Result |
|---|---|---|
| Theorem 2.3, p. 6 | Matching matrices for the four-dimensional truncated algebra, four and six slots; exact integer elimination with unit pivots | Every remaining column reduces to zero. The ranks by total exponent agree with the printed sequences and total $36$ and $400$. This also confirms that the nonzero Smith factors are units. |
| Corollary 3.3, p. 8 | Matching matrices with six edge labels over $\mathbb F_7$, four and six slots | The $108$ and $3240$ columns have ranks $90$ and $1860$, respectively, as stated. |
| Theorem 3.4, p. 9 | Products of four displayed pure and mixed residue forms in profile $(3,3,2)$, using exterior multiplication over $\mathbb F_7$ | All fourteen ranks in exponents $7$ through $20$ agree with the manuscript and sum to $288$. My enumeration produces $1610$ nonzero product columns. |

In the table, $\mathbb F_7$ denotes the field with seven elements. The independent word-weight counts also agree with the invariant ranks $90$, $1860$, and $288$. In particular, the numerical step needed for the Jacobian cube is reproducible from the PDF alone.

These checks should not be mistaken for verification of every computational statement. I did not reproduce the complete six-model, all-profile calculation underlying Proposition 3.1 (pp. 7–8), inspect its selected integer minors and their factorizations, or verify the fourteen-field Smith computations and cycle-image assertions in Remark 3.2. Nor did I inspect the second, cyclotomic-basis Pfaffian certificate mentioned at the end of Theorem 3.4.

The strategy described for Proposition 3.1 is mathematically sufficient if implemented as stated: an explicit nonzero maximal-rank integer minor confines possible rank-loss primes to its prime divisors, and checking those primes gives an exhaustive support result. Merely testing a finite list of small primes would not suffice. Likewise, reduction modulo three establishes the number of three-divisible invariant factors, not their valuations. The manuscript correctly reserves the claim of elementary three-primary groups in profile $(3,3)$ for its field-specific exact computations.

## Major comments and required revisions

1. **Make the computational supplement an identifiable part of the paper** (Theorem 2.3, p. 6; Proposition 3.1 and Remark 3.2, pp. 7–8; Theorem 3.4, p. 9). The PDF repeatedly refers to a “supplement” or “accompanying programs” without naming its constituent files or giving a precise availability statement. Provide the supplement, an execution entry point, the arithmetic used, and a mapping from each output to the claim it proves. For Proposition 3.1, include a compact certificate record for every model/profile or block: dimensions, rational rank, selected nonzero minor or an independently checkable equivalent, its prime factors, and ranks at the relevant odd primes. This is required for acceptance, not merely a stylistic preference. My independent checks reduce concern about the specific matrices tested but do not replace that material.

2. **Specify the scope of the fourteen-field claims within the paper** (Remark 3.2, p. 8). The phrase “fourteen specified fields” does not identify any fields in the supplied PDF. Give their defining data in a table or an unambiguous reference to a numbered supplementary table. Separate the exact Smith-factor assertions from the assertion that graph classes fill the quotient, and identify the computation verifying the latter. These are distinct claims. If the material is intended only as exploratory support for Conjecture 3.5, say so; its field-specific nature must remain explicit.

3. **Label the computer-assisted dependencies consistently** (Theorem 2.3, p. 6; Proposition 3.1, pp. 7–8). Theorem 3.4 is expressly labelled computer-assisted, but these earlier results also rely on finite computations as currently proved. A short opening statement or parenthetical label would make the dependency structure transparent. Corollary 3.3's direct certificate should remain visibly independent of the fourteen-field tables.

None of these requests calls for changing the statement of Theorem 1.1 or retracting the Jacobian cube result. The first two concern missing verification and scope information in the supplied presentation.

## Exposition and organization

The paper is admirably compact, but the compression is greatest precisely where the integral issues are most delicate. Section 1 would benefit from isolating the monogenic exterior-power saturation argument as a lemma. A reader should be able to see separately the rational invariant calculation, the equality of integral orders, and the transfer calculation.

The progression from a structural theorem to low-dimensional applications is sensible. However, the distinction between universal structural proofs, universal finite model checks, field-specific Smith computations, and the separate Jacobian certificate should be stated before Section 3. That would help readers understand which conclusions depend on which evidence.

The final question and conjecture are well chosen and should be retained. They clarify both the limitation of divisor generation as a route to algebraicity and the open arithmetic question on powers.

## Minor comments and suggested improvements

- **Page 2, Section 1.1:** Add the one-sentence proof that cyclic and faithful over the commutative image algebra implies the regular-module description. Also distinguish explicitly the definition of $E$ as an image from the later conclusion that its reduction acts faithfully.
- **Page 3, Section 1.2:** Explain that passing to residual characters detects whether the transfer ideal is proper because the residual algebra is finite-dimensional and its local components have nilpotent maximal ideals. This makes clear why the nonreduced structure does not invalidate the support test.
- **Page 5, Theorem 2.1:** Specify that “the span contains $2R$” refers to the image of the bilinear map over all inputs. The displayed identity is correct but the quantifier could be easier to read.
- **Pages 5–6, Lemma 2.2:** Give a short example of the suffix-word matching, including the case with surplus $y$'s. The central-binomial count concerns all such suffix words, not only balanced words, and this distinction is easy to miss.
- **Page 7, opening of Section 3:** Add a sentence explaining why the divisor-product image splits by Künneth grading: each degree-two Künneth component is itself an integral Hodge class and hence a divisor class, so products can be expanded into homogeneous divisor products integrally.
- **Pages 8–9, Corollary 3.3 and Theorem 3.4:** Record explicitly that the inverse integral Fourier transform is also induced by an integral algebraic correspondence, with the appropriate sign/inversion convention. The proof uses this direction as well as the forward transform.
- **Page 9, Theorem 3.4:** State the number of generated product columns, or the column-generation convention, next to the rank table. It would make independent reproduction easier. Repeated forms and exterior signs should be specified in the supplement.

## Editorial conclusion

This manuscript contains a convincing structural theorem and a worthwhile application to integral algebraicity on a specific Jacobian cube. The integral lattice arguments survive detailed scrutiny, and independent reconstruction confirms the most prominent numerical claims, including the complete rank calculation needed for Theorem 3.4. I therefore favor publication after the revisions above. Acceptance should await the clearly identified computational supplement and verification of the general residue-model and field-specific assertions that were not independently certified in this review. I do not see a reason to require a different conceptual proof or a substantial expansion of the paper's mathematical scope.
