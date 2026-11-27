# Referee report

**Manuscript:** *Reconstructing Projective Frames from Their Continuation Graphs*

## 1. Summary and contribution

The manuscript studies the graph of legal one-point continuations of a projective frame in \(\mathrm{PG}(2,q)\), with adjacency recording incompatibility of two continuations. Its main theorem establishes that, for \(q\geq9\), every graph automorphism extends uniquely to a semilinear collineation stabilizing the frame. The resulting group is \(S_4\times C_e\), where \(q=p^e\). An accompanying reconstruction statement treats isomorphisms between frame graphs.

The proof has two distinct ingredients. First, geometric clique bounds recover tangent traces and their four centre classes from the uncoloured graph. Second, the resulting four coordinate partitions encode
\[
x,\qquad y,\qquad x/y,\qquad (x-1)/(y-1).
\]
Compatibility of the two quotient expressions forces the induced symbol permutations to arise from a field automorphism.

The manuscript also provides:

- an extension to arbitrary fields with at least nine elements;
- an \(O(n^2)\) recognition algorithm over a supplied finite field, with coordinate certificates and a matching deterministic adjacency-query lower bound;
- an exact computational treatment of the finite boundary, including the exceptional groups at \(q=5,8\);
- general trace- and centre-recovery bounds, and examples explaining why fewer selected points do not give uniform rigidity.

I find the principal mathematical arguments sound. In particular, I found no substantive error in the arbitrary-field extension, the two algebraic lemmas, the local trace test, or the recognition theorem. The revisions requested below concern precision, explicit algorithmic specifications, and presentation of the computational proof.

## 2. Significance and scope

The strongest contribution is the combination of intrinsic partition recovery with the elementary algebraic argument that recovers the field structure. The five-vertex bound for non-tangent cliques gives a useful improvement over general intersection-hypergraph bounds and is responsible for reaching the sharp uniform threshold \(q\geq9\).

The partition-recovery strategy has an established precedent. The comparison with Latin-square graphs is appropriate: Proposition 2.4 of Bailey–Cameron–Praeger–Schneider recovers the three partitions by large cliques and disjointness. The manuscript’s additional work is the punctured table, the fourth coupled partition, and the resulting field rigidity. [Bailey–Cameron–Praeger–Schneider](https://arxiv.org/pdf/2007.10726)

Likewise, the discussion of the multipartite clique bound appropriately distinguishes the argument extracted from Francetić–Herke–McKay–Wanless from the stronger hypotheses of their stated lemma. [Francetić–Herke–McKay–Wanless](https://arxiv.org/pdf/1508.00951)

The recognition result adds substance beyond the automorphism computation: it constructs coordinates from an arbitrary input graph and provides a certificate whose correctness does not depend on the reconstruction search. The two-resolution phenomenon at \(q=8\) is also interesting because it identifies a concrete failure of geometric reconstruction.

The scope is specialized but coherent and suitable for a journal in finite geometry or algebraic combinatorics. The manuscript correctly limits reconstruction to the family of Desarguesian frame graphs; it does not establish recognition of arbitrary projective planes or rigidity for general arcs. The arbitrary-field result deserves greater prominence because it shows that the algebraic argument is not fundamentally finite.

## 3. Correctness

### Intersection representation and coordinates

**`prop:intersection`.** Correct. Legality ensures that each symbol is a tangent line, and two distinct continuation points cannot share two such lines. The argument establishing injectivity of \(x\mapsto S_x\) is necessary and is supplied.

**`prop:normal`.** Correct. The six secant equations give precisely the stated domain, and the four expressions label the four tangent pencils. Distinct legal points agree in at most one position.

### Recovery of traces and centres

**`lem:frame-clique`.** I checked the assignment argument and its characteristic-dependent possibilities. The proof is valid.

The initial reduction correctly produces a tangent containing three clique points if a non-tangent clique has at least six vertices. After sending this tangent to infinity, every outside clique point determines a permutation of the three affine centres. The subsequent cases exhaust pairs of nonidentity assignments:

- two distinct transpositions give a forbidden triangle-side direction;
- the two cycles satisfy the displayed determinant identity;
- a transposition together with a cycle forces the latter’s joining direction to be a triangle-side direction.

The determinant evaluates to \(1\) also in characteristics two and three. There is no hidden division by \(2\) or \(3\). The displayed five-clique over \(\mathbb F_7\) is correct and was reproduced by the witness checker.

For readability, the proof should explain explicitly that candidate points are retained only when they satisfy all three direction conditions and are legal and distinct. This is already implicit in the argument and is not a mathematical gap.

**`cor:frame-traces`.** Correct. Trace size \(q-3>5\), together with the preceding bound, proves both the characterization and maximality.

**`lem:centre-seeds`.** Correct. For two different centres, an illegal intersection of tangent lines must lie on the secant through the remaining two frame points. This gives at most one disjoint trace in another class. The edge-closure formula follows, and a mixed disjointness clique has at most four members.

### The algebraic lemmas

**`lem:isotopy`.** Correct, including the threshold \(q\geq5\).

The missing diagonal first forces \(\alpha=\beta\). The auxiliary choice
\[
y\notin\{1,s^{-1},(rs)^{-1}\}
\]
excludes at most three nonzero elements, so it is available when the multiplicative group has at least four elements. The applications of the punctured identity are legitimate. The separate inverse case supplies the remaining multiplicativity relation.

Finally, the argument \(AD=D\Rightarrow A=1\) is a complement argument, not a finite-cardinality argument. It remains valid over infinite fields.

**`lem:frobenius`.** Correct. The map \(z\mapsto1-\chi(1-z)\) permutes \(D\), so the second application of `lem:isotopy` is justified. For
\[
w=-z/(1-z),
\]
both \(w\in D\) and \(1-w=(1-z)^{-1}\) hold. Substituting into the translation identity and cancelling nonzero factors gives \(\lambda(1-z)=\chi(1-z)\), hence \(\lambda=\chi\). The final additivity argument correctly separates the case \(a+b=0\).

The paragraph extending these lemmas to two fields is also correct. A multiplicative-group isomorphism preserves the existence of nontrivial \(2\)-torsion, which detects characteristic two and identifies the image of \(-1\). No cyclicity or finiteness is needed.

**Suggested revision:** state the two-field versions formally, with equations interpreted in the target field. At present, a substantial generalization is carried by prose following finite-field statements.

### Rigidity, reconstruction, and Hamming extension

**`thm:main`.** Correct. Trace and centre recovery reduce an arbitrary graph automorphism to one preserving the four partitions; the algebraic lemmas then apply. The direct-product assertion is justified because normalized frame permutations are represented over the prime field. The faithfulness argument is valid.

**`cor:reconstruction`.** Correct. The vertex count distinguishes the finite field order in the relevant range. Composing with a projectivity reduces the assertion to `thm:main`, and faithfulness gives uniqueness.

**`cor:code-extension`.** Correct. The graph determines the entire restricted Hamming metric because distinct words have distance three or four. Recovery of the four partitions gives surjectivity of restriction. Distinct restricted partitions and occurrence of every symbol give injectivity.

The displayed formulas for \(s_1,s_2,s_3\) agree with the stated projectivities. The code size, minimum distance, and comparison with the Singleton bound are correct.

**`rem:small-order`.** Correct.

**`rem:arbitrary-fields`.** The extension is valid. The five-clique argument uses only finitely many points and field identities. The trace and centre characterizations therefore apply to infinite fields without a finiteness assumption. An infinite field gives infinitely many legal pairs, so a graph isomorphism cannot connect the finite and infinite cases. In the infinite case, the recovered fibre bijections—not graph cardinality—produce the field isomorphism.

Two wording changes would improve precision:

1. Replace expressions such as \(|F|-3>5\), when discussing infinite fields, by statements about deleting finitely many elements or about trace sizes.
2. Replace “fails trivially for \(q\leq4\)” by “the faithful, unique-extension conclusion fails for \(q\leq4\).” Nonfaithfulness and nonexistence of extensions are different issues; small graphs alone establish the former.

### General recovery bounds

**`lem:clique`.** Correct. For each nonempty part \(C_t\), the centres joining an outside point to its members are distinct and exclude the two identified centres. Summing gives \(k(k-2)+1\).

**`thm:traces`.** Correct. The lower bound \(q-\binom{k-1}{2}\) follows by removing intersections with secants through the other selected points. The maximal-clique argument is valid.

**`thm:centres`.** The counting proof is correct: a trace has at most \(\binom{k-2}{2}\) disjoint traces in another centre class, and consequently every mixed clique has at most \(k\binom{k-2}{2}\) members.

The phrase “have been recovered” should specify whether tangent lines are distinguished individually or represented solely by their vertex subsets. Outside the preceding recovery range, different tangent lines can have identical singleton traces. For example, a triangle in \(\mathrm{PG}(2,2)\) has one legal point, and its three tangent traces coincide as subsets. This does not affect the applications in the paper, where traces are large and distinct. A concrete clarification is to assume explicitly that the recovered traces are distinct subsets, or to formulate the theorem as applying after `thm:traces`.

The displayed sufficient thresholds are consistent with the two strict inequalities.

### Obstructions with fewer selected points

**`prop:one-point`.** Correct; the asserted decomposition follows directly from the lines through the selected point. A one-sentence proof would make this section uniform in presentation.

**`thm:rook`.** Correct. The coordinate-free bijection with pairs of tangents proves the rook-graph description. The two group-order formulas and the comparison for \(q\geq4\) are correct.

**`thm:triangle`.** Correct. Multiplicative automorphisms preserve the three fibre relations. For \(q\geq3\), traces contain enough points to force an ambient map preserving these partitions to fix the three centres. The resulting diagonal-semilinear form proves the assertion. The inversion argument for \(q\geq5\), and the \(q=3\) exception, are correct.

### Recognition and certificates

**`lem:seeds`.** Correct. An outside point has at most three neighbours in a trace, so four seed vertices exclude every outside point. The size test and the five-clique bound give the converse.

**`lem:local-trace`.** Correct. The use of open neighbourhoods is handled accurately. For two vertices on the same trace through \(v\), there are at least \(q-6\) common neighbours in \(N(v)\). For adjacent vertices on different traces, the four contributions are bounded by
\[
1,\quad1,\quad2,\quad2,
\]
giving at most six. Thus the threshold seven works at \(q\geq13\). The fallback at \(q=9,11\) is justified.

**`thm:recognition`: coverage.** Correct. Splitting at all vertices of \(B_1\cup B_2\) records every trace meeting either selected trace. A missed trace is disjoint from both. For every class except the class of \(B_1\), disjointness from \(B_1\) leaves at most one possibility; for that remaining class, use \(B_2\). Thus each class loses at most one trace.

In the induced disjointness graph on recorded traces, an edge within a class closes to its recorded part. Mixed cliques still have at most four vertices, whereas each recorded class has at least \(q-3>4\) members. Complementation therefore restores the missing traces.

**Table completion.** Correct. Missing row-column incidences identify the two alphabets, missing row symbols identify the third alphabet, and the missing column symbols restore the identity row. Testing the complete division table against exponent subtraction avoids assuming associativity of an unchecked table.

For arbitrary inputs, the rejection conditions should be enumerated more explicitly: unique row-column intersections, bijectivity of the missing-label matchings, and complete and consistent table entries. The implementation performs the relevant checks; the manuscript currently groups them under “inconsistent or nonunique entries.”

**Generator images and early rejection.** Correct. Once one abstract cyclic generator is fixed, its primitive images enumerate all isomorphisms to the supplied multiplicative group. On a genuine frame graph, any image passing the fourth-partition test already gives the required four fibre partitions. Hence rejecting after the first such image fails the final pairwise check does not cause a false negative. For arbitrary inputs, acceptance is certified by that final check.

**Cost analysis.** The \(O(n^2)\) bound is achievable as stated in the arithmetic/query model. The essential bounds also hold for arbitrary inputs passing the preliminary checks:

- only \(O(q)\) vertices undergo local splitting;
- each successful split contributes four sets, so only \(O(q)\) candidate traces arise;
- each split takes \(O(q^3)\);
- there are \(O(q^2)\) disjointness edges, with at most \(O(q^2)\) work per closure, including its clique check;
- table construction, cyclic-table search, and generator-image tests fit within the stated total;
- the final verification costs \(O(n^2)\).

The paper should explicitly specify ordinary representations supporting these bounds, including deduplication and field-element indexing. This is a modest implementation-detail omission, not a missing algorithmic idea.

**Optimality.** Correct for exact deterministic recognition from unrestricted adjacency queries. Flipping an unqueried unordered pair preserves the execution transcript but changes the required edge count. Thus every unordered pair must be queried on an accepted graph.

This lower bound does not separately prove optimality of the number of field operations, nor does it apply unchanged to a promised-regular input model. The theorem itself states the appropriate deterministic query claim; the abstract should retain that qualification.

**`prop:size`.** Correct, including the \(q=4\) case.

### Finite boundary and remaining assertions

**`prop:boundary`.** The exhaustive-cover methodology is valid. The recursive choice of an uncovered element, followed by all available covering sets, is complete and does not duplicate unordered covers. The manuscript accurately discloses the shared exact-cover recursion.

I performed the following read-only checks:

- the source/evidence/hash checker passed;
- recognition tests passed at \(q=9,11,13,16,17,19,25\), including the alternate \(\mathbb F_{16}\) model;
- the displayed geometric and exceptional-group witness checks passed;
- direct replay reproduced the clique, parallel-class, and resolution digests and expanded resolution lists at \(q=5,7,8,9,11,13\);
- the recorded permutation groups were enumerated and their adjacency preservation and resolution actions checked.

The complete `replay_boundary.py` invocation could not finish because `dreadnaut` is unavailable in this environment. I did not rerun Sage generation, the PDF rebuild, or independently authenticate the remote archive. These limitations should be distinguished from failures of the supplied mathematical or computational checks.

There is also a useful alternative upper-bound argument. The algebraic lemmas prove that the stabilizer of the geometric resolution has order \(24e\). If the exhaustive census finds \(r\) resolutions, then
\[
|\operatorname{Aut}(G_K)|\leq 24er.
\]
The verified generated groups attain this bound in every listed case. Consequently, nauty can serve as an additional cross-check rather than a necessary upper-bound premise.

**`cor:exceptional-groups`.** Correct. The verified relations give the commuting factors and trivial intersection, and their product has the full required order. The stated actions on the two resolutions follow.

**Scope remarks and open problems.** The description of the continuation complex’s minimal nonfaces is correct. The extremal bounds agree with the preceding results. The adjacency-list certificate observation is correct provided the verifier explicitly checks the claimed degree condition and the coordinate bijection; the current phrase “since both graphs are … regular” should state that the input’s regularity is checked.

## 4. Exposition and organization

The manuscript is generally clear and well organized. The separation between geometric recovery and algebraic rigidity gives the reader a usable proof outline. The recognition box and worked division-table example are helpful.

The most compressed material is the assignment calculation in `lem:frame-clique` and the two-field extension of the algebraic lemmas. These deserve slightly more formal treatment. Conversely, the introduction, reading guide, scope discussion, and verification appendix repeat several statements about reconstruction and computational independence; some shortening would improve pace.

The distinction between written proof, finite exhaustive computation, and source-integrity metadata is handled responsibly. In particular, the manuscript does not confuse hash checks with mathematical verification or claim formalization that is absent.

I would promote the arbitrary-field result to a theorem or corollary and state the algebraic lemmas in their natural two-field form. This would strengthen the presentation without changing the mathematics.

## 5. Major comments

These are the principal requested revisions, although none requires a new main proof.

1. **Make the arbitrary-field formulation self-contained.** State the two-field algebraic lemmas explicitly, specify the target-field interpretation of the equations, and replace informal infinite-cardinal subtraction. The current proof is valid but its full scope should not depend on readers translating finite-field notation themselves.

2. **Make the recognition specification fully auditable.** Enumerate the table-consistency checks, state the representation and arithmetic cost conventions, and explicitly note that successful local splits produce only \(O(q)\) candidate traces even on nongeometric inputs. Preserve the explanation justifying the single final pairwise check.

3. **Simplify the computational upper-bound justification.** Include the inequality \( |\operatorname{Aut}(G_K)|\leq24er \). It connects the exhaustive resolution census directly to the algebraic proof and makes the role of the independent automorphism packages clearer.

4. **Clarify the hypothesis of `thm:centres`.** Distinguish recovered vertex subsets from line-indexed traces, particularly when singleton traces coincide. An explicit distinctness hypothesis or restriction to the preceding recovery setting resolves the ambiguity.

## 6. Minor comments

1. **`lem:frame-clique`:** after introducing assignments, say explicitly that every outside clique point gives one assignment and that each assignment has at most one candidate.

2. **`lem:frame-clique`:** expand “agreement at \(u\) forces \(a=b\)” with the corresponding determinant equation. This would make the characteristic-two case immediately transparent.

3. **`lem:isotopy`:** display the inverse-case comparison once, rather than leaving the two applications of the punctured identity implicit.

4. **`lem:frobenius`:** “Compatibility with translation” is a better descriptive name than the internal label “frobenius,” especially after generalization to arbitrary fields.

5. **`rem:arbitrary-fields`:** distinguish failure of faithful unique extension at \(q\leq4\) from failure of every automorphism to have an ambient realization.

6. **`thm:recognition`, local splitting:** specify whether “each a clique” means a clique in the auxiliary local relation or in the original graph. The implementation checks the original graph; completeness and final soundness remain valid either way.

7. **`thm:recognition`, cost:** give a brief account of deduplication and primitive-element enumeration. Neither threatens the overall quadratic bound.

8. **Abstract and README:** consistently describe optimality as deterministic adjacency-query optimality.

9. **`prob:list-recognition`:** explicitly require checking \(4(q-4)\)-regularity before using equality of edge counts to certify the converse adjacency implication.

10. **Verification appendix:** retain the distinction between the archived census and the later recognizer and group supplements, and ensure the final revised bundle is durably deposited.

## 7. Editorial recommendation with reasons

**Recommendation: minor revision.**

The manuscript contains a coherent rigidity theorem, a valid arbitrary-field extension, a constructive recognition result, and an informative exact boundary classification. The proofs singled out for scrutiny withstand checking, and the computational results I could replay agree with the manuscript.

The requested changes concern explicit hypotheses, algorithmic specification, and presentation of the computational trust boundary. They do not require replacing the central arguments or changing the principal conclusions. Subject to these revisions, I consider the paper suitable for publication in a specialist journal in finite geometry or algebraic combinatorics.