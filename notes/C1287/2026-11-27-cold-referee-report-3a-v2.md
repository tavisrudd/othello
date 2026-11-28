**Referee report**

**Recommendation: Major Revision.**

The manuscript contains promising rigidity mechanisms, and several substantial arguments appear correct. However, the proof of the principal universal rigidity theorem has an unresolved lifting step, and the spherical example does not establish the claimed necessity of diagonal invariance. Consequently, the manuscript does not presently justify all its main conclusions.

This assessment uses the supplied manuscript and verification script as mathematical sources. I have not consulted the companion papers, literature, saved census JSON, or checksums. I audited the graph constructions computationally, but did not recompute the automorphism groups: `dreadnaut` is unavailable in this environment.

**1. Summary and contribution**

The paper associates graphs to configuration spaces modulo a permutation group. Two labeled configuration orbits are adjacent when deleting a common coordinate makes them equivalent; the paper also considers deletion of several coordinates and an unordered version.

Its four principal results are:

- A universal reconstruction theorem for free \(f\)-frame actions, under separation, connectivity, cycle, and diagonal hypotheses.
- A boundary theorem for star-transposition Schreier graphs when the acting group has minimal degree at least eight.
- A uniform bound on non-fibre cliques in the unordered graph, yielding recovery of a two-level incidence poset.
- Recovery of the one-outlier graph from the \(r\)-outlier graph using intrinsically characterized maximal cliques and common-fibre counts.

The proposed universal automorphism group is
\[
S_n\times N_{\operatorname{Aut}(\mathcal C)}(G)/G.
\]
Specializations include regular group actions, projective lines, and Euclidean or affine transformation groups. A finite census supplies examples below the sufficient theoretical thresholds.

The strongest conceptual features are the short-cycle recovery of coordinate classes, the bounded outside-neighborhood argument for unordered fibres, and the characterization of outlier fibres through domination by outside vertices.

**2. Significance and scope**

A correct theorem reconstructing an arbitrary permutation action from an uncolored configuration graph would be a substantial contribution. The regular-action specialization is especially attractive: it provides a uniform configuration construction recovering an abstract group and realizing its automorphism group.

The unordered and outlier results also have independent interest. In particular, the outlier argument identifies a graph-intrinsic substitute for “large fibre,” avoiding reliance on finite cardinality.

There are nevertheless two qualifications.

First, the general theorem has extensive hypotheses. Its significance depends on both a complete reconstruction proof and convincing verification of those hypotheses in useful families. At present, the unrestricted verification is compressed, and the affine applications rely on assertions and an unavailable companion theorem.

Second, the manuscript does not yet establish its position sufficiently broadly for a leading journal. Its related-work discussion principally compares the results with the author’s companion papers and Frucht’s theorem. A revision should explain the relationship with reconstruction results for configuration, injection, Johnson-type, and Schreier graphs. I make no priority judgment without consulting that literature.

**3. Correctness**

**The phase-transition lemma, Lemma 2.1.**  
The three arguments are sound.

For part (i), two witnesses agree on an admissible \(f\)-subframe outside the two omitted coordinates, so freeness forces them to coincide.

For part (ii), the same argument consistently aligns representatives around a triangle. A triangle with three distinct coordinate classes is then impossible; a triangle with two equal classes contradicts part (i).

For part (iii), an \(f\)-subframe outside the at most four relevant coordinates aligns the four representatives. Equality in coordinate \(i\) then forces the two endpoints in the \(i\)-fibre to coincide, after which part (ii) excludes distinct transversals. If the other endpoints already coincide, the transversals are identical. The recovery statements follow from (T1).

The thresholds are sufficient; the lemma does not establish their optimality, appropriately reflected in its title.

**Universal rigidity, Theorem 1.1.**  
Step 1 correctly recovers coordinate-value sets from connected slices. Diagonal invariance then forces the coordinate bijections within a chart to agree.

Step 2 contains a valid uniqueness-and-propagation argument **provided actual common extensions exist and their graph covers the stated overlap**. The definition of the frame-change graph does not quite ensure this; see Major Comment 2.

Step 3 correctly kills holonomy on the specified generating cycles: the unchanged frame coordinates and the auxiliary common points form an admissible \(f\)-frame fixed by the holonomy element. Subject to Step 2, this constructs compatible local maps and an injective global map using pair extension.

The principal gap occurs in Step 4. The proof asserts that the slot-labeled adjacency relation on the quotient frame graph is intrinsically recovered and then that paths in this quotient lift uniquely “by freeness.” Freeness on frames does not establish unique lifting for the adjacency graph described there. Different neighboring frames can have the same quotient vertex and slot label. Moreover, quotient adjacency can lose the distinctions between different alignments and their common-extension graphs.

This step is needed to show that the aligned images exhaust \(\mathcal F'(B',r)\). That exhaustion is then used to prove
\[
\varphi(b_r)=b'_r.
\]
Thus the problem occurs before global coordinatewise realization has been established. The subsequent inverse-map and conjugation arguments cannot repair it retrospectively.

Once coordinatewise realization and bijectivity are available, Step 5’s conjugation argument and kernel computation are correct. The coordinate permutation factor is also justified by the prior recovery of fibration classes.

I have not found a counterexample to the theorem itself. I do not regard its current proof as complete.

**Unrestricted configurations, Proposition 2.2.**  
The verifications of pair extension, frame separation, fibre size, slice connectivity, and diagonal invariance are correct.

The class-connectivity argument is valid after spelling out the use of spare points when coordinate targets collide. Adjacent distinct base orbits yield at least \(|X|-n\) distinct transversal edges because the retained frame is free.

The cycle-generation assertion is plausible and consistent with the intended injection graph, but its supplied proof is insufficiently explicit. The sentence saying that canonical paths differ by commuting and rerouting updates needs an argument ensuring that every intermediate tuple remains injective. Fresh-value choices for different targets must also be reconciled.

There are two literal problems in the concluding estimate:

- \(f\ge2\) is false when \(f=1\), although the proposition explicitly includes that case.
- An arbitrary four-cycle can lie entirely in one coordinate clique and use four values in that slot, so its frame union can have size \(f+3\), not \(f+2\).

Both are readily repairable: distinguish elementary two-coordinate squares from four-cycles with chords, and handle \(f=1\) directly. The stated cardinality assumptions leave enough spare points.

**Spherical example, Proposition 2.3.**  
The free-action statements are correct. Two distinct non-antipodal unit vectors determine a rotation; three vectors not on a great circle span \(\mathbb R^3\) and determine an orthogonal transformation.

Coordinatewise sign changes preserve the two indicated configuration families and commute with the diagonal orthogonal action. The stated kernels on generic configurations are also correct. Faithfulness of the full semidirect product additionally needs a generic configuration excluding nontrivial signed coordinate permutations; this is easy to supply.

However, the claimed conclusion about the necessity of diagonal invariance is not established. These spherical families also fail (T0), as detailed below.

For the non-antipodal family, the stated missing-pair graph really is a disjoint union of \(K_{2,2}\)’s. That description should not be extended to the no-three-on-a-great-circle family, whose forbidden-pair relation has further constraints.

**Concrete instantiations and Table 1, Corollary 2.4.**  
I checked all six rows.

| Row | Assessment |
|---|---|
| Regular action of \(G\) | The holomorph quotient is correct. The automorphism and group-recovery conclusions follow conditionally on Theorem 1.1 and Proposition 2.2. The size threshold is correct. |
| Projective line | Freeness on triples and the field-size conversion are correct. The normalizer identification is standard but should be explicitly stated or cited. |
| Orientation-preserving planar isometries | Freeness on pairs is correct, and the displayed similarity quotient is correct. The asserted abstract permutation-normalizer identification needs a more explicit justification. |
| Euclidean isometries in affine general position | The proposed normalizer quotient is correct inside the affine group. Verification of the universal theorem’s hypotheses is not supplied in sufficient detail. |
| Similarities and direct similarities | The two normalizer quotients are correct, subject to the same hypothesis-verification issue. |
| Special affine group | The determinant quotient \(\mathbb R^\times\) is correct, again subject to the same issue. |

For the last three rows, preservation of the admissible \(n\)-tuples must first be shown to recover affine dependence, before invoking the Fundamental Theorem of Affine Geometry. This is feasible because independent tuples extend, but should be written down.

The diagonal-invariance assertion for affine general position is explicitly imported from another manuscript. Under this review’s source restriction, I cannot certify that dependency. Thus “verified instantiations” is stronger than the supplied self-contained evidence supports.

**Star-transposition rigidity, Theorem 1.2.**  
This proof is correct.

Minimal degree at least eight excludes loops, collapsed generator edges, and additional closed reduced walks of length at most six: such a word has support at most seven. In the star Cayley graph, the reduced length-six identities are precisely the alternating two-generator relations. The triple-product argument correctly distinguishes a transposition from a four-cycle.

The hexagons recover colors: across an edge of another color, a unique hexagon transports the given color; across an edge of that color, the edge itself identifies it. Connectedness therefore gives exactly \(n\) intrinsic color classes.

The color-preserving automorphisms are the left-normalizer quotient. Right multiplication by the stabilizer of \(0\) supplies the coordinate-color permutations, commutes with the left action, and has trivial intersection with it.

The edge case \(n=2\), \(G=1\), gives \(C_6\), with
\[
\operatorname{Aut}(C_6)\cong S_2\times S_3,
\]
as claimed.

Corollary 3.1 follows from the stated normalizer facts. Its minimal-degree calculations are correct. The Mathieu normalizer assertion is externally cited rather than proved; I did not independently audit that citation.

**Unlabeled recovery, Theorem 1.3.**  
The proof is correct.

For a vertex outside \(L(S)\), an adjacency witness must map exactly \(n-2\) elements of \(S\) into \(Q\). Choosing an \(f\)-subset and its injective image bounds the possible group elements by
\[
\binom{n-1}{f}\binom nf f!.
\]
Each witness permits at most two extension points. The clique bound follows by covering the neighbors of one clique vertex with its at most \(n\) deletion fibres.

The separate intersection estimate correctly proves injectivity of \([S]\mapsto L(S)\). Together with the clique bound, it also establishes that the fibres are exactly the maximal cliques larger than the threshold.

The argument works for infinite fibres and does not require transitivity. It recovers the stated two-level incidence structure, not full unordered rigidity; the manuscript correctly leaves the latter open.

**Outlier recovery, Theorem 1.4.**  
Parts (i) and (ii) are correct independently of the universal reconstruction proof.

The outside-neighborhood argument uses \(n-2r\ge f\) exactly where needed to bound the number of witnesses. Each witness contributes at most \(r\) coordinate slices.

The distinctness argument for indexed fibres correctly uses the common retained coordinates to fix the alignment. The non-covering hypothesis then excludes containment in one slice.

The characterization by \(N_r\)-undominated maximal cliques is sound in both directions. In particular, for a non-fibre maximal clique, the selected outside vertices genuinely lie outside that clique and cover its intersections with the fibres through the chosen base vertex.

For common-fibre counting, all witnesses coincide on at least \(f\) retained coordinates. Consequently the count is
\[
\binom{n-t}{r-t},
\]
where \(t\) is the number of discrepancies under the unique witness. For \(1\le t\le r<n\), this decreases strictly with \(t\), yielding the required characterization of one-coordinate adjacency. The case \(r=1\) is included.

Part (iii)’s assertion that an outlier-graph isomorphism recovers the one-outlier graph follows. Its final normalizer formula remains conditional on Theorem 1.1.

The unrestricted sufficient bound is correct: avoiding the finitely many slice constants while choosing the \(r\) distinct variable coordinates gives the stated bound. Substitution yields \(60+5=65\).

**Verification script.**  
The script faithfully constructs the graphs described in the manuscript:

- Regular-action vertices are normalized by left multiplication so that the first coordinate is the identity.
- Retained subtuples are normalized in the same way.
- Each deletion set is processed separately, preventing accidental identification of different coordinate classes.
- The unordered construction correctly identifies both configuration orbits and deletion-subset orbits.
- The non-transitive example uses actual tuple orbits rather than regular-action normalization.

I checked the four multiplication tables for identity, associativity, and the Latin-row property, and audited all ten constructed graphs for symmetry and absence of loops. The resulting counts were:

| Example | Vertices | Edges |
|---|---:|---:|
| \(S_3\), labeled, \(r=1\) | 120 | 300 |
| \(C_7\), labeled, \(r=1\) | 360 | 1,800 |
| \(D_4\), labeled, \(r=1\) | 840 | 6,300 |
| \(Q_8\), labeled, \(r=1\) | 840 | 6,300 |
| \(C_7\), labeled, \(r=2\) | 360 | 14,400 |
| \(D_4\), labeled, \(r=2\) | 840 | 60,900 |
| \(Q_8\), labeled, \(r=2\) | 840 | 60,900 |
| \(C_{13}\), unordered | 99 | 1,788 |
| \(\operatorname{AGL}(1,17)\), unordered | 49 | 873 |
| Non-transitive \(C_3\) | 240 | 600 |

These agree with the manuscript wherever counts are supplied. This construction audit did **not** validate the claimed automorphism orders or recorded JSON hash.

The `dreadnaut` interface appears appropriate. Conversion through floating point is harmless for the small integer orders claimed here, although not a satisfactory general exact-order parser.

**4. Exposition and organization**

The overall organization is effective: definitions and main results are followed by separate proofs, applications, and computational evidence. The manuscript distinguishes sufficient cutoffs from experimental observations and does not present finite computations as proofs of the general results.

The main exposition problem is compression precisely where the argument is most delicate. The quotient frame graph, its edges, alignments, and path transport require explicit definitions. Currently, “adjacency,” “edge,” and “lift” carry more information in Step 4 than was actually defined or recovered.

The application section similarly compresses substantial geometric verifications into “hyperplane avoidance.” In a paper advertised as universal, readers need to see how the abstract cycle and diagonal hypotheses are checked.

The notation \(\Gamma_n(X,G)\) suppresses the configuration family even when several families on the same \(X,G\) are discussed. This is particularly confusing in the spherical proposition.

**5. Major comments**

**(a) Supply a valid replacement for the quotient-path lifting argument.**

An explicit example shows why the stated justification is insufficient. Take
\[
X=\mathbb F_{11},\qquad G=\operatorname{AGL}(1,11),\qquad f=2,\qquad n=6
\]
with unrestricted configurations. The action is free and transitive on ordered pairs. Hence the quotient frame graph has one vertex. Starting at \((0,1)\), the frames \((0,2)\) and \((0,3)\) are distinct slot-2 neighbors projecting to the same quotient vertex and slot adjacency.

Thus that adjacency information does not determine a unique lift.

An edge-orbit multigraph with appropriate oriented-edge data may support a lifting argument. But then the paper must define that object and prove that the configuration graph recovers its additional data. Alternatively, prove the needed correspondence of frame components directly from configuration edges and chart maps.

**(b) Close the common-extension existence loophole.**

A graph on the singleton \(U_B\cap U_{\widetilde B}\) is connected and nonempty even when there is no common extension. Since \(n-f\ge4\), a singleton overlap cannot contain the variable coordinates of such an extension.

Consequently, the frame-edge definition can formally admit an edge to which Step 2’s argument does not apply. Require that the common-extension graph contain an edge, explicitly require a common extension together with the needed coverage/connectivity, or prove that the other hypotheses exclude the singleton case.

This is a deficiency in the stated argument, not a demonstrated counterexample satisfying all hypotheses.

**(c) Correct the necessity claim for diagonal invariance.**

For the non-antipodal spherical family,
\[
U_B=S^2\setminus\{\pm b_1,\pm b_2\}.
\]
For every frame \(B_1\in\mathcal F(B,r)\), the point \(-b_r\) remains excluded from \(U_{B_1}\). Therefore
\[
\{b_r,-b_r\}\subseteq
\bigcap_{B_1\in\mathcal F(B,r)}(S^2\setminus U_{B_1}),
\]
contrary to (T0).

The example exhibits extra sign symmetries and failure of diagonal invariance, but also fails frame separation. It therefore does not show that diagonal invariance is independently necessary under the remaining hypotheses.

Either weaken the claim throughout, including the abstract, or provide an example satisfying the other hypotheses.

**(d) Complete the unrestricted cycle-generation proof.**

Provide a precise elementary-cycle reduction, with admissibility checked at every move. Correct the \(f=1\) estimate and distinguish elementary squares from arbitrary four-cycles.

**(e) Substantiate the affine applications.**

Give a lemma verifying the required separation and connectivity conditions, including cycle compatibility, and state precisely the imported diagonal-rigidity theorem. Until this is done, the last three table rows should be presented as conditional applications.

**6. Minor comments**

- In the abstract, graph isomorphisms are described as induced by point bijections; the coordinate permutation must also be mentioned.
- The setup allows \(n=f\), although \(\mathcal C_{f+1}\) and the one-point forgetful maps then fall outside the defined range. Restrict those definitions to the range where they are used.
- Define \(U_S\) for unordered \((n-1)\)-sets explicitly.
- Replace “pairs of ordered \(f\)-subsets” in the counting arguments with “an \(f\)-subset and an injective assignment of its points to the target set.” This makes the single factor \(f!\) transparent.
- State explicitly the projective-line normalizer fact used in Table 1.
- Expand the planar-isometry normalizer justification, particularly how the abstract action recovers circles or affine structure.
- Clarify that the \(K_{2,2}\) missing-pair description concerns the non-antipodal family.
- Move the definition of \(N_r\)-undominated before Theorem 1.4.
- Specify the working directory and required `nauty` installation in the manuscript’s replay instructions; the script docstring is clearer on this point.
- Label the small-order computations as selected examples rather than suggesting an exhaustive census over groups or parameters.
- The deck-overlap discussion would benefit from an explicit admissible range of \(n\) and a brief explanation of the implication involving the complement automorphism and twin permutations.

**7. Editorial recommendation**

**Major Revision.**

The Schreier theorem, unordered fibre bound, and outlier reconstruction mechanism provide a substantial mathematical core. The computational construction is aligned with the definitions, and I found no error in those independent arguments.

Nevertheless, the central universal theorem is not currently proved: its global reconstruction depends on an unjustified quotient-lifting assertion. The spherical necessity claim is also incorrect as stated, and the applications require fuller verification.

I would support reconsideration after these issues are resolved. Acceptance at the level of the proposed journals would additionally require a clearer account of novelty and significance beyond the companion-paper framework.