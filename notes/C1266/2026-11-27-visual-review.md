I inspected all 16 rendered pages. **The main body is generally well contained; Appendix A has serious right-margin overflow, including clipped text.** The other priorities are paragraph structure inside long proofs, Table 4’s placement, and the Section 4 heading. Recommendations below concern visual typesetting, not mathematical correctness. No files were changed.

1. **Page 1 — title, abstract, introduction**
   - The title fits, but occupies nearly the full text width. No repair is necessary.
   - The abstract is visually heavy, especially its second paragraph, beginning “The proof exposes a sharp phase transition…”. Insert a paragraph break before “We also establish the partial forgetful-map rigidity threshold…”, separating the central proof mechanism from additional results.
   - In the introduction, “For each \(i\in\{1,\ldots,n\}\)” begins a new definition inside the opening paragraph. Start a paragraph there, keeping the forgetful-map display with its introduction.
   - Keywords, classification, Section 1 heading, and page number are clean. No visible clipping.

2. **Page 2 — Table 1 and main theorem**
   - **Table 1 is crowded between “Proved rigidity cutoff” and “Finite exceptions”.** The parenthetical certification text nearly exhausts the third column. Use a wrapping column and put the computational extensions on a second line in the \(n=5,6\) rows. Retain the current readable font size.
   - The top float separates “These actions commute…” from the actions introduced on page 1. Prefer placing Table 1 after the theorem and its explanatory paragraph, near “Three regimes and proof overview”.
   - Break the \(n=5\) overview paragraph before “The core step is proving…” so that the geometric model and the proof mechanism have separate paragraphs.
   - Theorem 1.1 and its concluding display have adequate spacing; no visible equation overflow.

3. **Page 3 — Theorem 1.2 and related work**
   - **Theorem 1.2’s four cases run together.** Replace its `nosep` setting with modest `itemsep`, approximately `3pt`, while retaining compact spacing within each item.
   - Case (iii), beginning “If \(k=n-1\)”, is particularly dense. Put the field-size alternatives in a separate aligned display or otherwise separate the hypotheses from “every graph isomorphism…”.
   - Split “Related work” before “In finite geometry…” and before “For \(n=5\) and \(k=4\)…”. The current single block combines several distinct comparisons and the novelty statement.
   - No visible margin overflow or stranded heading.

4. **Page 4 — Lemmas 2.1–2.3**
   - Lemma 2.1 and equation (1) are clean; the five-coordinate display fits.
   - **Lemma 2.2’s proof needs internal paragraphs.** Break before “Writing \(x=ry\)…” and before “Finally, \(h(x)/\gamma(x)=A\)…”. These separate identification, multiplicative extension, and normalization.
   - Lemma 2.3’s statement ends the page, with its proof beginning page 5. This is permissible, but keeping the statement with the first few proof lines would improve continuity if the preceding reflow permits it. Do not force the entire lemma into an unbreakable block.

5. **Page 5 — Lemma 2.3 and Proposition 2.4**
   - In Lemma 2.3’s final paragraph, break before “Extending \(\chi(0)=0\)…” to distinguish the equality of the two multiplicative maps from the additive extension.
   - **The inductive step of Proposition 2.4 is a substantial wall of text.** Insert paragraph breaks before:
     - “For each \(i\in I\setminus\{n\}\), fix an induced…”
     - “Hence two fibres \(L,L'\in\mathcal P_n\)…”
     - “By induction, \(\phi_n\) and \(\phi_{n-1}\)…”
     - “Uniqueness is immediate…”
   - Give “Base case” and “Inductive step” consistent, modest separation as proof-step openings.
   - Displays and QED symbols are contained; the page is dense but not visibly overflowing.

6. **Page 6 — Theorem 3.1, Steps 1–3**
   - Add modest separation between the theorem’s four refinement cases; the current list is tightly packed.
   - The step labels are present but visually submerged. Use consistent `\par\smallskip` separation before Steps 1, 2, and 3.
   - In Step 1, break before “If every fibre meets \(C\) in at most 3 points…”, separating the intersection bound from the counting argument.
   - **The page ends at “Since \(\sigma_i\) is a derangement,”**, leaving its consequence on page 7. Prefer a break before that sentence, keeping it with “\(Q_{\sigma_i}\) and \(P\) agree…” after reflow.
   - Equations (5)–(7) fit. Equation (5) is wide, but no visible collision requires splitting it.

7. **Page 7 — case analysis and sharpness**
   - **This is the most compressed proof page.** Replace the case list’s `nosep` with small positive `itemsep` and `parsep`.
   - In the harmonic case, insert a paragraph before “The two 4-cycles…”.
   - In the characteristic-3 case, insert paragraphs before “Direct substitution modulo 3 shows…” and “Within \(D_1\)…”.
   - Add clear separation after the list before “Combining Step 1 with Step 4…”, and before “Step 5: Sharpness.”
   - Step 5’s conditions “(1)… (2)… (3)…” should become a short numbered list. Keep “Under \(\operatorname{char}F\ne2,3\)…” as the concluding paragraph.
   - Equation (8) fits; the problem here is density rather than overflow.

8. **Page 8 — Tables 2–3 and fibre recovery**
   - Both tables fit and remain readable. Their stacked placement is defensible because both support the preceding proof.
   - Table 3’s formula-heavy header would benefit from slightly more row height, locally—for example, an `\arraystretch` near `1.1`.
   - Lemma 3.2’s display and proof have adequate spacing.
   - In the concluding proof, start a new paragraph at “For \(F\in\{\mathbb F_{11},\mathbb F_{13}\}\)…”, separating the finite certification cases from the general argument.
   - No visible clipping or orphaned heading.

9. **Page 9 — Section 4 and Lemma 4.2**
   - **Definite heading defect:** Section 4 ends its first line with “thresh-” and leaves “old” alone on the second line.
   - Shorten the heading to **“Fibre recovery and the \(k\)-of-\(n\) threshold”**; the opening sentence already supplies \(n\ge6\). This is preferable to shrinking the heading.
   - In Lemma 4.2, give cases (i) and (ii) modest separation and start “Set \(\tau:=1\)…” as a visibly distinct paragraph after the list.
   - In the proof of (i), break before “When \(n\ge7\), if two distinct classes…”, separating the general count from its sharper bound.
   - The proof’s continuation onto page 10 is ordinary; no body-text clipping is visible.

10. **Page 10 — combined theorem proof**
    - The initial conclusion of Lemma 4.2 is readable, but the following combined proof needs stronger internal structure.
    - Start a separate paragraph at “The remaining finite orders…”.
    - In the proof of Theorem 1.2(i), break before “Suppose an element \(g=(\sigma,\chi)\)…” and before “Hence \(\sigma\) fixes…”.
    - Separate the finite-field argument beginning “For finite \(F=\mathbb F_{p^e}\)…” from “For infinite \(F\)…”.
    - Within the infinite-field argument, give “If \(\mu=\mathrm{id}\)…” and “If \(\mu\ne\mathrm{id}\)…” distinct paragraphs.
    - **The final paragraph breaks after “(so”**, with its continuation delayed by Table 4 on page 11. Move that float out of the proof; if needed, keep the opening of the proof of (ii) with several following lines.

11. **Page 11 — Table 4 and Section 5**
    - **Table 4 interrupts an unfinished proof before Section 5 begins.** Move its source placement after the Section 5 opening paragraph and constrain it to remain after that introduction.
    - The table fits, but its middle headers are crowded, especially the natural-group order column next to “Idx”. Use a two-line header and a wrapping final column.
    - Consider two separate rows for \(G_5(\mathbb F_{11})\) and \(G_5(\mathbb F_{13})\); the paired numerical entries currently make that row harder to scan.
    - Add modest item separation in Proposition 5.1.
    - Its final statement breaks across pages at the displayed-in-prose group product. If necessary after reflow, display the product or keep the concluding sentence together.
    - Section 5 itself has appropriate heading spacing.

12. **Page 12 — Proposition 5.2 and recognition theorem**
    - In Proposition 5.2’s proof, start a new paragraph at “For each \(u=(x,y)\in B\)…”, separating the structural argument from the finite verification.
    - The piecewise display is clean and well spaced.
    - **Theorem 6.1’s proof opening compresses the entire preliminary complexity estimate into one paragraph.** Break before “We first note that…” and distinguish the \(n=6\) and \(n\ge7\) estimates.
    - Display the long bound beginning \(M\ge M(7,q)\) rather than leaving the complete chain inline.
    - Section 6’s transition is clean; no definite margin overflow.

13. **Page 13 — recognition algorithm**
    - **The algorithm’s `nosep` list produces an almost continuous page of text.** Use approximately `itemsep=4pt` and `parsep=2pt`, scoped to this list.
    - Step 2: break before “Verify that \(L\) is a clique…”, “Because accepted fibres…”, and “After all edges are scanned…”.
    - Step 3: put the walk \(v\to M\to w\to L'\) in a display; break before “Form \((\mathcal F,\sim)\)…”.
    - Step 4: separate construction from the paragraph beginning “By Proposition 2.4…”.
    - Step 5: preserve the paragraph beginning “Using the supplied generator…”, and give “Completeness:” and “Total cost:” separate paragraphs.
    - **Step 6 starts with only two lines at the bottom.** Keep its label and at least three or four lines together, preferably moving its start to the following page.
    - No definite clipping; the long inline mathematics is crowded.

14. **Page 14 — algorithm conclusion and remarks**
    - Step 7 should separate coordinate validation from “For each of the \(n\) forgetful maps…”.
    - Add modest space between the end of the algorithm list and “Every step either halts and rejects…”.
    - Split Remark 6.2 before “In our pure-Python prototype…”, separating conceptual comparison from benchmarks.
    - In “Nonlinear projective-configuration codes”, break before “Theorem 1.1 therefore determines…”.
    - The higher-dimensional paragraph breaks the target \(X(d+1,n-1)(F)\) awkwardly across lines. Display the forgetful map to keep its domain and codomain legible.
    - Section 7 and its run-in headings otherwise have a clear hierarchy.

15. **Page 15 — open problems and Appendix A**
    - The open problems and Appendix A heading are well separated.
    - **Severe overflow:** the first bundle’s long filename line runs off the right edge; the second bundle’s script path also overruns. Several replay lines extend far beyond the text block.
    - Replace long `\texttt{verification/...}` paths with breakable path formatting, such as `\path{...}` with suitable URL-breaking support.
    - Put each bundle’s bold title on its own paragraph, followed by description, file paths, checksum, and replay command. Do not attach both filenames to the heading in one parenthesis.
    - Replace the current `\\`-separated `\scriptsize\texttt` metadata with properly scoped, wrapping blocks. Use `\footnotesize` if practical; further shrinking would disguise rather than fix the problem.
    - Break replay commands at argument boundaries, preferably in a wrapping verbatim environment. Preserve the exact command text.
    - The fourth bundle is split from its checksum and replay command on page 16. Keep each bundle together where practical, or move the fourth bundle as a unit.

16. **Page 16 — remaining metadata, disclosure, references**
    - **The opening replay command extends substantially into the right margin.** Apply the same wrapping fix as on page 15.
    - The detached checksum/replay pair lacks its bundle title on this page. Fix the preceding page break rather than leaving these two lines isolated.
    - Add modest paragraph separation before “Trust boundary.”
    - Disclosure and references are clean: entries fit, no heading is stranded, and the final DOI is contained.
    - The large blank area below the bibliography is normal for the final page; no stretching is needed.

Apply the Appendix A repairs, paragraph breaks, list spacing, and shorter Section 4 heading **before** fine-tuning page breaks. Those changes will alter pagination. Use local spacing and break controls; avoid global `\sloppy`, reduced margins, or shrinking tables to preserve the present 16-page count.