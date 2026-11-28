**Recommendation: Major Revision.** The manuscript contains promising reconstruction arguments and substantial finite computations. I found no counterexample to its principal rigidity statements. However, the proof of the advertised critical-range theorem needs additional justification, one intermediate geometric bound is false, and several computational interpretations exceed what the script explicitly verifies.

I read only the two requested files. I also replayed the finite combinatorial checks without the unavailable `dreadnaut` dependency and checked the Gaussian-rational calculations using exact rational arithmetic in place of SymPy. I did not inspect the companion papers, stored JSON certificate, or checksum files. Accordingly, the automorphism orders below are source-audited, not independently recomputed.

**1. Summary and contribution**

The paper studies graphs on ordered projective and affine configurations modulo their respective transformation groups, with adjacency defined by agreement after forgetting one of a prescribed set of markings.

Its principal claims are sharp rigidity thresholds:

- Projective configurations in dimension \(d\ge2\): \(k=n-d-2\).
- Affine configurations in dimension \(d\ge2\): \(k=n-d-1\).

These are asserted over arbitrary infinite fields and finite fields exceeding explicit bounds, including the smallest admissible configuration sizes.

The main construction recovers hyperplane slices from a closed forbidden-pair bipartite graph using an undominated-maximal-biclique criterion. Disjointness then recovers pencils, functional dependence recovers the frame, and additional arguments recover the field. Further results concern cross-dimension rigidity, a maximal non-fibre nine-clique over \(\mathbb Q(i)\), small-field exceptions involving Gale duality, and quaternionic obstructions.

The strongest prospective contribution is the reconstruction of the underlying incidence structure from partial forgetful adjacency, particularly in the critical regime where non-fibre cliques exist.

**2. Significance and scope**

The threshold statements are potentially substantial. They connect a sparse collection of forgetful relations to recovery of the entire field and configuration geometry. The undominated-biclique construction is also of independent interest.

The manuscript nevertheless combines three rather different contributions: general rigidity theorems, a small-field census, and elementary division-ring obstructions. Their relative importance should be made clearer. The MDS-code interpretation is useful, but the paper presently establishes a rigidity theorem for code-equivalence spaces rather than a new coding bound or classification theorem.

The nine-clique and Baer-subline observations are attractive concrete results. The division-ring section is informative but considerably lighter than the main reconstruction theory.

A judgment of novelty relative to the three companion preprints cannot be completed from the permitted material. The manuscript should distinguish more sharply which reconstruction ingredients are new here and which are imported.

**3. Correctness**

**Forbidden-pair rigidity.** The four-step proof is broadly coherent.

The undominated-biclique argument has the right structure. The finite-field inequality
\[
\pi_{d-1}(q)-h\pi_{d-2}(q)>M^2\pi_{d-2}(q),
\qquad h=\binom{d+2}{d},
\]
follows from the stated cutoff. The non-pencil case correctly uses an outside point to force intersections into finitely many proper subspaces. In its first case, the existence of \(w_H\) should be explicitly deduced from the same counting argument; it is not supplied by maximality alone.

Recovery of the diagonal requires that the pencil slices separate points. This is true in the displayed coordinates but deserves one explicit sentence.

The disjointness argument and the bound on mixed pencil cliques are sound. The functional-dependence calculation correctly distinguishes Johnson-graph tops from stars. In particular, the exceptional \(J(6,3)\) symmetry is addressed rather than inadvertently retained. The separate \(d=2\) and \(d=3\) treatments are consistent.

Field recovery is conditional on the cited \(G_{5,4}\) rigidity results. The projection construction and the compatibility of the resulting field isomorphisms are plausible and correctly organized. The cited hypotheses and conclusions need to be stated precisely enough to check this application without reconstructing two companion papers.

**Projective threshold theorem.** At the threshold, the Hamming-coordinate model, auxiliary-point connectivity argument, recovery of admissible pairs, and compatibility of the coordinate maps fit together correctly. The hyperplane-avoidance cutoff is generous.

Below the threshold, the component-supported automorphisms are valid constructions. The argument excluding their being natural automorphisms is too compressed: distinct coordinates alone do not establish that a simultaneous marking permutation and semilinear transformation must be trivial. A pointwise-fibre faithfulness lemma is needed, with its finite-field hypothesis checked.

For the stable range and the next-to-critical range, crucial transversal assertions are imported or asserted briefly. Their precise hypotheses should be recorded.

In the critical range, the unique-completion argument for a triangle of three distinct classes is convincing. It gives the stated non-fibre clique bound. The subsequent recovery of fibration classes depends on a change-of-chart degree estimate that is insufficiently justified; see Major Comment A.

There is also a definite error in the asserted bound for irreducible quadrics; see Major Comment B. The weaker bound actually used appears valid, so this does not itself refute the theorem or require a larger cutoff.

**Cross-dimension corollary.** Conditional on the preceding reconstruction results, the argument is sound. The minimum number of classes producing a connected spanning subgraph recovers \(n-d-2\). Finite undomination then recovers the pencil slices without knowing \(d\), and the number \(\binom{d+2}{3}\) determines \(d\).

Here “subgraph induced by … classes” should mean the spanning subgraph retaining edges in those classes, not a vertex-induced subgraph.

**Nine-clique proposition.** I checked the supplied construction with exact Gaussian-rational arithmetic. The checks reproduced:

- Nine distinct legal configurations.
- Exactly one shared forgetful coordinate for each pair.
- The two profiles \([5,1,1,1,1]\) and four profiles \([2,2,2,2,1]\).
- Determinant and coordinate-difference prime support exactly \(\{2,5\}\).
- No extension among the forty triangle-completion candidates.

The completeness argument for those candidates is valid: an extension must form a non-fibre triangle with one of the two anchor edges, and the ordered class triple determines the candidate.

The specialization statement correctly excludes characteristics \(2,5\). It claims legality and clique structure after reduction, not maximality; that distinction is appropriate.

In fact, the same unique-completion argument establishes maximality over every extension field of \(\mathbb Q(i)\), since all candidate completions already belong to \(\mathbb Q(i)\). This modest strengthening could be stated.

**Small-field proposition and Table 1.** The following vertex counts were reproduced:

| Table entry | Recomputed vertex count |
|---|---:|
| \(X(3,6)(\mathbb F_7)\) | 140 |
| \(X(3,6)(\mathbb F_8)\) | 390 |
| \(X(3,6)(\mathbb F_9)\) | 882 |
| \(X(3,7)(\mathbb F_7),X(3,7)(\mathbb F_8)\) | 120, 1200 |
| \(B^{(3)}(\mathbb F_8),B^{(3)}(\mathbb F_9)\) | 240, 420 |
| \(A(2,5)(\mathbb F_5),A(2,5)(\mathbb F_7)\) | 66, 540 |
| \(A(2,6)(\mathbb F_7)\) | 3360 |

All displayed “Natural” orders agree arithmetically with the claimed natural groups, assuming faithful action. All displayed indices are arithmetically consistent with the reported automorphism orders.

The replay also confirmed:

- Gale duality preserves full adjacency at \(q=7\), but not at \(q=8,9\).
- At \(q=7\), there are sixty Gale-fixed configurations, exactly the conic configurations, and none of the 120 fibres maps to an original fibre.
- The stated component sizes for \(X(3,7)(\mathbb F_8)\).
- Cross-pencil disjointness counts \(180\) and \(210\).
- The \(X(4,7)(\mathbb F_9)\) split into 180 bases of fibre size 28 and thirty of fibre size 36, with the stated Baer-subline criterion.
- Maximum non-fibre clique sizes \(7,8,9\).
- The affine subthreshold component histogram \(16\times114,\ 12\times104,\ 3\times96\).

The conic argument is valid, including in characteristic two: a geometrically singular plane conic cannot contain such a six-arc.

I did not rerun the automorphism-order computations. The script constructs the intended graphs, but numerical group orders alone require a separately justified faithful natural action before they imply the stated group identification. The “inheritance” mechanism at \(q=8\) also needs more than the computed order; see Major Comment D.

**Punctured multiplicative three-web lemma.** I found no error in this proof.

The exceptional \(b=2\) case is handled correctly. The exclusions on \(v\) ensure the required identities, including in characteristic three. The subsequent choice of \(z\) excludes at most six nonzero values, so \(|F|\ge8\) suffices. In characteristic two, \(S_0\) is empty and the argument remains valid.

Bijectivity of the coordinate functions follows from preservation of the foliations and nonemptiness of their leaves. Stating explicitly that the foliations are preserved individually would remove an ambiguity.

**Affine pencil reconstruction and threshold theorem.** The barycentric model is correct. In particular, the ratio \(-1\) is genuinely allowed, including for \(d=2\) in characteristic two. The triangle-versus-star distinction at \(d=3\) is also handled correctly.

The passage from multiplicative to additive structure is sound. The unique-full-row argument forces \(b'\ne0\), identifies the constants, and recovers
\[
\alpha(x)+\alpha(1-x)=1.
\]
The treatment of \(-1\) and characteristic two is correct.

The last critical-range class-recovery paragraph omits the fixed-chart estimate needed for the undomination argument. This is likely repairable using projective coordinates on affine-dependence coefficients, but the argument must be written.

**Division-ring proposition.** The frame-stabilizer calculation is correct for right vector spaces with matrices acting on the left.

The quaternionic example gives distinct orbits with three common forgetful images, and adjoining distinct real points preserves the construction. The identities were reproduced.

The anti-automorphism calculation on the projective line is correct: right multiplication is realized by the indicated diagonal matrix. The explanation of triviality for at most five quaternionic markings and nontriviality from six onward is also consistent.

The higher-dimensional quaternionic collinearity counterexample is correct. A general anti-automorphism version follows immediately by replacing \(\mathbf i,\mathbf j\) with noncommuting \(a,b\); the manuscript currently proves this part explicitly only for \(\mathbb H\).

**4. Exposition and organization**

The paper is readable locally, but the proof of the main theorem compresses too many independent reconstruction steps into one argument.

I recommend separating out short lemmas for:

- Pointwise-fibre faithfulness.
- Recovery of parallel classes from transversals.
- Critical-range changes of normalization.
- The finite-field hypersurface bound.

The distinction between fibres, hyperplane slices, pencils, and fibration classes should remain explicit throughout. These are different levels of structure, and switching among them is where the proof is hardest to audit.

The title and abstract are overloaded. The principal threshold theorem should dominate them; the census and division-ring examples can be described more economically.

**5. Major comments**

**A. Supply the critical change-of-chart argument.**  
The projective proof infers that each pencil hyperplane pulls back to a hypersurface of degree at most two because coordinate ratios have degree at most two. That implication is not valid in general: different denominators can raise the degree after clearing them.

The special pencil hyperplanes may indeed satisfy the claimed bound. A promising explicit proof uses the reciprocal-coordinate normalization change: these hyperplanes have support on at most three coordinates, so clearing denominators produces a polynomial of degree at most two. The manuscript should give the formulas, prove properness of the pullback, and explain why they cover every relevant chart change.

The affine counterpart likewise needs its degree-one estimate in a common chart. Without these steps, the critical-range undomination argument—and therefore part of the headline theorem—is incomplete.

**B. Correct the false irreducible-quadric bound.**  
The claimed bound
\[
q^{d-1}+\frac{q^{d-1}-1}{q-1}
\]
for an irreducible quadratic hypersurface is false. A nonsingular hyperbolic quadric in \(\mathbb P^3(\mathbb F_q)\) has
\[
(q+1)^2=q^2+2q+1
\]
points, exceeding \(q^2+q+1\).

The needed weaker bound
\[
2\frac{q^d-1}{q-1}
\]
is compatible with a valid general quadratic-hypersurface bound. Replace the erroneous parenthetical argument with a correct proof or precise reference and explicitly retain the cutoff calculation.

**C. Make the main theorem’s dependencies and faithfulness arguments checkable.**  
State the exact imported reconstruction lemmas, including size hypotheses and whether they apply to partial sets of classes. Add a proof that a natural automorphism fixing an entire relevant base fibre pointwise is trivial. The present explanation does not justify the below-threshold exclusion rigorously, especially over finite fields.

**D. Separate computational group orders from structural identification.**  
The script computes orders but does not explicitly verify the natural permutation representation or its faithfulness. Add that verification or a short mathematical argument for the small fields.

Likewise, the asserted inheritance from the exceptional automorphism of \(G_{5,4}(\mathbb F_8)\) is not established by recording order \(288\). Exhibit the lift or provide a precise structural argument.

This is not an objection to using a stored JSON comparison: that comparison can validate recorded numerical outputs. It is an objection to treating numerical agreement as proof of an additional structural mechanism.

**6. Minor comments**

- The expression \((S_I\times S_{I^c})\times\operatorname{Iso}(F,F')\) parametrizes isomorphisms; when \(F\ne F'\), it is not naturally a group.
- Specify consistently that automorphisms of \(B^{(d)}\) preserve the two parts.
- Define “adjacent parallel fibres” and “common transversal” before using their counts.
- Replace “subgraph induced by classes” with “spanning subgraph retaining those classes.”
- Mark the switch to zero-based indexing prominently.
- Describe `GF` as supporting the specific extension fields implemented; it is not a general prime-power field constructor.
- Avoid converting `dreadnaut` group orders through floating point. This is harmless for the small tabulated integer orders, but can lose precision for larger values below the current \(10^{18}\) threshold.
- Several census assertions depend on the external JSON comparison rather than explicit assertions in the script. This is acceptable, but the trust-boundary discussion should say so.
- The quaternion verifier checks illustrative identities rather than independently implementing the orbit-space argument; distinguish these roles.
- The division-ring discussion could state the general noncommuting-\(a,b\) collinearity obstruction instead of presenting a broadly named split through the quaternion example alone.

**7. Editorial recommendation**

**Major Revision.**

The central ideas are credible, and the checks I could replay support the explicit constructions and finite combinatorial claims. The characteristic-two arguments are notably careful. I do not see grounds for rejecting the principal results as false.

Nevertheless, the critical-range theorem currently rests on inadequately justified chart-transition estimates, and the manuscript contains an incorrect geometric bound. The imported hypotheses, pointwise-faithfulness argument, and computational group interpretations also need to be made explicit.

A revised manuscript addressing these points would merit reconsideration. Acceptance at the proposed journal level should additionally depend on a satisfactory assessment of the main theorem’s novelty and independence from the companion papers.