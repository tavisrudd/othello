# Independent referee report

**Manuscript** — *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*

**Paper ID** — `sym5-fano-selmer`
**Source revision** — `e7c922d86623d41f2c0209a6dd8889990112a0b8`
**Referee role** — Literary and mathematical exposition
**Review stage** — Independent cold reading
**Editorial recommendation** — Minor revision on literary grounds, subject to separate mathematical and computational assessment.

## 1. Cold reading and assessment of the contribution

### Inferred reader and question

I take the principal reader to be an arithmetic geometer interested in algebraic cycles, Galois representations and the Bloch–Kato conjecture. Such a reader will know what a Selmer group measures and why constructing classes is only part of the problem. Relatively few readers, even within this community, will be equally at home in the geometry of cubic threefolds, explicit descent, rigorous numerical analysis and the cohomology of unitary Shimura varieties.

The question I infer from the manuscript is whether, in an example of symmetric-power Selmer rank greater than one, one can exhibit algebraic cycles that account for the **entire integral Selmer lattice** and establish this by an independent upper bound.

That is a compelling question. The manuscript would benefit from asking it explicitly near the beginning.

### Principal result and mechanism

For the elliptic curve
\[
E\colon y^2=x^3-x^2-77x+289
\]
of conductor \(176\), the principal assertion is that two explicitly constructed Fano cycles \(A,B\) on \(E^5\) have seven-adic Abel–Jacobi classes forming a \(\mathbf Z_7\)-basis of the integral Bloch–Kato Selmer lattice for
\[
T=\operatorname{Sym}^5T_7(E)(-2).
\]

I found the following to be the natural spine of the paper.

1. Incidence of lines on a cubic threefold supplies five maps from its Fano surface to an elliptic curve. Two suitably related members of the pencil supply cycles on the same fivefold.
2. Intersections with two Frobenius graphs yield a point on the remaining elliptic factor. Representation theory converts this intersection problem into a calculation with fixed lines.
3. A quite different description of the residual representation turns the upper bound into a problem about units and a class group. Two equations cut four unit directions down to two.
4. A relative class-number identity, an index bound and a rigorous Hecke-value enclosure remove the outstanding class-group contribution.
5. Reduction modulo seven and Nakayama's lemma give the integral basis.

The second principal theorem concerns analytic order. The completed functional equation and the positive enclosure for the second derivative leave the possibilities zero and two. A separate detection of the class of \(A\) at coefficient prime \(29\), followed by either conditional argument (P) or (D), supplies central vanishing over a biquadratic field. Three nonvanishing twist values identify the rational factor.

### Significance and scope

The striking feature is the conjunction of explicit geometry, independent control of the upper bound and integral generation. On the manuscript's account of the literature, the comparison with Buhler–Schoen–Top gives an especially intelligible measure of the advance. The paper takes a familiar geometric strategy for producing classes considerably further by determining the lattice they generate.

The choice of seven is particularly satisfying. The signed projector has denominator \(5!\), while the residual descent exploits \(5=7-2\). The same prime accommodates the geometry and the representation theory for quite different reasons. This coincidence deserves slightly greater prominence.

The scope is appropriately particular. The basis theorem concerns the specified curve and lattice. It establishes no general rank-two theorem for the pencil or for other coefficient primes. The geometric independence statement in Proposition 5.3 has its own interest and uses a shorter chain of results. The seven-primary discrete quotient in Theorem 6.14 is a further consequence of the descent. The leading-term discussion involves additional conjectural assumptions.

The most memorable consequence for me is Corollary 5.2. Two surfaces defined through lines on cubic threefolds and two combinations of units in a degree-48 field describe the same residual plane. That is an excellent reason to continue reading beyond the proof of the rank statement.

### Evidence and correctness boundary

I have treated the mathematical claims as provisionally correct. The manuscript distinguishes exact computations, numerical enclosures with error bounds, verification of witnesses, and consistency checks. These distinctions are indispensable to the reader's understanding of the results.

In particular, the basis theorem is presented as computer-assisted and independent of a Riemann hypothesis. The analytic equality retains the assumptions (P) or (D). The numerical evidence concerning heights has a different status again.

My assessment concerns how intelligibly and consistently these claims and dependencies are presented. I have not adjudicated the proofs, established priority, verified imported theorems or replayed computations. I identify several matters of mathematical expression for the managing editor below.

### Material inspected

I inspected the principal TeX file, the complete sequence of its included sections and subsections, and bounded selections from every included TeX file. I read the introduction and conclusion, the main theorem statements and their surrounding arguments, and representative routine and difficult proofs throughout the manuscript.

Particular attention went to Propositions 2.4 and 2.6, Theorem 3.2 and its arithmetic diagonal, the calibration argument, the residual representation and Kummer description, the class-number and enclosure arguments, Section 5, the analytic alternatives, and the successive stages of integral reciprocity. I also examined the computational discussion, the supplied evidence maps in both READMEs, and relevant entries in the supplied bibliographies.

I inspected the actual 84-page rendered PDF through text extraction and direct page images, including pages 1–3, 11, 15, 18–19, 25, 29, 35–36, 41, 43–44, 52, 56, 63, 66, 69, 71–75 and 80–81. This was a substantial selective reading, not a line-by-line mathematical audit.

## 2. Audience, framing and organization

### Audience assessment

The title is long but informative. It names the geometric source, the arithmetic result and the relevant symmetric power. Its two-line setting on the first page is satisfactory. I would retain it.

The abstract establishes the essential hierarchy relatively quickly. Its first half is particularly successful. The final sentences introduce fixed-prime vanishing, unitary transfer, periods, Shimura varieties, a boundary scalar and twist isolation in rapid succession. The reader has little opportunity to appreciate which of these is the decisive new idea in the longer conditional argument.

The introduction assumes appropriate familiarity with Tate modules, the Bloch–Kato group and étale Abel–Jacobi classes. The explanations of the Fano surface, incidence maps and the relation between the integral lattice and the rational group are useful even to the principal reader. Elementary introductions to the usual cohomological machinery would dilute the paper.

The writing becomes appreciably more demanding in Sections 6.6–6.8. Here familiarity with the definitions is insufficient by itself. The reader must keep track of what each comparison is supposed to accomplish and which information survives passage between lattices, localizations and coefficient quotients. This is where a modest improvement in conceptual guidance would have the greatest effect.

### Kinds of explanation

| Kind | Assessment |
|---|---|
| **Essential to following the proof** | The distinction between arithmetic and geometric cohomology in Lemma 3.5, saturation in Lemma 4.3, one-sided enumeration bounds, the fixed losses in Proposition 6.9, and the treatment of the actual image \(B_*\). Preserve these details. |
| **Essential to the principal audience** | The two reasons for using seven, the distinction between \(\lambda_p\) and \(\Lambda_p\), the interpretation of the moment equation, and the reason a fixed-prime implication is required at \(29\). |
| **Helpful to adjacent readers** | The incidence description of the edge maps, the numerical separation argument in Section 4.5, elementary descriptions of the definite period, and Table 6's local witnesses. Most are well judged. |
| **Redundant anticipatory explanation** | Repeated lists of proof stages, several successive descriptions of the same computational safeguards, and some repeated explanations of limitations already made precise at the point of use. These offer the best opportunities for shortening. |

### Charter comparison

**N/A.** The editorial charter, audience exemplars, style guide and venue calibration were withheld. I have made no inference about their contents. The audience and stylistic judgments here are those of the cold reading alone.

## 3. Literary assessment

Scores use the requested scale, with 5 indicating competent writing with substantial friction, 7 good specialist writing, 9 exceptional writing and 10 a rare benchmark. They concern the inspected manuscript as mathematical exposition.

| Dimension | Score | Evidence |
|---|---:|---|
| Structure | **7** | Sections 2–5 form an unusually coherent progression. Section 6 carries several distinct enterprises under one heading. |
| Argumentative spine | **8** | Independent lower and upper bounds converge cleanly. The scalar argument in Section 6 has a strong underlying spine that becomes intermittently obscured. |
| Clarity | **7** | Excellent local explanations in Sections 2–5. The burden of maintaining definitions across Sections 6.6–6.8 is considerable. |
| Elegance | **8** | The moment map, arithmetic diagonal and rational separation arguments are presented with real mathematical economy. |
| Precision of expression | **7** | Strong distinctions among lattices, assumptions and evidence types. A few compressed statements give a broader impression than their detailed versions. |
| Surprise and delight | **9** | The passage from fixed lines to Selmer coordinates, the agreement with the unit plane, and the recovery of exact arithmetic from an enclosure are genuinely memorable. |
| Rhythm | **6** | The alternation of constructions, proofs and numerical examples works well through Section 5. Longer stretches of the conditional argument and the computational inventory are less varied. |
| Economy | **6** | Considerable necessary density, together with avoidable repetition in proof maps, computational descriptions and qualifications. |
| Rendered presentation | **7** | Consistent typography and generally effective displays. Some significant theorem breaks and a very dense final computational table impair navigation. |

I would resist reducing these observations to an overall numerical score. The manuscript's best mathematics is transmitted unusually well. The principal opportunities for improvement concern hierarchy and the cumulative burden on the reader.

## 4. Passages deserving protection

These are my independently identified strong passages.

### The base line and the edge maps, Sections 2.1–2.3

The observation that an invariant cubic of odd degree vanishes on the negative eigenspace of an involution is a fine introduction to the geometry. It gives the reader something concrete before the coordinate calculations begin.

The formula
\[
f_{ij}^*\xi=(e_i-e_j)\otimes\upsilon(\xi)
\]
in Proposition 2.4 then makes the terminology of edges and the star of five maps feel inevitable. The geometry acquires a simple representation-theoretic form that remains useful many pages later.

### The signed projector, Proposition 2.6 and Remark 2.8

The explanation of why alternating five odd-degree factors produces a symmetric power, followed by the example with four equal letters, is exemplary. A possible sign confusion and an integral denominator issue are disposed of by one transparent calculation.

### The arithmetic diagonal, Lemma 3.5, page 15

This is the strongest individual passage of exposition in the manuscript. The proof is organized around the precise obstruction left by geometric equality. The reader sees the relevant \(H^1(k,H^3)\), understands why it could matter and watches the representation theory remove it.

The sentence following the proof is worth retaining. It explains what has been gained before the calculation resumes.

### The three rows, Proposition 3.9, page 18

\[
\begin{array}{c|cc}
p&A&B\\ \hline
23&0&1\\
97&3&0\\
653&5&2
\end{array}
\qquad\bmod 7.
\]

This small matrix is the paper's most effective example. It makes the purpose of the preceding machinery immediately visible. The rows also generate a genuine mathematical question in Section 8.2. Their appearance in both the introduction and the proof is justified.

### The moment map, Proposition 4.5, page 22

The exact sequence with
\[
\mathrm m(f)=\sum_{v\ne0}f(v)v
\]
is particularly appealing. The dimensions \(6,8,2\), the eight lines and the vanishing of the relevant sums of monomials allow the reader to reconstruct the argument without carrying a large apparatus.

### The rational separation argument, Corollary 4.21, page 35

After the considerable analytic work, the decisive step is comprehensible at sight. The manuscript has brought
\[
\frac{\mathcal H}{H_0}
   =\frac{N}{[\mathcal C:\mathcal G']}
\]
within \(8.4\cdot10^{-9}\) of one, while any distinct admissible rational is separated from one by more than \(4.3\cdot10^{-8}\).

The contrast in scale between the work required and the simplicity of the conclusion is aesthetically effective. The numerical details here earn their place.

### The final assembly and the one-scalar argument

The proof of Theorem 1.1 and Remark 5.1 on page 36 explain the integral conclusion with admirable restraint.

In Section 6.8.5, the passage from the detected scalar to a global coordinate is especially valuable. The observation that the local functional itself need not arise from a global map reveals the point of several preceding constructions. It is the sort of sentence that makes a difficult proof worth the effort of understanding.

## 5. Major editorial comments

The following are the substantive priorities for revision. They concern the reader's ability to recover the argument and the scope of the conclusions.

### 1. Give the two principal theorems a clearer hierarchy

**Location** — Abstract, introduction, Sections 5–6, especially pages 36–45.
**Severity** — High editorial priority.

The principal result is finished on page 36. The analytic investigation subsequently occupies roughly another 37 pages, much of it devoted to one of two conditional routes. By the time the reader reaches the later argument, the relative independence of the two results is easy to forget.

The introduction does distinguish them, and Section 6.5 explicitly allows a reader using (P) to proceed to Section 6.9. These are good decisions. The difficulty is that the section hierarchy gives insufficient visual prominence to the resulting division of the manuscript.

**Smallest sufficient remedy.** Give the opening of Section 6 a compact division into the derivative estimate, the common nonzero class, the two conditional routes and the final factorization. Make the beginning and end of route (D) conspicuous in the existing headings. Identify Section 6.10 separately as a return to the seven-primary arithmetic and the leading-term question.

This could replace some of the existing introductory summaries. A brief contents list with page numbers would also be useful in a manuscript of this length.

**Risk.** A wholesale reorganization could conceal the useful relation between the two applications of the graph method. I would preserve their present order.

### 2. Make the purpose of each comparison in route (D) easier to retain

**Location** — Sections 6.6–6.8, pages 45–71.
**Severity** — High editorial priority.

This was the point at which my attention most often faltered. The local constructions and comparisons are individually motivated, but the reader must wait a considerable time to discover which portion of the preceding information is actually used.

The most helpful organizing principle is already present in Proposition 6.9. The argument must preserve a positive exponent after four fixed losses,
\[
m-a-h_0-h_1-c>0.
\]

This is a much stronger guide to the proof than another inventory of the imported results.

**Smallest sufficient remedy.** Use the paragraph following Proposition 6.9 to associate the four losses explicitly with their later constructions. At the ends of Sections 6.6 and 6.7, emphasize the precise outputs passed forward.

- Section 6.6 supplies the fixed integral period vector.
- Section 6.7 supplies the rank-six comparison and the more limited rank-seven projection and root exclusion.
- The early part of Section 6.8 supplies operators with fixed denominator costs.
- The boundary and coordinate arguments preserve enough exponent for the final contradiction.

Most of this information is already in the text. Redistribute it into a few pointed transition sentences. Preserve the detailed hypotheses and integral arguments.

**Risk.** An excessively schematic account could suggest equivalences or uniformity stronger than those claimed. In particular, retain the distinction between a functional on \(Y\) and an identification of the entire singular cohomology.

### 3. Control the changes of notation where the mathematical objects change

**Location** — Notation on pages 4–5, Theorem 3.2, Sections 6.4–6.10.
**Severity** — Moderate to high.

The notation table is useful through Section 5. Its statement about local exceptions anticipates some later changes, but the most demanding ones occur after that table has ceased to be an effective reference.

For example, \(A,B\) are the Fano cycles and later the localized cohomology modules. The letter \(M\) denotes the field of descent, a local extension in the period argument, and the tensor product in the boundary calculation. The letter \(V\) successively denotes the seven-adic representation, a rational 29-adic representation and a module over a Hecke algebra. The parameter \(z\) becomes a cohomology class. A bar can indicate geometric base change or reduction at a prime.

These uses are generally decipherable. Their cumulative cost is a repeated need to recover the type of an object before reading its formula.

**Smallest sufficient remedy.** Treat Sections 2–5 and 6.4–6.9 as distinct local notation regimes. A short local key at the start of Section 6.8 would be more useful than expanding the front table. Consider distinguishing the two cohomology modules typographically from the cycles. Restore the original meanings of \(T,V\) explicitly at the start of Section 6.10.

In Section 3, state once that \(\lambda_p\) acts on reduced cycles and \(\Lambda_p\) on global classes, with the chosen logarithm supplying scalar coordinates.

**Risk.** A global renaming would introduce avoidable discrepancies with the local conventions of the imported arguments. Concentrate changes at the transitions.

### 4. Sharpen the distinction among proved, computed, conditional and conjectural conclusions

**Location** — Section 6.10, Tables 1 and 7, Sections 7.1–7.4, Problem 8.1.
**Severity** — Moderate to high.

The paper takes this distinction seriously. Its presentation could nevertheless be made more economical and more complete.

Table 1 usefully identifies the two-trace calculation at \(71\). Section 7.1 describes the corresponding programs. Table 7, which is presented as the classification of the computations, has no corresponding entry for the two-trace calculation or the admissibility arithmetic at \(29\). The supplied verification README does include them.

The height discussion also moves quickly from the definition of \(R_{AB}\) to a numerical quantity \(R\) with conditional geometric identifications, then to a conjectural formula involving \(R_{AB}\). Problem 8.1 subsequently states that the height determinant remains to be computed. These positions can readily be reconciled, but the reader should not have to do that reconciliation unaided.

**Smallest sufficient remedy.** Complete Table 7 with a compact entry or an explicit reference to the exceptional material in Section 7.1. In Section 6.10, identify in a single sentence the precise status of the numerical \(R\) relative to \(R_{AB}\), and carry that distinction into Problem 8.1. Give the unconditional discrete quotient and the conjectural leading-term calculation separate paragraph headings.

**Risk.** Compression must preserve the actual dependencies of the computations and the additional hypotheses in the height discussion. The existing care about these distinctions is a strength of the paper.

### 5. Shorten the computational commentary selectively

**Location** — Section 7, particularly pages 74 and 77–80.
**Severity** — Moderate.

The distinction between producing a result and verifying a witness is excellent. So is the explanation of why the comparison at \(653\) supplies information beyond the matrix fitted at \(23,97\).

The section becomes less effective when the same limitations are described in the table, the account of each control, the replay discussion and the subsequent account of what the controls do not settle. The long archived-witness inventory on page 77 largely duplicates information available in the accompanying evidence map. The closing inventory on page 80 further delays the return to mathematics.

**Smallest sufficient remedy.** Retain the classification table, mathematical explanations of the principal computations, individual limitations of the controls, and an economical account of replay status. Consolidate the repeated inventories and detailed operational directions in the existing supplement. Keep the distinctions between shared inputs and independent calculations visible in the paper.

The concluding paragraph of Problem 8.4 could similarly end with the mathematical interest of a structural class-group argument. Replay times make a comparatively weak final impression.

**Risk.** Removing the evidence boundaries would significantly weaken the exposition. The appropriate cuts concern duplication and logistics.

## 6. Minor comments and matters for the managing editor

| Location | Observation and smallest remedy | Priority and risk |
|---|---|---|
| Introduction, page 1 | The conductor, discriminant, label and \(j\)-invariant arrive before the motivating question. Defer some of these data to their first substantial use. | Low. Retain an unambiguous identification of the curve. |
| Introduction, page 2 | The description of the Kummer eigenspace compresses the distinction between \(\mathcal K\) and its valuation-restricted subspace \(\mathcal K_0\). Include the valuation restriction when describing the four unit directions and class-group contribution. | Moderate. This is a scope clarification for the mathematical editor. |
| Introduction, pages 2–3 | The page break divides Theorem 1.2 immediately before the order assertion and its hypotheses. Keep these parts together if pagination permits. | Low. No need to crowd the preceding page. |
| Section 2.4, Remark 2.9 | The excursion into integral Hodge classes interrupts the passage from the general projector to the two actual cycles. Relocate the discussion, preserving its references, to the contextual material. | Low. Avoid losing its distinction between the two problems. |
| Section 3.1, pages 10–11 | The formal space, idempotent and invariant functionals are introduced before the reader knows their respective jobs. Move the explanatory sentence about the target linear combination nearer the first display defining \(m_{g,i}\) and \(\mathsf D\). | Moderate. Keep the exact statement of Theorem 3.2 intact. |
| Remark 3.11, page 19 | The phrase “only the rank of the matrix has a meaning” reads too broadly in light of the subsequent discussion of zeros and the relation within the row at \(653\). Describe the freedom to rescale each row and identify the features under discussion that survive it. | Moderate. Refer the precise wording to the mathematical editor. |
| Section 4.5, pages 25–35 | The long subsection would benefit from visible internal divisions for the index bound and the certified enclosure, alongside the existing treatment of units and regulators. | Low. The current mathematical order is effective. |
| Section 5, page 36 | The sentence announcing that the theorem joins two unrelated bounds contributes little before Corollary 5.2. The corollary itself makes the connection beautifully. | Low. Safe to shorten. |
| Sections 6.4–6.6 | The definitions of \(F^+,F,T_{29}\), the base-change representation and several image calculations recur in close succession. Retain one complete common setup and refer back where the specialization is unchanged. | Moderate. Preserve any hypotheses particular to the separate routes. |
| Table 5, page 41 | The final caption sentence is awkward about the scaling between the enclosures for \(\Phi(0)\) and \(L(3)\). State the factor of two directly, consistently with the preceding proof. | Low. The displayed numerical bounds should remain unaltered pending mathematical review. |
| Section 7.2, K3, page 78 | The statement about the programs using the “same character” sits uneasily beside the immediate identification of their characters as \(\psi'\) and \(\psi\). Express the comparison in terms of the common \(L\)-function and the choice of complex conjugation. | Moderate. Convention 4.11 should govern the final wording. |
| Section 8.2, page 80 | The predicted simultaneous vanishing at \(103\) provides a concrete test of the connection between cycles and units. Give it slightly more visual prominence. | Low. Keep its status as a prediction of the descent and distinguish it from direct graph evaluation. |

The entries concerning mathematical scope and consistency are passed to the managing editor as questions of formulation. I am making no adverse finding about the underlying mathematics.

## 7. Suggested opening architecture

I would organize the first paragraph around the question of finding a complete geometric basis in rank greater than one. Introduce the specific curve and the two Fano surfaces immediately afterwards, explaining in one sentence why an icosahedral cubic threefold can supply a cycle on a fifth power of an elliptic curve. Then introduce the lattice \(T\) and state precisely what integral generation means. Let Theorem 1.1 follow with its computer-assisted qualification. Use the existing lower- and upper-bound paragraphs to show how the two independent arguments meet, bringing out the double significance of seven. Introduce the conditional analytic comparison only once the reader understands what has already been achieved arithmetically. This arrangement requires little additional prose and preserves the manuscript's direct mathematical voice.

## 8. Editorial recommendation and sign-off

**I recommend minor revision on literary grounds.**

The manuscript already contains a distinctive and often excellent piece of mathematical exposition. Its strongest passages give concrete geometric meaning to abstractions and reduce substantial calculations to intelligible final decisions. The author is particularly effective at explaining why a particular obstruction disappears.

The principal weakness is cumulative. As the paper changes mathematical communities, notation and evidentiary status, the reader has to reconstruct too much of the organization independently. The suggested changes would make the conditional argument easier to follow, clarify several important qualifications and recover space currently devoted to repeated computational commentary.

Further editorial change is therefore warranted. I see no literary reason to demand a reconstruction of the principal argument, a general simplification of the technical proofs, or a change of authorial voice.

This recommendation is confined to mathematical writing and exposition. Publication judgment on the correctness of the mathematics, the computational evidence and the imported results belongs to the corresponding specialist assessments.

**Signed off — Independent literary referee**
Cold review completed 14 December 2026.
