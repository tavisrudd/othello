**Referee report**

**Recommendation: Minor Revision.** The principal reconstruction arguments appear sound, and the computational checks I could execute agree with the manuscript. There is one definite error in a proof: fixing three points of a projective line does not make a semilinear transformation the identity on that line. This is repairable without changing the theorem. Several other arguments need short clarifications, particularly the recovery of fibration classes and the distinction between candidate and legal triangle completions.

My mathematical review is based on the two requested files; I did not consult `notes/`, companion papers, or external literature. Thus conclusions involving the two explicitly imported companion results are conditional on those results as stated. I executed the standard-library finite-field portions and independently checked the Gaussian-rational construction. I did **not** rerun `nauty`, verify the referenced JSON/hash, or execute the SymPy implementation: the required dependencies were unavailable.

**1. Summary and contribution**

The manuscript studies graphs on ordered projective and affine configurations modulo their respective transformation groups, with adjacency defined by agreement after deleting an allowed marking.

Its principal contribution is a sharp threshold theorem: for projective dimension \(d\ge2\), rigidity begins at \(k=n-d-2\), and for affine dimension \(d\ge2\), at \(k=n-d-1\), over infinite fields and finite fields exceeding explicit bounds. The threshold is also the minimum number of allowed deletion classes yielding connectivity.

The main mechanism reconstructs geometric pencils from intrinsically characterized maximal bicliques of a forbidden-pair graph. Functional dependence among pencils then recovers the frame, and subsequent arguments recover the field. Further results establish cross-dimension rigidity, describe exceptional small finite fields, construct a maximal non-fibre nine-clique over \(\mathbb Q(i)\), and exhibit obstructions over noncommutative division rings.

The strongest contribution is the pencil-reconstruction method and its application to the sharp threshold. The finite examples and quaternionic observations provide useful boundary information.

**2. Significance and scope**

The threshold collapse is a substantial structural statement: surprisingly few deletion relations recover the field and the complete natural symmetry group. The intrinsic characterization of pencil bicliques is especially attractive because it avoids assuming that the initial graph isomorphism respects geometric coordinates.

The projective and affine arguments are meaningfully different. In particular, the affine puncture supplies additive information after multiplicative structure has been recovered.

The MDS-code interpretation is an equivalent formulation rather than a separate coding-theoretic theorem. Likewise, the division-ring section establishes concrete obstructions, not a division-ring rigidity classification. These distinctions should be reflected more strongly in the title and introduction.

I cannot independently certify novelty from the permitted sources. On its stated merits, the work warrants consideration by a specialist finite-geometry or algebraic-combinatorics journal. Suitability for the broadest journals named would depend on the editor’s assessment of the reconstruction method’s wider significance.

**3. Correctness**

**3.1. Forbidden-pair rigidity, Theorem 2.1**

I found no substantive error in the four-step reconstruction.

- The hyperplane-size estimate suffices for maximality and \(M\)-undomination. The converse domination argument correctly handles both a biclique side contained in a pencil hyperplane and one contained in none.
- The disjointness argument correctly bounds mixed cliques and separates them from entire pencils.
- Functional dependence distinguishes the Johnson-graph tops from stars. The exceptional \(J(6,3)\) symmetry at \(d=4\) is properly excluded by retaining the ternary relation, rather than merely its underlying graph.
- The separate treatment of \(d=2\), and recovery through \(J(d+2,2)\) for \(d\ge3\), are consistent.
- Projection to the four-point quotient yields the stated \(M_{0,5}\) structure. Compatibility on shared three-subsets correctly identifies the field maps.

The last step depends essentially on imported result (I1). I have checked its use against its stated hypotheses, not its external proof.

Two elementary facts should be made explicit: the pencil values separate points, and the projected fibres meet the open set because no such fibre lies in a removed frame hyperplane. Both are justified by the given coordinate geometry.

**3.2. Projective threshold, Theorem 1.1(i)**

The normalized Hamming-graph argument at \(k=n-d-2\) is convincing. Pairwise compatibility alone need not characterize a larger general-position configuration, but the proof does not incorrectly assume this: hyperplane avoidance supplies the necessary extension of admissible pairs.

The consolidated cutoff is sufficient for the displayed avoidance and counting arguments. I found no small-\(d\) or characteristic-two exception in the projective reconstruction.

The critical case \(n=d+4\) is particularly important. The triangle-completion uniqueness follows from the diagonal stabilizer of the \(d+1\) unchanged points. Consequently,
\[
|C|\le 1+(d+4)(d+2)
\]
for non-fibre cliques is justified. The replacement-frame formula is correct. The cancellation in the three-term pullback leaves degree at most two, including in characteristic two. The ensuing hypersurface bound supports the undominated-clique recovery of classes.

There is, however, a false step in the subthreshold argument, at manuscript line 389: a semilinear collineation fixing three points of a line need not fix the line pointwise. This affects a written justification, not the apparent truth of the result; see Comment 1 below.

For \(n=d+5\), the transversal bounds and connectivity needed for class recovery are compressed too far. They are plausible and admit short proofs from the existing machinery, but should be supplied.

**3.3. Cross-dimension rigidity, Corollary 2.2**

The argument is sound conditional on the preceding reconstruction and imported fibre-recovery result.

The minimum number of classes whose spanning subgraph is connected determines \(n-d-2\). Over infinite fields, finite undomination recovers pencil bicliques without knowing \(d\), and infinite maximal cliques in their disjointness graph recover the number
\[
M=\binom{d+2}{3}.
\]
Strict monotonicity then determines \(d\), and hence \(n\). This avoids circularly using a dimension-dependent threshold to recognize the pencils.

“Subgraph induced by classes” should be replaced by “spanning subgraph retaining edges in those classes.”

**3.4. Nine-clique, Proposition 3.1**

I independently checked the displayed construction using exact rational-pair arithmetic for \(\mathbb Q(i)\). The results were:

| Check | Result |
|---|---:|
| Distinct legal vertices | 9 |
| Shared deletion classes for each distinct pair | Exactly 1 |
| Profiles in classes \(0,1,2,3\) | \([2,2,2,2,1]\) |
| Profiles in classes \(4,5\) | \([5,1,1,1,1]\) |
| Prime support of determinant norms | \(\{2,5\}\) |
| Prime support of nonzero coordinate-difference norms | \(\{2,5\}\) |
| Ordered triangle candidate cases examined | 40 |
| Legal candidate cases, counted with repetition | 34 |
| Extensions outside the nine-clique | 0 |

The maximality argument remains valid over every extension of \(\mathbb Q(i)\): each possible non-fibre triangle completion is uniquely determined by rational operations on the anchor data.

The reduction assertion is also justified. Denominators and nonzero determinant/difference norms exclude only characteristics \(2,5\); adjacency identities survive reduction. The proposition appropriately does **not** claim maximality in every positive-characteristic reduction.

The phrase “all 40 unique triangle completions” is inaccurate: there are 40 candidate cases, some illegal and potentially repeated.

**3.5. Finite boundary, Proposition 3.2 and Table 1**

Execution of the finite-field enumeration and clique-search portions reproduced:

- \(X(3,6)\) vertex counts \(140,390,882\) for \(q=7,8,9\).
- Gale adjacency preservation at \(q=7\), and failure at \(q=8,9\).
- Exactly 60 Gale-fixed configurations at \(q=7\), precisely the conic configurations.
- Zero original fibres mapped to original fibres at \(q=7\).
- Maximum non-fibre clique sizes \(7,8,9\).
- \(X(3,7)\) vertex counts \(120,1200\), and all stated \(q=8\) component distributions.
- \(B^{(3)}\) vertex counts \(240,420\), with cross-pencil disjointness counts \(180,210=30(q-2)\).
- The \(X(4,7)(\mathbb F_9)\) fibre histogram \(180\times28+30\times36\), including the asserted complementary Baer-subline characterization.
- Affine vertex counts \(66,540,3360\), and the subthreshold component histogram \(16\times114,\ 12\times104,\ 3\times96\).

The clique search is exhaustive for its purpose: the two permutations generate \(S_6\), vertex-orbit representatives suffice, every non-fibre clique contains a non-fibre triangle, and the subsequent clique search uses valid pruning.

The conic determinant is correct. General position excludes geometrically singular conics even when the two component lines are defined only over an extension.

All **natural-group orders** in Table 1 agree with the specified permutation factors and field automorphisms. The script constructs the corresponding uncoloured graphs, and correctly restricts the \(B^{(3)}\) computation to bipartition-preserving automorphisms.

The actual `nauty` automorphism orders—including every asserted rigidity index—remain computational claims I checked for implementation alignment but did not independently rerun. I found no discrepancy in that alignment.

**3.6. Affine lemmas and Theorem 1.1(ii)**

The punctured multiplicative three-web lemma is correct as written.

In particular:

- The exceptional set \(S_0\) is correctly empty in characteristic two.
- The special \(b=2\) argument forces \(\lambda=1\).
- The exclusion counts permit the auxiliary choices at \(|F|=8\).
- The final steps recover both coordinate maps on the exceptional values as well.

The affine pencil reconstruction correctly includes the ratio value \(-1\). Functional dependence distinguishes triangles from stars at \(d=3\); the \(d=2\) case also works.

The passage from multiplicative to additive structure is convincing. Full rows identify the nonzero puncture parameter and force equal coordinate constants. Preservation of the deleted locus then yields
\[
\alpha(x)+\alpha(1-x)=1,
\]
and the treatment of \(\alpha(-1)\), including characteristic two, completes additivity.

The affine replacement-frame formula
\[
Y_s=\sum_rX_r,\qquad Y_r=-X_r\quad(r\ne s)
\]
is correct and explains why only linear hypersurface bounds are needed.

As in the projective proof, the subthreshold discussion inherits the semilinear-fixing issue, and the near-critical transversal argument deserves expansion. I found no additional cutoff failure.

**3.7. Division rings, Proposition 5.1**

The assertions check out with the stated right-vector-space convention.

- The frame stabilizer is precisely the inner-automorphism action.
- The quaternionic configurations are inequivalent, while the three specified deletions agree.
- An anti-automorphism normalizes the generators of the projective-line action; the displayed diagonal matrix correctly realizes right multiplication.
- Quaternionic conjugation interchanges the two configuration orbits after an inner conjugation.
- The explanation for triviality on configurations with at most five markings is valid: two imaginary vectors can be simultaneously negated by a rotation.
- The higher-dimensional example correctly breaks right-collinearity.

The last assertion establishes failure of the specified coordinatewise operation to preserve projective geometry. It should not be interpreted as a classification excluding every conceivable graph symmetry associated with duality.

**4. Exposition and organization**

The overall proof architecture is strong, but the presentation is unusually dense.

The title gives equal prominence to the central threshold theorem, an equivalent coding interpretation, a special clique, and an obstruction section. A shorter title emphasizing rigidity would better represent the paper.

The most useful organizational improvement would be a reusable hyperplane-avoidance lemma covering configuration extension, connectivity, and common transversals. Currently these related facts are distributed across several long paragraphs.

The finite-field boundary section is interesting but interrupts the projective/affine development. Placing both main rigidity proofs before the census would improve continuity.

The imported-results paragraph and explicit computational trust boundary are welcome. Versioned references for the companion results would further improve auditability.

**5. Major comments**

Here “major” denotes mathematically consequential comments; I do not think they require a new central argument.

1. **Replace the invalid semilinear fixed-point argument.**  
   A nontrivial Frobenius automorphism fixes a projective frame and an entire prime-subfield subline. Three—or even several—fixed points do not imply pointwise fixation of a line.

   A direct repair is available. For any point \(p\), choose two distinct lines through \(p\), each passing through a point of \(S\). Such lines are not contained in any removed hyperplane. Each contains at least two fixed points under the stated bounds, hence is preserved setwise. Their intersection \(p\) is fixed. Explain the existence of the two lines using the same avoidance bound. This proves that the collineation fixes every projective point without the false assertion.

2. **Supply the near-critical transversal argument and the connectivity hypothesis.**  
   For \(n=d+5\), explain why two distinct-class fibres have at most one transversal of any specified third class. Normalizing the frame outside those three markings gives the required short argument. Also explicitly establish connectivity of the parallel-fibre transversal graph when invoking (I2). The affine analogue needs the corresponding explanation.

3. **Make computational certification claims more directly inspectable.**  
   Several tabulated orders are returned and checked only by comparison with the external JSON, rather than asserted against the manuscript’s values in the script. This is not a mathematical error, but explicit expected-value assertions and a brief explanation of faithfulness of the natural actions would make the claimed rigidity conclusions easier to audit.

**6. Minor comments**

1. Replace “40 unique triangle completions” by “40 ordered candidate-completion cases.”
2. Define “transversal” precisely: an edge, a fibre meeting two fibres, and a class should not be conflated.
3. Use “spanning subgraph retaining specified classes,” not “induced subgraph,” in the cross-dimension argument.
4. State explicitly that pencil values separate points.
5. Describe the cutoffs as sufficient bounds, not optimal field-size thresholds. “Polynomial” should specify that \(d\) is fixed.
6. In the verification output, `fibre_size` records one sample fibre. Either assert constancy where intended or record the full set of fibre sizes.
7. Parse integer `nauty` output directly as integers where possible. The current float conversion is harmless for the small reported orders but obscures the advertised exactness.
8. Clearly distinguish claims proved uniformly, claims established by finite enumeration, and conjectural questions in the abstract and conclusion.

**7. Editorial recommendation**

**Minor Revision.**

The principal results appear correct, the geometric reconstruction is substantial, and the executed computations support the exceptional examples. The definite proof error has a short repair already available within the manuscript’s methods. The remaining requests concern making necessary local arguments and computational dependencies explicit.

I would support acceptance after those corrections, subject to the editor’s assessment of novelty and journal scope, and satisfactory verification of the cited companion results and the complete `nauty` census.