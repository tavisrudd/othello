**Referee report**

**Recommendation: Major Revision.**

The manuscript contains a coherent reconstruction strategy and several convincing combinatorial arguments. I found no explicit counterexample to its principal theorems. However, the proof of the main reconstruction theorem contains an insufficiently justified inverse-chart step, and the verification of the cycle hypothesis—particularly for the geometric applications—is not complete enough for publication in a leading journal. These issues appear repairable, but they concern essential parts of the argument.

This report is based exclusively on the two requested files. I did not consult `notes/`, companion papers, references, or stored census results. Consequently, external results and priority claims are assessed as dependencies, not independently verified facts.

1. **Summary and contribution**

   The paper studies graphs on ordered configurations modulo a permutation group, with adjacency defined by agreement after deleting coordinates. Its main contributions are:

   - Reconstruction of coordinate classes and the underlying permutation action from the one-deletion graph, subject to freeness, thickness, connectivity, separation, and diagonal-invariance hypotheses.
   - A boundary theorem for star-transposition Schreier graphs under the minimal-degree condition \(\mu(G)\ge8\).
   - A uniform bound on non-fibre cliques in the unordered quotient, allowing recovery of a two-level incidence structure.
   - Recovery of one-deletion adjacency from \(r\)-deletion adjacency using an intrinsic characterization of fibres as undominated maximal cliques.

   The main automorphism formula is
   \[
   \operatorname{Aut}(\Gamma_n)
   \cong S_n\times
   \bigl(N_{\operatorname{Aut}(\mathcal C)}(G)/G\bigr).
   \]
   Applications include regular group actions, projective-line actions, and Euclidean transformation groups. A spherical example explains why freeness alone does not imply this formula.

   The finite census supplies examples below the sufficient theoretical bounds. It supports the plausibility of stronger results but does not validate the general reconstruction arguments.

2. **Significance and scope**

   The strongest feature is the separation of the reconstruction mechanism from a particular geometry. The sequence
   \[
   \text{graph}\longrightarrow\text{fibres}\longrightarrow
   \text{coordinate classes}\longrightarrow
   \text{local charts}\longrightarrow\text{global action}
   \]
   is useful and conceptually clear. The outlier theorem’s undominated-clique criterion is especially attractive: it remains meaningful for infinite graphs and avoids relying on maximum clique cardinality.

   The scope needs more restrained presentation in two respects.

   First, “universal” describes a conditional theorem. Conditions (T0)–(T3), especially cycle compatibility, and diagonal invariance impose substantial reconstruction structure. The unconditional unrestricted-configuration specialization is therefore crucial to the paper’s significance.

   Second, recovering
   \(S_5\times\operatorname{Aut}(G)\) is a natural configuration-graph construction, but it is not literally a graph realization of \(\operatorname{Aut}(G)\) alone. The comparison with Frucht should acknowledge this distinction.

   The related-work discussion is too narrow to establish the claimed contribution at the level expected by the proposed journals. It should position the results against existing work on permutation-action reconstruction, configuration/injection graphs, and automorphisms of Cayley and Schreier graphs. Within the prescribed reading restriction, I cannot certify novelty or identify a priority conflict.

3. **Correctness**

   **The setup and hypotheses.** The use of projected configuration families is appropriate: it ensures that all subframes used in freeness arguments are admissible. Nontransitivity is handled explicitly. Pair extension prevents unused ambient points from becoming invisible to the graph. The missing-pair formulation correctly isolates the equality relation needed to identify local coordinate maps.

   The definition of (T3) needs a precise based-loop formulation: cycles at different vertices generate a fundamental group only after choosing connecting paths, or equivalently through an explicitly stated normal-generation condition.

   **Phase-transition lemma.** All three assertions are sound.

   - At \(n\ge f+2\), two witnesses for distinct deletion coordinates agree on an admissible \(f\)-frame.
   - At \(n\ge f+3\), a hypothetical non-fibre triangle can be aligned using the unchanged coordinates. The remaining coordinate equalities give a contradiction.
   - At \(n\ge f+4\), the common frame outside the four potentially changing coordinates aligns the two transversals. This forces their endpoints in one fibre to coincide, after which the triangle argument applies.

   The maximal-clique characterization and recovery of classes then follow from (T1). The statement establishes sufficient thresholds, not their optimality; the lemma’s title correctly reflects this.

   **Universal free-frame theorem.**

   - **Step 1:** Correct. Slice connectivity recovers coordinate-value sets, and diagonal invariance makes the coordinate bijections agree.
   - **Step 2:** Correct. The shared \(f-1\) frame entries together with one extension point determine the aligning group element. Common-extension connectivity propagates this alignment across the entire overlap.
   - **Step 3:** Correct subject to making (T3)’s loop-generation convention precise. The unchanged frame entries and the chosen common points form an admissible \(f\)-frame, so the holonomy is trivial. Connectivity of frames admitting a given point then gives a well-defined global map.
   - **Step 4:** Injectivity follows correctly from pair extension. The subsequent lifting of target frame edges is insufficiently justified; see Major Comment 1. This is the main proof gap.
   - **Step 4 after that gap is repaired:** Frame separation gives frame-coordinate consistency. The argument using an anchored inverse and propagation then establishes bijectivity.
   - **Step 5:** Correct once Step 4 is established. The local conjugating elements agree on admissible \(f\)-frames across frame edges. The same propagation proves the kernel assertion. Coordinate permutations commute with uniform point maps, and class recovery makes the intersection of the two factors trivial.

   **Unrestricted-configuration proposition.** The checks of (T0), (T1), (T2), and diagonal invariance are correct. The available spare points suffice for coordinate changes, connected slices, and at least two transversals between successive fibres.

   The intended triangle-and-square generation result for (T3) is plausible, but the supplied homotopy argument omits a material step; see Major Comment 2. The final numerical estimates are correct:
   \[
   |X|-(f+2)\ge\max(n-f,f),
   \]
   so the proposed generating cycles have enough common extension points.

   **Spherical counterexample.** Freeness on non-antipodal pairs for \(\mathrm{SO}(3)\), and on linearly independent triples for \(\mathrm O(3)\), is correct. Coordinate sign changes preserve the families and deletion adjacency.

   The generic-Gram-matrix argument proves faithfulness of the stated signed-permutation actions, provided the tuple is also chosen to span \(\mathbb R^3\) and have nonzero pairwise inner products. These are available generic conditions and should be stated.

   The failures of frame separation and diagonal invariance in the non-antipodal family are correctly identified. However, faithfulness alone does not prove the final comparison with the natural normalizer-induced subgroup; an additional argument is needed to show that the extra signed maps are not uniform point-map actions. See Major Comment 4.

   **Concrete corollary and every Table 1 row.**

   | Row | Assessment |
   |---|---|
   | Regular action | Correct conditional on the universal theorem and unrestricted proposition. The normalizer is the holomorph, with quotient \(\operatorname{Aut}(G)\). The cardinality and \(n\) bounds are consistent. |
   | Projective line | Freeness and the cardinality conversion \(|\mathbb P^1(F)|=|F|+1\) are correct. The displayed quotient follows from the stated normalizer theorem. That external theorem is not established by the brief explanatory sentence. |
   | Unrestricted planar orientation-preserving isometries | The free-frame parameter \(f=2\) is correct, and the normalizer quotient is consistent. The argument that normalizing the action maps circles to circles is sound; the last implication to a similarity deserves a precise lemma or reference. |
   | General-position Euclidean isometries | The displayed affine normalizer quotient is correct, once the asserted configuration automorphism group and hypotheses are established. |
   | Similarities and direct similarities | The quotients \(1\) and \(C_2\) are correct in the stated \(d\ge2\) setting. |
   | Special affine group | The quotient \(\mathbb R^\times\) follows from determinant and is correct. |

   The last three rows correctly identify affine diagonal invariance as external and conditional. They also depend on the manuscript’s unsupported blanket assertion that (T0)–(T3) follow from sequential hyperplane avoidance; see Major Comment 3.

   **Star-transposition Schreier theorem.** The proof is convincing.

   Minimal degree excludes nonidentity words of length at most six in conjugate stabilizers, since their supports have size at most seven. It also excludes loops and repeated neighbours. The Cayley-graph calculation gives precisely the alternating hexagons, which survive in the quotient. Distance-two edges in those hexagons propagate each colour through the connected graph.

   A colour-preserving automorphism is an equivariant automorphism of the transitive coset action, giving the normalizer quotient. The coordinate-permuting action commutes with it and intersects it trivially. The \(n=2\), \(G=1\) case is consistent: the graph is \(C_6\), with automorphism group \(S_2\times S_3\).

   The three ensuing corollary computations are consistent with their stated group-theoretic inputs. For the Mathieu and projective examples, sharp transitivity immediately gives the required lower bound on minimal degree; the exact equalities additionally use nontrivial stabilizers of the indicated smaller frames. The cited Mathieu normalizer facts were not independently checked.

   **Unlabeled theorem.** The proof is correct.

   An outside vertex can meet a fixed fibre only through transformations matching at least \(n-2\ge f\) points. Selecting source and target \(f\)-subsets and a bijection between them gives the stated transformation bound. Each transformation contributes at most two possible extension points.

   Covering a clique through one vertex by at most \(n\) fibres gives \(C(n,f)\). The separate intersection estimate proves injectivity of the fibre assignment. The outside-neighbour bound also establishes maximality of the large fibres, completing their intrinsic characterization.

   The theorem recovers only the two-level incidence poset, not the full underlying action. The later open problem correctly preserves that distinction.

   **Outlier theorem.** All three proof steps are sound.

   - The overlap of the matching coordinates with the fixed complement has size at least \(n-2r\ge f\), giving the stated finite number of alignment elements.
   - The outside-neighbour bound, non-coverability assumption, and maximality argument characterize precisely the \(N_r\)-undominated maximal cliques.
   - Distinct indexed fibres cannot coincide, because an inclusion between fibres with different omitted sets traps one in a coordinate slice.
   - Common-fibre witnesses agree on an admissible \(f\)-frame. Consequently, the number of common fibres is
     \[
     \binom{n-t}{r-t}.
     \]
     For \(1\le t\le r<n\), this is strictly decreasing in \(t\), so it detects \(t=1\).

   The \(r=1\) case and pairs sharing no \(r\)-fibre are consistent. The unrestricted sufficient bound and its specialization \(60+5=65\) are correct. The final automorphism conclusion inherits the universal theorem’s proof dependency.

   **Open problems.** These are reasonable directions. The deck-overlap discussion should explicitly state the relevant range of \(n\) and that twins are defined using closed neighbourhoods. Its reconstruction implication needs that qualification; small orders should not be left implicit.

   **Verification-script alignment.** The constructors match the mathematical definitions:

   - Left normalization of retained coordinates correctly computes regular-action orbit keys, including for the nonabelian groups.
   - The outlier constructor takes the union over all omitted \(r\)-subsets.
   - Unordered orbit and deletion-orbit bucketing correctly constructs the quotient graphs.
   - The nontransitive example uses the stated diagonal \(C_3\)-action on two three-point orbits.

   I independently checked the four multiplication tables and enumerated their group automorphisms, obtaining \(6,6,8,24\) as supplied. I also executed the graph-construction portions, with the nauty call and its order assertions explicitly bypassed for this structural check:

   | Example | Vertices | Edges |
   |---|---:|---:|
   | \(S_3,\ r=1\) | 120 | 300 |
   | \(C_7,\ r=1\) | 360 | 1,800 |
   | \(C_7,\ r=2\) | 360 | 14,400 |
   | \(D_4,\ r=1\) | 840 | 6,300 |
   | \(Q_8,\ r=1\) | 840 | 6,300 |
   | \(D_4,\ r=2\) | 840 | 60,900 |
   | \(Q_8,\ r=2\) | 840 | 60,900 |
   | Unlabeled \(C_{13}\) | 99 | 1,788 |
   | Unlabeled \(\mathrm{AGL}(1,17)\) | 49 | 873 |

   The nontransitive constructor gives 240 vertices. These agree with the manuscript’s reported structural data.

   **I did not independently reproduce the graph-automorphism orders:** `dreadnaut` was unavailable. Nor did I inspect the excluded JSON or checksum files. The script computes orders through nauty and compares them with supplied expectations; it does not independently certify nauty’s answers.

4. **Exposition and organization**

   The four main theorems and their distinct conclusions are organized effectively. The outlier proof is particularly readable.

   The principal obstacle is that proof-critical concepts are concentrated in long hypothesis paragraphs, while the hardest verification steps are compressed. A short explanation of the separate roles of separation, slice connectivity, diagonal recovery, and trivial holonomy would help substantially.

   The affine applications should be separated more sharply into proved internal claims and external conditional inputs. Configuration-family superscripts should remain visible in their formulas: writing \(\Gamma_n(\mathbb R^d,G)\) alone risks suggesting unrestricted configurations.

   The title and opening claims are broader than the demonstrated scope warrants until the hypothesis-verification arguments are completed.

5. **Major comments**

   **1. Complete the inverse-edge lifting argument in Step 4.**

   The proof constructs a source frame \(P_{t+1}\) from one target common extension, then asserts “by symmetry” that the entire common-extension graphs are isomorphic.

   The preceding argument only controls the part of the source overlap reached from the target overlap. It does not yet exclude additional source overlap points or components. Invoking Step 2 in the source direction requires precisely the source connectivity being established.

   A plausible repair is available. Apply Steps 1–3 and the injectivity argument independently to \(\Phi^{-1}\), before establishing frame-coordinate consistency. This produces a globally injective inverse-chart map \(\psi\), anchored at the relevant target frame.

   If \(h\) adjusts the globally aligned image representative of the neighbouring source frame to the desired target representative, then on the two source charts one has
   \[
   \psi\circ\varphi=\mathrm{id},
   \qquad
   \psi\circ h\circ\varphi=\mathrm{id},
   \]
   respectively. On their overlap, injectivity of \(\psi\) forces
   \(h\varphi(x)=\varphi(x)\). This supplies the missing control of the full overlap. The manuscript should spell out the representative choices and then prove preservation of common extensions in both directions.

   **2. Supply a complete triangle-and-square generation proof.**

   In the unrestricted proposition, the collision case replaces a two-step path by a buffered detour; it does not directly commute the two coordinate changes. The subsequent assertion that every edge can be pushed into the fixed-coordinate hyperplane needs an explicit homotopy argument.

   State the auxiliary paths from \(P\) to \(\bar P\), show that each resulting edge loop is filled by the permitted triangles and squares, and justify independence of fresh-point choices under the finite cardinality bound. Alternatively, invoke a precise applicable result with matching hypotheses.

   **3. Prove the affine general-position hypothesis verification.**

   “Sequential hyperplane avoidance” is not a sufficient proof of all of (T0)–(T3). In particular, avoidance proves existence of generic choices; it does not by itself establish the required fundamental-group generation with compatible common points.

   Provide a lemma covering frame separation, fibre-class connectivity, slice connectivity, common-extension connectivity, and the cycle condition. The explicit external assumption concerning diagonal invariance does not supply these other requirements.

   **4. Justify the spherical comparison with the natural subgroup.**

   The proof establishes faithful signed-permutation actions. It does not explicitly establish the claimed strict enlargement beyond the normalizer-induced action.

   Show directly that a single-coordinate sign flip cannot be represented by a coordinate permutation followed by a uniform point bijection, or compute the relevant normalizer quotients. State precisely that the natural subgroup is properly contained in the full graph automorphism group.

6. **Minor comments**

   - Replace “preserving every circle” in the planar normalizer discussion with “mapping each circle to a circle”; circles need not be fixed setwise.
   - Define \(D_4\) explicitly as the dihedral group of order eight.
   - Describe the unlabeled counting argument using two unordered \(f\)-subsets and a bijection between them, avoiding ambiguity about the single factor \(f!\).
   - State \(d\ge2\) explicitly for all relevant table rows.
   - Clarify that diagonal invariance is a condition on a pair of spaces for isomorphism recovery, and a self-condition for automorphism recovery.
   - The script’s floating-point conversion is harmless for the reported small orders, but it is not a general exact-order parser. Restrict or replace it if larger examples are added.
   - The executable does not enforce the advertised nauty version. Recording the actual version in the output would improve reproducibility.
   - Python assertions disappear under optimization. Explicit checks would make the verification contract more robust.
   - Give precise supporting statements for the projective normalizer and circle-preserving-bijection claims.

7. **Editorial recommendation**

   **Major Revision.** The manuscript has substantial promise, particularly the fibre reconstruction and outlier arguments. The principal concerns are concentrated and appear repairable; I do not recommend rejection on correctness grounds.

   Acceptance should require a complete inverse-chart argument, rigorous cycle-hypothesis verification in the unrestricted and affine settings, and a justified spherical strictness claim. A revised manuscript should also establish its relationship to existing reconstruction and graph-automorphism literature more convincingly.