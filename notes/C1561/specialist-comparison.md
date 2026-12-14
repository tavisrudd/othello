# Comparative referee report

## Summary and contribution

The primary reader is a specialist in local Langlands correspondence, particularly one constructing polarized local parameters with prescribed residual conditions. The question is which finite sets \(C\) of Frobenius eigenvalue ratios can be excluded while retaining the freedom to exclude **every finite set \(B\) of eigenvalues**.

For an unramified quadratic extension \(E/K\), odd residue characteristic \(p\), even dimension \(n=p^a2^km\) with \((m,2p)=1\), and \(\ell\ne p\), Theorem 1.1 gives the criterion
\[
 C\cap R_\ell(H_f)=\varnothing\quad\text{for some }f\mid m,
 \qquad H_f=\operatorname{lcm}(2^tf,\operatorname{ord}_{m/f}(q^2)),
\]
where \(t=\max(0,k+1-v_2(q^2-1))\). Here \(R_\ell(h)\) contains the nonidentity \(h\)-th roots and additionally \(1\) when \(\ell\mid h\).

The mechanism combines a forced cycle on wild-inertia blocks with an induced representation permitting independent variation of paired cycle products. The representation and arithmetic lift may depend on the exclusions. Necessity already follows from the particular entry test \(B_*\), under weaker representation hypotheses.

## Significance and scope

The contribution is substantial within its specialist scope. The simultaneous criterion, the distinction between preparing alternatives and using summands together, and the common-lift construction go appreciably beyond entry avoidance. The consequence that arbitrary simultaneous exclusions are possible precisely when \(2n_{p'}\mid q^2-1\) is particularly clean.

Both versions contain essentially the same mathematics. B communicates its scope more accurately. Its abstract and README replace A’s “a criterion for avoiding a prescribed finite set of ratios” with “which finite sets of residual Frobenius ratios can be avoided for every finite list of forbidden eigenvalues.” This identifies the essential quantifier immediately.

## Correctness and major comments

**1. Theorem 4.3, p. 8.** B’s numbered equivalence is a material improvement. For fixed \(\ell,C\) and partition, the assertion is
\[
 [\forall B\text{ finite}\ \exists(\rho_1,\ldots,\rho_j,F)
       \text{ passing (2)}]
 \iff
 [\forall i,\ n_i\text{ even and admissible for }C].
\]
Each part may use its own divisor. The lift is common, the summands pairwise inequivalent, and cross ratios are tested.

A’s continuous sentence, “For every finite \(B\) there exists a sum … if and only if each \(n_i\) is even,” admits a false pointwise reading. For \(B=C=\varnothing\), the partition \(1+1\) works using the trivial character and the restriction of a ramified quadratic character of \(W_K\). Both have positive conjugate sign and value \(1\) on \(F^2\). Taking \(B_*\) establishes the intended necessity.

The sufficiency proof survives scrutiny. The adjustment \(\delta^{q-1}=\zeta_d^b\) makes \(\delta^d\) rational over \(K\), allowing compatible projections of one lift. Choosing depth after intersecting earlier kernels is essential. Conjugate duality preserves those kernels under \(F\), and the enlarged entry sets control both directions of cross ratios.

**2. The permutation and obstruction, pp. 2–4.** A’s “The exclusion of \(B_*\) forces its cycles to be even” has an ambiguous antecedent. B correctly specifies “the cycles of \(A\)” and “Frobenius acts by \(A^2\).” The distinction matters because Frobenius cycles can have odd length.

Lemma 2.1 correctly distinguishes equal wild types in different inertia spaces. The odd-dimensional reciprocal-spectrum argument excludes odd block cycles of \(A\). In Proposition 2.2 the valuation calculation gives \(v_2(r)\ge t\), and the simultaneous Chinese-remainder choices force the odd-part order on the *same* cycle. Merely computing the permutation order would leave a genuine gap.

I also checked the normal-basis and trace-lattice argument in Lemma 3.2 and the reciprocal variation in Proposition 3.3. Independence survives reduction through the \(p\)-power diagonal subgroup. The two quadratic exclusions and four exclusions per earlier root justify (6).

**3. Dimension ten, p. 2.** With \(q=3,\ell=7\), the obstruction sets are
\[
 R_7(H_1)=\{-1\},\qquad R_7(H_5)=\mu_5\setminus\{1\}.
\]
For \(B_*\), avoiding \(-1\) forces all four nonidentity fifth roots. Avoiding even one primitive fifth root forces \(-1\). Neither alternative forces a collision. Indeed one can add \(1\) to either admissible forbidden list.

B corrects A’s potentially misleading “must allow the fifth roots.” Its “The other choice” should explicitly name the \(f=1\) construction. The README’s unchanged “can force failure” is accurate, though less informative.

**4. Precedent and signs.** Peng’s Definition A.1.2 and discussion immediately preceding Lemma A.1.3 confirm the supercuspidal question. That lemma constructs sums of two-dimensional parameters under \(\ell\nmid2pr\), with additional \(q^2\) exclusions.

Peng’s A.2.2 proof, pp. 54–55, supplies the ordinary induction and polynomial used here. For odd \(r\), disjointness and the coprime-order character argument justify restriction. Squaring gives \(X^r-a^{\pm2}\), so the cross ratios have \(r\)-th powers \(a^{\pm4}\). The enlarged exclusions in §5.1 are valid without Peng’s additional hypothesis for his optional \(q\)-test. B appropriately credits this deduction and identifies its limits.

Bushnell–Henniart §§1.4, 6.3 and Sécherre Lemma 5.15(2), Proposition 9.8(1) support B’s revised attribution. Scholze Theorems 1.2 and 2.7 support the normalization and correspondence argument. Takanashi Lemma 4.3(i) supplies the split-group symmetry. B correctly separates that symmetry from the Weil sign proved independently in Lemma 3.2.

## Exposition and minor comments

The rendered proofs are legible and well organized. B’s principal regression is organizational. Moving the dimension-ten example inside “Relation to earlier work” interrupts the literature discussion and weakens its immediate connection to Corollary 1.2. Restore its standalone position while retaining B’s precision and a backward or forward reference to the restriction argument.

Both abstracts and READMEs could say “at most two” summands, matching Corollary 4.4, and specify blocks within inertia constituents.

## Editorial recommendation

**Recommend B for publication after minor revision.** Its quantifier repair, precise permutation description, improved attribution and separation of signs outweigh the modest organizational regression. I found no substantive mathematical regression or unresolved obstruction to publication in the arguments examined.
