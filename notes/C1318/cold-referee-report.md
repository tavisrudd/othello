# Cold referee report on Paper A, v1

The Integral Hodge Conjecture in Codimensions Two and Three for Products of Elliptic Curves

Referee: gpt-6-astra, fresh session. Submission: 27-page PDF at commit `4fd0c1a54`, SHA-256 `599bd375c76507f8e202170c60d231467ea9f7186c5c866a77341368a2e02d7f`.

I recommend **major revision**. The proof of Theorem 1.1 is convincing, subject to the standard results imported by citation. The principal outstanding issue is the integral argument in Proposition 6.1, which supports the additional headline theorem about arbitrary powers of four curves. I found no counterexample to that proposition, but its outline does not establish the asserted simultaneous bases and Smith factors.

This report uses only the submission. I did not consult source files, drafting material, prior reviews, other agents, or the references themselves. The computational checks mentioned below were reconstructed independently from the definitions and matrices printed in the paper. Page references are to the printed pagination.

The paper’s main contribution is an integral realization argument for Hodge classes on products of mutually isogenous elliptic curves. The class formula identifies the multilinear component of an abelian subvariety with a determinant divided by a covering degree. The balancing lemma then realizes the primitive generator of its rational line on the original product. Four-slot realization and six-slot separation supply enough such lines to prove Theorem 1.1. This is a substantial result: it addresses the integral lattices of the actual factors, including nonisomorphic curves in the same isogeny class.

The distinction between algebraicity and generation by divisors is another strength. The three-leaf criterion and the examples with unbounded indecomposable torsion explain why proving algebraicity requires more than producing divisor products. Corollary 7.7 is especially interesting in this respect. The scope is also appropriately bounded: the unrestricted eight-slot problem remains open. I have not independently verified the priority claims against the literature; the claimed novelty should therefore be distinguished from my assessment of the mathematics submitted.

My detailed mathematical assessment follows.

1. **The intrinsic class formula is correct. Lemma 2.2, pp. 5–6.**

   The denominator is the index of the pulled-back cohomology lattice, and hence the degree of the isogeny onto the image. It is neither a square root of that index nor a degree associated only with the individual factor markings.

   After clearing a common denominator in \(v\), let
   \[
   \psi:E^k\longrightarrow Y\subset A.
   \]
   Since \(Y\) is an abelian subvariety, \(H_1(Y,\mathbb Z)\) is primitive in \(H_1(A,\mathbb Z)\). Consequently restriction
   \[
   H^1(A,\mathbb Z)\longrightarrow H^1(Y,\mathbb Z)
   \]
   is surjective. Pulling back to \(E^k\) gives precisely
   \[
   \psi^*H^1(Y,\mathbb Z)
   =\sum_i v_i\otimes L_i=N(v).
   \]
   Its index in \(H^1(E^k,\mathbb Z)\) is \(\deg\psi\).

   Integration of the pulled-back \(2k\) test classes gives the determinant \(\alpha(v)\). The transported, unimodular slot pairings in Subsection 2.2 then identify the multilinear component with
   \[
   \pi[Y]=\pm\frac{\alpha(v)}{\operatorname{covol}N(v)}.
   \]
   The only remaining sign comes from ordering the degree-one factors. Scaling the entire matrix to clear denominators multiplies numerator and covolume by the same power, so the rational-matrix formulation is consistent.

   I also checked Example 7.5 directly from its printed lattices and multiplicity matrix. The gcd of the maximal minors is \(4\), and evaluation at all sixteen words gives
   \[
   \alpha(v)=-F+2G.
   \]
   Thus its stated projection \(\pm(-F/4+G/2)\) agrees with the intrinsic formula.

2. **The balancing argument withstands examination. Lemmas 3.1–3.2, pp. 7–8.**

   The minimum-mean-cycle argument in Lemma 3.2 supplies the required diagonal conjugation. Its essential point is the uniqueness of the least-valuation permutation term on the chosen vertex set. An alternative tight permutation either contains a shorter minimum-mean cycle or supplies a tight chord that closes such a cycle. Thus cancellation cannot invalidate the contradiction with integral principal minors.

   The application to paired columns also has the correct scaling direction:
   \[
   BM\operatorname{diag}(p^{w_i})
   =B'\operatorname{diag}(p^{-w_i})M\operatorname{diag}(p^{w_i}).
   \]
   The selected transversal therefore generates the full column lattice after rescaling. The globalization over the finite set of bad primes preserves primitivity at all other primes. This establishes the stronger statement actually needed: primitivity of the Künneth projection, rather than merely primitivity of the full cycle class.

3. **Step 3 of the six-slot separation lemma is valid. Lemma 4.3, p. 10.**

   The inference from rank at most one in each variable to a common image line is justified by the dense-open argument. The possible zero intermediate values do not furnish a counterexample.

   More explicitly, work over \(k=\overline{\mathbb F}_p\), and let
   \[
   X=\prod_{i=1}^6(\overline L_i\otimes_{\mathbb F_p}k).
   \]
   The map \(\Phi\) is nonzero because its values span the four-dimensional quotient \(Q\). For each \(j\), the map
   \[
   X\times X\longrightarrow X,\qquad (w,w')\longmapsto w^{(j)}
   \]
   is surjective. Therefore the condition \(\Phi(w^{(j)})\ne0\) defines a nonempty open subset of the irreducible affine space \(X\times X\). The intersection of these seven open subsets is nonempty and dense.

   On that intersection, adjacent values are nonzero and belong to the image of a rank-at-most-one map in the changing variable. They are consequently proportional, and proportionality propagates along the entire chain. The polynomial
   \[
   \Phi(w)\wedge\Phi(w')
   \]
   vanishes on a dense open subset and hence identically. The image spans at most a line, contradicting its spanning \(Q\).

   Step 2 also works at \(p=2\): the values at \((1,0),(0,1),(1,1)\) recover the coefficients of a binary quadratic in every characteristic. Finally, saturation supplies the injection of \(H/pH\) into the space of reduced multilinear forms. These observations validate the separation argument and its use in Theorem 4.4, pp. 10–11.

   A useful expository improvement would be to state explicitly that the hybrid-tuple maps are surjective. That supplies the reason each open subset in Step 3 is nonempty.

4. **The selector construction and plane-tree count are correct. Theorem 7.6, pp. 18–19.**

   There are two separate assertions here, and both can be checked from the printed construction.

   First, \(B_j\) contains \(c_j\) ones from the preceding segment and \(c_j+2\) zeros from \(0\sigma_j\). Thus
   \[
   |B_j|=2(c_j+1).
   \]
   All its ones precede all its zeros, so the ones are exactly its \(c_j=|B_j|/2-1\) least-depth positions. Its selector is therefore the prescribed set of ones.

   Second, the binary word recovers the data. Its initial run of ones determines \(c_1\). The segment \(0\sigma_1\) contains exactly \(c_1+2\) zeros and ends immediately before the next zero, if there is one. Counting its ones determines \(c_2\), and the procedure repeats. Hence two distinct data sets cannot yield the same selector.

   The plane-tree interpretation also gives the claimed count. Put \(c_j+1\) vertices at height \(b-j+1\), with one root at height zero. In \(\sigma_j\), zeros represent children and ones separate the consecutive parents at the next lower level. This records the ordered numbers of children of all parents, allowing zero children. It determines a plane tree uniquely and recovers every plane tree with \(m\) edges.

   I independently enumerated the data through \(m=8\); their numbers and their numbers of distinct selectors were
   \[
   1,2,5,14,42,132,429,1430,
   \]
   with no collisions. The argument above supplies the proof beyond these checks.

   The valuation comparison in Step 2 is also sound: the strict depth gaps exceed every possible valuation contribution in the relevant Vandermonde product. This yields a unique surviving coordinate modulo \(p\), and the selector count then gives a basis by saturation.

   Corollary 7.7, p. 19, follows from this basis. In particular, increasing all depths by \(e\) changes the normalization of a block of size \(2r\) by \(p^{(r-1)e}\). The coefficient of the single-block class in a proper \(k\)-block product is consequently divisible by \(p^{(k-1)e}\). This supports the asserted lower bound \(p^e\); the paper correctly refrains from claiming an exact order.

5. **The apartment and tripod coordinate choices are consistent. Proposition 7.1 and Theorem 7.2, pp. 16–17.**

   The conventions must be derived from Subsection 2.2, p. 5, where coordinates of forms are their **values on test words**, and Lemma 5.1, p. 11, where words are compared at their greatest differing slot, with \(x_i<y_i\).

   In the apartment proof,
   \[
   x_i=p^{a_i}e,\qquad y_i=p^{b_i}f,
   \]
   and the slots are ordered by increasing \(a_i-b_i\). For \(i<j\), normalization of the bracket gives coordinates
   \[
   1\quad\text{at }x_i y_j,\qquad
   -p^{(a_j-b_j)-(a_i-b_i)}\quad\text{at }y_i x_j.
   \]
   The first word is the greater one because its letter in slot \(j\) is \(y_j\). The leading coefficient is therefore a unit, as claimed.

   In the tripod proof the author deliberately chooses
   \[
   x_i=p^{d_i}v_c,\qquad y_i=u_c.
   \]
   For two slots on the same arm, with \(d_i\le d_j\), the normalized coordinates are again \(1\) at \(x_i y_j\) and \(-p^{d_j-d_i}\) at \(y_i x_j\). For slots on different arms, the coordinate at \(y_i y_j\) is the unit \(\det(u_c,u_{c'})\), and this is the greatest word.

   Thus no interchange of \(x\) and \(y\) is required. Imposing a global convention that \(x\) must always be the shallow vector would create an error absent from the submission.

   The converse direction of Theorem 7.2 is also persuasive: at four leaves, every primitive pair bracket reduces to a scalar multiple of the tensor of the two edge-annihilating linear forms. All three matching products consequently lie in one line modulo \(p\), whereas the saturated four-slot Hodge lattice has rank two.

6. **Proposition 6.1 needs a complete integral proof. Statement on pp. 13–14; outline on p. 14. This is my major mathematical revision request.**

   Step 1 is substantially convincing. Factoring out the forced bracket part reduces the rational invariant space to
   \[
   B\,\operatorname{Sym}^h(H_4\otimes\mathbb Q_p).
   \]
   The primitive polynomial \(B\) remains nonzero modulo \(p\). Since \(F,G\) are independent modulo \(p\), their ratio is nonconstant in the rational function field and hence transcendental over \(\mathbb F_p\). Consequently the reductions of
   \[
   BF^{h-j}G^j,\qquad 0\le j\le h,
   \]
   are independent. This gives the claimed saturated polynomial lattice, and replacing \(G\) by \(\delta G\) describes the bracket-product lattice in this fully identified setting.

   The unresolved issue is the passage to separated slots in Step 2.

   To state it precisely, let \(\mu\) identify a block variable \(u=(x,y)\), of degree \(s\), with one further same-type variable \(z\). Use \(H_{s,1}\) and \(P_{s,1}\) for the corresponding invariant and bracket-product lattices. The polynomial identity
   \[
   xP+yQ=0\implies(P,Q)=(-yR,xR)
   \]
   identifies the kernel in the ambient polynomial lattice, and hence gives the expected kernel for saturated invariants:
   \[
   \ker(\mu|_{H_{s,1}})=[u,z]H_{s-1}.
   \]

   The Smith calculation also requires
   \[
   \boxed{\ker(\mu|_{P_{s,1}})=[u,z]P_{s-1}.}
   \]
   The outline does not prove this equality. The polynomial divisibility argument gives only
   \[
   [u,z]P_{s-1}
   \subseteq\ker(\mu|_{P_{s,1}})
   \subseteq[u,z]H_{s-1}.
   \]
   Dividing an integral invariant polynomial by a primitive bracket preserves integrality. It does not, by that fact alone, preserve membership in the sublattice generated by products of primitive brackets.

   The proposed lifts establish surjectivity on the right and provide elements whose \(\delta^j\)-multiples lie in \(P\). They do not establish the missing kernel equality. Without it, the asserted simultaneous bases of \(H(S)\) and \(P(S)\), and therefore the elementary divisors \(\delta^j\), have not been justified.

   A plausible repair is an integral straightening lemma for identical slots. Such a lemma should track the normalization factors in the Plücker exchanges and prove that all kernel relations reduce to \([u,z]\) times bracket products on the remaining slots. The argument must include residue characteristic two. The induction on partially identified blocks and the preservation of the number \(j\) of copies of \(G\) should then be written explicitly.

   I have no counterexample to Proposition 6.1. Independent Smith calculations for the printed binary configuration and a four-branch ternary configuration agreed with its predictions in several six- and eight-slot multiplicities, including \((2,2,2,2)\). These checks support the proposition but do not resolve the general kernel issue.

   This gap affects Theorem 1.2 in the genuinely four-type non-CM case, its exact exponent statement, Remark 6.2, and the corresponding positive cases listed after Problem 10.1. It does **not** affect Theorem 1.1, the three-leaf criterion, or the depth-gap construction.

7. **The appendix checks are reproducible from the mathematical data in the PDF. Proposition A.1, p. 25; acceptance criteria on p. 22.**

   I independently reconstructed the determinant forms for all 127 nonempty even subsets in each family and the products over all 379 even-block partitions. The stated acceptance criteria were reproduced:

   | Check | First family | Second family |
   |---|---:|---:|
   | Criterion (1), including the strict inequalities | Passed | Passed |
   | Catalan rank on every even subset at depth \(3\) | Passed | Passed |
   | Full-set proper-product rank at depth \(3\) | \(13\) | \(13\) |
   | Rank after adjoining the single-block class | \(14\) | \(14\) |
   | Valuation minima for \(2,3,4\) blocks | \(-2,-4,-6\) | \(-2,-4,-5\) |
   | Proper-product ranks at depths \(0,1,2\) | \(14,14,14\) | \(14,14,14\) |

   The deduction for every \(N\ge3\) is then correct. The two-block minimum gives \(N-2\), and the minima from partitions with more blocks are no smaller.

   Proposition A.2, p. 26, also appears correct. In the determinant expansion, the selected leading terms give the unique maximal-weight contribution: every other selection lowers at least one row’s weight, while the total contribution from the two distinguished variables is fixed. Thus the determinant is nonzero. The degree-four interpolation argument works for \(p\ge5\), and the final kernel-dimension argument establishes separation. The paper correctly identifies the missing algebraic realization step.

The remaining arguments fit together coherently. Proposition 2.1 uses saturation correctly in passing from rational invariant spaces to tensor products of integral lattices. The CM proof in Lemma 5.2, pp. 12–13, avoids an integral eigenbasis and supplies the required unit-leading-word basis, including unequal conductors. These results, together with the four- and six-slot arguments, establish the stated scope of Theorem 1.1. The correspondence-closure arguments in Section 8 are consistent with the covering-degree explanation and correctly concern cohomology.

The exposition is generally clear. The introduction explains the distinction between algebraicity and divisor generation, the main proof has an identifiable chain of dependencies, and Section 9 usefully separates mathematical arguments from computational evidence. The principal organizational weakness is that Proposition 6.1 receives an outline despite carrying an additional headline theorem and a precise Smith formula.

My minor comments are as follows.

- **Remark 2.3, p. 6:** With \(v\) displayed as a \(2k\times k\) matrix, write the change of multiplicity coordinates as right multiplication, or explicitly define the notation \(gv\).

- **Theorem 7.6, Step 1, p. 18:** Give the contraction in the actual \(\nu\)-coordinates. For coordinate vectors \(q_0,\ldots,q_{r-1}\), it is
  \[
  \kappa(q\otimes(c,d))_j=dq_j-cq_{j+1},
  \qquad 0\le j\le r-2.
  \]
  This makes integral split surjectivity visible and avoids confusion with symmetric-power conventions involving binomial coefficients. Handle \(r=1\) separately or declare the target to be zero.

- **Proposition 6.1, p. 14:** Define the intermediate partially identified lattices and maps before the induction. Once the kernel issue is resolved, this will make the ballot-path multiplicities independently checkable.

- **Section 9, pp. 21–23:** Archive the verification material cited by filename as a stable journal supplement. The independent reconstruction above supports the numerical assertions, but readers should also be able to access the author’s stated certificates and verifier.

- **Introduction, p. 3:** Replace reliance on an accompanying “claim ledger” with a conventional, self-contained account of prior results and their hypotheses. Complete the abbreviated bibliographic entries.

- **Coda, p. 24:** Preserve the distinction between the conditional implication in Remark 10.4 and the application requiring the companion manuscript. The latter is not independently established by this submission.

The main theorem and the depth-gap results provide a strong mathematical core. The five specifically requested tests reveal no false central statement: the separation inference, selector injection, intrinsic class formula, and coordinate choices are sound; the four-type Smith argument contains an unresolved proof gap. A revised manuscript should supply the missing integral kernel argument and full induction for Proposition 6.1, or narrow the dependent claims. With that issue addressed, the paper would merit serious consideration for publication.