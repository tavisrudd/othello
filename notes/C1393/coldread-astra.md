# Referee report

**Manuscript:** *Infinite-Dimensional Griffiths Groups of \(E^3\) Outside a Thin Set of Rational \(j\)-Invariants*

**Recommendation:** Major revisions before a first DOI stamp. The central arguments are promising and substantially more convincing than the manuscript’s auxiliary claims and literature positioning. I did not find a fatal obstruction in the two-prime construction or the explicit \(t_0=49\) argument, but several assertions need correction before the note should be presented as a finished mathematical result.

## Summary and contribution

The manuscript proposes three principal results:

1. For each fixed \(R\), the rational Griffiths group of \(E^3_{\overline{\mathbf Q}}\) has dimension at least \(R\) for all but finitely many rational \(j(E)\).
2. Outside a finite exceptional set, an explicit local condition (W) implies infinite dimension; the rational \(j\)-invariants failing (W) form a thin set.
3. Infinite dimension holds for the explicit value
   \[
   j(E)=\frac{13027640977}{21609},
   \]
   corresponding to \(t_0=49\), without Cadoret’s specialization theorem or Serre’s open image theorem.

The main construction combines the Shnidman–Sweeting tower of \(2\)-isogenous Legendre curves with specialization of an existing nonzero \(17\)-adic Abel–Jacobi class. Its distinctive feature is the coordination of two local requirements along a single global tower: one prime supplies the twist-sign separation, while another supplies repeated nonvanishing. The passage from a finite collection of independent classes at the explicit base point to a cofinite bounded-rank statement is also attractive.

If established in the stated form, these results would be a meaningful advance from particular arithmetic families to rational points on the \(j\)-line. The distinction between “every fixed finite rank cofinitely” and “infinite rank outside a thin set” is substantive and is generally maintained correctly. The finite-box computation is supporting evidence for (W), rather than a certification of infinite rank for its individual entries; the manuscript states this limitation clearly.

## Scope of this review

I read the supplied TeX manuscript, inspected the verification script and recorded JSON, and ran `replay.sh` successfully in a temporary copy of the bundle. The replay verified the recorded checksums and regenerated the JSON byte for byte.

I consulted the following cached external texts, limited to the relevant statements and surrounding arguments:

- Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*, arXiv:2612.00332v1: principally Lemmas 5.1, 5.3 and 5.4 and the discussion surrounding Conjecture 7.1.
- Shnidman–Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction*, arXiv:2612.00336v1: Section 13, including Theorem 13.2, Lemma 13.3 and its independence argument.
- Cadoret, *Representations of étale fundamental groups and specialization of algebraic cycles*: the setup and Corollary 4.4.2, with its surrounding specialization discussion.
- Schoen, *The Chow group modulo \(\ell\) for the triple product of a general elliptic curve*: Proposition 3.1 and its proof.

I did not independently inspect the original sources for the Buhler–Schoen–Top table and specialization calculations, Nori’s two lemmas, Zhang’s formula, Beauville’s decomposition, Serre’s lifting and exceptional-image results, Mazur’s theorem, or the relevant modular-curve genus calculations. These remain imported dependencies rather than independently checked components of this report. No web search or repository history was used.

## Major comments

### 1. The claimed full \(2\)-adic image conflicts with the manuscript’s Kummer lemma

This is a concrete internal inconsistency.

The Kummer lemma states that, for the specified untwisted Legendre model and a basis lifting \((P_0,P_1)\), every Galois matrix has the form
\[
\begin{pmatrix}
1+2a&2b\\
2c&1
\end{pmatrix}\pmod4.
\]
Thus its lower-right entry is always \(1\pmod4\). In particular, its image cannot equal
\[
\Gamma(2)=I+2M_2(\mathbf Z_2),
\]
whose reduction modulo \(4\) includes matrices with lower-right entry \(3\). This also excludes \(-I\) from that image.

Consequently:

- The second assertion of Corollary \(\ref{cor:kummer}\), under the assumption that the image of \(E'_{t_0}\) equals \(\Gamma(2)\), has an impossible hypothesis for the models under consideration.
- The discussion of the “generic \(2\)-adic image \(\Gamma(2)\)” in the boundaries paragraph is incorrect for this family.
- The literature positioning needs qualification.

The cached Shnidman–Sweeting preprint does indeed print the full-\(\Gamma(2)\) hypothesis and the subsequent density-one remark quoted here. Thus this is not simply an inaccurate transcription by the present author. Nevertheless, the present manuscript proves a Kummer formula that exposes the conflict and cannot repeat the density-one interpretation without addressing it.

The author should determine the appropriate actual image subgroup, formulate any intended exact criterion for that subgroup, and distinguish carefully between what the cited preprint states and what has been verified. Alternatively, delete the unnecessary full-image corollary and the corresponding generic-image discussion.

This does **not** appear to invalidate the central two-prime proof: that proof uses containment of a sufficiently deep congruence subgroup, which remains compatible with the mod-\(4\) restriction.

### 2. The asserted resolution of the bounded-degree case of Conjecture 7.1 is overstated

The extension remark says that the bounded-degree nonvanishing result “settles the bounded-degree case” of Shnidman–Sweeting’s Conjecture 7.1.

The cited conjecture concerns a general one-parameter family with Hodge-generic generic fiber and an infinite-order complex Abel–Jacobi image. The cited paper explicitly says that the particular \(S_4\)-family used here is **not** Hodge generic.

The manuscript establishes a statement about this particular family, not the bounded-degree case of that general conjecture. The claim should be replaced by an accurately scoped comparison. A useful result does not need this stronger attribution.

Moreover, the implication from non-torsion \(x_t\) to a nonzero Griffiths class should retain the non-CM qualification used elsewhere, or explicitly remove the finitely many bounded-degree CM parameters. Cadoret’s nonvanishing conclusion and the subsequent passage to Griffiths groups are separate steps.

### 3. The bounded-degree extension of the infinite-rank theorem does not follow “verbatim”

The rational-\(j\) proof removes a finite set of \(j\)-invariants with inadequate mod-\(17\) image over \(\mathbf Q\). It then uses the solvable Legendre splitting extension and quadratic twisting to preserve \(\mathrm{SL}_2(\mathbf F_{17})\).

For algebraic \(j\) of arbitrary fixed bounded degree, the same finite-exception argument at the fixed prime \(17\) is not supplied. Faltings gives finiteness of rational points on a fixed high-genus curve; it does not give finiteness of all points of every prescribed bounded degree. For sufficiently large degree bounds, modular curves have infinitely many points of bounded degree.

The bounded-rank specialization argument plausibly extends after increasing its degree bound and treating bounded-degree CM values. The infinite-rank theorem requires an additional argument controlling the \(17\)-adic image or a replacement for that part of Step 2. These two extensions should be separated. The unsupported infinite-rank extension should either be proved or removed.

## Correctness of the central arguments

### The \(17\)-adic checkpoint in Steps 2–3

The central group-theoretic mechanism appears sound, with some exposition needed.

The presence of \(-I\) in the \(17\)-adic image gives the stated vanishing of invariants and torsion-freeness of the relevant \(H^1\). Writing a nonzero class as \(17^e y\), with \(y\) primitive, also uses finite generation, or at least \(17\)-adic separatedness, of the cohomology group. This standard input should be stated.

Sah’s lemma is correctly applied: \(-I\) acts by \(-1\) on the odd symmetric power, and \(-2\) is invertible. The conclusion that restriction remains nonzero modulo \(17\) is valid, but the clean explanation applies the same vanishing argument to \(T/17\), with the finite group \(G_{17}\) acting through its reduction. Merely saying that the class modulo \(17^{e+1}\) restricts nontrivially would not establish this stronger assertion.

Once this is made explicit, irreducibility of \(\operatorname{Sym}^3(\mathbf F_{17}^2)\) gives surjectivity modulo \(17\), and Nakayama gives the full translation subgroup modulo \(17^{e+1}\). The semidirect-product description follows.

The perfectness argument is convincing. A perfect group has trivial image in a finite \(2\)-group, so the intersection with the finite \(2\)-division field lies in the determinant extension. The subsequent choice of a compatible determinant is legitimate.

The phrase “the eigenvalue-\(1\) direct summand” should be made more precise. When \(d=1\), or when other eigenvalues coincide modulo \(17\), this is not a uniquely distinguished eigensummand. What is needed is the explicitly chosen monomial coordinate in \(\operatorname{Sym}^3\) on which \(\operatorname{diag}(1,d)\) acts as \(1\). That coordinate provides the required projection even when eigenvalues coincide.

The local detection argument then works. Its conclusion is nonzero integral localization, potentially torsion locally; global torsion-freeness is what converts this into global non-torsion. The manuscript uses this distinction correctly.

### Hensel eigenlines and synchronization of the two primes

The inequalities in the Hensel lemma are sufficient. The stated congruence modulo \(2^{2k+1}\) yields the required eigenline precision, and the displayed shear lies in the available congruence subgroup. Thus the exact conjugation of the Frobenius eigenline to the preselected global line is justified.

The order of construction is important and is handled well: the tower is fixed first at the prime witnessing (W), and the second prime is subsequently adapted to that tower. This avoids making unrelated sign choices at the two primes.

The induction showing that the conjugated Frobenius fixes every \(K_n\) is credible. The invariant cyclic subgroup of order \(4\) forces the relevant upper-right entry modulo \(4\) to vanish; the Kummer lemma then fixes the chosen square root. Unramifiedness of the division fields at an odd prime of good reduction gives the degree-one residue extensions.

Two details deserve a few additional sentences:

- Explain that conjugating the Frobenius lift changes the identification of the coefficient module but preserves the nonzero localization assertion.
- Expand the injectivity argument for the finite residue map \(F\), keeping track of the labeled \(2\)-torsion points and the unique eigenline continuation. Recovering merely an isomorphism class of elliptic curves would be weaker than recovering the labeled Legendre parameter needed here.

I found no contradiction in this synchronization argument.

The norm calculation in Step 5 is correct. The non-square norm obstructs the new twist from becoming a square after adjoining the earlier twist roots, because those earlier elements already lie in \(K_{N-1}\) and contribute squares to the norm. The use of common multiples of the two periods is appropriate.

### The explicit theorem at \(t_0=49\)

The arithmetic checks support the stated value:
\[
j(E'_{49})=\frac{2353^3}{3^2 7^4}
=\frac{13027640977}{21609}.
\]
The relation with Schoen’s \(E_{47}\) is accounted for by an explicit \(2\)-isogeny and the correct quadratic twist. Schoen’s Proposition 3.1 supplies the required nonvanishing and its proof supplies the mod-\(17\) image assertion.

The alternative transvection argument is also appropriate: \(v_7(j)=-4\), with \(17\nmid4\), supplies nontrivial unipotent inertia after the usual potentially multiplicative reduction description; combined with irreducibility, this forces the required large image. A brief reference for this standard local statement would improve the presentation.

The square classes \(-1,-3,715\) are independent. Their multiquadratic extension is unramified at \(17\), while the relevant cyclotomic extension is ramified there. Together with perfectness, this justifies the disjointness used to obtain a single Chebotarev prime satisfying both local requirements.

The valuation induction is correct. It would be clearest to distinguish the normalized discrete valuations on \(K_n\) from the extension of \(v_7\) normalized by \(v_7(7)=1\). In the latter convention,
\[
v_7(t_n)=2^{1-n}\qquad(n\ge1).
\]
This forces every step after the first to be quadratic.

The argument genuinely avoids the two ineffective theorems named in its statement. It still depends on the imported cycle comparison and nonvanishing results; that dependence is appropriately acknowledged.

### The cofinite bounded-rank theorem

The specialization strategy is convincing, subject to the imported cycle formalism and the explicit theorem.

A finite tower cover carrying the chosen cycles is the correct setting. Independence at the selected point implies generic independence, and Cadoret’s Corollary 4.4.2 provides the required bounded-degree specialization statement once the Lie-invariant part vanishes.

The degree estimate is sufficiently generous if \(\deg(B^\circ/U)\) denotes the degree over \(\mathbf Q(t)\), including the constant-field contribution. This convention should be stated. The proof should also explicitly take a finite normalization before removing the boundary, so that the finite set of omitted fibers and the existence of points above the remaining parameters are transparent.

The exclusion of the rational CM values is appropriate for the final passage from projected Abel–Jacobi independence to independence modulo algebraic equivalence. The proof should end with the explicit resulting rank inequality rather than stopping immediately after defining \(\Phi_R\).

### Thinness and the \(1728-v^2\) family

The Hilbert irreducibility argument is sound in outline. The four generic square classes are independent by valuations and the constant class \(-1\); preserving the Galois group of a suitable finite Galois closure preserves the relevant relative degree and hence the specialized independence. The finite branch and bad-specialization set should be included explicitly in the thin exceptional set.

The identity for \(J(t)-1728\) is correct. For \(j=1728-v^2\), \(v\ne0\), it indeed produces a square root of \(-1\) in each parameter field. The manuscript correctly presents this as failure of a sufficient criterion, not as proof that (W) fails. This distinction should be retained.

## Verification bundle

The replay passed. In particular, the supplied computation reproduces:

- The Landen, norm and \(J(t)-1728\) identities.
- The \(t_0=49\) arithmetic and listed small witness primes.
- The finite residue-graph checks.
- The generation calculations modulo \(8\) and \(16\).
- Witnesses for all \(4406\) non-CM rational values in the stated box, with largest least witness prime \(941\).

The script is readable and uses exact arithmetic for the substantive computations. The checksums in the manuscript agree with the supplied files.

There are two worthwhile improvements:

1. The script records Boolean checks but does not itself fail when one becomes false. The current replay detects differences from the recorded JSON, which is useful, but explicit assertions of the intended mathematical conditions would make the checker more robust.
2. The output retains aggregate witness statistics rather than a witness \((p,r)\) for every rational \(j\). Recording those witnesses, ideally with their residue cycles, would permit a smaller independent certificate checker.

The finite matrix calculations do not prove the infinite \(2\)-adic generation assertion, and the graph computations do not prove the all-primes periodicity proposition. They should continue to be described as finite checks supporting the separate proofs.

## Exposition and minor comments

The manuscript has a recognizable mathematical structure and avoids a drafting-history narrative. Nevertheless, it needs editorial tightening.

- The abstract is overloaded. It should emphasize the three main conclusions; the square-class criterion and finite-box result can move to the introduction.
- Repeated “Status. Conditional on the imported results” paragraphs blur the distinction between reliance on established theorems and reliance on unverified statements in recent preprints. A single precise dependency paragraph would be clearer.
- The points \(P_1,P_2\) on the quartic reuse notation already assigned to elliptic \(2\)-torsion points. Rename one pair.
- “Every point of order two maps to \(X=0\)” in the Landen proof should exclude the kernel point, which maps to the identity.
- The notation \(\iota_e\) as an Abel–Jacobi embedding with \(e=e_0=\frac12(P_1+P_2)\) needs clarification: \(e_0\) is a rational divisor class, not a chosen point. Explain the rational-cycle convention or choose a genuine base point and use the translation comparison.
- The phrase “its two quadratic characters” is imprecise. The quotient in question has two independent quadratic characters and three nontrivial ones.
- Replace repository-specific bundle paths in the deposited manuscript with a stable supplementary-material reference and a portable replay instruction.
- The assistance disclosure is concise and appropriately separated from the mathematical argument.

## Editorial recommendation

I recommend **major revisions before the first DOI stamp**.

The core proof architecture deserves serious consideration, and the successful replay supports its explicit arithmetic components. The required revision is not a request for more numerical experimentation. It is a request to resolve the incompatible full-image assertion, correct the claim concerning Conjecture 7.1, and either prove or withdraw the bounded-degree infinite-rank extension. The principal proofs also need the relatively short clarifications identified above.

After these changes, the rational-\(j\) results and the explicit theorem could form a strong, focused note. In its present form, the manuscript includes mathematical and literature claims that should not be preserved as-is in its first permanent version.
