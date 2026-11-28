**Referee report — Recommendation: Major Revision**

The manuscript contains a potentially substantial rigidity theorem and several interesting finite-geometric examples. However, the proof of the projective theorem in the critical regime contains an unresolved change-of-coordinates issue, and the verification script does not maintain the exact arithmetic claimed for its symbolic certificate. These require correction before acceptance.

The mathematical review below is restricted to the two requested files. No files under `notes/` or cited companion papers were consulted. I reproduced the dependency-free census calculations and performed an exact Gaussian-rational replay of the nine-clique calculation. I did not rerun the nauty group-order computations or compare the generated output with the excluded JSON certificate.

1. **Summary and contribution**

   The principal claim is a sharp threshold for semilinear rigidity of partial forgetful-map graphs:

   - For projective configurations in dimension \(d\ge2\), rigidity begins at \(k=n-d-2\).
   - For affine configurations, rigidity begins at \(k=n-d-1\).

   The proposed mechanism is reconstruction of a forbidden-pair incidence structure from maximal bicliques, followed by recovery of pencils, the normalized frame, and the underlying field. The manuscript also proves a stable-range cross-dimension reconstruction result.

   Additional contributions include an explicit maximal non-fibre nine-clique over \(\mathbb Q(i)\), small-field graph censuses involving Gale duality and a Baer-subline phenomenon, and quaternionic examples explaining why division-ring analogues require different formulations.

   The biclique reconstruction and the characteristic-uniform punctured-web argument are the most substantial conceptual parts. The finite examples provide useful information about behavior below the sufficient field-size bounds.

2. **Significance and scope**

   Recovering a field and configuration parameters from an uncoloured graph is a meaningful rigidity problem. If established with the stated quantifiers, the collapse to the smallest connected number of forgetful classes would be a strong result.

   The scope needs more careful presentation:

   - “Sharp” concerns the threshold in \(k\), subject to sufficient field-size assumptions. The field-size cutoffs are not claimed or shown to be sharp.
   - The MDS-code interpretation supplies an equivalent formulation. The manuscript does not presently establish a separate coding-theoretic application.
   - The nine-clique and quaternionic examples are interesting but secondary to the main reconstruction theorem.
   - The proof depends materially on results in three companion preprints. Their hypotheses and conclusions need sufficiently explicit restatement to make the present paper assessable independently.

   Novelty relative to the wider literature cannot be certified from the permitted sources. For a leading journal, the related-work discussion should explain more precisely how the reconstruction method differs from existing incidence-geometry and configuration-space rigidity methods.

3. **Correctness**

   **Theorem 2.1: forbidden-pair rigidity.** The four-step argument is largely convincing, conditional on the cited \(G_{5,4}\) theorem.

   In Step 1, the hyperplane-complement estimate correctly prevents domination of a pencil slice by at most \(M\) outside vertices. The converse construction of dominating vertices is also sound: an outside point confines the relevant intersection to a finite union of proper subspaces. The diagonal is recovered because the pencil values separate points; the latter fact should be stated explicitly.

   Step 2 correctly bounds mixed disjointness cliques. The argument also works at \(d=2\), where the intersections in question are points.

   Step 3 correctly identifies functional dependence through overlapping three-subsets. The treatment of the exceptional Johnson-graph symmetry at \(d=4\) is appropriate: the ternary relation distinguishes tops from stars. The \(d=2\) and \(d=3\) cases have been handled separately where necessary.

   Step 4 plausibly produces the four-fibration \(M_{0,5}\) quotient and consistently glues the field isomorphisms. Its final justification depends on companion results that were outside this review. The paper should state the exact field-size and isomorphism hypotheses imported there.

   **Theorem 1.1(i): projective threshold.** At the minimum connected threshold, the Hamming-coordinate reconstruction, generic extension argument, and pairwise compatibility of reconstructed semilinear maps are convincing. The sequential hyperplane-avoidance bounds are conservative and adequate for the uses described.

   Below threshold, the component-supported automorphism construction is appropriate. The assertion that a natural automorphism fixing an entire base fibre must be the identity needs a proper argument: “generic tuples have distinct coordinates” alone does not exclude a combined marking permutation and field automorphism. In particular, the varying points avoid additional hyperplanes determined by the fixed base, so they do not literally range over all of the original \(U\). This looks repairable by an avoidance argument, but should be proved.

   In the stable and intermediate regimes, the stated frame counts agree with the cited hypotheses: \(f=d+2\), with the stable range beginning at \(n=d+6\). Verification of the imported combinatorial lemma remains conditional.

   In the critical regime \(n=d+4\), the unique-completion argument for prescribed triangle classes and the resulting non-fibre clique bound are convincing. However, the subsequent reconstruction of fibration classes changes normalization charts without controlling the resulting forbidden loci. This is a substantive gap, detailed in Major Comment A below. Consequently, the complete theorem, especially its advertised finite-field cutoff in this regime, is not established as written.

   **Corollary 2.2: cross-dimension rigidity.** The recovery of \(k\), then \(n-d-2\), and finally \(\binom{d+2}{3}\), is coherent. Over infinite fields, finite undomination gives a dimension-independent characterization of pencil bicliques. Strict monotonicity then recovers \(d\). This stable-range corollary does not use the problematic critical-regime argument.

   **Proposition 3.1: the nine-clique.** An exact Gaussian-rational replay of the supplied enumeration confirmed:

   - nine distinct legal vertices;
   - exactly one shared forgetful class for each pair;
   - the six stated fibre profiles;
   - determinant and nonzero coordinate-difference prime support \(\{2,5\}\);
   - zero extensions outside the clique among the 40 prescribed triangle completions.

   The completeness argument for those 40 candidates is valid: every proposed extension is caught by one of the two anchor edges, and a prescribed class triple determines at most one completion.

   The specialization conclusion follows from the determinant and difference checks, together with the normalization identities. It asserts a legal nine-clique after reduction, not maximality after reduction; that distinction is correctly maintained.

   Nevertheless, the supplied symbolic implementation itself is not exact throughout. Major Comment B explains the defect. The exact replay supports the proposition but does not excuse the certificate’s implementation error.

   **Proposition 3.2 and Table 1.** I reproduced the following non-group-order data:

   | Space | Reproduced data |
   |---|---|
   | \(X(3,6)(\mathbb F_7)\) | 140 vertices; fibre size 7; Gale preserves adjacency; 60 fixed vertices, exactly the conic configurations; no original fibre maps to a fibre |
   | \(X(3,6)(\mathbb F_8)\) | 390 vertices; fibre size 13; Gale does not preserve adjacency |
   | \(X(3,6)(\mathbb F_9)\) | 882 vertices; fibre size 21; Gale does not preserve adjacency |
   | \(X(3,7)(\mathbb F_7)\) | 120 vertices |
   | \(X(3,7)(\mathbb F_8)\) | 1200 vertices; all four stated component-size decompositions |
   | \(B^{(3)}(\mathbb F_8)\) | 240 vertices; 180 cross-pencil disjoint pairs |
   | \(B^{(3)}(\mathbb F_9)\) | 420 vertices; 210 cross-pencil disjoint pairs; the \(180\times28,\ 30\times36\) fibre histogram and Baer-subline equivalence |
   | \(A(2,5)(\mathbb F_5), A(2,5)(\mathbb F_7)\) | 66 and 540 vertices |
   | \(A(2,6)(\mathbb F_7)\) | 3360 vertices |

   The finite maximum non-fibre clique calculations reproduce \(7,8,9\). The search is complete: the two marking permutations generate \(S_6\), vertex-orbit representatives suffice when all incident triangle seeds are considered, and every non-fibre clique contains such a triangle. The branch-and-bound pruning is valid.

   The group-order entries are arithmetically consistent with the claimed natural groups: \(48,144,96\) at projective \(k=2\); \(720,2160,1440\) at \(k=6\); \(5040,15120\) for the two \(X(3,7)\) cases; \(360,240\) for the two bipartite graphs; and \(12,36,720\) in the indicated affine cases. The exceptional orders \(1440\) and \(288\) give the stated index two.

   The script constructs the appropriate uncoloured graphs and imposes the bipartition for \(B^{(3)}\). I found no graph-construction error. However, I did not independently reproduce the nauty orders, so those entries remain computational claims supported by the inspected implementation.

   The conic determinant test is correct, including in characteristic two. A geometrically singular conic cannot contain the required arc. The equivalence between the point-projection graph and the Gale-conjugated deletion graph deserves a short explicit explanation rather than merely “equivalently.”

   **Lemma 4.1: punctured multiplicative web.** The argument is sound. The exceptional \(b=2\) case is handled without dividing by two in characteristic two. The selection of \(v\) excludes the roots relevant to both quadratic conditions. The later auxiliary choice excludes at most six nonzero elements, so \(|F|\ge8\) suffices. The extension from generic inputs to every multiplicative input is valid.

   **Lemma 4.2 and Theorem 1.1(ii): affine reconstruction.** The ratio-pencil method and the recovery of addition from the omitted hyperplane are convincing. In particular:

   - the unique-full-row argument distinguishes \(b\ne0\) from \(b=0\);
   - the pairwise multiplicative maps glue through shared coordinate maps;
   - preservation of multiplicative two-torsion handles the characteristic-two distinction;
   - the identity \(\alpha(x)+\alpha(1-x)=1\) yields additivity, including the \(u+v=0\) case;
   - the final scalar is indeed \(c=1\).

   There is an erroneous exclusion of the ratio value \(-1\) in the proof of Lemma 4.2; see Major Comment C. The affine critical stabilizer and triangle count are otherwise correct. Unlike the projective case, changes of the omitted affine frame can be represented projectively linearly in affine-dependence coordinates; this should be explained when importing the disjointness argument.

   **Proposition 5.1: division rings.** The quaternionic example is correct. Conjugation by \(\mathbf j\) and \(\mathbf i\) gives the two asserted deletion coincidences, while multiplicativity prevents equivalence of the full tuples. Adding distinct central real markings preserves the argument for every \(n\ge6\).

   Anti-automorphisms normalize the projective-line action because they exchange left and right multiplication, both of which are projective transformations. Quaternion conjugation exchanges the two orbit classes after a further inner conjugation. Its triviality for at most two remaining normalized points follows from the stated rotation argument.

   The higher-dimensional right-collinearity counterexample is correct, and the exact quaternion calculations pass. Its scope is an obstruction to coordinatewise anti-automorphisms as point transformations; it is not a classification excluding all duality-related graph symmetries.

4. **Exposition and organization**

   The manuscript is readable locally but overly compressed at several global reconstruction steps. The main theorem should be separated clearly into:

   - reconstruction of fibres and their classes;
   - reconstruction of the forbidden-pair structure;
   - reconstruction of frame and field.

   The critical projective argument especially needs explicit coordinate identifications.

   The title and abstract give nearly equal prominence to the main theorem, the code interpretation, the nine-clique, and division rings. A shorter title centered on configuration-graph rigidity would better communicate the principal contribution.

   The finite census section should distinguish mathematical deductions, computations actually performed by the script, and facts only recorded in a certificate. Companion results should be restated sufficiently precisely to expose the dependency structure.

5. **Major comments**

   **A. Critical projective reconstruction uses incompatible normalization charts.**

   In the proof of Theorem 1.1(i), lines 446 onward, the identification of a class \(\mathcal P_i\) with \(U\) depends on the other class \(j\): the frame consists of the markings outside \(\{i,j\}\).

   For a fixed \(j\), the forbidden neighborhood is indeed a union of \(M\) hyperplanes in that chart. For several different outside classes, these are different charts. Their transition maps need not preserve hyperplanes.

   Already in dimension two, exchanging the variable point \((a,b,1)\) with \(e_3\), while retaining \(e_1,e_2,\mathbf1\), gives
   \[
   a'=\frac{a}{a-1},\qquad b'=\frac{b}{b-1}.
   \]
   The pencil equation \(a'/b'=t\) pulls back to
   \[
   (1-t)ab-a+tb=0.
   \]
   For \(t\ne0,1\), this is a genuine conic, not a line.

   Thus the simultaneous hyperplane-cover argument does not follow from the pairwise normalization. Over infinite fields, a repair using proper algebraic loci appears feasible. Over finite fields, an explicit common-chart degree/count bound is required, followed by verification against the consolidated \(q_0(d,n)\). I am identifying a proof gap, not asserting that the theorem or final numerical cutoff is false.

   **B. The claimed exact symbolic certificate introduces floating-point arithmetic.**

   In `np2`, script lines 255–256, division occurs before SymPy receives the result. With the standard frame and a point having last coordinate \(1\),
   \[
   d_3(p_0,p_1,v)/c_2
   \]
   can be Python’s integer division \(1/1=1.0\). Subsequent `sp.cancel` does not restore exact rational arithmetic.

   This affects forgetful-coordinate comparisons and potentially the extension rejection tests, which use structural equality.

   All determinant values should enter an exact coefficient domain before division. Add assertions excluding floating-point atoms and use canonical exact representations for comparisons. Regenerate the certificate afterward. My exact Gaussian-rational replay recovered the claimed results, so this is a repairable certification defect rather than evidence against the nine-clique.

   **C. The affine proof incorrectly excludes \(c=-1\).**

   Lemma 4.2’s proof excludes \(c=-1\) for \(d=2\). But on
   \[
   X_r+X_s=0,
   \]
   the remaining coordinate \(X_t\ne0\) gives
   \[
   X_0+X_1+X_2=X_t\ne0.
   \]
   This is a valid ratio slice, also in characteristic two. Remove the exclusion and ensure the biclique characterization includes this entire slice. The stated lower bounds can accommodate the correction.

   **D. The reproducibility appendix overstates the script’s coverage.**

   The appendix attributes the \(31\)-component affine decomposition, with sizes
   \[
   16\times114,\qquad12\times104,\qquad3\times96,
   \]
   to the verification bundle. `verify_affine()` does not compute or record connected components. I independently computed this histogram from the generated graph and obtained exactly those values, but the supplied certificate-producing code should include the check.

   Likewise, distinguish recording nauty orders from checking the natural action’s faithfulness and identifying an exceptional generator. Explicit assertions would make the “certified boundary” terminology more defensible.

6. **Minor comments**

   - Define precisely whether a foliation-preserving bijection preserves each foliation individually or may permute them. Lemma 4.1 uses individual preservation.
   - Define “semilinearly rigid” formally, including faithfulness and uniqueness.
   - Replace “induced by \((S_I\times S_{I^c})\times\operatorname{Iso}(F,F')\)” with “induced by a unique pair consisting of…” when discussing different fields; \(\operatorname{Iso}(F,F')\) is not itself a group.
   - State that the polynomial field-size bounds are polynomial in \(n\) for fixed \(d\).
   - In the conic discussion, say “geometrically a union of two lines, possibly coincident”; singularity need not mean splitting over the ground field.
   - The anti-automorphism calculation writes a projective point as though it were an element of \(\operatorname{PGL}_2(D)\). Give the corresponding diagonal matrix.
   - Parse small nauty integer orders directly as integers. The floating-point conversion is harmless for the displayed small orders but is unnecessarily weak infrastructure.
   - Explain that the forty triangle candidates may repeat vertices; completeness, rather than distinctness of candidates, is what matters.
   - Supply a short proof of the pointwise-base-fibre faithfulness assertion used below threshold.
   - Separate “maximal” from “maximum” consistently when discussing the rational nine-clique and finite-field searches.

7. **Editorial recommendation**

   **Major Revision.**

   The manuscript has a credible central idea and several independently corroborated results. The punctured-web lemma, stable-range reconstruction, finite census geometry, and explicit nine-clique are promising.

   Acceptance should require a corrected critical projective class-reconstruction argument with justified finite-field bounds, genuinely exact symbolic verification, correction of the affine ratio-slice error, and accurate alignment between computational claims and the script. These changes are substantial enough to require another mathematical review.