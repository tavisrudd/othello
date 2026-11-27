**Referee report**

*Scope: I reviewed only `papers/m0n-forgetful-rigidity/m0n_forgetful_rigidity.tex`. References below are to its source lines and LaTeX labels. I did not inspect the cited computational bundles, other manuscripts, or external literature.*

### 1. Summary and contribution

The manuscript studies the graph on \(M_{0,n}(F)\) in which two configurations are adjacent when they agree after forgetting one marking. Its principal claim, Theorem `thm:main`, is that, above explicit field-size thresholds, this uncoloured graph determines the field and the configurations up to marking permutations and a field isomorphism.

The proof has three substantive components:

- Reconstruction of field operations from preservation of four forgetful partitions.
- Recovery of fibres and their partition classes from the graph.
- A separate analysis of \(n=5\), where non-fibre cliques occur, culminating in a sharp universal bound of ten.

The manuscript additionally claims an exact threshold for partial collections of forgetful maps, describes exceptional finite automorphism groups, and proposes an efficient recognition algorithm.

The central reconstruction problem is attractive. The stable-range rigidity argument appears substantially stronger than several ancillary claims, which currently contain false statements or significant proof gaps.

### 2. Significance and scope

Recovering field structure from a single adjacency relation on configurations would be a meaningful contribution to algebraic combinatorics and discrete geometry. The distinction between \(n=5\) and \(n\ge6\) is particularly appealing: the former requires a genuine clique analysis, whereas the latter admits a short normalization argument excluding non-fibre triangles.

The partition-preserving algebraic argument and the common-transversal construction give the work a coherent mathematical core. The exceptional finite cases could also be valuable if their proofs and computational dependencies were presented adequately.

The comparison with automorphism theorems for \(\overline M_{0,n}\) is appropriately described as a counterpart, rather than an immediate extension: the underlying objects and permitted maps differ. I have not independently verified the novelty claims or the descriptions of the cited literature.

For a strong research journal, the paper needs tighter control of its scope. The abstract currently presents the threshold, boundary classification, and algorithmic complexity with a level of certainty that their proofs do not support.

### 3. Correctness

**The algebraic stabilizer argument is largely convincing.**

Lemma `lem:unique-agree` (lines 251–264) correctly uses three retained markings to eliminate projective ambiguity.

Lemma `lem:isotopy` (lines 276–299) handles the punctures carefully. The auxiliary choice excludes at most three elements of \(F^\times\), so the hypothesis \(|F|\ge5\) suffices. The final argument \(AD_{F'}=D_{F'}\Rightarrow A=1\) is valid also for infinite fields, because multiplication by \(A\) moves the omitted element \(1\) to \(A\).

Lemma `lem:field-iso` (lines 301–337) also appears correct. For \(z\notin\{0,1\}\), the substitution
\[
w=-z/(1-z)
\]
is defined and belongs to \(D_F\). The denominators used subsequently are nonzero. The characteristic-two argument is sound, although it would help to say explicitly that a multiplicative-group isomorphism preserves the existence or absence of an element of order two.

The induction in Proposition `prop:stabilizer` (lines 339–378) is credible. The relevant incidence component is a complete bipartite graph minus a matching, with at least three vertices on each side; its connectedness should be stated explicitly. The two projections indeed retain a common coordinate when \(n\ge6\).

**The ten-clique argument appears viable, but its exceptional algebra deserves fuller presentation.**

In Theorem `thm:ten-clique`:

- The incidence argument forcing a four-point fibre is correct (lines 405–415).
- The projection formulas `eq:proj` and cross-ratio identity `eq:chasles` have the expected form. Legality of the four intersections justifies the denominators and cross-ratio differences.
- The permutation encoding and the \(V_4\)-coset argument provide a plausible and effective bound.
- The harmonic and characteristic-three refinements are considerably more compressed than the generic argument.

In particular, lines 493–505 give equations for groups of permutations without specifying which permutations belong to each group. A small table would make the characteristic-three verification independently auditable. Similarly, the characteristic-two calculation at lines 461–463 should display the three factorizations rather than describe their products verbally.

I did not find a contradiction in these reductions. These requests concern making a central characteristic-sensitive proof adequately inspectable, rather than an identified counterexample.

The ten-point construction at lines 513–522 would benefit from a table of its five fibre coordinates. This would simultaneously verify legality, distinctness, adjacency, and the asserted profile after reduction to every allowed characteristic. The finite sharpness examples in parts (i)–(iv), however, are explicitly delegated to external computations; they are not proved in the supplied manuscript.

**The stable-range fibre recovery is convincing, subject to local repairs.**

Lemma `lem:n5-partitions` (lines 526–545) gives a clean recovery argument. Together with the ten-clique bound, it supports the \(n=5\) stable-range proof.

Lemma `lem:no-triangles` (lines 565–582) is correct: normalizing three markings outside the three proposed edge directions forces a contradiction.

Lemma `lem:transversals` needs several corrections and additions:

- Line 612 contains the tautology \(z_j=z_j\), where coordinates of the two configurations need to be distinguished.
- At lines 622–624, the forbidden union has **\(n\)** points, not \(n-1\). The correct calculation is
  \[
  (q+1)-n=q-(n-1).
  \]
  Thus the stated answer and thresholds are consistent, but the displayed justification is not.
- The “if and only if” at lines 628–629 requires the converse observation that a common transversal between two fibres of the same class induces adjacency of their quotient points.
- At lines 617–618, agreement outside \(\{i,j\}\) should be supplemented by a legality argument for the proposed intersection. The existing transversals supply this, but agreement alone does not automatically guarantee a legal configuration.

These appear repairable without changing the stated stable-range thresholds. I found no counterexample to Theorem `thm:main` in its noncomputational range.

**The exact \(k\)-of-\(n\) threshold is not correct as stated.**

Theorem `thm:k-of-n` (lines 187–204) has both quantifier and conceptual problems.

First, the subgroup assertions lack a nonemptiness hypothesis. For example, \(n=7\), \(F=\mathbb F_5\) gives an empty configuration space. Its automorphism group cannot contain \(\operatorname{Sym}(D_F)\cong S_3\). An action on an empty set is not a subgroup embedding.

More importantly, the displayed coordinate actions need not be *additional* symmetries beyond marking permutations. For \(k=n-2\), inversion
\[
(x_1,\ldots,x_{n-3})\longmapsto(x_1^{-1},\ldots,x_{n-3}^{-1})
\]
comes from swapping the two omitted markings \(0,\infty\). Thus
\[
\operatorname{Aut}(F^\times)\supsetneq\operatorname{Aut}(F)
\]
does not by itself establish failure of semilinear rigidity.

There are explicit counterexamples to the claimed implications under the natural meaning of semilinear rigidity:

- For \(n=5\), \(k=2\), \(F=\mathbb F_5\), select the two variable markings. The six vertices are ordered distinct pairs from \(\{2,3,4\}\), and the graph is \(C_6\). Its full automorphism group is already the natural marking group \(S_2\times S_3\).
- For \(n=5\), \(k=3\), \(F=\mathbb F_5\), select the maps with coordinates \(x,y,x/y\). The graph is the triangular prism. Its triangles are
  \[
  \{(2,3),(2,4),(4,3)\},\qquad
  \{(3,2),(3,4),(4,2)\},
  \]
  with matching edges
  \[
  (2,3)(3,2),\quad (2,4)(3,4),\quad (4,3)(4,2).
  \]
  Its full automorphism group is \(S_3\times C_2\), again the natural marking group. Nevertheless,
  \(\operatorname{Aut}(\mathbb F_5^\times)\cong C_2\) strictly contains
  \(\operatorname{Aut}(\mathbb F_5)=1\).

For general \(I\), the natural marking subgroup is the image of
\[
S_I\times S_{I^c},
\]
not merely \(S_k\). The manuscript needs to define “semilinearly rigid” for partial graphs and compare its proposed extra automorphisms with this full natural group.

Consequently, the unconditional “if and only if” in the abstract, line 69, is untenable. It also ignores the small-field exceptions explicitly stated elsewhere in the paper.

**The finite group classifications require additional arguments.**

Proposition `prop:normalizer-tower` (lines 697–720) correctly invokes the centralizer formula for a transitive coset action. But a permutation centralizing the \(S_n\)-action need not preserve the graph: it may permute the orbitals defining adjacency.

Thus the successive assertions “yielding \(\operatorname{Aut}(G)=\cdots\)” require:

1. Verification that the proposed normalizer-quotient elements preserve adjacency.
2. An upper bound excluding further automorphisms.
3. Verification of the asserted direct-product structure.

The proposition supplies no proof of these steps. They may be computationally established, but that dependence must be explicit.

Similarly, Proposition `prop:piecewise-frob` (lines 731–754) proves at most a lower-bound construction, conditional on its external adjacency check. Commuting with \(S_5\times\operatorname{Aut}(\mathbb F_9)\) does not establish centrality in the full graph automorphism group before that full group is determined. The concluding equality requires the computational upper bound. The assertion about the two resolutions is also not proved there.

**The recognition theorem is not established by the supplied algorithm sketch.**

Theorem `thm:recognition` (lines 764–809) has a substantial gap in Step 4. “Fixing two initial labels” and “propagating” do not specify an algorithm. The manuscript must explain:

- The propagation rules.
- Why they recover every label, including over nonprime fields.
- How unresolved choices and inconsistent assignments are handled.
- Why some attempted initialization succeeds on every positive instance.
- The total cost across all attempted initializations.

The count of \(O(q^2)\) anchor pairs does not establish an \(O(q^3)\) total runtime without a bound on the work per attempt. Proposition `prop:stabilizer` proves uniqueness up to field automorphisms; it does not provide the missing algorithm.

There are additional complexity issues:

- Step 2 explicitly marks \(\binom f2\) edges, so its claimed \(O(nf)\) cost per fibre is false when \(f\) is large relative to \(n\). This particular defect is repairable: an \(O(nf+f^2)\) bound can still fit the claimed overall budget.
- Quotient construction and induced partition recovery need precise descriptions; the union–find sentence is insufficient.
- The data structures and computational model for deterministic bucketing, adjacency tests, and field arithmetic must be specified.
- Runtime and rejection behaviour must be justified on arbitrary inputs, not only genuine forgetful-map graphs.

The final coordinate checker can guarantee soundness of an accepted output. It cannot establish completeness or the claimed runtime of the preceding construction.

**The boundary and computational scope are overstated.**

The “complete” finite boundary omits nonempty small cases. For example, \(G_5(\mathbb F_4)\) has two vertices and no edges, and \(G_6(\mathbb F_5)\) has six vertices and no edges. A boundary classification restricted to fibres of size at least two should say so.

The open problem at lines 864–868 says only \(q=13\) remains computational among rigid finite \(G_5\) cases, whereas Theorem `thm:main` and its proof explicitly treat both \(q=11\) and \(q=13\) computationally. A noncomputational \(q=11\) argument is missing if that sentence is intended literally.

Appendix `sec:verification` distinguishes some computational dependencies, but provides only repository-local paths and abbreviated hashes. It does not make those computations independently reproducible from the manuscript. I therefore regard the finite classifications and finite attainment claims as reported computational results, not independently verified conclusions of this review.

### 4. Exposition and organization

The main progression—algebraic reconstruction, exceptional \(n=5\) geometry, then higher-\(n\) recovery—is effective. The two-field formulation is a strength, as is the decision to include the algebraic core rather than merely cite it.

The presentation becomes less reliable when it moves from the central proof to broader claims. The abstract and introduction compress conditional statements into unconditional slogans, while the finite classifications and algorithm receive less proof than their prominence warrants.

I recommend separating:

- The stable-range mathematical rigidity theorem.
- Carefully qualified partial-graph results.
- Explicitly computational finite classifications.
- A fully specified algorithmic theorem, if retained.

The characteristic-sensitive clique calculations deserve more space. The algorithm needs an actual construction, not additional motivational prose. The citation to the companion continuation preprint should also include a stable identifier and the exact theorem being used.

### 5. Major comments

1. **Replace or substantially revise Theorem `thm:k-of-n`.** Its subgroup assertions need field-size hypotheses, and its nonrigidity implications fail to account for the natural permutations of omitted markings. The \(\mathbb F_5\) examples above contradict the advertised threshold under the natural interpretation.

2. **Prove or withdraw Theorem `thm:recognition` in its present form.** Coordinate propagation, completeness, and the deterministic complexity bound are not established.

3. **Complete the proofs of the finite automorphism-group identifications.** Normalizer quotients do not automatically preserve adjacency or determine the full automorphism group. Distinguish structural proofs, computational lower bounds, and computational upper bounds.

4. **Supply a publication-quality computational supplement.** It should have a stable location, exact execution instructions, field representations, full hashes, and a clear account of what each computation certifies. Include explicit small sharpness examples where practical.

5. **Align the abstract, boundary claims, and appendix with the actual hypotheses and dependencies.** In particular, remove the unconditional threshold claim, qualify “complete boundary,” and resolve the \(q=11\) inconsistency.

### 6. Minor comments

1. Table `tab:regimes`, lines 176–177: under the definition at lines 383–385, a two-vertex clique is contained in its edge fibre. Thus “Max non-fibre clique \(=2\)” should be “none,” or the terminology should be changed.

2. Line 563, “non-fibre cliques disappear completely,” is consistent with that definition; the table should agree.

3. “Linear space” at lines 157 and 560 is potentially misleading. The fibres form a partial linear space; not every pair of vertices lies on a fibre.

4. Line 473 uses \(1/2\) in a case discussion that includes characteristic two. Define the harmonic exceptional set only where those expressions exist.

5. Correct the coordinate typo at line 612 and the forbidden-set count and arithmetic at lines 622–624.

6. “Orthogonal” in the abstract is not explained and is misleading for an intersection matrix \(6(J_6-I_6)\), whose entries are not constant.

7. In Proposition `prop:piecewise-frob`, disjointness of all five special fibres does not follow solely from \(x=y=-1\) being illegal. Add the marking-symmetry argument and the fact that \(-1\) has singleton anharmonic orbit in characteristic three.

8. At lines 752–753, introduce \(u=(x,y)\) before referring to its Frobenius image.

9. The coding paragraph, lines 838–844, needs the relevant range hypotheses. Unique agreement gives a lower bound on minimum distance; equality requires an edge. Clarify whether “Hamming-isometry group” means isometries of the code or ambient Hamming-space automorphisms preserving it.

10. The benchmark figures should specify hardware and what preprocessing is included.

### 7. Reasoned editorial recommendation

**Major revision.**

The central stable-range rigidity result appears promising and potentially suitable for a strong journal. Its algebraic reconstruction and fibre-recovery mechanisms form a substantial mathematical contribution.

The manuscript is not presently acceptable, however. The partial-graph threshold is incorrectly formulated and includes false implications; the recognition theorem lacks its essential constructive proof; and several finite classification statements omit necessary arguments or rely on computational evidence not adequately exposed in the submission.

These are theorem-level issues rather than cosmetic defects. A substantially revised paper, possibly narrowed to its strongest mathematical core, would merit a fresh review.