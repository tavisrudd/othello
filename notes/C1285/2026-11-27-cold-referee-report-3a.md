**Referee report**

**Recommendation: Reject in its present form.**

The manuscript contains promising reconstruction arguments, particularly the unlabeled clique bound and the outlier-fibre recovery mechanism. However, several advertised geometric conclusions are false, and the proof of the central reconstruction theorem contains an unresolved compatibility step. These are substantive mathematical issues.

This report is based exclusively on the two requested files. I inspected the verification script but did not execute its automorphism computations: `dreadnaut` is unavailable. I did not inspect the referenced certificates, companion papers, or other files.

## 1. Summary and contribution

The paper studies graphs whose vertices are orbits of ordered configurations under a permutation group, with adjacency defined by agreement after deleting coordinates. Its four principal claims are:

1. Recovery of coordinate classes and the underlying permutation action from the one-point-deletion graph, under freeness and conditions (T0)–(T3).
2. An automorphism-group formula for star-transposition Schreier graphs when the acting group has minimal degree at least eight.
3. Recovery of unordered deletion fibres from sufficiently large cliques.
4. Recovery of one-point-deletion adjacency from an outlier-consistency graph, using intrinsically recognizable maximal cliques.

The intended conclusion is a uniform normalizer formula
\[
\operatorname{Aut}(\Gamma_n)
 \cong S_n\times N_{\operatorname{Aut}(\mathcal C)}(G)/G.
\]

The manuscript’s strongest components are the elementary freeness-based local arguments, the bounded outside-neighborhood argument for unordered fibres, and the analogous slice-covering argument for outlier fibres. The attempted passage from local coordinate charts to a global conjugating bijection is substantially more delicate than the presentation acknowledges.

## 2. Significance and scope

A correct theorem recovering arbitrary transformation actions from these configuration graphs would be interesting. The combination of local graph reconstruction with normalizer recovery could provide a useful framework connecting permutation groups, configuration spaces, and geometric rigidity.

The present scope is overstated in three respects.

First, the results require much more than freeness. Conditions (T2) and (T3) encode substantial reconstruction and compatibility assumptions. They may be reasonable hypotheses, but they are not automatic consequences of a free frame action.

Second, the assertion that the hypotheses hold for all the listed infinite geometric configuration spaces is false. The spherical examples fail the diagonal-recovery requirement and admit additional automorphisms.

Third, the numerical examples mostly illustrate behavior outside the hypotheses of the theorems they accompany. They are useful experimental observations, but cannot certify the stated universal results.

Under the requested source restriction, I cannot assess priority against the literature or the companion manuscripts. The editorial recommendation below rests on internal mathematical correctness.

## 3. Correctness

### 3.1 Setup and hypotheses

The definitions of the labeled, unlabeled, and outlier graphs are generally clear. There are nevertheless two foundational issues.

**The frame family is defined twice.** Initially \(\mathcal C_f\) is a prescribed nonempty family. Subsequently, for \(f\le m\le n\), \(\mathcal C_m\) is defined as the projection of \(\mathcal C_n\), including \(m=f\). The proofs require every frame under consideration to extend to an admissible \(n\)-configuration. The manuscript should explicitly require equality between the prescribed frame family and that projection.

**Condition (T2) needs a precise invariance formulation.** “The diagonal … is canonically determined by the missing-pair bipartite graph” is a strong assumption. It should specify that the distinguished diagonal relation is preserved by the relevant bipartite graph isomorphisms, including those between different configuration spaces. This is exactly what Step 1 needs.

The statement that (T0)–(T3) hold automatically for unrestricted configurations is plausible in the stated range, but its fundamental-group assertion needs a proof or an exact supporting result. The corresponding blanket assertion for geometric general-position spaces is not valid.

### 3.2 Lemma 2.1: the phase-transition lemma

Parts (i) and (ii) are correct. The bounds \(n-2\ge f\) and \(n-3\ge f\) provide exactly the common frame needed to identify transition elements.

Part (iii) also has the correct underlying argument: normalizing on the coordinates outside the four possible colours forces \(p_1=p_2\).

There is a small error in the final justification. Distinct transversals with the same endpoint are excluded using part (ii), since otherwise they and the second fibre produce a non-fibre triangle. This does not follow directly from part (i), as cited.

The subsequent recovery of fibration classes follows from (T1) once “transversal” means an edge joining the two fibres.

The lemma establishes sufficient thresholds. It does not itself establish the advertised **sharp** phase transition.

### 3.3 Theorem 1.1: universal free-frame rigidity

**Step 1: local chart maps.** This is valid under a sufficiently precise interpretation of (T2). Connectivity identifies coordinate slices, and preservation of the distinguished diagonal forces the coordinate bijections within a chart to agree.

**Step 2: alignment across one-point changes.** The argument is sound for an actual edge of \(\mathcal G_1(\mathcal C_f)\). The shared \(f-1\) frame coordinates and one extension coordinate determine the transition element. Connectivity of the common-extension graph then makes it independent of the extension.

**Step 3: cycle compatibility.** The holonomy calculation is convincing. The unchanged frame coordinates and the chosen extension points form an admissible \(f\)-frame fixed by the accumulated transition element. Freeness therefore kills that element.

The construction consequently gives a well-defined global **map** from the chart maps.

However, the claim that applying the construction to \(\Phi^{-1}\) immediately gives its inverse needs justification. One must show that the independently transported target charts and source charts correspond with the required representatives. Before frame-coordinate consistency has been established, that correspondence is not automatic. This could be handled later, but the current sentence does not establish bijectivity.

**Step 4: frame-coordinate consistency.** This is the main gap.

The proof changes the base-coordinate set from \(\{1,\dots,f\}\) to
\[
J_1=\{1,\dots,f+1\}\setminus\{r\}
\]
and constructs a second global map \(\widetilde\varphi\). It then identifies this new construction with the original construction without proving compatibility between the two choices of coordinate slots.

There are three specific problems:

- The ordered tuple \(F_1\), as written by deleting \(b_r\) and appending \(x_1\), is generally not a one-coordinate change of \(B\). Reordering can correct this bookkeeping issue, but must be explicit.
- Even after that correction, differing in one coordinate does **not** imply adjacency in \(\mathcal G_1\). Its definition additionally requires the entire common-extension graph to be connected and nonempty. The proof does not establish this for the selected replacement.
- Agreement on \(U_B\cap U_{F_1}\) does not imply agreement on all of \(U_{F_1}\). In particular,
  \[
  b_r\in U_{F_1},\qquad b_r\notin U_B.
  \]
  Thus the value whose equality is needed lies outside the overlap used to justify it.

Moreover, \(\varphi_{F_1}\) from the original fixed-slot construction and \(\widetilde\varphi\) from the changed-slot construction are not identified merely by invoking Step 2.

A separate compatibility lemma is required. Without it, the proof has not established
\[
\Phi([p_1,\dots,p_n])
 =[\varphi(p_1),\dots,\varphi(p_n)].
\]

**Step 5: conjugation and kernel.** Conditional on a bijective, coordinatewise realization from Step 4, this argument is essentially correct. Independence of the element \(g'\) across adjacent frames follows by comparing on an admissible frame consisting of the shared \(f-1\) coordinates and a common extension point. The same reasoning propagates the kernel calculation.

For clarity, the reverse inclusion in \(\varphi G\varphi^{-1}=G'\) should explicitly invoke the inverse construction.

**Conclusion:** Theorem 1.1 is not proved by the supplied argument. This is a proof gap, distinct from the explicit counterexamples to the geometric applications below.

### 3.4 Theorem 1.2: star-transposition Schreier rigidity

For \(n\ge2\), the proof is convincing.

The support bound
\[
|\operatorname{supp}(w)|\le \ell+1\le7
\]
correctly excludes new quotient cycles of length at most six. The alternating hexagons recover the colour classes, and colour-preserving automorphisms give the normalizer quotient. The right action fixing \(0\) supplies the commuting colour-permutation factor.

The theorem nevertheless has a literal edge-case error: it does not assume \(n\ge2\). For \(n=1\) and \(G=\{1\}\), the minimal-degree hypothesis holds under the stated convention, but the graph is \(K_2\), which has no cycle and does not have girth six. Add \(n\ge2\).

The classification of six-cycles in the star Cayley graph should receive a short proof or citation.

The regular-group and projective-line specializations have the correct parameter calculations. The Mathieu assertions depend on group-specific minimal-degree and normalizer facts that are stated without support in the supplied material.

### 3.5 Theorem 1.3: unlabeled fibre-inclusion recovery

This theorem’s counting argument is sound.

For an outside vertex \([Q]\), an adjacent extension of \(S\) requires an element \(g\) mapping \(n-2\) elements of \(S\) into \(Q\). Choosing \(f\) source points, \(f\) target points, and their bijection gives the valid upper bound
\[
\binom{n-1}{f}\binom nf f!
\]
for possible elements \(g\). Each contributes at most two extension points.

The covering by the \(n\) deletion fibres through \([P]\) then gives the stated non-fibre clique bound. The separate intersection bound proves injectivity of \([S]\mapsto L(S)\).

The final maximal-clique characterization follows because an outside vertex cannot be adjacent to an entire fibre larger than the bound.

Here “non-fibre clique” must mean a clique **not contained in any fibre**, rather than merely a clique unequal to a whole fibre. The proof uses the former meaning.

The recovered poset is the two-level incidence poset between \((n-1)\)- and \(n\)-orbits, not the full configuration-subset poset.

### 3.6 Theorem 1.4: outlier consistency

**Step 1 is correct.** The inequality \(n-2r\ge f\) bounds the possible transition elements by
\[
\binom{n-r}{f}.
\]
For an outside vertex, at least one matching coordinate must lie among the deleted coordinates. This gives the claimed union of at most \(r\binom{n-r}{f}\) slices.

**Step 2 is substantially correct.** The slice-covering hypothesis makes each \(r\)-fibre maximal and prevents domination by \(N_r\) outside vertices. Conversely, a non-fibre maximal clique can be dominated by choosing an outside point in each fibre through \(p_0\).

**Step 3 has the correct counting mechanism.** Common witnesses agree on at least \(f\) coordinates, so they coincide. If the mismatch set has size \(t\), the count is
\[
\binom{n-t}{r-t},
\]
strictly decreasing for \(1\le t\le r\). Pairs in no common fibre have count zero.

Two details should be supplied:

- Different indexed \(r\)-fibres must be shown to define different recovered cliques. The slice-covering hypothesis can establish this: equality for different omitted-coordinate sets would force a fibre into a coordinate slice.
- Part (iii) must explicitly require the target space to satisfy the corresponding hypotheses.

Thus parts (i)–(ii) appear valid after these clarifications. The automorphism formula in part (iii) remains dependent on the unresolved Theorem 1.1.

The abstract’s recovery claim for \(\Gamma^{(2)}_5(G,G)\) for **every** group of order at least seven is unsupported. At \(f=1,n=5,r=2\), the slice bound is
\[
2\binom31\binom52=60.
\]
The manuscript’s sufficient unrestricted-space condition is therefore \(|G|>65\), not \(|G|\ge7\). The three numerical examples do not establish the asserted general result.

### 3.7 Table 1 and the geometric corollaries

The spherical rows contain explicit counterexamples.

For any sign vector \(\varepsilon\in\{\pm1\}^n\), define
\[
T_\varepsilon(p_1,\ldots,p_n)
 =(\varepsilon_1p_1,\ldots,\varepsilon_np_n).
\]
This preserves non-antipodal configurations and configurations with no three points on a great circle. It commutes with the diagonal orthogonal action and preserves deletion adjacency.

Consequently:

- For \(\mathrm{SO}(3)\), the graph admits a faithful subgroup
  \[
  C_2^n\rtimes S_n.
  \]
  Generic configurations distinguish these transformations; the simultaneous antipodal map is not a rotation. This contradicts \(S_n\times C_2\).

- For \(\mathrm O(3)\), simultaneous antipodal replacement is already in the acting group, but independent replacements give a faithful subgroup
  \[
  (C_2^n/\langle(-1,\ldots,-1)\rangle)\rtimes S_n.
  \]
  This contradicts the claimed group \(S_n\).

These are counterexamples to the conclusions, not merely missing proofs.

They also expose the failed hypothesis. For a fixed non-antipodal base frame, missing pairs include both
\[
x_j=x_i\quad\text{and}\quad x_j=-x_i.
\]
The missing-pair graph has \(K_{2,2}\) components indexed by available antipodal pairs. Independent swaps on its two sides preserve that graph but interchange diagonal and antipodal matching. The diagonal is not canonically recoverable as required by (T2).

The caption’s assertion
\[
\operatorname{Aut}_{\mathrm{gc}}(S^2)=\mathrm O(3)
\]
is independently false. For nonorthogonal \(A\in\mathrm{GL}_3(\mathbb R)\), the bijection
\[
x\longmapsto Ax/\|Ax\|
\]
preserves great circles. Arbitrary swaps within antipodal pairs also preserve every great circle setwise.

The remaining rows require the following assessments:

| Row | Assessment |
|---|---|
| Regular action of any group | The holomorph quotient is correct. The graph formula depends on repairing Theorem 1.1. |
| Projective line | Missing finite-size restrictions make the displayed graph formula false as written. |
| Higher-dimensional projective space | Needs an exact admissible family, extension assumptions, and field/cardinality restrictions. The stated semilinear automorphism group is not justified for arbitrary projected families. |
| Affine space | The same qualification applies. Finite configuration availability and geometry recovery cannot be omitted. |
| Euclidean isometries | The displayed normalizer quotient is consistent with the standard full affine-general-position interpretation, but that interpretation and the hypotheses need proof. |
| Similarities and direct similarities | The quotients are consistent for \(d\ge2\), conditional on the intended configuration family and the main theorem. |
| Special affine group | The determinant quotient \(\mathbb R^\times\) is correct within \(\mathrm{AGL}_d(\mathbb R)\). |
| Spherical rotations | Graph automorphism formula false by independent antipodal replacements. |
| Full spherical orthogonal group | Both the claimed configuration automorphism group and graph automorphism formula are false. |
| Hyperbolic and conformal spaces | Precise general-position families, dimension restrictions, and proofs of their automorphism groups and (T0)–(T3) are missing. |

For a concrete finite projective-line counterexample, take \(F=\mathbb F_7\) and \(n=8\). Then \(|X|=n=8\), so every deletion fibre is a singleton. The graph is edgeless on
\[
8!/|\mathrm{PGL}_2(7)|=40320/336=120
\]
vertices. Its automorphism group is \(S_{120}\), not the table’s \(S_8\).

### 3.8 The group-theoretic threshold remark

The proposed normalizer-collapse criterion is not established and conflicts with its own projective example.

For the stated \(r=2\) example, \(H_2=\mathrm{AGL}(1,F)\) fixes the remaining frame point. Its normalizer preserves that distinguished point, whereas the normalizer of \(\mathrm{PGL}(2,F)\) contains the transitive projective group. Thus
\[
N_{\mathrm{Sym}(X)}(H_2)\ne N_{\mathrm{Sym}(X)}(G)
\]
in the claimed setting.

Furthermore, normalizing the generated subgroup does not imply normalizing each specified generating stabilizer. The remark requires a separate argument and corrected formulation.

### 3.9 Verification-script alignment

The script’s graph constructions align with the definitions:

- Regular-action configurations are normalized by left translation to first coordinate \(0\).
- Retained subtuples are normalized correctly.
- Fibre buckets generate the appropriate one-point and outlier adjacency.
- Unordered orbit construction and deletion-subset orbit bucketing implement the unlabeled graph.
- The nontransitive example correctly uses simultaneous cyclic shifts on two three-point orbits.

The multiplication tables have the intended identities and group operations. The use of `len(sc)` for orbit identifiers produces gaps, but not collisions; it is not a bug.

The limitations are substantial:

- The script computes automorphism **orders**, not explicit identifications or conjugating actions.
- The \(S_3\) and nontransitive \(C_3\) examples have size-two fibres and lie outside Theorem 1.1. Their minimal degrees also lie below Theorem 1.2’s threshold.
- All three outlier examples fail the stated slice-covering hypothesis: fixing one variable coordinate already covers the fibre with only four or five slices.
- The unlabeled examples also lie outside Theorem 1.3’s large-fibre hypothesis. Its bounds are \(201\) for \(f=1,n=5\) and \(3601\) for \(f=2,n=6\).
- Equalities of automorphism orders for selected groups do not establish general group-isomorphism recovery.

The header’s “Certifies” language should therefore refer to individual census results, not universal theorems.

The code does not enforce the reported nauty version. Its floating-point conversion is harmless for the listed small orders but should not be presented as generally exact. I could not verify the reported numerical outputs or certificate hash without execution and access to the excluded certificate.

## 4. Exposition and organization

The overall organization is effective: local fibre reconstruction, global reconstruction, the finite boundary, unlabeled recovery, and outlier recovery form a natural progression.

The main weakness is compression at the most difficult point. Step 4 needs more detail than the elementary counting arguments, but receives less. The manuscript should distinguish clearly between:

- actual frames and frame orbits;
- frame values and their coordinate slots;
- local chart maps and globally glued maps;
- conditional abstract theorems and separately verified geometric applications.

Table 1 should move after rigorous application lemmas. Every row should specify its configuration family and parameter range.

The numerical examples should explicitly say when they explore cases outside the theorem hypotheses. This would improve their scientific value rather than diminish it.

## 5. Major comments

The following changes are necessary before reconsideration:

1. **Resolve the spherical counterexamples.** The stated automorphism groups are false; the extra coordinatewise antipodal symmetries must be incorporated or the configuration spaces changed.
2. **Repair Theorem 1.1’s global reconstruction.** Prove compatibility between different choices of frame-coordinate slots, justify bijectivity, and remove the invalid overlap inference in Step 4.
3. **Replace the blanket geometric hypothesis assertion with proofs.** In particular, diagonal recovery must be checked rather than asserted.
4. **Correct Table 1’s configuration automorphism groups and parameter ranges.**
5. **Remove or prove the universal order-seven outlier recovery claim.**
6. **Rewrite or withdraw the threshold-normalizer remark.**
7. **Separate computational observations from theorem verification.** The census does not test several of the stated hypotheses and cannot establish universal conclusions.

## 6. Minor comments

1. Add \(n\ge2\) to Theorem 1.2.
2. Correct the final citation in Lemma 2.1(iii) from part (i) to the relevant triangle argument.
3. Define “non-fibre clique” and “common transversal” explicitly.
4. State the target hypotheses in Theorem 1.4(iii).
5. Explain why distinct indexed \(r\)-fibres give distinct recovered cliques.
6. Replace “regular action on \(S_m\)” with “regular action on an \(m\)-element set, embedded in \(S_m\).”
7. Supply support for the Mathieu-group facts and geometric normalizer assertions.
8. Reserve “sharp” for thresholds with demonstrated failure below them.
9. Specify dimensions in the final table row and define all uses of “general position.”
10. Clarify that the unlabeled theorem recovers a two-level incidence poset.

## 7. Editorial recommendation

**Reject in its present form.**

Theorem 1.3 and the core reconstruction mechanism of Theorem 1.4 appear worthwhile, and Theorem 1.2 appears correct after a small parameter correction. Nevertheless, the principal universal theorem has an unresolved proof step, and prominent geometric corollaries are explicitly false.

A substantially revised manuscript could merit renewed consideration if it supplies a complete global compatibility argument, corrects the spherical symmetry analysis, and replaces the broad application table with individually proved statements. Those changes exceed an ordinary revision of an otherwise established result.