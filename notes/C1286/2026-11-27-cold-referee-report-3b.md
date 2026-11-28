**Referee report**

**Recommendation: Reject in the present form, with reconsideration possible after substantial mathematical revision.**

The manuscript contains promising ideas and several reproducible finite computations. However, the principal rigidity results are not established by the proofs supplied, one geometric interpretation of the finite census is incorrect, and the verification appendix overstates what the accompanying script checks.

This report concerns only the manuscript and the specified verification script. References to companion papers are treated as external dependencies, not independently verified results. I reproduced selected dependency-free computations from the script; I did not execute the SymPy or `dreadnaut` computations, since those dependencies were unavailable.

**1. Summary and contribution**

The paper studies graphs on ordered configurations in projective and affine spaces modulo their transformation groups. Adjacency means agreement after forgetting one of a prescribed set of markings.

The principal claimed contribution is a sharp change from the projective-line rigidity threshold to substantially smaller thresholds in higher dimensions:

- Projective: \(k=n-d-2\).
- Affine: \(k=n-d-1\).

The proposed mechanism reconstructs geometric pencils from maximal bicliques in a forbidden-pair graph, then recovers frame permutations and field operations. Additional contributions comprise a nine-vertex non-fibre clique over \(\mathbb Q(i)\), finite-field boundary calculations, and a proposed extension to noncommutative division rings.

These are several distinct contributions. The manuscript currently presents all of them as established, although their evidentiary status differs substantially.

**2. Significance and scope**

If proved in the stated generality, the threshold-collapse theorem would be an interesting contribution to combinatorial reconstruction. Recovering semilinear structure from a restricted family of forgetful maps is a meaningful problem, and the biclique reconstruction method deserves attention.

The finite \(X(3,6)\) examples are also interesting. In particular, the exceptional Gale symmetry over \(\mathbb F_7\) and the non-fibre clique calculations provide concrete information beyond a general asymptotic theorem.

The MDS-code interpretation is useful, but the paper does not establish a separate coding-theoretic application beyond translating configurations and their deletion maps. Likewise, the algebraic-geometric implications are mostly contextual. The strongest case for publication is presently in combinatorial and incidence-geometric reconstruction.

The division-ring section is substantially less developed than the field case. Its inclusion as a completed resolution overstates what is proved.

The related-work discussion is too limited to establish the significance expected at the journals named in the request. Since the review was restricted to the two supplied files, I make no independent priority or novelty determination.

**3. Correctness**

**3.1. Forbidden-pair rigidity: Theorem 2.1**

There is substantial sound material in the large-field argument.

The estimate for a pencil slice,
\[
|H\cap U|\ge P_{d-1}(q)-\binom{d+2}{d}P_{d-2}(q),
\]
where \(P_r(q)=1+\cdots+q^r\), supports the stated domination bound under
\(q>M^2+\binom{d+2}{d}\). The non-pencil biclique argument also has the right structure: an external point restricts common neighbors to a finite union of proper subspaces. For infinite fields, the corresponding finite-union argument is appropriate.

The disjointness argument plausibly recovers pencil classes under the second displayed cutoff. However, several subsequent steps need completion.

- **Functional dependence.** The support-count argument does not, by itself, imply the asserted form
  \[
  T_3=(T_1\cap T_2)\cup\{p\}.
  \]
  When \(|A_1\cap A_2|=2\), the containing set has \(d\) elements, whereas \(T_3\) has \(d-1\). One must rule out omitting a common zero and killing both shared support points. This can be repaired: such a combination vanishes on \(d\) frame points, making the intersection lie in an excluded frame hyperplane. That argument should be supplied.

- **Frame reconstruction.** Recovering the incidence structure between triples and quadruples is not yet a proof that its automorphism group is precisely \(S_{d+2}\). A short reconstruction argument or an exact reference is needed. The discussion of \(d=4\) addresses an important exceptional symmetry but does not replace the general argument.

- **Field reconstruction.** “Quotienting by the four pencils” needs a precise equivalence relation and a proof that the induced map is a bijection of the required four-fibration graphs. The compatibility of the field isomorphisms on overlapping four-subsets should be expressed using explicit pencil coordinates.

- **Small-field exceptions.** The proof does not establish the parenthetical assertion covering \(d=2\), \(q=7\) and every \(q\ge9\). The script does not directly construct \(B^{(2)}(\mathbb F_q)\), and it only examines the relevant configuration graphs at \(q=7,8,9\). Rigidity of the ordinary graph \(H^{(2)}\) does not automatically establish diagonal preservation for an arbitrary bipartition-preserving automorphism of its closed-neighborhood bipartite graph. A separate deduction is required.

The \(d=3\), \(q=8,9\) exceptions are directly targeted by the script, subject to its computational trust boundary.

**3.2. Projective threshold: Theorem 1.1(i)**

At the threshold \(k=n-d-2\), the normalized Hamming-subgraph approach is convincing in outline. Recovering coordinate fibres through common transversals, proving connectivity by generic intermediate configurations, and reconstructing forbidden pairs are appropriate steps.

The displayed connectivity cutoff is consistent with the number of points used in the sequential avoidance construction. Nevertheless, the proof needs clearer bookkeeping of the following:

- Connectivity of the space of fixed tuples used to link parallel fibres.
- Extension of every admissible pair to a full configuration.
- Agreement of the semilinear maps recovered from different coordinate pairs.
- Faithfulness and hence uniqueness of the resulting natural action.

The low-\(k\) argument unnecessarily asserts that the components are mutually isomorphic. This is not proved and is not automatic for configuration spaces with different fixed bases. Component-supported automorphisms can potentially prove the conclusion without that assertion, but the argument must also establish that such an automorphism cannot be a global natural symmetry.

For larger \(k\), essential work is delegated to companion-paper lemmas whose precise hypotheses are not reproduced.

In the critical case \(n=d+4\), the diagonal-torus uniqueness argument is credible. It can yield the bound
\[
1+n(n-2)=(d+4)(d+2)+1
\]
by bounding each class of neighbors of a chosen clique vertex using a vertex outside that fibre. This counting step should be written explicitly.

There is also an actual error in the subsequent disjointness criterion: two fibres from different classes are disjoint when their normalized base points are **equal**, as well as when they are adjacent in \(H^{(d)}\). The correct relation is the closed forbidden-pair relation \(B^{(d)}\). Equality can likely be absorbed into the same pencil-union estimate, but the stated “if and only if” is false.

The critical-case domination argument needs an explicit proof that the outside witnesses exist for every non-class maximal clique. Calling the argument analogous is insufficient at the point where global fibration classes are recovered.

**3.3. Cross-dimension rigidity: Corollary 2.2**

This corollary is not proved.

Strict monotonicity of \(\binom{d+2}{3}\) only helps after that number has been reconstructed intrinsically from the original graph. The preceding proof uses \(d,n\), a selected threshold-size family of classes, and domination thresholds depending on \(d\).

For an isomorphism between graphs with initially different parameters, the paper must explain how to recover these data without first assuming them. It must also explain how \(n\) follows once the class count and dimension have been recovered.

“Stable range” requires a precise definition here.

**3.4. The \(\mathbb Q(i)\) nine-clique: Proposition 3.1**

The script contains meaningful exact checks for legality, adjacency, fibre profiles, determinant prime support, coordinate differences, and candidate extensions.

Its maximality search is more convincing than the written proof. In the prose, if \(w\) shares class \(4\) with \(u\), then \((u,a_1,w)\) lies in that fibre; it is not the required non-fibre triangle. One must use the neighbor in the other distinguished class.

The script searches both anchor edges and therefore addresses this issue. It loops over \(5\cdot4=20\) ordered class choices per anchor, not the stated \(4\cdot4=16\). The proof should describe the actual exhaustive search and justify its completeness.

I found no structural defect in the finite maximum-clique search. The two permutations used generate \(S_6\); the search seeds triangles through vertex-orbit representatives and explores their common neighborhoods. Unique edge classes justify the reduction from non-fibre cliques to non-fibre triangles.

Executing that portion reproduced the maxima
\[
7,\quad8,\quad9
\]
over \(\mathbb F_7,\mathbb F_8,\mathbb F_9\), respectively.

The reduction outside characteristics \(2,5\) is plausible given the symbolic checks, but I did not rerun those checks.

**3.5. Small-order boundary: Proposition 3.2 and Table 1**

The following vertex counts were reproduced:

| Graph or space | Reproduced vertex count |
|---|---:|
| \(X(3,6)(\mathbb F_7)\) | 140 |
| \(X(3,6)(\mathbb F_8)\) | 390 |
| \(X(3,6)(\mathbb F_9)\) | 882 |
| \(X(3,7)(\mathbb F_7)\) | 120 |
| \(X(3,7)(\mathbb F_8)\) | 1200 |
| \(B^{(3)}(\mathbb F_8)\) | 240 |
| \(B^{(3)}(\mathbb F_9)\) | 420 |
| \(A(2,5)(\mathbb F_5)\) | 66 |
| \(A(2,5)(\mathbb F_7)\) | 540 |
| \(A(2,6)(\mathbb F_7)\) | 3360 |

The natural-group orders and displayed indices are arithmetically consistent with the claimed groups. The script constructs the relevant graphs and requests their automorphism orders from `dreadnaut`; I did not independently reproduce those orders.

The Gale implementation is coherent. I reproduced:

- An involution at each of \(q=7,8,9\).
- Graph preservation at \(q=7\), but not \(q=8,9\).
- Exactly 60 fixed vertices at \(q=7\), equal to the conic locus.
- No original fibre mapped to an original fibre at \(q=7\).

The reduced \(3\times3\) conic determinant used by the script is equivalent to the advertised Veronese test after imposing the frame conditions. General position rules out a reducible conic containing these six points, including in characteristic two.

Two other claimed geometric certifications are absent or incorrect:

- **Hyperoval nuclei:** the script computes component sizes but never computes a nucleus or tests the claimed geometric identification. Component sizes alone do not certify that identification.

- **Twisted cubics:** the script computes fibre sizes and their histogram, not twisted-cubic membership. More seriously, the stated explanation of the sizes \(28\) and \(36\) is incorrect.

  Every admissible six-point base in \(\mathbb P^3(\mathbb F_9)\) determines a twisted cubic. That cubic has ten rational points, six already used, so every such fibre contains four on-cubic extensions. Consequently a fibre of size 28 has four on-cubic and 24 off-cubic extensions; a fibre of size 36 has four on-cubic and 32 off-cubic extensions. The fibre sizes cannot themselves classify the seventh point as off or on that cubic.

The reproduced histogram is 180 bases with fibre size 28 and 30 with fibre size 36. Its geometric explanation remains unresolved in the submitted material.

**3.6. Affine threshold and Lemma 4.1**

The affine normalization and forbidden ratio pencils are appropriate. The proof of the threshold theorem nevertheless has significant gaps.

The punctured-web lemma may be true, but its proof does not establish several intermediate assertions. In particular, the special \(b=2\) comparison does not show explicitly how it forces \(\tilde h(1)=1\), and the claimed recovery at the excluded diagonal value similarly lacks the necessary identities.

Expressions involving \(b/2\) are undefined in characteristic two. The proof must instead distinguish the equation \(2x=b\), which has no solution when the characteristic is two and \(b\ne0\).

Once \(\tilde f=\tilde g\) has been established, the three-avoidance-variable argument for multiplicativity is sound. The gap lies in reaching that premise.

The higher-dimensional affine additivity argument has a further substantive omission. It writes
\[
c_0\alpha(t-y_2)=c_0\alpha(t)-c_2\alpha(y_2),
\]
but the preceding identity does not identify its constant term with \(c_0\alpha(t)\). Substituting the omitted value \(y_2=0\) would not be legitimate.

Moreover, the proposed substitution \(y_2=-t\) is forbidden in characteristic two, because then \(-t=t\). The parenthetical alternative “comparing with the puncture” supplies no proof of the required identities.

For \(d=2\), the intended puncture argument is considerably clearer. It should explicitly extend \(\alpha\) by \(\alpha(0)=0\), justify preservation of \(-1\), and handle zero summands when deriving additivity.

Finally, extension above the affine threshold is asserted “exactly as” in the projective case. The affine critical-case fibre and class recovery, and the inequalities validating the affine cutoff, need their own argument.

**3.7. Division rings: Proposition 5.1**

Part (i) is correct. The frame stabilizer calculation is also correct with the usual central-scalar definition of \(\mathrm{PGL}\). The quaternion conjugations reproduce the three simultaneous deletion agreements, and fixing both \(\mathbf i\) and \(\mathbf j\) prevents changing their product \(\mathbf k\).

The projective-line normalization claim in part (ii) is valid: anti-automorphisms conjugate the listed generators to projectivities, including right multiplication.

However, the claimed **faithfulness** requires a range and proof. Over \(\mathbb H\), conjugation acts trivially on configurations with at most five markings: after normalizing three markings, the imaginary parts of the remaining two quaternions can simultaneously be negated by a rotation, hence by an inner automorphism. The claim is false without an appropriate restriction on \(n\).

Entrywise application of an anti-automorphism is not a well-defined self-map on right projective points: changing a representative by right multiplication becomes left multiplication after applying the anti-automorphism. The opposite-ring formulation is meaningful, but must be separated from a chosen affine-chart map.

The intended affine-chart failure of collinearity can be shown cleanly using
\[
(0,0),\qquad (1,\mathbf i),\qquad(\mathbf j,\mathbf k).
\]
These points are right-collinear, whereas their coordinatewise conjugates are not.

Part (iii), the framed rigidity theorem, is not proved. It invokes an unstated noncommutative analogue of the punctured-web lemma, normalizes functions at \(1\) although \(1\) is excluded from the relevant coordinate domain, and asserts the shifted-ratio implication without deriving it. The noncommutative extension of the pencil-reconstruction argument also needs careful treatment of multiplication order and permissible subspace operations.

There is additionally a faulty local description: a hyperplane through the listed \(e_k\) with \(k\notin\{i,j,d+1\}\) can have an \(x_{d+1}\) term. The displayed equation omits that possibility.

The quaternion routine checks the explicit examples. It cannot certify the universal rigidity theorem.

**3.8. Quantifiers and computational trust boundary**

The isomorphism theorems impose a size hypothesis on \(F\), but not explicitly on \(F'\). Their proofs apply reconstruction arguments on both sides. The authors must either impose the corresponding target hypothesis or prove that it follows from the existence of the graph isomorphism.

The script’s finite-field arithmetic, normalization formulas, configuration enumeration, and clique-search structure are generally coherent for the specified fields. However:

- The nucleus and twisted-cubic “checks” advertised in its docstring are absent.
- `p1_conj_normalizes_pgl2=True` is returned without testing the general normalization assertion.
- Several numerical claims are recorded rather than asserted; their certification depends on the external reference JSON.
- Large automorphism orders may be represented in scientific notation. Such output should not be presented as an exact integer certificate without documenting its precision.
- The JSON hash and full replay comparison were not checked in this review.

The appendix must distinguish computations actually performed from conclusions inferred mathematically.

**4. Exposition and organization**

The paper is too compressed for the breadth of its claims. Several decisive arguments terminate in “forces,” “exactly as,” or a parenthetical sketch precisely where a new reconstruction theorem is needed.

A more effective organization would establish:

1. The large-field forbidden-pair theorem.
2. The projective threshold theorem.
3. A separately proved affine reconstruction theorem.
4. The finite exceptions and explicit clique.

The division-ring material should remain a separate, clearly qualified section unless a complete proof is supplied.

The abstract should be revised only after the theorem scope is settled. At present, “sharp,” “determines,” “certify,” and “resolve” repeatedly exceed the demonstrated results.

**5. Major comments requiring resolution**

1. Complete the projective reconstruction proof, including critical-case class recovery and the target-field hypotheses.
2. Prove cross-dimension reconstruction independently of parameters assumed in its construction.
3. Replace the punctured-web proof and supply a characteristic-uniform affine additivity argument.
4. Correct the twisted-cubic interpretation and either implement or remove the claimed nucleus certification.
5. Supply a complete division-ring rigidity proof, or withdraw part (iii) and narrow the accompanying claims.
6. Align the verification appendix, script docstring, and manuscript with the computations actually performed.
7. Justify the small-field exceptions in Theorem 2.1 rather than treating ordinary-graph rigidity as sufficient for bipartite diagonal recovery.

These are mathematical and evidentiary issues, not editorial polishing.

**6. Minor comments**

- Define \(G^{(2)}_{n,k}\) explicitly when replacing \(I\) by its cardinality.
- State the change to zero-based marking indices in the nine-clique section.
- Replace the nine-clique candidate counts by the actual loop bounds.
- Specify “at most \(M\)” in domination definitions, or explain padding witnesses.
- Distinguish equality from adjacency in every forbidden-pair statement.
- Explain precisely which coding equivalences identify shortening with the projection graph.
- Replace the question mark in the division-ring hyperplane calculation with a finished argument.
- Include dependency versions and describe which outputs are exact certificates versus census summaries.

**7. Editorial recommendation**

I recommend **Reject in the present form**.

The reason is not an absence of interesting mathematics. The biclique method and several finite examples merit further development. However, the principal projective, affine, cross-dimension, and division-ring claims require substantial additional proofs, while the finite-certification narrative contains an incorrect geometric interpretation and unimplemented checks.

A narrower submission with a complete large-field reconstruction theorem and accurately delimited finite computations could warrant serious consideration. The present manuscript is not yet mathematically reliable enough for acceptance or routine revision at the proposed journal level.