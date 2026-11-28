**Referee report — Recommendation: Major Revision**

The mathematical assessment below uses the two specified files. No files under `notes/`, companion papers, or external literature were consulted. I checked all stated results and proof arguments, inspected the entire verification script, and reran its dependency-free finite computations. I also checked the nine-clique using exact rational Gaussian arithmetic in place of SymPy. I could not rerun nauty, which is unavailable in this environment, or compare against the JSON certificate excluded from the reading scope.

1. **Summary and contribution**

The paper studies graphs on ordered projective and affine configurations modulo their transformation groups, with adjacency defined by agreement after deleting one permitted marking.

Its principal claims are sharp rigidity thresholds:
\[
k\ge n-d-2\quad\text{(projective)},\qquad
k\ge n-d-1\quad\text{(affine)},
\]
for \(d\ge2\), over infinite fields and sufficiently large finite fields. Above these thresholds, all graph isomorphisms should arise uniquely from marking permutations and field isomorphisms.

The principal reconstruction device is a characterization of pencil hyperplanes by undominated maximal bicliques in a closed forbidden-pair graph. Subsequent steps recover pencil groupings, the frame, and the field. Additional results concern cross-dimension rigidity, an explicit maximal nine-clique over \(\mathbb Q(i)\), finite-field exceptions, and division-ring obstructions.

The central reconstruction argument is promising. However, the manuscript contains a false quantitative inequality, an incorrect affine stabilizer description, and an inaccurate computational trust-boundary statement. Several compressed steps also need explicit justification before the advertised uniform theorem can be accepted.

2. **Significance and scope**

The threshold collapse in dimensions at least two would be a substantial contribution. Recovering both the field and the dimension from an uncoloured graph is particularly attractive. The biclique method supplies a coherent explanation for why incidence restrictions can eliminate the multiplicative flexibility occurring on the projective line.

The nine-clique and small-field phenomena are interesting complements, especially the exceptional Gale symmetry and the Baer-subline characterization. The division-ring examples effectively explain why the commutative argument does not transfer directly.

The MDS-code interpretation is mathematically appropriate, but it is principally a translation of the configuration-space results; the manuscript does not establish a separate coding-theoretic application. Likewise, its algebraic-geometric contribution is primarily the reconstruction of field-valued configuration spaces from combinatorial data.

The significance of the principal theorem could justify consideration by a strong specialist journal. Suitability for the broadest journals named in the request would additionally depend on a convincing account of independence from, and advancement beyond, the three companion manuscripts. Their contents and the paper’s novelty claims cannot be independently assessed within the prescribed reading scope.

3. **Correctness**

**Theorem 2.1: forbidden-pair graph rigidity.** The four-step argument is substantially coherent.

- The biclique argument correctly distinguishes pencil slices from non-pencil bicliques. The finite-field estimate excludes coverage by \(M^2\) proper hyperplane sections; the infinite-field argument uses the corresponding finite-union fact.
- The disjointness argument gives the stated bound on mixed pencil cliques. Its use of three excluded frame members explains the pencil size \(q-2\).
- The functional-dependence calculation correctly identifies triples arising from four-element tops. The separate treatment of \(d=2\) and the distinction between tops and stars at \(d=4\) address the important small-dimensional Johnson-graph exceptions.
- Projection to a four-frame quotient plausibly gives the asserted \(M_{0,5}\) structure. Compatibility on overlapping triples then forces a common field isomorphism.

Two details should be supplied explicitly: why the recovered pencil memberships separate points, and why the stated quotient graph is exactly the cited \(G_{5,4}\), including its marking conventions. The final field-reconstruction step remains conditional on the cited companion results and their precise finite-field hypotheses.

I found no characteristic-two defect in these four steps.

**Theorem 1.1(i): projective threshold.** Normalization at the minimal connected threshold gives the correct Hamming-type model. Unique edge classes and the absence of non-fibre triangles in that model are valid. Recovering forbidden coordinate pairs by extending admissible pairs is also the right mechanism.

However, the displayed common-transversal lower bound is false; an explicit counterexample to the inequality appears in comment 5(a). Consequently, the quantitative connectivity and class-recovery paragraph requires repair.

The critical-regime triangle argument is otherwise sound: fixing \(d+1\) independent projective points leaves a diagonal torus, and the image of an additional general-position point determines its element uniquely. The resulting non-fibre clique bound
\[
1+(d+4)(d+2)
\]
follows. The critical fibre-disjointness argument is plausible, but should explicitly explain how the coordinate identifications obtained using different omitted markings preserve the pencil arrangements.

For the subthreshold direction, component-supported automorphisms are the correct obstruction. The assertion that a natural semilinear action cannot fix an entire base fibre pointwise while moving another needs a short proof, rather than being treated as automatic from disconnectedness.

The stated cutoffs appear sufficiently generous to permit repairs. I did not find a counterexample to the threshold itself, but the false estimate prevents certifying the proof as written.

**Corollary 2.2: cross-dimension rigidity.** Conditional on fibre/class recovery and the minimal-threshold connectivity result, the argument is convincing. Finite undomination identifies pencil bicliques independently of \(d\), and their grouping recovers
\[
M=\binom{d+2}{3},
\]
which determines \(d\). Recovering \(n-d-2\) from the minimum number of connecting classes then determines \(n\).

The phrase “restricting to any two fibration classes” is compressed: the coordinate sets must be reconstructed using the connected minimal-class graph and its complementary-class subgraphs, not merely by looking at an isolated two-class restriction.

**Proposition 3.1: the nine-clique.** The exact arithmetic check confirms:

- nine distinct legal configurations;
- exactly one shared deletion class for each pair;
- profiles \([2,2,2,2,1]\) in classes \(0,1,2,3\);
- profiles \([5,1,1,1,1]\) in classes \(4,5\);
- determinant and coordinate-difference prime support \(\{2,5\}\);
- no extension among the forty triangle-completion cases.

The completion formula in the script has the correct direction: it maps the altered anchor coordinate back to the original one and applies that same diagonal transformation to the candidate moving coordinate.

The forty-case search is exhaustive for maximality over \(\mathbb Q(i)\), given the unique-edge and triangle-completion arguments. The reduction claim is also justified: the norm conditions preserve legality and distinctness outside characteristics \(2,5\). The proposition appropriately does **not** claim that maximality survives every reduction.

The finite non-fibre clique searches return \(7,8,9\) at \(q=7,8,9\). Their symmetry reduction and triangle seeding are complete: the two supplied marking permutations generate \(S_6\), and every non-fibre clique of size at least three contains a non-fibre triangle.

**Proposition 3.2 and Table 1.** The enumerators correctly impose general position and normalize deletion images. I reproduced every listed vertex count:

| Family | Reproduced counts |
|---|---:|
| \(X(3,6)(\mathbb F_{7,8,9})\) | \(140,390,882\) |
| \(X(3,7)(\mathbb F_{7,8})\) | \(120,1200\) |
| \(B^{(3)}(\mathbb F_{8,9})\) | \(240,420\) |
| \(A(2,5)(\mathbb F_{5,7})\) | \(66,540\) |
| \(A(2,6)(\mathbb F_7)\) | \(3360\) |

The Gale map is an involution in all three tested fields. It preserves the full graph at \(q=7\), fails at \(q=8,9\), and at \(q=7\) has precisely sixty fixed configurations, exactly the conic configurations. None of the original fibres maps to an original fibre.

The component-size multisets for \(X(3,7)(\mathbb F_8)\) are:
\[
\begin{array}{c|l}
k&\text{components}\\ \hline
3&10\times120\\
4&3\times120,\ 840\\
5&2\times120,\ 960\\
6&120,\ 1080.
\end{array}
\]
Thus the manuscript’s statement about isolated 120-vertex components is correct, but should not be read as saying that every component has that size.

The cross-pencil disjointness counts are \(180\) and \(210\), agreeing with \(30(q-2)\). At \(q=9\), the fibre histogram is exactly \(30\) bases of size \(36\) and \(180\) of size \(28\); the complementary cross-ratio test agrees with the claimed Baer-subline characterization.

All “Natural” entries in Table 1 agree with the appropriate factorial products and finite-field automorphism orders. The reported automorphism orders and indices align with the script’s intended graph inputs. They remain **unverified by execution in this review**, since they require nauty. Several are recorded rather than asserted against their manuscript values; a complete check additionally requires the excluded JSON comparison.

**Lemma 4.1: punctured multiplicative web.** I find the proof correct. The exceptional \(b=2\) case is handled properly, including characteristics where some excluded values coincide. The six-value avoidance argument is valid because \(b\ne0\): equations with zero coefficient contribute no forbidden value. The endpoint recovery of \(f\), \(g\), and \(h\) also checks out.

For clarity, explicitly state that the coordinate maps are bijective maps of the complete nonzero coordinate sets. This follows from preservation of the foliations and surjectivity of the web bijection.

**Theorem 1.1(ii): affine threshold.** The barycentric model and the final recovery of additivity from the deleted sum hyperplane are correct in substance. The proof handles the empty tuple at \(d=2\) correctly.

Three points need attention:

- The affine pencil reconstruction is asserted by analogy rather than proved at the stated cutoff; see 5(b).
- The target slice parameter \(b'\) is not explicitly shown to be nonzero before the web lemma is applied. This follows from the existence of a full coordinate row in \(W_b\), which \(W'_0\) lacks, and should be stated.
- The affine critical-regime stabilizer is incorrectly described as one-dimensional; see 5(c).

The characteristic-two additivity conclusion is valid, but the text should explain that a multiplicative-group isomorphism preserves the existence of nontrivial elements of order two, hence source and target agree on whether their characteristic is two.

**Proposition 5.1: division rings.** The quaternion unique-edge obstruction is correct, including the three deletion indices and extension by arbitrary distinct real markings. The normalized frame stabilizer is indeed the inner automorphism group.

The projective-line anti-automorphism normalization argument is correct; right multiplication is a projectivity. Quaternion conjugation acts nontrivially on the displayed six-point orbits and trivially on configurations with at most two residual quaternion coordinates. The right-collinearity counterexample is correct and is confirmed by the rational-quaternion checks.

The higher-dimensional example establishes failure of the coordinatewise quaternion-conjugation construction. It should not be presented as a classification excluding every conceivable extra graph symmetry over arbitrary division rings.

4. **Exposition and organization**

The projective reconstruction section is the clearest part of the paper. Its progression from bicliques to pencils, frame combinatorics, and field structure is effective.

The affine proof is disproportionately compressed relative to the strength of its conclusion. It needs a separate affine forbidden-pair lemma, with its own slice counts, reconstruction argument, and cutoff verification.

The manuscript also relies heavily on unpublished companion results. For independent refereeing, state the precise imported lemmas and their hypotheses, particularly the free-frame fibre-recovery lemma and the \(G_{5,4}\) rigidity theorem.

The computational section should distinguish structural results, exhaustive computations, and interpretations of those computations. The title is unnecessarily long; the division-ring and nine-clique material could be presented as applications or complementary phenomena without listing every topic in the title.

5. **Major comments**

**(a) A displayed transversal bound is false.**

In the minimal-threshold projective proof, the claimed lower bound is
\[
|U|-\binom{d+2+k}{d}\frac{q^{d-1}-1}{q-1}.
\]
Forbidden choices are generally hyperplanes in \(\mathbb P^d\), not codimension-two subspaces of \(\mathbb P^d\).

Take \(d=2,n=6,k=2,q=37\), which satisfies \(q>q_0(2,6)=36\). Here
\[
|U|=(q-2)(q-3)=1190,
\]
so the displayed bound is \(1190-15=1175\). But a single pencil line through a normalized base point can already exclude \(q-3=34\) elements of \(U\). Consequently, two parallel fibres have at most \(1190-34=1156\) common transversals, contradicting the asserted lower bound.

Replace this estimate and explicitly recheck all connectivity, slice-connectivity, and pair-extension conclusions under the published cutoff.

**(b) The affine reconstruction needs its own quantitative proof.**

The affine domain removes \(d+1\) coordinate hyperplanes **and** the hyperplane at infinity, while the stated pencil-grouping threshold is \(M(d+1)\). A verbatim transfer of the projective covering argument does not establish that threshold.

The ratio-hyperplane arrangement has special structure that may yield a sharper estimate, but this must be proved. Also supply the frame-recovery argument, including the distinction between triangle and star configurations at \(d=3\).

**(c) The affine stabilizer assertion is incorrect.**

An affine transformation fixing \(d\) affinely independent points pointwise does not generally form a one-parameter scaling group. After choosing coordinates so that those points span \(x_d=0\), it has the form
\[
(x',x_d)\longmapsto(x'+x_dv,\;a x_d),
\qquad v\in F^{d-1},\ a\in F^\times.
\]
This is a \(d\)-parameter family.

The needed uniqueness statement survives: the image of one point outside that hyperplane determines \(v\) and \(a\). Replace the false description with this argument and explicitly connect it to the triangle-completion bound.

**(d) The computational trust boundary is inaccurate.**

The appendix says all computed automorphism orders are at most \(15{,}120\). The script also computes the order for \(G^{\mathrm{aff}}_{2,6,2}(\mathbb F_7)\).

Its component histogram is
\[
16\times114,\qquad12\times104,\qquad3\times96.
\]
There are 31 nonempty four-point base fibres. Independently swapping the two movable markings on each gives a subgroup \(C_2^{31}\), already of order \(2^{31}>15{,}120\).

Moreover, `nauty_aut_order` converts reported orders through floating-point arithmetic and returns strings for sufficiently large values. This is not a uniform exact-integer certificate. Restrict the exactness claim to the small tabulated orders and handle the large disconnected example separately, or implement an exact certification method.

These issues warrant revision; they do not presently supply a counterexample to the principal rigidity statements.

6. **Minor comments**

- Replace “each component \(C_j:=\pi_I^{-1}(y_j)\)” with “each base fibre”; the text immediately allows it to contain multiple connected components.
- Explain why a conic through six points of an arc is smooth: a singular geometric conic cannot contain six such points.
- Define “cross-pencil disjointness” explicitly as a count of unordered slice pairs from distinct pencils.
- Replace the informal “jumping to nine when \(\sqrt{-1}\in\mathbb F_q\)” with the precise observation for \(q=7,8,9\); these computations do not establish a general field criterion.
- State polynomial dependence of the finite-field cutoff with the intended variables fixed.
- Avoid using a single sampled `fibre_size` as a generic census descriptor; record histograms or assert uniformity.
- Add explicit assertions that the computed Gale permutation is bijective and involutive.
- Supply the complete component histograms above, which are more informative than the present summary.
- Give stable versions or identifiers for every imported companion theorem.

7. **Editorial recommendation**

**Major Revision.**

The manuscript contains a potentially significant rigidity theorem and several convincing subsidiary results. The explicit nine-clique, finite clique maxima, Gale calculations, Baer-subline split, and quaternion obstructions withstand the checks performed here.

Acceptance is premature because the main proof includes a demonstrably false estimate, the affine reconstruction is insufficiently justified at its advertised cutoff, and the computational exactness statement is incorrect. These appear repairable. A revised submission should provide corrected quantitative arguments, a self-contained affine reconstruction lemma, and an accurately delimited computational certificate.