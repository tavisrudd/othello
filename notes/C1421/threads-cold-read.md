# Cold read of papers/summary/THREADS.md

Read: `papers/summary/THREADS.md`, `README.md`, `ABSTRACTS.md` (the series and pencil entries),
`papers/style-guide.md`, and bounded passages of the paper sources named below. Nothing under
`notes/` was read. Exact checks (sympy, replayable from the claims as stated): the Paley
order-six matrix has S² = 5I; I + S/√5 has eigenvalues 2 and 0, each of multiplicity three;
(I + S/√5)/2 is idempotent; the A₅-invariants in Sym³ of the five-dimensional irreducible module
have dimension two (character count); Klein's form xy(x¹⁰ + 11x⁵y⁵ − y¹⁰) reduces mod 11 to
x¹¹y − xy¹¹; six labels have ten 3+3 splittings.

## 1. What the page conveys

A first-time reader learns one thing clearly: a single six-point A₅-set carries a conference
matrix, a pencil of cubics, a code and an oscillator network, and several papers from different
areas of the catalogue work on that one object. That first section succeeds. It is the part of
the page a mathematician would remember, and every identification in it survives checking
(section 2), in one place more strongly than the page says.

The remaining sections are weaker as a guide. They move from an object ("the carrier") to
loose themes ("exceptional small fields", "degeneracy broken by a finer effect") without saying
that the register has changed. A reader cannot tell which sentences record an identity proved in
a paper and which record a resemblance. Two sections ("Elliptic curves, binary forms and
invariant theory" and "Degeneracy broken by a finer effect") are lists of occurrences, not
connections. The page also misses the strongest arithmetic-to-geometry link available: the
elliptic curves of the symmetric-fifth-power papers and of the resolvent paper are the same
curves (section 4).

The page does not yet say why these threads exist. The README intro gives the reason (the
object-driven approach); the page should open from it and close on its stated purpose.

## 2. Accuracy

Verdicts: correct / imprecise / unsupported / wrong. Line numbers are those of THREADS.md.

| #  | Claim (line)                                                                      | Verdict     | Evidence                                                                                                                                                                                                                                                                                                                                                                  |
|----|-----------------------------------------------------------------------------------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | A₅ ≅ PSL₂(𝔽₅) on six points = six Sylow-5 subgroups = six icosahedral axes (9–10) | correct     | Standard. Used in this form in `sym5-fano-selmer/sections/02-fano-cycles.tex` (subsec. "The pencil") and `chordal-conference-reconstruction` Prop. `prop:twelve-points`(ii).                                                                                                                                                                                              |
| 2  | Sum-zero module is five-dimensional and "carries most of the objects below" (10–11) | imprecise   | The cubics live on the sum-zero module. The conference matrix does not: S acts on the full six-dimensional space and does not preserve sum zero (S·1 = (1,1,1,1,1,5) for the Paley representative). The golden eigenspaces are subspaces of the six-dimensional space.                                                                                                     |
| 3  | S² = 5I (13–14)                                                                   | correct     | Exact check; `clebsch-rigidity` abstract (B² = 5I).                                                                                                                                                                                                                                                                                                                       |
| 4  | "golden idempotent (I + S/√5)/2 projects onto two three-dimensional eigenspaces" (14) | imprecise   | One idempotent projects onto one eigenspace. The pair (I ± S/√5)/2 gives the two. Exact check: rank three each.                                                                                                                                                                                                                                                            |
| 5  | Six equiangular lines with Gram matrix I + S/√5 (15)                              | correct     | Exact check: positive semidefinite of rank three, off-diagonal ±1/√5. `chordal-conference-reconstruction` intro (angle arccos(1/√5)).                                                                                                                                                                                                                                      |
| 6  | Clebsch-code paper "recovers S, the polarity and A₅ from the deep-hole locus" (16–17) | imprecise   | Abstract: the locus gives the parity-check geometry, the conic gives the polarity, Dye's theorem gives A₅. The conference matrix comes from nearest-codeword ambiguity, and only up to switching and global negation. The paper calls it B.                                                                                                                               |
| 7  | Hitchin paper "gives four operator realizations of the conference cubic" (18–19)   | imprecise   | Abstract: "four equivalent descriptions" of the triangle-product cubic; one of the four is the triangle-product formula itself, not an operator.                                                                                                                                                                                                                          |
| 8  | Balanced-cuts paper: order six unique nontrivial "spectrally rigid" order (20–21) | correct     | Abstract: exchange spectrum independent of the cut exactly when d ≤ 3. "Spectrally rigid" is not the paper's term; "symmetric" is missing.                                                                                                                                                                                                                                |
| 9  | Invariant cubics form a pencil spanned by the Segre and triangle cubics (22–23)   | correct     | `chordal-conference-reconstruction` abstract, with hypothesis characteristic ≠ 2, 3, 5, which the page omits. Character count gives dimension two. Over ℂ the pencil is due to Pinardin–Zhang (paper's "Earlier work"); the page gives no credit.                                                                                                                          |
| 10 | Chordal members are frame determinants of the six axes in the golden eigenspaces (24–26) | correct     | Same abstract.                                                                                                                                                                                                                                                                                                                                                            |
| 11 | Cubic-threefold papers study the smooth members of this pencil (27–29)            | correct     | `six_axis_cubic_pencil` intro: the pencil is P((Sym³W₅*)^{A₅}). `cubic_gluing_resolvent` §"The result": X_t = {P + tQ = 0} on the sum-zero hyperplane of ℂ⁶, P = Σzᵢ³, Q the signed triple sum. Same pencil.                                                                                                                                                               |
| 12 | Sym⁵ papers use "an A₅-invariant pencil written on the same six coordinates" (30–33) | correct, understated | `sym5-fano-selmer` §2: X_t = {p₃ + t·g₃ = 0} on the sum-zero hyperplane of ℚ^{P¹(𝔽₅)}. Since the invariant space is two-dimensional this is the same pencil, not merely a similar one (on sum zero, Q = 2g₃ − p₃/3). The "from … to …" range of titles does not say which papers are meant.                                                                              |
| 13 | Cubic-phase paper restricts its logical cubic to a chordal member (34–35)         | correct     | `clebsch-cubic-phase/sections/04-shadow.tex`, Prop. `prop:shadow`: over 𝔽₁₁ the restriction to the five-dimensional A₅-constituent is a Hankel determinant, "a chordal member of the invariant pencil". Only the 𝔽₁₁ code; "its qudit codes" is too broad.                                                                                                                |
| 14 | Clebsch code, six-point syndrome example, Clebsch hexagon in the eight-arc paper (36–39) | correct, imprecise wording | `mds_css_transversal_groups/sections/12-six-point-syndrome-example.tex` names the Clebsch/H₃ code. `equivariant-robust-completion/sections/03-…` has a corollary on the Clebsch hexagon viewed in PG(2,11²); the paper's intro calls it a secondary consequence, so "used in" overstates.                                                                                   |
| 15 | Six-oscillator landscape: twenty minima, dodecahedral graph (40–41)               | correct     | `conference-noise-metastability` abstract.                                                                                                                                                                                                                                                                                                                                |
| 16 | Ten oscillators indexed by the ten 3+3 splittings, S₆ symmetry, six states ↔ six labels (41–43) | correct     | `body.tex` after eq. (simplex): rows of B are the ten balanced 3+3 sign partitions; S₆ acts by signed permutations preserving C; the six binary states are equivalent under it.                                                                                                                                                                                           |
| 17 | The same bullet sits under "the six-point icosahedral carrier"                    | imprecise (revised, see section 7) | The ten 3+3 sign vectors are the ten nodes of the Segre cubic in sum-zero coordinates (classical), so the six labels are the six coordinates of the carrier. The paper does not say this (no occurrence of "Segre" in `body.tex`), and the symmetry there is S₆, with no A₅ selected. The page should state the Segre-node identification, not leave it to placement.         |
| 18 | Eigenvalues ±√(n−1) (47)                                                          | correct     | Standard.                                                                                                                                                                                                                                                                                                                                                                 |
| 19 | "When n − 1 is not a square (n = 6) the eigenspaces are golden and irrational" (47–48) | imprecise   | Irrational in general; golden only at n = 6 (n = 14 gives √13).                                                                                                                                                                                                                                                                                                           |
| 20 | "when it is a square (n = 10, 26) … binary eigenvectors appear" (48–49)           | unsupported as stated | The paper proves the converse direction: a binary eigenvector forces √(n−1) ∈ ℤ (`body.tex`, "elementary arithmetic cause"). Existence is proved at n = 10 only; at 26 the paper says the Paley ground state "leaves the graph regime".                                                                                                                                   |
| 21 | Order ten gives the six binary ground states (49–50)                              | correct     | Abstract.                                                                                                                                                                                                                                                                                                                                                                 |
| 22 | "Two-graphs, the switching classes of these matrices" (50)                        | imprecise   | A two-graph is a switching class of graphs (Seidel matrices); conference two-graphs are those of symmetric conference matrices.                                                                                                                                                                                                                                           |
| 23 | Order-six and order-ten Paley signings "are the zero-energy jammed states" of Marvel–Strogatz–Kleinberg (51–52) | correct as the paper states it; "the" is wrong | `body.tex` related work: "the Paley constructions on six and ten nodes give zero-energy jammed states of the triad energy of Marvel, Strogatz and Kleinberg". Zero energy is immediate (tr S³ = 0). Not checked against the 2009 letter itself. "The" implies these are all such states. "Connect the conference papers with signed-network models" rests on this one related-work sentence. |
| 24 | Choice between golden eigenspaces is a choice of √5 (59)                          | imprecise   | Abstract: "a choice of √5 twisted by the sign of the two-graph, a residual C₂-torsor". The twist is dropped.                                                                                                                                                                                                                                                              |
| 25 | Global negation acts as Frobenius on a two-dimensional 𝔽₄-module (60)             | correct     | `chordal_conference_reconstruction.tex` intro (lines near 280): on the natural module of A₅ ≅ SL₂(𝔽₄) inside D₆∨/2D₆∨, S ↦ −S and the outer coset act by the Frobenius of 𝔽₄ (Prop. `prop:global-negation-frobenius`). The page does not say which module.                                                                                                                 |
| 26 | Residual marking of the PG(2,13) paper governed by Frobenius on an 𝔽₈-commutant (61–62) | imprecise   | `passant_code_q13.tex` Prop. `prop:hidden-field`: the binary Bose–Mesner algebra acts through 𝔽₈ and the identification of the classes (A₉, A₁₀, A₁₂) with (α, α², α⁴) "is canonical up to Frobenius". The paper has no object called a "residual marking"; what is undetermined is that labelling.                                                                       |
| 27 | Gluing packet splits into rational and golden sheets (63)                         | correct     | `cubic-gluing-resolvent` abstract: three rational, two golden; the golden pair is the sign (discriminant) cover. This is a quadratic resolvent, which fits the heading, but the page does not say so.                                                                                                                                                                     |
| 28 | 𝔽₅ six-point action; 𝔽₇, 𝔽₁₁ quadratic trades B₃/F₇, H₃/F₁₁; 𝔽₁₃ passant code (67–69) | correct     | Abstracts. Notation mixes 𝔽₇ with F₇ in one sentence.                                                                                                                                                                                                                                                                                                                    |
| 29 | 𝔽₁₁ the unique field order admitting a conic-filling six-arc (68–69)              | correct     | Companion abstract (Sylvester-graph obstruction).                                                                                                                                                                                                                                                                                                                         |
| 30 | "the twelve points of P¹(𝔽₁₁) are exactly the points the pencil cuts on its singular quartic" (69–70) | correct, badly worded | `chordal-conference-reconstruction` Prop. `prop:twelve-points`: every member other than the chordal one meets the singular rational normal quartic R_r exactly in twelve points Z_r, the fixed points of the six Sylow-5 subgroups; (iii): R_r(𝔽_q) = Z_r(𝔽_q) if and only if q = 11. Consistent with Klein's form mod 11 (exact check). The pencil has no "singular quartic": the curve is the singular locus of a chordal member and is itself smooth. The paper's stronger "only q = 11" is not used. |
| 31 | 5, 7, 11 are exactly the p > 3 with PSL₂(p) transitive on p points, theorem of Galois (70–71) | correct mathematics; link unsupported | Standard (Galois's last letter). No paper checked cites it (bounded search for "Galois" in `clebsch-factorization`, `chordal-conference-reconstruction`, `clebsch-rigidity`, `clebsch-cubic-phase`). The page also uses 𝔽₅ for the action on six = p + 1 points, so the reader cannot see what the theorem explains. The actual link is the point stabilizers A₄, S₄, A₅, the rotation groups behind B₃/𝔽₇ and H₃/𝔽₁₁. |
| 32 | Elliptic curves enter through intermediate Jacobians and "the root curves" (75–76) | correct, undefined term | `sym5-fano-selmer` §2 "Two elliptic curves" defines the root curve R_z and quotient curve E_z. "Root curve" is paper-internal vocabulary.                                                                                                                                                                                                                                 |
| 33 | Catalecticant, Klein's forms, rational normal quartics in the conic-matching and chordal papers (76–78) | imprecise   | "Catalecticant" and "Klein" occur in both sources (bounded counts). A rational normal quartic is not an invariant of binary forms. "Conic-matching paper" and "chordal-cubic paper" are nicknames.                                                                                                                                                                        |
| 34 | Weak noise selects six states because flat basins outweigh narrow arcs (83–84)    | correct     | Abstract.                                                                                                                                                                                                                                                                                                                                                                 |
| 35 | "Balanced cut spectra fix order six among all conference orders" (84)             | correct, misfiled | True, but it is a uniqueness theorem, not a degeneracy broken by a finer effect.                                                                                                                                                                                                                                                                                          |
| 36 | "Each paper separates prose proofs, cited inputs, Lean kernel checks, …" (92–93)  | imprecise   | README: verification is claim-specific; not every paper has Lean checks.                                                                                                                                                                                                                                                                                                  |

No claim is wrong. Items 17, 20 and the link in 31 are unsupported; the rest are correct or need
tighter wording.

## 3. Overreach

1. **Line 4–5, "it makes no claim beyond what the individual papers prove."** The page then
   states a theorem of Galois that no paper cites, and files the ten-oscillator system under
   the icosahedral carrier. Either the disclaimer goes or those two items are fixed.
2. **Oscillators under the six-point carrier (40–43).** The order-six system belongs there. The
   order-ten system has six labels with S₆ symmetry; no paper relates them to the six
   icosahedral axes. Coincidence of the number six is presented as shared carrier.
3. **"Residual ambiguity as a Galois action", "The loss is repeatedly a Galois or Frobenius
   action" (56–57).** Four instances, three of them inside the same six-point object. Accurate
   as a list; "Many results" and "repeatedly" suggest a general principle the papers do not
   state. Say "in four places".
4. **"Exceptional small fields" (65–71).** 𝔽₁₃ is in the list although the Galois sentence
   excludes 13, and no paper proves that these fields recur for one reason. The section is a
   list with one real theorem in it (q = 11 twice: conic-filling six-arcs and the twelve
   points). Rebuild it around 𝔽₁₁.
5. **"Degeneracy broken by a finer effect" (80–85).** One genuine instance (noise selection)
   and one misfiled uniqueness theorem. "A higher-order or entropic term does the selecting" is
   a slogan covering a single paper. Thematic, presented as a pattern. Cut the section and keep
   the noise sentence under the conference section.
6. **"connect the conference papers with signed-network models" (50–52).** One related-work
   sentence in one paper. Reduce to that sentence's content.
7. **Novelty by silence.** The Clebsch hexagon, the order-six conference matrix, the six
   equiangular lines and the A₅-cubic pencil are classical or due to others (Pinardin–Zhang
   over ℂ for the pencil and its chordal members). The page presents them without attribution;
   a reader may take the carrier itself as the portfolio's discovery.
8. **"Across all areas the papers look for cheap witnesses" (89).** The README says "much of
   this work". Match it.

## 4. Omissions

1. **The elliptic curves are shared, not parallel.** `cubic-gluing-resolvent` gives the
   norm-axis period j = (T + 27)(T + 3)³/T with T = 81t² for X_t = {P + tQ = 0}.
   `sym5-fano-selmer` gives j(R_z) = (z + 27)(z + 3)³/z and j(E_z) = (z + 27)(z + 243)³/z³ with
   z = ((t′ + 6)/t′)² for X = {p₃ + t′g₃ = 0}. On sum zero Q = 2g₃ − p₃/3, so t′ = 6t/(3 − t),
   z = 9/t² and zT = 729; substituting, the norm axis has the j-invariant of the quotient curve
   E_z, and the root curve R_z is its 3-isogenous partner (the two parameters differ by the
   Fricke involution of X₀(3)). This is my calculation from the two sources, which do not cite
   each other; it should be confirmed (including which triple orbit is 𝒯₊) before the page
   states it. If confirmed it is the best thread on the page after the carrier: the
   intermediate Jacobians of the pencil are isogenous to fifth powers of these curves, which is
   why the same pencil produces both the gluing-packet results and the Sym⁵ cycles.
2. **Level three.** X₀(3) and X₀(6) appear in the resolvent paper (Γ₀(3) ∩ Γ(2)), the 3-isogeny
   R_z → E_z in the Sym⁵ construction, the 3-isogeny towers in the Griffiths-group papers, and
   the level-three exceptional curves. One thread.
3. **The five-A₂ members.** Singular members with five A₂ points occur in the chordal paper
   (singular-member list) and as the ramification of the root cover in the resolvent paper.
4. **Secant defects → Clebsch code.** ABSTRACTS states that the chord-defect identity of the
   Clebsch-code paper is the single-arc specialization of the identity in *Secant Defects with
   Prescribed Holes*. A proved cross-area link, missing.
5. **AME rigidity → MDS–CSS groups.** The transversal-group paper imports the AME rigidity
   theorem. A logical dependency, missing.
6. **Schur squares.** The conductor (C⋆²)⊥ decides the transversal group; a strength-two trade
   annihilates all quadratic coordinate products, that is, it lies in the dual of a Schur
   square; the cubic-phase codes are built from those trades. One mechanism in three papers.
7. **Reconstruction from low-arity data.** Continuation graphs, forgetful-map graphs on M₀,ₙ,
   the passant code (exact arity two), two-graphs from aligned four-sets, the Clebsch code from
   its deep-hole locus. The page touches this only through "residual ambiguity". It is the
   README's "reconstruction invariants" and deserves its own thread.
8. **One-stabilization theorem → the pencil**, and the integral-Hodge paper's use for powers of
   J(X) (README map edges). Missing.
9. **Origin.** The README traces the Clebsch hexagon to the queens game, cap games and
   Reed–Solomon deep holes. One clause would connect the page to that account.
10. **Fermat cubic.** The pencil contains the Fermat cubic (`six_axis_cubic_pencil`
    Remark `rem:fermat-in-pencil`); a reader meeting "nonstandard" would want this.

## 5. Exposition and conformance with the style guide

Sections of `papers/style-guide.md` that apply to a summary page, in order.

**Stylistic model.** "Make the central idea visible early": met in the carrier section, not in
the opening paragraph, which describes the page instead of the idea. "Calm tone, do not
advertise": met; no promotional word occurs. "Do not hedge a precise claim": "carries most of
the objects below" hedges where a precise statement is available (item 2).

**Governing principles.** (1) Lead with the object: the opening leads with the page's
organization. (2) Make every word tell; delete defensive prose: "it makes no claim beyond what
the individual papers prove" is defensive and, as written, untrue. (3) Preserve hierarchy:
proved identities (carrier, pencil, twelve points) and loose themes (fields, degeneracy) get
equal headings. (4) Natural strength with hypotheses visible: the characteristic hypothesis on
the pencil, "symmetric" for conference orders, "up to switching and global negation" for the
recovered matrix, and the 𝔽₁₁ restriction on the chordal restriction are all missing.

**Layered exposition.** "One-clause operational gloss at first use": missing for conference
matrix, two-graph, chordal cubic, Segre cubic, triangle cubic, deep-hole locus, gluing packet,
root curve, quadratic trade, B₃/F₇, H₃/F₁₁, passant-line code, jammed state, commutant. For a
page whose readers come from five areas, the first four need a clause each. "State conventions
where adjacent experts may disagree": "the pencil" is projective while "invariant cubic forms
form a pencil" is linear; say "span a two-dimensional space".

**Two-track architecture.** "Give each navigational device one job": the last section, "Method",
repeats the README's cheap-witness section and VERIFICATION.md without adding a thread.

**Introductions and abstracts.** README ledes say "We prove", and the README intro is written in
the first person plural. THREADS.md is impersonal throughout ("The papers are grouped", "This
page follows them", "Many results reconstruct"). See the voice comparison below.

**Programme papers.** "Name a companion by its own title at first mention": three titles are
truncated at first mention (*Balanced Cuts of Conference Matrices*, *Strength-Two Trades and
Transversal Cubic Gates*, *Noise Chooses Six States*). After first mention the short form is
acceptable. Nicknames with no title given: "the cubic-threefold papers", "the
symmetric-fifth-power papers", "the conference papers", "the conic-matching and chordal-cubic
papers", "the passant-line code". The project guide asks for papers to be named, not
nicknamed.

**README math.** Plain Unicode throughout, no TeX: conforms. A₅, PSL₂(𝔽₅), P¹(𝔽₅), S² = 5I,
√5, [6,3,4]₁₁ are all legible as plain text. One inconsistency: 𝔽₇ and 𝔽₁₁ beside F₇ and F₁₁
in the same sentence (67–68). "PSL₂(p)" beside "PSL₂(𝔽₅)". ℚ is written "Q" inside a title,
which matches the README catalogue and should stay.

**No process details.** Conforms. No draft, reviewer, card or session language.

**Literature, novelty and tone.** "Distinguish known object from new interpretation": not done
(overreach item 7). "Be generous about precedence": Pinardin–Zhang, Hitchin (only in a title),
Dye, and Marvel–Strogatz–Kleinberg (named) — the first should be named where the pencil is
introduced. "Do not call a result novel without a check": the page claims no novelty; conforms.

**Terminology and notation.** "One notation for one role": the page uses S; the Clebsch-code
paper uses B, the oscillator paper C. Using S throughout the page is right, with one clause
saying so. "Avoid near-synonyms": "six points", "six axes", "six labels", "six coordinates",
"the carrier", "the six-point action" all occur; the first three are distinct sets in the
oscillator bullet, which is exactly where the page blurs them. "Define acronyms": none
undefined except CH₀, which is standard. "Title case": headings are in sentence case
("The six-point icosahedral carrier") while the README's are in title case.

**Sentence and paragraph discipline.**

- *Topic sentence first.* The carrier section opens with "Let the alternating group … act",
  a definition, and the topic sentence ("carries most of the objects below") comes second.
  "Elliptic curves, binary forms and invariant theory" has no topic sentence: two unrelated
  inventory sentences.
- *One job per paragraph.* "Conference matrices and two-graphs beyond order six" does three
  jobs in one paragraph: eigenvalue arithmetic, the order-ten oscillator result, social
  balance. "Exceptional small fields" does three: a field list, the twelve-point theorem,
  Galois's theorem.
- *Stacked abstractions.* "Residual ambiguity as a Galois action"; "Degeneracy broken by a
  finer effect"; "special configurations that lower-order data cannot distinguish"; "one local
  computation amplified by structure".
- *Canned contrasts and mini-slogans.* "A higher-order or entropic term does the selecting."
  "This page follows them." Both are short closing slogans.
- *Groups of three.* "one local computation amplified by structure, a single invariant that
  decides a question, or a certificate checked in place of a search"; "(the catalecticant,
  Klein's icosahedral forms, rational normal quartics)"; "intermediate Jacobians, gluing
  packets and CH₀-triviality". The second is a padded triple (its third member is not an
  invariant). The third is a correct inventory and can stay.
- *Excess-word list.* None of the listed words occurs.
- *Automatic transitions, participial endings.* None.
- *Parentheses carrying a second argument.* "(twenty minima joined in a dodecahedral graph)"
  and "(the unique field order admitting a conic-filling six-arc)" are both the most
  informative part of their sentence; promote them.
- *Lists reveal parallel structure.* The carrier list mixes levels: three bullets are objects
  with paper sub-bullets, the fourth ("Oscillators") is a paper. The Galois list is parallel.
- *Banned phrase.* Absent.

**Conclusions.** "End mathematically, not administratively": the page ends on a pointer to
VERIFICATION.md.

**Voice against the README intro (lines 17–33).** The intro speaks as "we": "We seek small but
sufficient invariants, cheap witnesses, exact obstructions"; "Our approach is object-driven
rather than discipline-driven, in the spirit of John Horton Conway"; "We select mathematically
fertile objects with rich symmetry, multiple representations … then follow their structure
wherever it leads"; "which information can be discarded … and which information must be
retained". It names mechanisms concretely (hidden symmetries, conserved quantities,
low-dimensional carriers, simple certificates) and states purpose in plain declaratives.
THREADS.md has the calm but not the voice or the purpose: it is impersonal, it describes the
page ("This page follows them"), and it never says why the threads exist or what they are for.
Its vocabulary overlaps the intro's in one word only ("carrier") and one borrowed phrase
("cheap witnesses") in the final section. The intro's own terms fit the page exactly and
accurately: the six-point set is a low-dimensional carrier; the pencil, the conference matrix
and the twelve points are small invariants; "residual ambiguity" is the intro's question of
which information is discarded and which must be retained. Section 6 rewrites the opening, the
section leads and the close in that voice, quoting or paraphrasing the README and adding no new
mission language.

## 6. Edits and verdict

Edits are old → new, in page order. Each can be applied directly. E16 depends on confirming
omission 1 and is marked.

**E1. Opening paragraph (lines 3–5).**

Old:
> The papers are grouped by area in the [README](README.md), but several objects and phenomena run
> across the areas. This page follows them. It describes connections between the papers; it makes no
> claim beyond what the individual papers prove.

New:
> Our approach is object-driven rather than discipline-driven: we select objects with rich
> symmetry and several representations, then follow their structure wherever it leads
> ([README](README.md)). The common threads on this page are what that approach produces. The
> clearest case is the six-point icosahedral carrier, one object that we have followed into
> codes, cubic threefolds, arithmetic and dynamics. The README groups the papers by area; here
> we follow the objects and mechanisms that cross the areas. Each connection below is proved in
> the papers named beside it, or is classical and marked as such.

**E2. Section headings to title case**, matching the README: "The Six-Point Icosahedral
Carrier", "Conference Matrices beyond Order Six", "Residual Information as a Galois Action",
"The Field of Eleven Elements", "Elliptic Curves and Level Three", "What the Threads Are For".

**E3. Carrier lead (lines 9–11).**

Old:
> Let the alternating group A₅ ≅ PSL₂(𝔽₅) act on the six points of P¹(𝔽₅), equivalently on its six
> Sylow-5 subgroups or the six axes of the icosahedron. The five-dimensional module of vectors of
> coordinate sum zero on these six points carries most of the objects below.

New:
> One six-element set is the low-dimensional carrier of most of the Clebsch and conference
> series and of the A₅ cubic-threefold and symmetric-fifth-power papers. It is the projective
> line P¹(𝔽₅) under A₅ ≅ PSL₂(𝔽₅), equivalently the six Sylow-5 subgroups of A₅ or the six axes
> of the icosahedron. The objects on it are classical; what we add is the passage between them.
> We write S for the conference matrix (the papers also write B or C) and call the
> five-dimensional space of vectors of coordinate sum zero the sum-zero module.

**E4. Conference-matrix bullet (lines 13–15).**

Old:
> - **The order-six conference matrix.** The six points carry a symmetric conference matrix S with
>   S² = 5I, and its golden idempotent (I + S/√5)/2 projects onto two three-dimensional eigenspaces.
>   The six axes are six equiangular lines with Gram matrix I + S/√5.

New:
> - **The order-six conference matrix.** Up to switching and global negation, the six points
>   carry one symmetric conference matrix: a symmetric matrix S with zero diagonal, entries ±1
>   elsewhere, and S² = 5I. The golden idempotents (I ± S/√5)/2 project the six-dimensional
>   coordinate space onto the two three-dimensional eigenspaces of S, and I + S/√5 is the Gram
>   matrix of the six axes, which are six equiangular lines.

**E5. Clebsch-code sub-bullet (lines 16–17).**

Old:
> recovers S, the polarity and A₅ from the deep-hole locus of the Clebsch code over 𝔽₁₁.

New:
> recovers the conic, its polarity and the stabilizer A₅ from the deep-hole locus (the points
> on no chord of the six-arc) of the Clebsch code over 𝔽₁₁, and recovers S up to switching and
> global negation from nearest-codeword ambiguity.

**E6. Hitchin sub-bullet (lines 18–19).**

Old: `gives four operator realizations of the conference cubic.`

New: `gives four equivalent descriptions of the conference cubic, the cubic of triangle products of S.`

**E7. Balanced-cuts sub-bullet (lines 20–21).**

Old:
> - *Balanced Cuts of Conference Matrices* shows that order six is the unique nontrivial order
>   whose balanced cuts are spectrally rigid.

New:
> - *Balanced Cuts of Conference Matrices: Squared-Spectrum Rigidity and Hermitian Holonomy*
>   shows that order six is the only nontrivial order of a symmetric conference matrix whose
>   balanced exchange spectrum is the same for every cut.

**E8. Pencil lead (lines 22–23).**

Old:
> - **The A₅-invariant cubic pencil.** The invariant cubic forms on the sum-zero module form a
>   pencil spanned by the Segre cubic and the triangle cubic of the conference two-graph.

New:
> - **The A₅-invariant cubic pencil.** Over a field of characteristic other than 2, 3 and 5,
>   the invariant cubic forms on the sum-zero module are spanned by the Segre cubic s = Σ x³ and
>   the triangle cubic c of the conference two-graph, so the invariant cubic threefolds form a
>   pencil. Over ℂ the pencil and its two chordal members, the cubics singular along a rational
>   normal quartic, were found by Pinardin and Zhang.

**E9. Chordal sub-bullet (lines 24–26).** Old: `shows that its two chordal members are` → New:
`shows that the chordal members are 5s ± 3√5·c and that they are`.

**E10. Cubic-threefold sub-bullet (lines 27–29).**

Old:
> - The cubic-threefold papers *Integral Divisor Products on the Nonstandard A₅-Invariant Cubic
>   Pencil* and *The Discriminant Resolvent of the A₅-Cubic Pencil* study the smooth members as
>   complex threefolds: intermediate Jacobians, gluing packets and CH₀-triviality.

New:
> - *Integral Divisor Products on the Nonstandard A₅-Invariant Cubic Pencil* and *The
>   Discriminant Resolvent of the A₅-Cubic Pencil* study the smooth complex members of this
>   pencil: their intermediate Jacobians, gluing packets and universal CH₀-triviality.

**E11. Sym⁵ sub-bullet (lines 30–33).**

Old:
> - The symmetric-fifth-power papers, from *Fano Surfaces of Cubic Threefolds and a Rank-Two
>   Selmer Group for the Symmetric Fifth Power of an Elliptic Curve* to *Infinite-Dimensional
>   Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q*, build their Fano
>   cycles on members of an A₅-invariant pencil written on the same six coordinates.

New:
> - *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth
>   Power of an Elliptic Curve* builds its cycles on the Fano surfaces of lines of two members
>   of the same pencil, written there on the coordinates of P¹(𝔽₅). The later papers of that
>   series, listed under Arithmetic Geometry in the [README](README.md), reuse the construction
>   across the pencil.

**E12. Cubic-phase sub-bullet (lines 34–35).**

Old:
> - *Strength-Two Trades and Transversal Cubic Gates* restricts the logical cubic of its qudit
>   codes to a chordal member.

New:
> - *Strength-Two Trades and Transversal Cubic Gates: The Clebsch Cubic-Phase Codes and Their
>   Magic* restricts the logical cubic of its code over 𝔽₁₁ to the five-dimensional constituent
>   of A₅ and obtains a chordal member of the pencil.

**E13. Codes bullet (lines 36–39).**

Old:
> - **Codes on the six points.** The Clebsch code [6,3,4]₁₁, the six-point syndrome example of
>   *Exact Transversal Logical Groups of Quantum MDS–CSS Codes*, and the Clebsch hexagon used in
>   *Frobenius-Equivariant Pair Extension and Robust Repair of Eight-Arcs* are codes and arcs on the
>   same carrier.

New:
> - **Codes on the six points.** The Clebsch code [6,3,4]₁₁ is the code of the Clebsch hexagon,
>   a six-arc in PG(2,11) with stabilizer A₅. It returns as the six-point syndrome example of
>   *Exact Transversal Logical Groups of Quantum MDS–CSS Codes* and, viewed over 𝔽₁₂₁, in a
>   corollary of *Frobenius-Equivariant Pair Extension and Robust Repair of Eight-Arcs*.

**E14. Oscillators bullet (lines 40–43).**

Old:
> - **Oscillators.** *Noise Chooses Six States* uses the order-six conference matrix for its
>   six-oscillator landscape (twenty minima joined in a dodecahedral graph). Its ten-oscillator
>   system is indexed by the ten splittings of six labels into two triples, with S₆ symmetry, and its
>   six selected states correspond to the six labels.

New:
> - **Oscillators.** Six Kuramoto oscillators coupled by S have twenty isolated minima joined
>   in a dodecahedral pattern; *Noise Chooses Six States: Barrierless Switching of Ten Kuramoto
>   Oscillators* treats this system as the classical contrast to its main, order-ten case.

**E15. Second section (lines 45–52), whole section.**

Old: the paragraph beginning "Symmetric conference matrices of order n have eigenvalues ±√(n−1)."

New:
> ## Conference Matrices beyond Order Six
>
> A symmetric conference matrix of order n has eigenvalues ±√(n−1), and one arithmetic fact
> about them separates orders six and ten. An eigenvector with entries ±1 forces √(n−1) to be an
> integer. At order six the eigenvalues are ±√5 and no such eigenvector exists. At order ten
> they are ±3, and *Noise Chooses Six States* finds six binary eigenvectors, the six states
> that weak noise selects from a connected network of zero-energy arcs because their flat
> basins outweigh the narrow arcs.
>
> The order-ten system has its own six-element set. Its ten oscillators are indexed by the ten
> splittings of six labels into two triples, the symmetric group S₆ acts, and the six selected
> states correspond to the six labels. The paper does not identify these labels with the six
> points of the icosahedral carrier.
>
> The same paper notes that the order-six and order-ten Paley signings give zero-energy jammed
> states of the social-balance energy of Marvel, Strogatz and Kleinberg.

This absorbs the one supported sentence of "Degeneracy broken by a finer effect"; see E19.

**E16. Third section (lines 54–63).**

Old:
> Many results reconstruct an object from partial data and then identify exactly what is lost. The
> loss is repeatedly a Galois or Frobenius action:
>
> - the choice between the two golden eigenspaces is a choice of √5;
> - global negation of the conference matrix acts as Frobenius on a two-dimensional 𝔽₄-module;
> - the residual marking in *Reconstructing PG(2,13), Its Conic, and Polarity from the Minimum Words
>   of a Binary Conic Code* is governed by Frobenius on an 𝔽₈-commutant;
> - the gluing packet of the A₅-cubic pencil splits into rational and golden sheets.

New:
> ## Residual Information as a Galois Action
>
> We ask of each reconstruction which information is discarded and which must be retained. In
> four places the information that the data cannot fix is a Galois or Frobenius orbit:
>
> - the conference cubic, or the pair of chordal cubics, determines the six points; a single
>   chordal cubic is a choice of √5, twisted by the sign of the two-graph (*Chordal and
>   Conference Cubics*);
> - global negation S ↦ −S acts as the Frobenius of 𝔽₄ on the natural module of A₅ ≅ SL₂(𝔽₄)
>   inside the mod-2 reduction of the lattice D₆∨ (the same paper);
> - in *Reconstructing PG(2,13), Its Conic, and Polarity from the Minimum Words of a Binary
>   Conic Code*, the binary relation algebra acts on the code through 𝔽₈, and the labelling of
>   three of its classes by conjugate elements of 𝔽₈ is fixed only up to Frobenius;
> - the five-sheet gluing packet of the A₅-cubic pencil consists of three rational sheets and
>   two golden ones, and the golden pair is the discriminant cover of the rational triple
>   (*The Discriminant Resolvent of the A₅-Cubic Pencil*).

**E17. Fourth section (lines 65–71), whole section.**

Old: the paragraph beginning "A few small fields recur".

New:
> ## The Field of Eleven Elements
>
> Two theorems single out 𝔽₁₁. It is the only field order admitting a six-arc whose uncovered
> locus is a full conic (the companion to *Reconstructing the Clebsch Code from Its Deep-Hole
> Syndrome Locus*). It is also the only finite field over which the rational points of the
> singular curve of a chordal cubic, a rational normal quartic, are exactly the twelve points
> that the other members of the pencil cut on it; over 𝔽₁₁ these are the twelve points of
> P¹(𝔽₁₁) (*Chordal and Conference Cubics*).
>
> The other small fields of the series are 𝔽₅ for the six-point action, 𝔽₇ and 𝔽₁₁ for the two
> quadratic trades B₃/𝔽₇ and H₃/𝔽₁₁ of *Quadratic Trade Rigidity and Cubic Orientation in Conic
> Matching Quotients*, and 𝔽₁₃ for the binary passant-line code of the PG(2,13) paper. A
> classical theorem of Galois is in the background of the first three: 5, 7 and 11 are the
> only primes p > 3 for which PSL₂(p) has a subgroup of index p, and those subgroups are A₄, S₄
> and A₅. The papers do not use this theorem.

If the last two sentences are judged outside the page's remit ("proved in the papers … or
classical and marked as such" covers them), cut them; do not keep the original wording.

**E18. Fifth section (lines 73–78).** Conditional on confirming omission 1.

Old:
> Elliptic curves enter through intermediate Jacobians of cubic threefolds and the root curves of
> the symmetric-fifth-power papers. Classical invariants of binary forms (the catalecticant, Klein's
> icosahedral forms, rational normal quartics) appear in the conic-matching and chordal-cubic
> papers.

New (if confirmed):
> ## Elliptic Curves and Level Three
>
> Each smooth member of the A₅-cubic pencil has an elliptic curve attached to it, and this
> curve joins the Hodge-theoretic papers to the arithmetic ones. *The Discriminant Resolvent of
> the A₅-Cubic Pencil* calls it the elliptic norm axis and computes its j-invariant,
> (T + 27)(T + 3)³/T. *Fano Surfaces of Cubic Threefolds …* works with two 3-isogenous curves
> on the same pencil, of j-invariants (z + 27)(z + 3)³/z and (z + 27)(z + 243)³/z³; the
> intermediate Jacobians of its two cubics are isogenous to fifth powers of an elliptic curve,
> which is how Fano surfaces give cycles on E⁵. The parameters satisfy zT = 729, so the norm
> axis is the second of the two curves. Level three then runs through the series: the modular
> curves X₀(3) and X₀(6) in the resolvent paper, the towers of 3-isogenies in the
> Griffiths-group papers, and the level-three exceptional curves.

New (if not confirmed): keep only
> Elliptic curves enter through the intermediate Jacobians of the A₅-cubic pencil, which
> *Fano Surfaces of Cubic Threefolds …* shows are isogenous to fifth powers of an elliptic
> curve for its two cubics, and through the 3-isogenies used throughout the
> symmetric-fifth-power papers.

In either case delete the sentence on classical invariants of binary forms.

**E19. Delete "Degeneracy broken by a finer effect" (lines 80–85).** Its supported content is
in E15; the cut-spectrum sentence is already in E7.

**E20. New thread, after the carrier section (omissions 4–7).**

> ## Mechanisms Shared across Areas
>
> - **Reconstruction from pairwise data.** The continuation graph of a projective frame, the
>   forgetful-map graphs on M₀,ₙ(F), the weighted pair concurrences of the PG(2,13) code and the
>   aligned four-sets of a two-graph are small invariants from which the papers recover a field,
>   a plane or a switching class.
> - **Schur squares.** The codimension of one Schur square decides the transversal logical
>   group in *Exact Transversal Logical Groups of Quantum MDS–CSS Codes*; a strength-two trade
>   is a vector annihilating all quadratic coordinate products, and the cubic-phase codes are
>   built from such trades.
> - **Secant defects.** The chord-defect identity of the Clebsch-code paper is the single-arc
>   case of the identity in *Secant Defects with Prescribed Holes: Arcs, Caps, and Matching
>   Designs*.
> - **Stabilizer rigidity.** *Exact Transversal Logical Groups of Quantum MDS–CSS Codes* imports
>   the theorem of *Robust Local-Unitary Rigidity of Stabilizer AME States* to exclude
>   non-Clifford implementations.

**E21. Closing section (lines 87–93).**

Old:
> ## Method
>
> Across all areas the papers look for cheap witnesses: one local computation amplified by structure,
> a single invariant that decides a question, or a certificate checked in place of a search
> ([Examples of Cheap Witnesses](README.md#examples-of-cheap-witnesses)). Each paper separates prose
> proofs, cited inputs, Lean kernel checks, certificate-checked computations and trusted executions
> ([VERIFICATION.md](VERIFICATION.md)).

New:
> ## What the Threads Are For
>
> We follow these threads for the reasons the README gives. A shared object is a place to look
> for small but sufficient invariants and cheap witnesses, and for an exact account of which
> information can be discarded and which must be retained. A connection between two areas is a
> candidate for a mechanism that can be reused. Worked cases are in
> [Examples of Cheap Witnesses](README.md#examples-of-cheap-witnesses); the evidence behind each
> claim is described in [VERIFICATION.md](VERIFICATION.md).

**E22. Links.** At first mention, link each title to its ABSTRACTS.md anchor, as the README
does (for example
`[*Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus*](ABSTRACTS.md#reconstructing-the-clebsch-code-from-its-deep-hole-syndrome-locus)`).

### Verdict

**Publish after edits.** The first section is accurate and worth publishing; no claim on the
page is false. The edits that matter before publication are E1 (voice and removal of the
untrue disclaimer), E4–E5 and E8 (missing hypotheses and attribution), E14–E15 (the
ten-oscillator labels and the binary-eigenvector converse), E17 (the twelve-point sentence and
the Galois sentence) and E19 (the degeneracy section). Section 7 supersedes E1, E11, E14–E19
and E21 with versions that state the pencil identity plainly, place the golden sheets
correctly, and separate identities from themes; apply the section 7 versions.

## 7. Revision after the C1421 scoping report

`notes/C1421/scoping-report.md` (commit dc7833127) was read after the cold read, in bounded
passages (its summary items 1–2, check 3, and §3.3). How its findings sit against sections 2–6:

1. **Same pencil, exactly.** Agrees with rows 11–12 and with the independent calculation in
   omission 1. The scoping report's normalization is Q = c_S, P + tQ = s + t·c_S,
   X_h = h·s + 3c_S, t = 3/h. My z = 9/t² and zT = 729 are the same statement (z = h²,
   T = 81t²), and its check J(729/z) = J₁(z) is the j-invariant comparison of omission 1. The
   condition on E18 is therefore met. The chordal members 5s ± 3√5·c are the fibre h² = 5,
   that is T = 729/5, which is also where the Sym⁵ root curve degenerates (its d = z − 5).
2. **Golden sheets.** THREADS.md does not say the golden sheets are the chordal members, but
   it lists "a choice of √5" for the golden eigenspaces and "golden sheets" for the gluing
   packet in one list under one heading, and a reader will equate them. They are different
   double covers. The golden pair of sheets is the sign cover r² = T, split by the signed
   parameter t (`cubic-gluing-resolvent` abstract), and the sign of t is the sign of the
   two-graph: the outer coset fixes P and negates Q = c_S (same paper, §"The result"). That is
   the S ↔ −S of the 𝔽₄ bullet, not the choice of √5. The chordal pair is one fibre of this
   cover, over h² = 5, where the two signs are ±√5. The reading of the two sheets as the two
   𝔽₄-structures on the mod-2 module is the scoping report's and is not printed in a paper; the
   page can state the sign-of-t form, which is.
3. **Ten oscillators are the ten nodes of the Segre cubic.** Classical once said: the nodes of
   Σx³ = 0 on sum zero are the ten vectors with three entries +1 and three −1, up to sign,
   which are the rows of B in `conference-noise-metastability`. Row 17 is revised. The paper
   itself does not mention the Segre cubic, so the page must mark this as a classical
   identification, not as that paper's result. The link is static: it identifies the index
   set, and says nothing about the dynamics.
4. **Themes.** The scoping report's judgement that conference matrices beyond order six, arcs,
   exceptional fields and degeneracy selection are thematic matches overreach items 3–5. Its
   statement that the 𝔽₈ of `q13-passant-code` has no verified link to the carrier means the
   𝔽₈ bullet must leave the list of Galois actions on the carrier and go under themes.

The page should therefore have two parts with different leads: identities on the carrier, and
themes. Replacement edits follow; they supersede the same-numbered edits of section 6.

**E1′. Opening paragraph.** As E1, with the last two sentences replaced:

> … The README groups the papers by area; here we follow the objects and mechanisms that cross
> the areas. The first three sections record identities: each is proved in the papers named,
> follows from them by a comparison of coordinates, or is classical and marked as such. The
> last section records themes, resemblances between papers that no theorem yet joins.

**E11′. The pencil, stated once and plainly.** Replace the cubic-threefold and Sym⁵
sub-bullets (lines 27–33) by:

> - The cubic-threefold papers and the symmetric-fifth-power papers work on this same pencil.
>   Because the invariant cubics span only two dimensions, each paper's family is the pencil in
>   another parameter. *The Discriminant Resolvent of the A₅-Cubic Pencil* and *Integral
>   Divisor Products on the Nonstandard A₅-Invariant Cubic Pencil* write it as s + t·c;
>   *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth
>   Power of an Elliptic Curve* and the papers that follow it write it as h·s + 3c, so t = 3/h.
>   The chordal members are the two members with h² = 5.
>   - The first two study the smooth complex members: their intermediate Jacobians, gluing
>     packets and universal CH₀-triviality.
>   - The Sym⁵ papers build cycles on E⁵ from the Fano surfaces of lines of members of the
>     pencil.

**E14′. Oscillators bullet.** Replace lines 40–43 by:

> - **Oscillators.** Both systems of *Noise Chooses Six States: Barrierless Switching of Ten
>   Kuramoto Oscillators* are indexed by this carrier. Its six oscillators are coupled by S.
>   Its ten oscillators are indexed by the ten splittings of the six points into two triples,
>   which are classically the ten nodes of the Segre cubic, and the six states that noise
>   selects correspond to the six points. The symmetry of the ten-oscillator system is S₆, not
>   A₅, and the identification concerns the index set only, not the dynamics.

**E16′. Galois section.** As E16, with the lead "In three places, all on the six-point
carrier, the information that the data cannot fix is a Galois or Frobenius orbit, and two
different square roots are involved:", the 𝔽₈ bullet removed (it moves to E17′), and the last
bullet replaced by:

> - the five-sheet gluing packet of the pencil consists of three rational sheets and two golden
>   ones. The golden pair is the sign cover r² = T, split by the sign of t, and the sign of t
>   is the sign of the two-graph, S ↔ −S: the same sign as in the previous item, and not the
>   choice of √5. The two chordal cubics are the single fibre of this cover over h² = 5
>   (*The Discriminant Resolvent of the A₅-Cubic Pencil*; *Chordal and Conference Cubics*).

**E15′, E17′, E19′. One themes section** replacing "Conference matrices and two-graphs beyond
order six", "Exceptional small fields" and "Degeneracy broken by a finer effect". The proved
𝔽₁₁ paragraph of E17 (conic-filling six-arcs; the twelve points) stays among the identities,
as a bullet of the carrier section headed "**The field of eleven elements.**".

> ## Recurring Themes
>
> The following patterns recur across the papers. They are resemblances, not identities: no
> theorem in the portfolio joins the instances.
>
> - **Conference matrices beyond order six.** A symmetric conference matrix of order n has
>   eigenvalues ±√(n−1), and an eigenvector with entries ±1 forces √(n−1) to be an integer. At
>   order six no such eigenvector exists; at order ten *Noise Chooses Six States* finds six.
>   That paper also notes that the order-six and order-ten Paley signings give zero-energy
>   jammed states of the social-balance energy of Marvel, Strogatz and Kleinberg.
> - **Hidden fields in reconstruction.** In *Reconstructing PG(2,13), Its Conic, and Polarity
>   from the Minimum Words of a Binary Conic Code* the binary relation algebra acts on the code
>   through 𝔽₈, with a labelling fixed only up to Frobenius. This resembles the 𝔽₄ of the
>   six-point carrier; we know no link between the two.
> - **Small fields.** The series uses 𝔽₅, 𝔽₇, 𝔽₁₁ and 𝔽₁₃: the six-point action, the two
>   quadratic trades B₃/𝔽₇ and H₃/𝔽₁₁ of *Quadratic Trade Rigidity and Cubic Orientation in
>   Conic Matching Quotients*, the Clebsch code, and the passant-line code. Only for 𝔽₁₁ do the
>   papers prove that the field is forced.
> - **Arcs.** Six-arcs, eight-arcs and complete arcs appear in the Clebsch-code paper, in
>   *Frobenius-Equivariant Pair Extension and Robust Repair of Eight-Arcs* and in the
>   secant-defect papers. Apart from the Clebsch hexagon and the chord-defect identity named
>   above, these share a subject and not an object.
> - **Selection among equal minima.** In *Noise Chooses Six States* weak noise selects six
>   states from a connected set of minimum-energy configurations because their flat basins
>   outweigh the narrow arcs. It is the one instance in the portfolio so far.

If the Galois sentence of E17 is kept, it belongs under "Small fields", ending "The papers do
not use this theorem."

**E18′. Elliptic curves.** Use the "if confirmed" text of E18, with "The parameters satisfy
zT = 729" kept and one sentence added: "The papers of the two series do not yet cite each other
for this." Place it among the identities.

**E21′. Close.** As E21.

Resulting order of the page: opening; The Six-Point Icosahedral Carrier (conference matrix,
pencil, codes, the field of eleven elements, oscillators); Residual Information as a Galois
Action; Elliptic Curves and Level Three; Mechanisms Shared across Areas (E20); Recurring
Themes; What the Threads Are For.

Caveat on evidence. Items 1 and 3 of this section are immediate from the papers plus classical
facts, and I rechecked the coordinate algebra by hand. The 𝔽₄-structure reading of the golden
sheets, and the statement that the order-six oscillator matrix has the two-graph of S, rest on
the scoping report's checks, which I did not rerun; the proposed page text avoids the first and
uses the second only as "coupled by S", which the oscillator paper's own description of its
six-oscillator couplings should be checked against before publication.

### Observations outside the page

1. `papers/clebsch-cubic-phase/sections/04-shadow.tex` cites the chordal paper under its former
   title ("Chordal and Conference Cubics: Reconstruction and a Residual C₂-Torsor").
2. The README portfolio map has the edge "related icosahedral pencil" running from the
   integral-Hodge node (IH) to the Sym⁵ node (SB). The pencil belongs to the A₅ node; the edge
   source looks wrong.
3. The cubic-threefold and Sym⁵ series do not cite each other in the passages searched, although
   they use the same pencil and, by the calculation in omission 1, the same elliptic curves.
