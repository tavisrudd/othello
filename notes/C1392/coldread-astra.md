# Referee report

**Manuscript:** *Three-Adic Images and the Level-Three Exceptional Curves of the Symmetric-Fifth Griffiths Problem*  
**Author:** Tavis Rudd

**Recommendation:** Minor revisions before a first DOI-stamped release. The main argument appears correct relative to the stated imported results, and the verification bundle reproduces successfully. The manuscript should not be released unchanged: its row 2 table entry, branch-value wording, and model-sign convention need correction or clarification.

## 1. Summary and contribution

The note sharpens the level-three component of the exceptional set in the companion paper. Starting from its eight maximal certificate-avoiding subgroups of
\[
\Gamma=M_{\mathrm{sib}}\rtimes\operatorname{PGL}_2(\mathbf Z/9),
\]
it excludes five from occurring as the sheet-action image attached to a non-CM elliptic curve over \(\mathbf Q\). It identifies useful genus-three quotients for two remaining cases and explains why the last case imposes no restriction on the projective mod-nine image.

The principal new contribution is the explicit comparison between the companion’s sheet-action groups and the established \(3\)-adic image classification. The quartic model of the letters curve is a useful additional result. The note does not determine the remaining rational points or make the companion’s exceptional set effective; this limitation is stated clearly.

This is a worthwhile specialist sequel. Its significance lies in reducing a concrete arithmetic problem from eight high-genus obstruction curves to three, with two accessible quotient curves. It is not a new classification of \(3\)-adic images, and the Elkies cube obstruction is properly presented as an imported argument reproduced here.

## 2. Scope of this review and source audit

I read the submitted TeX manuscript and inspected its verification scripts, recorded outputs, manifests, input extraction, and provenance records. I also read the relevant portions of the permitted companion manuscript and its verification documentation.

The following companion statements were checked against their actual text, rather than inferred from the submitted note:

| Companion statement | File checked | Assessment |
|---|---|---|
| Main theorem and the non-effective nature of the exceptional set | `sym5_griffiths_exceptional.tex`, introduction and Theorem 1.1; `README.md` | The note accurately limits its contribution to one component of the exceptional set. |
| Lemma 6.1, especially the interpretation of \(h\mapsto J_3(h^3+9h^2+27h)\) as \(X_0(9)\to X(1)\) | `criterion.tex`, `lem:level-nine` | Supports the torsion-subgroup interpretation used in the reduction. |
| Lemma 6.2: squarefree octic, square norm, and branch data | `criterion.tex`, `lem:sheets`; `verification/level3/sheets.gp` and `sheets.txt` | Supports the construction. The submitted note attributes a slightly stronger branch-value statement to the lemma than its text actually states; see below. |
| Lemma 6.3(2), including the \(V_4\rtimes S_3\) action on six sheets | `criterion.tex`, `lem:s4` | Supports the four-letter interpretation. |
| Lemma 7.1: oriented sheets and \(\Gamma\) | `levelthree.tex`, `lem:oriented` | Matches the note’s group construction and orientation convention. |
| Proposition 7.4: local classes and arithmetic/geometric monodromy | `levelthree.tex`, `prop:local-classes` | Supplies the branch permutations used in the genus calculations. |
| Proposition 7.5: complex conjugation | `levelthree.tex`, `prop:complex-conjugation` | Supports the condition imposed on the avoiding groups. |
| Theorem 7.6: eight maximal avoiders and their genera | `levelthree.tex`, `thm:avoiders`; subgroup outputs and `avoiders.json` | Orders, row identification, and the surviving genera \(257,99,1449\) agree. |
| Proposition 7.8: construction of \(\Sigma^{(3)}\) and the decomposition-group criterion | `levelthree.tex`, `prop:level-three` | Supports the corollary, with the branch-value clarification below. |

I also inspected the companion’s `verification/README.md`, `trust.tex`, and relevant recorded verification outputs. The two subgroup-output files copied into the note are byte-identical to the corresponding companion files.

I did **not** independently referee the companion’s full Griffiths-group argument or rerun its maximal-subgroup searches. Nor did I consult the original RSZB or Elkies papers: those texts are not among the permitted source inputs. Their classification, rational-point, and uniqueness theorems therefore remain unchecked literature dependencies in this report. I did inspect the shipped RSZB data and its format documentation, and checked the computations that connect those data to the note.

## 3. Correctness of the mathematical arguments

### Reduction and comparison with \(3\)-adic images

The reduction from the sheet action to the action on the twelve cyclic order-nine subgroups is correct. Taking the full scalar preimage in \(\operatorname{GL}_2(\mathbf Z/9)\) gives the appropriate necessary condition on the \(3\)-adic image.

The transpose argument is also correct:
\[
g^T=\det(g)\,Jg^{-1}J^{-1}.
\]
For a scalar-containing subgroup, this identifies the transpose subgroup with a conjugate. It adequately resolves the row-versus-column convention issue.

The computations identify all eight projected groups by conjugacy, not merely by order or genus. Computing genera both through modular coset actions and through the companion’s branch permutations provides a useful consistency check, although these computations still share substantial software and input dependencies.

For rows 5, 6, and 8, the proof uses the right logical structure: a fixed mod-three line gives a rational \(3\)-isogeny; the cited classification restricts the image enlarged by \(-I\) to fourteen possibilities; and their reductions modulo nine fail the necessary containment tests. This does not confuse “no infinite family inside the group” with “no non-CM point.” The explicit fourteen-group classification is essential, and the script tests those fourteen groups.

Row 3 rests on the cited rational-point determination. Row 8 has both the isogeny-classification argument and a cited rational-point argument. The latter is corroborative rather than necessary.

### Row 2 and the cube lemma

The \(3\)-adic valuation argument is valid. For
\[
q(x)=3(x+1)^3-(x+2)^3,
\]
the two summands, when nonzero, have valuations in different residue classes modulo three. Consequently their valuations cannot cancel, and \(v_3(3q(x))\) is nonzero modulo three. The two cases where a summand vanishes are handled correctly. The value at infinity is also correct.

The computational bridge to Elkies’ curve is appropriately based on the order-24 intersection with \(\operatorname{SL}_2(\mathbf Z/9)\), its trivial intersection with the reduction kernel, and the imported conjugacy/uniqueness characterization. The argument does not depend on accepting the printed generator pair that the package finds to generate a larger group.

The shipped \(j\)-map agrees exactly with the displayed rational function, and the factorization into \(3q(x)\) times a cube is verified.

There is, however, an important presentation distinction. The proof establishes a necessary condition \(j=0\) for a hypothetical rational point arising in row 2. It does not establish that such a point exists. Indeed, the subsequent parenthesis says that \(9.81.1.1\) has no rational points at all. The table must not present the necessary condition as the rational-point set.

### Rows 4, 7, and 1

The computed overgroups support the asserted maps to the letters curve and the sheet curve. The split-Cartan interpretation in row 4 gives two distinct rational order-three subgroups, hence two independent rational \(3\)-isogenies. The Borel interpretation in row 7 gives a rational cyclic order-nine subgroup.

The index-16 letter stabilizers and index-24 sheet stabilizer are identified by conjugacy with explicitly constructed stabilizers. This is stronger evidence than an index/genus match alone.

For row 1, the projection has order \(648=|H_1|\), so its kernel is trivial. The absence of proper intermediate subgroups supports maximality and the stated absence of an intermediate factor of the given map to the \(j\)-line. The claim concerns information from the projective torsion representation; the abstract would benefit from saying this explicitly.

### The letters-curve model

The quartic identity for the four signed sums is correct. The resultant supplies the three elementary symmetric expressions in the values \(P_8(h_i)\), and its norm is a square. The specialization argument is valid because the polynomial is monic in \(X\): irreducibility at \(w=1\) excludes a nontrivial factorization over \(\mathbf Q(w)\).

The passage from a letter to its signed sum is justified generically by the stabilizer inclusion and the resulting degree-four extension. Changing the orientation sign produces the isomorphic model obtained by \(X\mapsto-X\).

There is a concrete convention mismatch in the package. With the manuscript’s displayed choice
\[
\rho=(w+243)(125w^3-488000619w^2-2415399345w-9685512225),
\]
the rational root at \(w=-729/35\) is
\[
X=-3650832/35.
\]
The recorded computation gives \(+3650832/35\), using the opposite square root. Its expanded quartic has the corresponding opposite odd-in-\(X\) terms. This does not invalidate the proposition, but the package should normalize \(\rho\) consistently or explicitly identify its output with \(F(w,-X)\). Printing a factorization of \(\rho\) obscures this unit-sign issue.

## 4. Verification bundle

The complete `verification/replay.sh` finished successfully with GAP 4.15.1 and PARI/GP 2.17.3, reporting:

> replay: all outputs reproduced

This regenerated the extracted group input and all seven recorded computational outputs, including both bounded searches, and compared them byte for byte.

Separately, I checked:

- All 17 entries in the note’s main manifest.
- Both entries in its subgroup-input manifest.
- All five entries in its RSZB-data manifest.
- All 14 entries in the companion’s level-three manifest.
- Byte equality of the copied pruned and unpruned subgroup outputs with the companion originals.
- Reproduction of the companion’s `sheets.txt` from `sheets.gp`.
- Irreducibility of the cubic factor in the branch-\(j\) resultant.
- Irreducibility of the manuscript’s \(F(1,X)\) and the sign convention described above.

I also checked the displayed Frobenius witness more concretely. At \(p=47\), the example has a line parameter \(w=9\), a unique rational root \(h=9\) of the cubic above that line, and \(P_8(h)\) is a nonsquare. This supports the asserted certificate-set membership.

The bounded searches are clearly separated from the theorem. The hyperelliptic search finds six affine points, together with the two points at infinity. The letters search tests 4,866,347 permitted rational parameters and finds the stated single parameter. These are bounded computations, not determinations of either complete rational-point set.

The bundle is strong evidence for reproducibility, not independent validation of every imported theorem or of GAP’s algorithms. The manuscript generally communicates that distinction well.

## 5. Major comments

The following are the substantive corrections needed before release. They are local enough that I classify the revision as minor overall.

1. **Correct the row 2 rational-point entry.**  
   Under a column headed \(X_{\widetilde H}(\mathbf Q)\), “\(j=0\) only” naturally describes an actual rational-point image. It conflicts with the later assertion that the curve has no rational points. Either state the empty set using the cited result, or change the column and entry to describe only the necessary condition established by the proof. The caption currently does not adequately resolve the conflict.

2. **Make the branch-value argument precise and cite its actual support.**  
   The companion’s Lemma 6.2(3) states that four additional branch values occur and identifies one as \(-12288000\). It does not explicitly state that the other three are irrational. That follows from the irreducible cubic factor displayed in `sheets.txt`, which I checked. State this additional computation. Also say “finite rational branch values”: \(\infty\) is a rational branch value of the modular cover. With these corrections, the inference that every non-CM elliptic \(j\)-invariant lies outside the branch locus is sound.

3. **Align the displayed model and its verification output.**  
   Fix or document the sign choice of \(\rho\), including the sign of the displayed rational point. This is an isomorphism issue, not a mathematical counterexample, but a verification package advertised as certifying the displayed coefficients should make the identification immediate.

4. **Qualify the Chabauty conclusion.**  
   A Jacobian rank at most two makes classical Chabauty applicable to a genus-three curve; it does not by itself guarantee a completed determination of all rational points. Additional arithmetic information and effective computations are required. Replace “would settle it” by a statement that such a rank bound would make Chabauty–Coleman a plausible approach, potentially with a Mordell–Weil sieve.

## 6. Minor comments and exposition

- **Abstract:** Replace “contain the class of complex conjugation” by “contain an element in the conjugacy class of complex conjugation.” The former wording is literally much stronger and cannot hold for several groups of the stated orders.

- **Abstract and positioning:** The first sentence is long and assumes familiarity with the companion. A short opening statement of the eight-to-three reduction would better foreground the result. “Invisible to any information at level nine” should be narrowed to the projective mod-nine Galois image.

- **Notation:** Explain that \(X_{S_3}\) refers to the local four-letter action: its stabilizer in the full group \(\Gamma\) is not itself a group of order six.

- **Normalization:** Define sheets as points of the normalized double cover. Literal square roots of \(D(h)\) at zeros or poles are not a uniform description of its fibres. This matters when the theorem is stated for every non-CM elliptic curve, beyond the initially excluded finite set.

- **Explicitness:** Printing \(P_8\) in the note, perhaps factored, would make the genus-three model usable without opening the companion’s computation files.

- **Rank terminology:** The RSZB data format calls its rank field the *analytic rank* of the Jacobian. The incidental table discussion should respect that terminology or provide the additional justification for the arithmetic rank assertion. Neither row 5 nor row 6 needs this rank discussion for its exclusion proof.

- **Exactness:** “All computations are exact” is too broad literally: `lettersearch.gp` includes a floating-point sanity check at \(w=7/3\). The theorem-supporting identity and the search decisions are exact. State that distinction or remove the redundant numerical check.

- **Terminology in the model proof:** \(s_2\) is an elementary symmetric expression, not a power sum.

- **Organization:** The progression from statement to group comparison to explicit model is effective. The computation-status section is useful. The generator discrepancy concerning Elkies belongs naturally in a short technical remark or verification documentation; it need not interrupt the main narrative.

The manuscript largely avoids drafting history and operational detail. The software versions, provenance, and reproducibility discussion serve a mathematical purpose. The AI disclosure is separate from the argument and does not obstruct the exposition.

## 7. Significance, literature positioning, and final recommendation

The note identifies its dependence on RSZB and Elkies and does not present their classification results as new. Its distinctive content is the interface between those results and the companion’s additional sheet-sign data. The residual row 1 obstruction explains why torsion-image information alone cannot finish the problem, while the two genus-three quotients provide concrete targets for further arithmetic work.

A short paragraph distinguishing these new contributions from the established classification would improve its journal positioning. I cannot certify broader novelty against the literature from the restricted source set, and the original external statements remain dependencies rather than directly checked sources in this review.

I found no defect requiring a new proof strategy or substantial new computation. The full submitted replay succeeds, the companion imports examined here support the intended argument, and the elementary cube obstruction is correct.

**The note is suitable for a first DOI-stamped release after minor revisions, but not as-is.** The necessary changes are the row 2 table correction, precise branch-value support, consistent model signs, and the qualifications identified above. Determining the remaining rational points is future work and should not be made a condition of releasing this narrower result.
