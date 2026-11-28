**Recommendation: Major Revision.** The manuscript contains a promising rigidity argument and interesting exact examples. I found an incorrect coordinate-change formula in a central proof, together with several places where essential arguments are compressed beyond what is appropriate for the stated generality. I did not find a counterexample to the main theorems; the principal error appears repairable without changing the advertised cutoff.

I read only the two requested files. I also executed the finite-enumeration portions without nauty and independently replayed the nine-clique calculations using exact Gaussian-rational arithmetic. The full nauty/SymPy replay was unavailable: SymPy and dreadnaut were not installed in the accessible environment, and the read-only filesystem prevented starting the specified Nix environment. Consequently, the automorphism-group orders below are source-audited, not independently recomputed. I did not inspect the JSON certificate or the cited companion papers.

1. **Summary and contribution**

   The principal result asserts sharp thresholds for semilinear rigidity of partial forgetful-map graphs:

   \[
   k\ge n-d-2\quad\text{in the projective case},\qquad
   k\ge n-d-1\quad\text{in the affine case}.
   \]

   These assertions concern arbitrary infinite fields and finite fields exceeding explicit bounds, including the smallest admissible configuration sizes.

   The main technique reconstructs geometric hyperplane slices as undominated maximal bicliques of a forbidden-pair graph. Disjointness then reconstructs pencils, and functional dependence reconstructs the frame. Field reconstruction completes the argument. The affine proof supplies a useful punctured multiplicative-web lemma.

   Additional results comprise intrinsic cross-dimension rigidity, a maximal non-fibre nine-clique over \(\mathbb Q(i)\), small-field censuses and exceptional Gale behaviour, and explicit division-ring obstructions.

2. **Significance and scope**

   Recovering the field and frame from an uncoloured graph at the connectivity threshold is a substantive rigidity result. The biclique characterization is the most conceptually interesting contribution. The treatment of critical configurations, where non-fibre triangles prevent the usual clique recognition, is also important.

   The affine argument offers more than a routine translation: the deleted hyperplane supplies additive information that upgrades a multiplicative isomorphism to a field isomorphism.

   The finite examples are valuable illustrations, particularly the second resolution at \(q=7\) and the Baer-subline characterization. They remain small-order classifications rather than general structural explanations. The MDS-code formulation is an interpretation of the configuration-space result; the manuscript does not establish a separate coding-theoretic theorem.

   The division-ring examples are correct and instructive, but comparatively elementary and somewhat detached from the main reconstruction theorem. The title and abstract give these secondary topics disproportionate prominence.

   Subject to correction and fuller presentation, the work merits consideration by a specialist combinatorics or finite-geometry journal. The two supplied files alone do not establish the novelty or broader significance needed for a stronger editorial judgment.

3. **Correctness**

   **Theorem 2.1: forbidden-pair rigidity.** The reconstruction strategy withstands scrutiny.

   - The hyperplane counting estimate is sufficient under the stated cutoff.
   - The converse biclique argument correctly constructs outside dominating vertices. In its first case, the existence of \(w_H\) should explicitly be justified using adjacency to the selected \(z_2\notin H\).
   - The disjointness argument correctly bounds mixed cliques by \(M\binom{d+2}{d}\).
   - The functional-dependence calculation identifies the four-element tops. The exceptional Johnson-graph symmetry at \(d=4\) is genuinely excluded by retaining the ternary relation.
   - The separate treatment of \(d=2\), and the subsequent recovery of stars for \(d=3\), are appropriate.
   - Diagonal recovery is valid because pencil values separate points. This separation deserves an explicit sentence.
   - Projection to four-frame-point quotients and agreement of the resulting field maps are plausible and coherent. The final field-reconstruction step nevertheless depends on companion results whose precise hypotheses are not reproduced here.

   There is a small missing justification in the converse functional-dependence argument: the linear combination killing the chosen frame point must not define a removed frame hyperplane. This follows because it contains the assumed nonempty intersection with \(U\), but should be stated.

   **Theorem 1.1(i): projective threshold.** Normalization at the threshold, coordinate connectivity, pair extension, and recovery of the forbidden-pair graph fit together correctly. The displayed hyperplane-avoidance bounds are generous enough for the constructions described.

   The critical non-fibre-clique bound is sound: after fixing the three edge classes, the diagonal transition is uniquely determined. At \(d=2\) this gives the advertised bound \(25\).

   The subsequent critical class-reconstruction argument contains an incorrect coordinate transformation; see Major Comment A. A corrected calculation appears to preserve the degree-two bound and hence the advertised cutoff.

   The below-threshold construction supplies graph automorphisms supported on a base fibre. However, the argument excluding their being natural automorphisms requires a proper semilinear fixed-point argument, especially over finite fields. The manuscript incorrectly describes a finite-field point set as Zariski-dense.

   **Corollary 2.2: cross-dimension rigidity.** Conditional on the preceding reconstruction and the cited stable-range fibre lemma, the proof is convincing. Minimum connected class count recovers \(n-d-2\); finite undomination recovers the pencil slices; infinite maximal disjointness cliques recover \(\binom{d+2}{3}\). Strict monotonicity then recovers \(d\). There is no apparent circular use of the unknown dimension.

   **Proposition 3.1: the nine-clique.** I independently replayed its arithmetic with an exact \(\mathbb Q(i)\) backend. The results agree with the manuscript:

   - nine distinct legal configurations;
   - exactly one common deletion coordinate for every vertex pair;
   - the six stated fibre profiles;
   - determinant and coordinate-difference prime support exactly \(\{2,5\}\);
   - zero additional common neighbours among the forty candidate constructions.

   The maximality argument is exhaustive. An extension must form a non-fibre triangle with at least one of the two chosen anchors. Its transition is uniquely determined over the ground field, so passing to an extension \(K/\mathbb Q(i)\) creates no additional candidates.

   The reduction statement is also justified: the denominators remain invertible, legality and distinctness survive, and the deletion identities remain valid. The manuscript appropriately claims a legal reduced clique, without asserting maximality in positive characteristic.

   “All 40 unique triangle completions” is inaccurate wording: these are forty class assignments producing candidate completions, some potentially invalid or repeated.

   **Proposition 3.2 and Table 1.** The finite-field construction and normalization routines correctly enumerate ordered configurations modulo the relevant frame action. The chosen polynomial models for \(\mathbb F_8\) and \(\mathbb F_9\) are appropriate.

   I reproduced these numerical assertions:

   | Case | Reproduced result |
   |---|---|
   | \(X(3,6)(\mathbb F_7)\) | 140 vertices; fibres of size 7; Gale preserves adjacency; 60 fixed/conic configurations; 0 of 120 fibres preserved |
   | \(X(3,6)(\mathbb F_8)\) | 390 vertices; fibres of size 13; Gale fails to preserve adjacency |
   | \(X(3,6)(\mathbb F_9)\) | 882 vertices; fibres of size 21; Gale fails to preserve adjacency |
   | \(X(3,7)(\mathbb F_7),X(3,7)(\mathbb F_8)\) | 120 and 1200 vertices; all stated \(q=8\) component sizes |
   | \(B^{(3)}(\mathbb F_8),B^{(3)}(\mathbb F_9)\) | 240 and 420 vertices; cross-pencil disjointness counts 180 and 210 |
   | \(X(4,7)(\mathbb F_9)\) | 180 bases with fibre 28; 30 with fibre 36; the asserted Baer-subline equivalence |
   | Affine table rows | 66, 540, and 3360 vertices; the stated 31-component histogram |
   | Maximum non-fibre clique sizes | Exactly \(7,8,9\) for \(q=7,8,9\) |

   The maximum-clique search is logically exhaustive: the two label permutations generate \(S_6\), every non-fibre clique contains a non-fibre triangle, and the seeded Bron–Kerbosch search examines its possible extensions.

   Every “Natural” and “Idx” entry in Table 1 is arithmetically consistent with the claimed groups. The code constructs the appropriate graphs for all reported automorphism orders, including the required bipartition colouring for \(B^{(3)}\). I cannot certify the nauty output without replaying it.

   The conic determinant is correct in characteristic two as well. A geometrically singular conic cannot contain a six-arc, so identifying the determinant-zero locus with smooth-conic configurations is legitimate.

   The puncturing/shortening interpretation is reasonable, but “point-projection graph” should be defined explicitly rather than introduced only through an equivalence claim.

   **Lemma 4.1: punctured multiplicative web.** I found no error. In particular:

   - characteristic two correctly makes \(S_0\) empty;
   - the exceptional \(b=2\) argument excludes enough values to make both square identities valid;
   - the associativity comparison excludes at most six nonzero elements;
   - \(|F|\ge8\) is sufficient;
   - the final recovery handles the exceptional diagonal value as well.

   Coordinate and ratio maps are bijective because their foliations are preserved by a bijection and their leaf sets are fully represented. Making this explicit would improve the statement.

   **Lemma 4.2 and Theorem 1.1(ii): affine reconstruction.** The ratio-slice reconstruction is sound. The slice \(c=-1\) is indeed valid for \(d\ge2\), including characteristic two. The \(d=3\) triangle/star distinction is handled correctly.

   The passage from the punctured web to a common multiplicative map, equality of the constants, and then additivity is valid. The unique-full-row argument excludes \(b'=0\), and the treatment of \(-1\) covers both characteristics.

   The critical affine class-reconstruction step omits the coordinate-transition estimate needed to justify the stated cutoff; see Major Comment B. This omission also appears repairable.

   **Proposition 5.1: division rings.** Both asserted obstructions are correct.

   The normalized frame stabilizer is simultaneous inner conjugation. The quaternion tuples are distinct because an inner automorphism fixing \(\mathbf i,\mathbf j\) fixes their product, while the three stated deletions do agree. Adding distinct central real markings preserves the argument.

   Anti-automorphisms normalize the projective-line action through the stated generators. Quaternion conjugation exchanges the two displayed orbits after an inner rotation. For at most two remaining quaternion coordinates, simultaneous negation of their imaginary parts is realizable by a rotation.

   The higher-dimensional right-collinearity counterexample is correct. Its conclusion concerns the specified coordinatewise affine-chart map; it should not be read as ruling out division-ring correlations or dualities.

4. **Exposition and organization**

   The main proof has a useful four-step organization, but too many central transitions are expressed as “hence,” “as in,” or citations to companion papers. This is especially problematic when the transition establishes a finite-field cutoff or handles the smallest configuration size.

   The paper would benefit from separating:

   - geometric reconstruction of forbidden-pair graphs;
   - graph-theoretic recovery of forgetful classes;
   - arithmetic reconstruction of the field.

   A compact lemma listing all hyperplane-avoidance consequences would make the constants auditable. The affine critical transition should be written out rather than left implicit.

   The computational appendix is unusually concrete and useful. It should distinguish computed data, asserted identities, and conclusions derived mathematically from those data.

5. **Major comments**

   **A. Incorrect projective coordinate-change formula.**

   In the critical \(n=d+4\) argument, replacing \(e_s\) by \(x=[x_1:\cdots:x_{d+1}]\), while retaining the other frame vectors and \(\mathbf1\), does not give
   \[
   y_r=(x_r-x_s)^{-1}
   \]
   up to fixed nonzero scalars.

   With the natural ordering of the replacement frame, the old point \(e_s\) has normalized coordinates
   \[
   y_s=1,\qquad y_r=\frac{x_r}{x_r-x_s}\quad(r\ne s).
   \]
   The missing numerator depends on the configuration and cannot be absorbed into a fixed scalar.

   The intended bound appears salvageable. Two-supported forms pull back to equations of degree at most two. For a three-supported form with coefficient sum zero, use
   \[
   \frac{x_r}{x_r-x_s}=1+\frac{x_s}{x_r-x_s}.
   \]
   The constant terms cancel; after clearing denominators, a nonzero factor \(x_s\) can be removed on \(U\), leaving degree at most two.

   The revised proof must include the cases involving coordinate \(s\), explain nonvanishing of the resulting equation, and cover the possible exchanged frame markings. This is an error in the proof as written, not merely a notation issue.

   **B. Missing affine transition estimate.**

   In the critical affine argument, pairwise forbidden relations are described in different normalizations. This alone does not establish the uniform bound on outside neighbours within one fixed class parametrization.

   There is a short repair. In homogeneous barycentric coordinates, put \(S=\sum_rX_r\). Replacing frame vertex \(s\) by the variable point sends the old vertex \(s\) to coordinates
   \[
   Y_s=S,\qquad Y_r=-X_r\quad(r\ne s).
   \]
   Consequently, ratio hyperplanes pull back to hyperplanes. This supplies the factor \(M\), rather than \(2M\), required by the affine cutoff. The manuscript should provide this calculation and the resulting domination bound.

   **C. The finite-field faithfulness argument needs a rigorous replacement.**

   A finite set of rational points is not Zariski-dense in projective space over the algebraic closure. More importantly, the proof needs to establish that a natural semilinear action fixing an entire base fibre is trivial.

   State and prove the required fixed-point lemma for complements of bounded hyperplane arrangements, with an explicit finite-field estimate dominated by \(q_0(d,n)\). Explain separately how varying moving coordinates eliminates their permutation. Apply the same lemma in the affine proof.

   This concerns the sharpness direction of the main theorem, not just terminology.

   **D. State the imported rigidity results precisely.**

   Theorem 2.1 imports field reconstruction from \(G_{5,4}\), and the main theorem repeatedly imports a free-frame graph lemma. These are essential dependencies. Include their exact statements, finite-field restrictions, and the versions for partial sets of colours.

   I do not claim those cited results are false. Their applicability cannot be fully verified from the supplied manuscript, particularly where an assertion for a full graph is used to reconstruct classes in a partial graph.

6. **Minor comments**

   - Define “semilinearly rigid” explicitly, including faithfulness and uniqueness.
   - Distinguish \(\operatorname{Iso}(F,F')\), an isomorphism set, from a group when \(F\ne F'\).
   - Replace “40 unique triangle completions” with “40 candidate class assignments.”
   - Clarify that the universal clique bound is obtained independently of the large-field fibre-recognition cutoff.
   - Explicitly justify the inference from computed automorphism order to rigidity by identifying the faithful natural subgroup in each small case.
   - `nauty_aut_order` converts through floating point below \(10^{18}\). This is harmless for the small tabulated orders, but unsafe as a general exact-integer parser above \(2^{53}\). Parse decimal output exactly.
   - Several census claims are recorded rather than asserted directly. This is acceptable with a trusted `--check` certificate, but adding assertions for the headline vertex counts, Gale behaviour, and expected group orders would make the script more self-checking.
   - The projective `fibre_size` field samples one fibre. Assert uniformity where a single value is reported.
   - The framed division-ring open problem should specify general position jointly with the fixed frame; general position among the moving points alone is weaker.
   - Shorten the title and reduce the abstract’s inventory of secondary phenomena.

7. **Editorial recommendation**

   **Major Revision.**

   The principal mechanism is credible, and the exact computations I could replay support the advertised examples. The punctured-web lemma and division-ring arguments survive detailed checking. The incorrect critical coordinate formula has an apparent repair, and I found no demonstrated failure of the main theorem.

   Nevertheless, the critical-regime proofs and the finite-field sharpness argument need explicit corrections before acceptance. A revised manuscript should supply those arguments, state its indispensable imported lemmas precisely, and permit a complete replay of the certified automorphism orders. These are sufficiently central that acceptance subject only to minor editorial changes would be premature.