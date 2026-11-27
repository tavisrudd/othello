# Referee report

All references below are to labels and source-line numbers in `m0n_forgetful_rigidity.tex`. I read only this manuscript; I did not consult the companion paper, computational bundles, repository notes, or external literature.

## 1. Summary and contribution

The manuscript studies the graph on ordered projective-line configurations modulo \(\mathrm{PGL}(2,F)\), with adjacency defined by agreement after forgetting one marking. Its principal result, Theorem `thm:main`, asserts that, in explicit stable ranges, every graph isomorphism is uniquely induced by a marking permutation and a field isomorphism.

The proof has three substantial ingredients:

- An algebraic reconstruction argument deriving a field isomorphism from preservation of four forgetful partitions.
- A field-general bound of ten on non-fibre cliques for \(n=5\), including characteristic-dependent refinements.
- For \(n\ge6\), recovery of fibres from triangles and recovery of their classes through common transversals.

The manuscript also treats partial collections of forgetful maps, reports exceptional finite automorphism groups, and proposes a deterministic recognition algorithm with coordinate certificates.

The central result is attractive: an uncoloured graph relation recovers both the underlying field and the labelled configuration structure, without regularity assumptions on the isomorphism.

## 2. Significance and scope

Assuming the claimed novelty, the stable-range rigidity theorem is a potentially substantial contribution to algebraic combinatorics and discrete geometry. The transition between \(n=5\) and \(n\ge6\) is particularly compelling. The ten-clique argument and the common-transversal reconstruction provide concrete mechanisms explaining that transition.

The comparison with automorphism theorems for \(\overline M_{0,n}\) is useful, provided it remains a comparison rather than an implication: the objects and admissible automorphisms differ substantially. The manuscript generally makes this distinction well.

The paper presently combines a strong structural core with several less fully secured extensions. In particular, the partial-graph theorem contains a false infinite-cardinality assertion, a transversal lemma is false under its stated hypotheses, and the recognition theorem’s running-time proof has gaps. These issues do not presently refute the principal stable-range theorem, but they prevent acceptance of the manuscript as written.

I cannot independently assess the priority claim in lines 255–259 from the permitted material.

## 3. Correctness

### Algebraic reconstruction

Lemma `lem:unique-agree` (lines 273–286) is correct. The requirement \(n\ge5\) supplies precisely the three common markings needed to fix the normalization.

The proofs of Lemmas `lem:isotopy` and `lem:field-iso` (lines 298–361) appear sound, including their small-field and characteristic considerations:

- In `lem:isotopy`, \(|F^\times|\ge4\) suffices to avoid the three excluded values in lines 313–315.
- The argument identifying \(\alpha=\beta\) uses surjectivity appropriately.
- The final scaling argument works for infinite fields as well: multiplication by \(A\) sends \(F'^\times\setminus\{1\}\) to \(F'^\times\setminus\{A\}\), forcing \(A=1\).
- In `lem:field-iso`, multiplicative-group isomorphism detects characteristic \(2\) through the existence of an involution. The substitution \(w=-z/(1-z)\) is legal for every \(z\in D_F\), and the subsequent divisions are by nonzero quantities.

Proposition `prop:stabilizer` (lines 363–407) also appears sound. The connected bipartite incidence graph \(K_{m,m}\) minus a matching correctly recovers induced partitions when \(m\ge3\). The overlapping coordinate in the two quotient maps then identifies their field isomorphisms. For infinite fields, the proof should avoid writing finite subtraction as though it were ordinary integer arithmetic, but the underlying connectivity argument remains valid.

### The ten-clique theorem

Theorem `thm:ten-clique` (lines 417–598) is the most intricate proof. Its overall structure is convincing.

The first counting step correctly forces a four-point fibre in a clique of size at least eleven. The projection formulas and cross-ratio encoding then give an injective map from outside vertices into the cross-ratio stabilizer.

The characteristic-\(2\) argument appropriately imposes adjacency in addition to permutation feasibility. In `eq:char2-dx`, the denominator \(a+y_0\) also requires attention: after substituting \(x_0=y_0^2\), the original denominator of \(y_4\) factors as
\[
y_0(y_0+1)(a+y_0),
\]
so its nonvanishing follows from the earlier legality condition. This should be stated explicitly.

The characteristic-\(3\) table is sufficiently explicit to make the elimination argument inspectable. For example, the simultaneous equations for \(D_1,D_2\) force \(y_0(1-y_0)=0\); those for \(T_4,D_3\) likewise force \(y_0^2=y_0\). These are indeed illegal. I found no evident characteristic exception undermining the stated upper bound.

Nevertheless, several important computations are compressed into “factoring out” and “direct substitution,” particularly lines 477–485 and 527–540. A short algebraic appendix giving the reduced factors and the exceptional-case eliminations would make this central proof substantially easier to audit.

The explicit ten-point table is valuable. The specialization claim in lines 570–573 should distinguish more carefully:

1. denominators;
2. factors ensuring vertex legality;
3. factors ensuring distinctness of different vertices.

The parenthetical exclusion of characteristic \(2\) appears intended to address the third item, but the current norm statement is ambiguous.

The finite sharpness assertions in parts (i)–(iv) are computational claims, not established by the displayed proof alone.

### Fibre and class recovery

Lemma `lem:n5-partitions` (lines 600–619) is correct under its stated size hypothesis. Together with the ten-clique bound, it gives a convincing proof of the \(n=5\) stable range.

Lemma `lem:no-triangles` (lines 640–658) is also correct. The normalization outside the three edge labels is exactly what fails at \(n=5\).

However, **Lemma `lem:transversals` is false as stated**. It assumes an arbitrary field, and part (ii) asserts an equivalence between existence of a common transversal and adjacency of the projections.

Take \(n=6\), \(I=\{1,\ldots,6\}\), and \(F=\mathbb F_5\). Every fibre has size
\[
q-n+2=1.
\]
Choose two distinct fibres in the same class. They are distinct singletons, and no singleton fibre can meet both. But their projections are distinct vertices of
\[
G_5(\mathbb F_5)=K_6,
\]
so the projections are adjacent.

The count \(q-(n-1)=0\) in the manuscript actually exposes this failure. The lemma can be repaired by assuming \(|F|\ge n\), or by separating the counting formula from the positive-existence assertion. Its stable-range applications already satisfy the stronger hypothesis.

Apart from this endpoint defect, the transversal proof appears sound. The connectivity argument in lines 719–722 should explicitly choose the three normalized markings so that every remaining affine coordinate corresponds to an available forgetful direction.

### Partial forgetful graphs

The diagonal permutation and multiplicative-automorphism constructions in lines 740–759 are natural and do preserve the specified adjacencies.

However, **Theorem `thm:k-of-n`(i) contains a false assertion for infinite fields**. Lines 209–210 claim
\[
|\operatorname{Sym}(D_F)|>6|\operatorname{Aut}(F)|.
\]
For \(F=\overline{\mathbb F_p}\), both sides have cardinality \(2^{\aleph_0}\): the field is countable and its automorphism group is the profinite group \(\widehat{\mathbb Z}\). Multiplication by six does not change this cardinality.

This does not disprove the claimed non-rigidity, but it invalidates the stated argument for infinite fields. A structural proof is required.

There is also an unproved intersection assertion in lines 746–749. To compare the diagonal symmetric group with the natural semilinear group, one must establish which marking permutations can act diagonally on all legal tuples, especially when \(k<n-3\) and omitted affine markings are present. The phrase “its diagonal action … has order at most 6” does not establish that classification.

Part (ii) is better supported: the subgroup fixing each selected partition is identified explicitly. The examples and the uniform finite-field totient assertion in lines 214–216 nevertheless deserve a brief proof or citation.

The \(n=5,\ k=4\) rigidity claim remains dependent on the cited companion paper. The present manuscript supplies the algebraic stabilizer, but not the necessary uncoloured partition-recovery theorem for that case.

### Finite computations

The manuscript commendably distinguishes several structural constructions from computational upper bounds, notably in Section `sec:boundary`.

However, the finite conclusions cannot be verified from the supplied manuscript. Appendix `sec:verification` names local repository paths and hashes without giving a public repository URL or persistent archive for these bundles. Each entry names two files but displays one hash without identifying its target.

This affects finite cases included in `thm:main` and `thm:k-of-n`, the sharpness clauses of `thm:ten-clique`, and the exceptional group and resolution claims. These are substantive parts of the paper, not merely illustrative computations.

### Recognition algorithm

Theorem `thm:recognition` requires revision.

**First, Step 2 does not establish its amortized bound on arbitrary inputs.** Lines 908–912 assume that every extracted \(f\)-clique covers \(\binom f2\) previously uncovered edges. Starting from an uncovered edge does not imply that all edges in its recovered clique are uncovered. Distinct maximal cliques can overlap in edges on malformed inputs; two triangles sharing an edge already illustrate the local obstruction.

Consequently, the claimed bound on the number of extractions does not follow. A simple repair is to reject immediately if a newly extracted fibre contains any previously covered edge. This preserves completeness for genuine instances and supplies the missing disjointness invariant.

**Second, subsequent steps assume partition structure not explicitly checked.** Step 3 verifies component counts and sizes, but Step 4 assumes each vertex has a unique fibre in every recovered class. That property needs an explicit check before the stated constant-time lookups.

**Third, the asymptotic statements require correction.**

- The \(O(Mn^2)\) assertion “on arbitrary inputs” must account for vertex-list processing and the \(O(N)\) initialization in lines 888–897. State \(O(N+Mn^2)\), or give an early-rejection implementation justifying the stronger bound.
- The estimates \(N=\Theta(q^{n-3})\) and \(M=\Theta(nq^{n-2})\) are not uniform when \(n\) varies with \(q\). The needed inequality \(q^4=O(M)\) can be proved directly without those assertions.
- The union–find implementation does not automatically give the literal \(O(mN_m)\) bound stated in lines 928–934. Use connected-component traversal or account for the data-structure overhead.
- Prefix bucketing and coordinate-key construction need explicit accounting in \(n\); a tuple is not generally a single RAM word.

The primitive-root chain search itself is a useful constructive idea. The independent final checker also provides a good route to soundness, provided legality, injectivity, and all malformed-input rejection conditions are explicitly implemented and bounded.

## 4. Exposition and organization

The principal proof architecture is clear, and the explicit formulas and tables are helpful. The distinction between fibres and fibration classes is maintained well.

The presentation would improve by separating three types of result more sharply:

- field-general mathematical theorems;
- computationally established finite extensions;
- algorithmic implementation claims.

The abstract is overloaded with thresholds, exceptions, group descriptions, and running times. It would be more effective to foreground the rigidity theorem and the clique/class-recovery mechanisms.

The central exceptional-characteristic calculations deserve more space than the application remarks. Conversely, internal bundle identifiers such as “C1255” should be replaced or supplemented by descriptive names meaningful to readers outside the repository.

## 5. Major comments

1. **Repair Theorem `thm:k-of-n`(i).** Remove the false infinite-cardinality inequality and prove non-rigidity structurally, including the intersection of diagonal permutations with the natural semilinear group.

2. **Correct Lemma `lem:transversals`(ii).** Its arbitrary-field formulation has the explicit \((n,q)=(6,5)\) counterexample above. Audit its statement and applications after imposing the appropriate hypothesis.

3. **Complete the recognition proof.** Establish the edge-disjointness invariant, verify recovered partitions before using them, and supply a uniform arbitrary-input complexity analysis. The current proof does not establish the advertised theorem.

4. **Provide an accessible computational supplement.** Include persistent locations, file-specific hashes, exact dependencies and commands, explicit sharpness witnesses, and precise descriptions of what each verifier checks. Clarify which results rely on trusted `nauty` output.

5. **Expand the finite algebra supporting the ten-clique theorem.** The proof appears promising, but its central characteristic-dependent reductions should be auditable without access to internal symbolic scripts.

## 6. Minor comments

1. **Lines 146–147:** At \(n=4\), forgetting a marking gives a constant map, so the graph is complete. Replace “no nontrivial forgetful relation” with this explicit statement.

2. **Lines 169–170:** Distinguish class recovery from the separate partition-preserving induction. “Reducing the stabilizer to \(n=5\)” currently compresses these two arguments.

3. **Lines 386 and 674:** Use separate finite and infinite formulations instead of expressions such as \(|F|-(n-3)\) in arguments involving infinite fields.

4. **Lines 802–828:** Supply short justifications or precise references for the particular subgroup embeddings and normalizer calculations. Abstract group names alone do not identify an embedding in \(S_n\).

5. **Lines 986–992:** Qualify the description of the Djoković–Winkler relation as “opposite edges in induced \(C_4\)’s.” That is not a general definition of the relation.

6. **Lines 1005–1012:** Clarify that real-coordinate determination concerns the entire configuration graph. The theorem does not imply reconstruction from an arbitrary finite collection of observed views.

7. **Lines 1021–1023:** Define “monomial/semilinear equivalence” for this configuration-valued alphabet and specify whether uniqueness refers to the code action or the ambient Hamming-space extension.

8. **Lines 1063–1069:** The statement that `thm:ten-clique` is independent of computation needs qualification because its finite attainment clauses are explicitly computational.

## 7. Reasoned editorial recommendation

**Major revision.**

The manuscript has a strong and potentially publishable structural core. I found no decisive counterexample to the main stable-range rigidity theorem, and its reconstruction strategy is persuasive.

Nevertheless, the present version contains a false assertion in a theorem, a lemma with insufficient hypotheses, and an incomplete complexity proof for a prominently advertised algorithmic result. Its computational theorem clauses also lack an accessible verification package in the manuscript.

These issues appear repairable without abandoning the central contribution. A revised submission should receive further mathematical review, particularly of the partial-graph non-rigidity argument and the recognition theorem, together with examination of the finite certificates.