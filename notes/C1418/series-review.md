# C1418: medium-depth review of the Clebsch series papers I–IV

Date: 2026-12-09. Read-only review; no file under `papers/` was edited. Scope: abstract, introduction,
every theorem statement and the headline proofs of

- `clebsch-rigidity` (main `clebsch_rigidity.tex` and `clebsch_rigidity_computational_companion.tex`),
- `clebsch-factorization` (`clebsch_factorization.tex`),
- `clebsch-passages` (`clebsch_passages.tex` and `sections/*.tex`),
- `q13-passant-code` (`passant_code_q13.tex`),

with the README and verification guide of each. The six failure modes checked are those of the
cold referee report on `chordal-conference-reconstruction` (notes/C1414/cold-referee-report.md §1–2,
notes/C1418/revision-plan.md §1): (1) formal thinness, (2) overstated verbs, (3) missed classical
identifications and field-specific constants, (4) dependence on companions, (5) trust-boundary
inconsistency, (6) style-guide defects with substance.

`clebsch-rigidity` and `clebsch-factorization` were read by two Opus sub-agents with the same brief;
`clebsch-passages` and `q13-passant-code` were read directly. Line numbers refer to the current TeX
sources. Throwaway check scripts (planning evidence only, not paper evidence) are in the session
scratchpad; each check is described well enough to redo.

## Checks run

| Paper                   | Check                                                                                         | Outcome                                                                                                      |
|-------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| `clebsch-rigidity`      | PGL₂(11)-orbit of the displayed arc A; uncovered locus of each                                 | 22 distinct six-arcs, all with U = C(F₁₁)                                                                    |
| `clebsch-rigidity`      | B² = 5I; det(B + diag x); support cubic C in the pencil s + tC at p = 11, 19                 | C equals the conference cubic c of `chordal-conference-reconstruction`; chordal members √5·s ± 3C            |
| `clebsch-rigidity`      | project e₀..e₅ onto the ±√5 eigenspaces of B over F₁₁                                         | a six-arc with 10 Brianchon points whose uncovered locus is the isotropic conic of the restricted form       |
| `clebsch-factorization` | rebuild B3/F₇, H3/F₁₁ orbits; compare μ₃ on the conic with classical SL₂ cubic invariants      | top part of μ₃ is λ·(catalecticant) at q = 7 and λ·J₃ = ((f,f)₄,f)₈ of binary octics at q = 11, exactly       |
| `clebsch-passages`      | Wigner (6 6 6; 0 0 0)² and the factorization of −784000/1247103                               | 400/46189 (46189 = 11·13·17·19); quotient 1960/27, as printed                                                |
| `q13-passant-code`      | minimal polynomial of 2cos(2π/7) mod 2                                                        | x³ + x² − 2x − 1 ≡ t³ + t² + 1, the paper's "hidden cubic"                                                   |
| `q13-passant-code`      | ρ-values as torus cos² values in F₁₃                                                          | inconclusive (only {1,3,9,12} arise this way); not used below                                                 |

---

## 1. `clebsch-rigidity` — *Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus*

**(1) Formal thinness.**
- Major. `thm:rigidity` (l.140; proof l.646–672) is a half-page argument: |U| = 22 − c(A) from the chord-defect
  identity, c ≤ 10 (Dye), and "a conic holds at most 12 uncovered points". The classification step is Dye's
  equality theorem. The surrounding apparatus (three Lean repositories, a claim map, a breadth-first orbit
  certificate for the classical A₅ orbit decomposition in `prop:a5-point-orbits`, l.946) is far larger than
  the theorem. Fix: present it as a short characterization with the concurrence spectrum and window; move
  certificate prose out of the body.
- Minor. `cor:conference-cubic-geometry` (l.1448): End(L⁻) = ℤ[B] = ℤ[√5] is immediate from B² = 5I and Schur;
  the "conductor at two" remark (l.1815) is unused. Fix: one sentence.
- Minor. `prop:decoding-oracle`, `cor:named-variety`, `prop:deep-hole-orbit` (l.921–1140) are routine once the conic
  is identified. Fix: merge into one proposition.

**(2) Overstated verbs.**
- Major. Title, abstract (l.47–50) and l.156 say the syndrome locus "reconstructs the six-column realization".
  The PGL₂(11)-orbit of A contains 22 distinct arcs with the same locus C(F₁₁) (checked); since any conic is
  projectively standard, "U lies on a conic" is a recognition property. Fix: retitle "Recognizing" or
  "Characterizing"; state the 22-to-1 fibre.
- Major. Abstract l.55, `thm:conference-two-graphs` (l.1399), l.218–221 ("intrinsic recovery"): the conference
  pair {[B], [−B]} is built from the A₅-action on the twelve conic points, and once A₅ ≅ PSL₂(5) acts on six
  points the pair is forced by representation theory. This is the same defect as the referee's M3 on
  `chordal-conference-reconstruction`. Fix: "A₅ on the six axes determines the Paley switching pair; the support
  cubic is its triangle-product cubic".
- Minor. `cor:decoder-brianchon` (l.1278): secant-index-three directions are Brianchon points by definition, so
  "the decoder reconstructs" is tautological. Fix: "the decoder multiplicities are the Brianchon incidences".

**(3) Missed classical identifications.**
- Major. The Segre cubic and the A₅ cubic pencil are absent ("Segre" occurs only as Segre's tangent method,
  l.695). The support cubic C is exactly the conference cubic c of `chordal-conference-reconstruction` in the same
  normalization; with s = Σx³ it spans the A₅-invariant cubics, and the chordal members are √5·s ± 3C (checked at
  p = 11, 19). Fix: one paragraph after `thm:conference-two-graphs` naming the pencil, citing Pinardin–Zhang
  (6.3)–(6.4) and Hunt/Dolgachev.
- Major. The Clebsch hexagon is the six icosahedral five-fold axes: projecting e₀..e₅ onto either ±√5 eigenspace of B
  gives the hexagon, with Gram matrix ∝ I + B/√5 (equiangular, cos² = 1/5), and its conic is the absolute conic
  (checked over F₁₁). The paper says "six axes" (l.1385) but never links B to the hexagon, so its two halves are
  one object presented twice. That the 10 Brianchon points are the three-fold axes and the 15 triangle vertices the
  two-fold axes is plausible from orbit sizes but unverified. Fix: state the identification; `prop:clebsch-normal-form`,
  the polarity S and `prop:a5-point-orbits` become corollaries of icosahedral geometry.
- Minor. The Clebsch diagonal surface is cited (l.192, l.1697) but the classical description as the blow-up of P² at
  this hexagon, with the Brianchon points giving the ten Eckardt points (Dolgachev, *Classical Algebraic Geometry* §9.5;
  unverified here), is not stated. Fix: one sentence.
- Minor. Constants: t = 8 (l.1876) is φ = (1+√5)/2 with √5 = 4 in F₁₁. In F₁₁ also φ = 2√5, which holds only at
  p = 11; so `chordal-conference-reconstruction`'s "8 = 2√5" and this paper's "8 = φ" are the same residue for two
  different reasons. The norms −5 and −9 (l.330–333) are explained as √5 and 3 shadows.
- Minor. Stated at q = 11 but general: `thm:rigidity` extends to every odd q ≥ 11 (for q ≥ 13 the lower bound
  |U| ≥ q² − 14q + 45 exceeds max(q+1, 2q−10); hand-checked). Fix: state it for all odd q ≥ 11.

**(4) Self-containment.** Minor only. Main theorems do not use companions. Remarks delegate the q = 9 exclusion
(l.761–773) and the classification through k = 8 (l.784) to the computational companion, whose q = 9 proof is a short
human argument (companion l.338–406); absorbing it would make "q = 11 is the only order" a main-paper theorem. The intro
(l.222–227) and the companion abstract bundle the unrelated q = 13 passant-code theorem; move it to the coda.

**(5) Trust boundary.**
- Major. Abstract l.63 says rigidity is proved "from a universal chord-defect identity and a partial-cover bound", but
  l.581–585 says the partial-cover bound is not used; the proof uses the line bound and Dye's classification.
  Fix: name the line bound and Dye's equality theorem in the abstract.
- Minor. README l.10–14 says nearest-codeword data "reconstruct" the code; the manuscript abstract says "recognition
  invariant". README says "The paper proves" (style guide: "We prove"). Fix: sync the lede.
- Minor. Semantic labels mislead: Theorem "Universal chord defect" is `lem:chord-defect`; Theorem "Conic-filling window" is
  `cor:conic-filling-window`. Fix: rename in step with the manifest.
- No proved-versus-delegated contradiction for the singular-locus claim (Gröbner over ℚ in text; Lean for
  char ≠ 2, 3, 5).

**(6) Style.** "load-bearing" at l.1856 and l.1872 (banned phrase). Process residue: "original computational form"
(l.226), "reads no later-paper artifact" (l.1898), companion abstract "preserves the original q=13 computations". The
proof of `prop:a5-point-orbits` (l.966–1006) is interrupted by Lean terminal names and checker filenames. The theorem is
early (page 2); ordinals appear only in the coda.

**Verdict: needs light-to-moderate repair** (framing, not mathematics). The checked mathematics is correct.
**Strongest contribution:** containment of the deep-hole locus in any conic, even a degenerate one, forces the Clebsch
hexagon at q = 11, from an elementary chord-defect identity and a line bound, together with the field-uniform
concurrence spectrum {0,1,2,3,4,6,10} and the conic-filling window 2k − 3 ≤ q ≤ (k(k−1)+3)/3.
**Upgrade in reach:** rebuild around B — hexagon = images of e_a in P(W_{±√5}(B)), U = isotropic conic, pencil
⟨s, C⟩ with chordal pair √5·s ± 3C — and state rigidity for all odd q ≥ 11. One characteristic-free object then
explains φ, √5, the norms −5 and −9 and t = 8.

---

## 2. `clebsch-factorization` — *Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients*

**(1) Formal thinness.**
- Major. `thm:factorization-recovery` clauses (iii)–(v) are lighter than presented: (iii) restates that the trade
  space is one-dimensional (a ±1 vector annihilating L^{∘2} is ±ε; `thm:balanced-cubic`(i), l.1811–1817); (iv)
  follows from the generic `lem:hyperplane-square` plus the sheet-sign definition of μ_j; (v) is the standard
  Gorenstein property of self-associated points with h-vector (1,n,n,1), which the paper concedes is the zero-defect
  case of Rodríguez-Pajares–Ruano–Salizzoni (l.1978–1987). Fix: state (i) and (vi) as the theorem; demote (iii)–(v)
  to a corollary.
- Minor. Clause (i), the all-q exclusion via `lem:uniform-sheet-exclusion`, is substantive; but once the sheet size is
  q, the q ∈ {5, 7, 11} outcome is Galois's theorem on index-q subgroups of PSL₂(q), never named (proof goes through
  Dickson/Giudici, l.956–970). Fix: name Galois.
- Major (apparatus). Appendices B–F (about 800 lines: profiles, modular depth, arithmetic splitting, the relative-cubic
  Tate plane) are computer-assisted H3 refinements that the appendix guide (l.2118–2130) says the main theorem does not
  need; they roughly double the paper. Fix: cut or move to a supplement.

**(2) Overstated verbs.**
- Major. "Cubic orientation" / "orients the recovered sheets" (abstract l.48–49; l.80, 87–90, 1794, 2047–2048). μ₃ is
  defined with the sheet sign, so swapping sheets negates it tautologically; without an external reference cubic it
  orients nothing. Fix: "the first nonzero signed moment is a cubic anti-invariant", or make the orientation real by
  comparing with the classical invariant J₃ (upgrade below).
- Minor. "Reconstruct/recover the sheets": the sheets are the PSL₂(q)-orbits and the trade line's level sets are those
  orbits (`thm:balanced-orbit-completeness`). Fix: "the level sets of the trade are the sheets". Title "Rigidity" and
  README "restores the faithfulness" name a classification; say "classification".

**(3) Missed classical identifications.**
- Major. μ₃ is never identified. Restricted to the conic, its top-harmonic part is exactly a scalar multiple of the
  classical SL₂ cubic invariant: the catalecticant (Hankel determinant) of binary quartics at q = 7 and
  J₃ = ((f,f)₄,f)₈ of binary octics at q = 11 (checked by exact pairing). With the apolar quadratic invariant
  I₂ (which the paper shows equals its second-moment form B), μ₃ = λ·J₃ − 3c·I₂·r. So the cubic is
  characteristic-free and SL₂-invariant up to a determinant twist, not merely PSL₂(q)-invariant. This is the bridge to
  `chordal-conference-reconstruction`, whose "Hankel cubic" in `prop:paper-ii-placement` is the catalecticant, that
  is, the secant cubic of the rational normal quartic. The sub-agent reports that its projection to the A₅-module V₅
  is a chordal member √5·s ± 3c; that last step was not re-derived here. The paper never mentions the Segre cubic,
  the catalecticant or the conference cubic. Fix: add a proposition μ₃ = λJ₃ + κI₂r with classical citations.
- Minor. The sheets are the exceptional 2-transitive actions (PSL₂(7) on the Fano plane's 7 points; PSL₂(11) on the
  11 points of the Paley 2-(11,5,2) biplane); `rem:paley-carrier` (l.1110) gives the incidence without naming either
  design. The isomorphism P₀/S ≅ Sym^{q−3} in `prop:modular-sheet-mechanism` is likely the heart of the
  defining-characteristic permutation module (Mortimer 1980; from memory, unverified). Fix: name and cite.
- Minor. "Clebsch-related H3/F₁₁ case" (l.81) is never explained. Fix: explain or drop.
- Not missed: stabilizers and one-factorizations are credited (Edge, Dye, Cameron–Korchmáros, Han). The edge constant c
  with c² = 1/4 is ±1/2, not a magic constant; no √5 occurs in the main text.

**(4) Self-containment.** None found in the main theorem. `RuddRigidity2026` is cited only in Appendix B (l.2636) as a
comparison; it lacks a DOI in the bibliography although the README has one (zenodo 21652792).

**(5) Trust boundary.** Minor. verification/README.md lists the classical inputs as "Edge, Dye, the Atlas, and Giudici";
the manuscript also imports Faber, Doty–Henke, Steinberg, Braun–Nebe and McDowell–Wildon (l.1197, 2163, 3516–3521).
The manuscript prints terminal counts (l.3491, l.3529). Appendix B's "exact finite input" (l.2628) is consistent with
"App. G supplies no logical premise" (l.221) only because Appendix B is outside the main theorem; say so. Gate names
agree across all three documents.

**(6) Style.** Programme ordinal in a gate name: `ClebschPaperIIStructural` (l.3484) and README "Paper-II-structural".
Process residue: "Historical radial coordinates" (l.1333), "Here is the promised derivation" (l.1046), repeated
defensive novelty prose (l.97–100, 151–157, 398–420). About 100 hard-coded `\tag{}` displays. Notation overload: c is
the cocycle, edge constant and radial constant; ε is the augmentation and the sheet sign; H is PSL₂, A₅ (l.1287) and
H_±; K is a stabilizer, A₄ and the field; the conic is XZ − Y² in the body but x² + y² + z² in Appendix B. The
theorem is early (l.122) and the reading map is good.

**Verdict: needs light-to-moderate repair.** Mathematics checked is correct; the all-field classification is real.
**Strongest contribution:** among all odd q, the only perfect-matching orbits on P¹(F_q) whose conic-quotient
evaluation code has a one-dimensional two-valued quadratic trade are B3/F₇ and H3/F₁₁, by a uniform
defining-characteristic argument with no field census, with the matching hypothesis shown sharp.
**Upgrade in reach:** prove μ₃ = λ·J₃(f) − 3c·I₂(f)·r. It is cheap given the existing apolar identification of B,
makes the cubic canonical and characteristic-free, gives "orientation" a real meaning (sign relative to J₃), and ties
the paper to the catalecticant/chordal cubic of `chordal-conference-reconstruction`.

---

## 3. `clebsch-passages` — *The Clebsch Cubic: Hitchin's Icosahedral Double Cover and Conference-Matrix Rigidity*

**(1) Formal thinness.**
- Major. `thm:marked-sheet-comparison` (Proposition, 01-introduction.tex l.178–218). Once `thm:arithmetic-main` gives
  ι_t*J₀ = 16σ₃² and z² = 5J₀, the pulled-back cover is z² = 80σ₃², so B₊ ⊔ B₋ with z = ±4√5σ₃ is immediate. The
  second paragraph ("equip B₊ with (C_𝔪, Z_𝔪) and B₋ with its deck-opposite pair") is a convention, not an assertion;
  the text concedes the component "is not asserted to determine 𝔪". This is the `chordal-conference-reconstruction`
  pattern in miniature: a marking datum 𝔪 (ordering, chart lift, outer labels, Petersen labels) wrapped around a
  two-element sign choice. Fix: reduce to a remark after the main theorem: "over E the cover splits as z = ±4√5σ₃;
  fixing a labelling of the six axes, deck exchange negates the conference matrix and its triangle cubic".
- Minor. "Forces n = 6" in `thm:triangle-pfaffian-recognition` (05-conference-operator.tex l.318–353; abstract) is a
  degree count (Pf of an n×n matrix of linear forms has degree n/2). The real content is A² = λI from translation
  invariance, which is short and genuine. Fix: say "a cubic Pfaffian needs n = 6; proportionality then forces
  A² = λI".
- Minor. `thm:harmonic-main` (05-harmonic-realization.tex l.59): the cubic A₅-invariants on the four-dimensional module
  form one line, so the restriction is forced to be a multiple of σ₃; the content is the scalar
  −784000/1247103 = −(400/46189)(1960/27) (checked). The paper's factorization of the constant is good; the
  "source–shadow–return" and "harmonic return" vocabulary inflates it. Fix: present as an exact constant computation.

**(2) Overstated verbs.**
- Minor. "Recover the conference switching class" (`thm:operator-shadows`(1), l.198) is the classical pentagon normal
  form, correctly reproved; "recovers" is fine there but should say "gives".
- None found for `thm:aligned-faithfulness` (l.797): the aligned four-set family is strictly less data than the
  two-graph, and seven is shown sharp; "reconstructs" is earned. Same for `thm:balanced-exchange-rigidity`.
- Minor. The title's "Conference-Matrix Rigidity" refers to `thm:conference-equality-rigidity`, a local Jacobian-rank
  statement (rank 14, kernel the scaling line). Accurate, but the title would better name the Pfaffian recognition.

**(3) Classical identifications.** Largely done well: Segre cubic, Joubert coordinates, diagonal Clebsch surface and the
Segre–Igusa polar map are identified with citations to Howard–Millson–Snowden–Vakil (`thm:operator-shadows`(3)–(4));
Hitchin, Mukai–Umemura and Dye are credited; the Gaunt factor is separated from the restriction scalar.
- Minor. The projectors P_{T,±} = (I ± C_T/√5)/2 (l.208) are the golden eigenspace projectors that
  `chordal-conference-reconstruction` uses for its cross-frame determinants and that `clebsch-rigidity` uses
  (unknowingly) for the hexagon. The constants 4√5, 10√5 and −8000 = −20³ are all normalizations of this one √5.
  Fix: one remark naming the shared operator and its constants.
- Minor. The six axes I_t over ℚ(√5) reduce, at a prime above 11, to the Clebsch hexagon of `clebsch-rigidity`
  (04-arithmetic-specialization.tex l.58 notes the six-arc survives reduction; `prop:spinor-specialization` works at
  F₁₁). Neither paper says so. Fix: state it once (this paper, char 0, is the natural home).
- Minor. The spinor class [2] of the exchanger R (`prop:spinor-specialization`) is stated for every finite field with
  √5; good, not field-specific.

**(4) Self-containment.** None found. No `Rudd*` citation occurs in sections 01–08; companions appear only in the coda.

**(5) Trust boundary.**
- Minor. The verification section (08-verification.tex) gives no trust status for `thm:triangle-pfaffian-recognition`
  in general n, `thm:conference-equality-rigidity` (rank-14 Jacobian via the reduced table) or
  `prop:nonsingular-complementary-minors`. They appear to be human proofs; say so. The Lean gate
  `FourShadowRecognition` is named in the paper but not by that name in verification/README.md ("four-shadow
  recognition gate", l.206); align.
- Minor. The README has no statement of formal coverage at all (three Lean gates in the paper); ARTIFACT.md carries it.
  The README lede is not "We prove" and is not identical in substance to the abstract (it omits the harmonic constant,
  adds "a discriminant rather than a fitted constant").

**(6) Style.**
- Minor. Process residue: "now prove" (08-verification.tex), "The human six-arc proof", "Its independent replay".
- Minor. Notation overload around one sign: marking datum 𝔪, chart lift, outer labels, Petersen labels, coherent outer
  family, determinant-line orientations, "source–shadow–return". The intro figure is a diagram of conventions.
- Minor. The coda programme map (09-programme-coda.tex) describes `chordal-conference-reconstruction`'s "marked
  transports and returns" and "common-carrier reconstruction". This becomes stale under the C1418 revision plan; update
  the codas of all five papers together.
- The main theorem is on page 2 and the first-pass route is good.

**Verdict: needs light repair** (one proposition to demote, vocabulary to thin, trust statuses to complete). The
arithmetic cover theorem, the Pfaffian recognition, the exchange-spectrum characterization and aligned-design
faithfulness are genuine and correctly framed.
**Strongest contribution:** the function field of Hitchin's icosahedral incidence cover is ℚ(P(H))(√(5J₀)), with the
twist 5 read off a single complete fibre over [xyz]; secondarily, aligned four-sets determine every two-graph on at
least seven points up to complement, sharply, kernel-checked.
**Upgrade in reach:** collapse the marking apparatus to one sentence and add a remark identifying C, its golden
projectors and the triangle cubic Z with the hexagon of `clebsch-rigidity` (mod 11) and the conference cubic of
`chordal-conference-reconstruction`, making this paper the series' characteristic-zero home for the six-axis carrier.

---

## 4. `q13-passant-code` — *Reconstructing PG(2,13), Its Conic, and Polarity from the Minimum Words of a Binary Conic Code*

**(1) Formal thinness.**
- Minor. The second half of `thm:main` (l.106–131) — Sylow-13 subgroups and involutions recover the plane, conic and
  polarity — is the classical dictionary PGL₂(q) ≅ SO₃(q) acting on P(𝔰𝔩₂), as §5 (l.840–904) itself shows and
  Tranchida is cited for. "Exact arity two" rests on unary statistics being constant, which is transitivity. The real
  content is d = 12, the four 91-orbits of 364 minimum words, the pair-count separation of the six scheme relations,
  Aut(H) = PGL(2,13), and the 𝔽₈ structure. Fix: lead with those; present the plane recovery as the classical
  consequence it is.

**(2) Overstated verbs.**
- Minor. "Reconstructing PG(2,13)" in the title is earned only up to the classical step above; the data (the unlabelled
  minimum-support hypergraph) genuinely lacks coordinates, so this is not the `chordal-conference-reconstruction`
  defect. Fix: optional retitle, e.g. "Minimum Words of the q = 13 Passant Code Determine Its Conic Plane".

**(3) Missed classical identifications.**
- Major (cheap). The "hidden field" 𝔽₈ and the cubic t³ + t² + 1 (`prop:hidden-field`, l.723–747) are unexplained
  at the characteristic-free level. t³ + t² + 1 is the reduction mod 2 of x³ + x² − 2x − 1, the minimal polynomial of
  2cos(2π/7) (checked). Here 7 = (q+1)/2 is the odd part of the nonsplit torus, the three Madison–Wu constituents are
  the reductions of the three degree-12 cuspidal characters of PSL(2,13), whose values lie in ℚ(ζ₇)⁺, and 2 has order
  3 mod 7, so it is inert there with residue field 𝔽₈. Fix: one remark; it explains why the field is 𝔽₈ and predicts
  the field for other q.
- Minor. The relation labels ρ ∈ {0,1,3,9,10,12} ⊂ F₁₃ (l.562–576) are field-specific names for a characteristic-free
  invariant; a quick attempt to match them to torus cos² values was inconclusive. Fix: give a q-independent description
  if one exists.
- Minor. Restriction to q = 13 is stated (abstract l.63); a remark on which steps are uniform in q (the elliptic scheme,
  the plane dictionary, the 𝔽₂(ζ_{(q+1)/2})⁺ structure) would help.

**(4) Self-containment.** None found. README notes provenance from the `clebsch-rigidity` computational companion and
says it is not needed.

**(5) Trust boundary.** Consistent: the trust table (l.940–990) separates human, certificate, Lean-kernel and
Lean-native ("Lean native evaluation" for the minimum layer) modes, and l.1025–1031 explains native evaluation. Minor:
verification/README.md l.26–30 speaks of "old" terminals "retained" alongside "theorem-facing" ones.

**(6) Style.**
- Minor. Programme ordinal in the body: `make check` "ends with Paper-IV q=13 evidence: PASS" (l.~927). Fix: rename the
  pass line.
- Minor. Process residue: "The earlier clique and syndrome programs remain", "retain their original exact replays"
  (l.917–919); README "replacing the corresponding subset and syndrome searches"; README "The paper proves".

**Verdict: sound and well-framed, light repair.**
**Strongest contribution:** a proof that the q = 13 passant code is [78,36,12]₂ with exactly 364 minimum words in four
PGL(2,13)-orbits, each spanning, whose weighted pair concurrences determine the elliptic scheme and Aut = PGL(2,13).
**Upgrade in reach:** the ζ₇ / cuspidal-character explanation of 𝔽₈ (one remark), and a statement of which steps
hold for all q.

---

## 5. Cross-series findings

1. **One six-axis carrier appears four times without being identified.** The six icosahedral axes I_t over ℚ(√5)
   (`clebsch-passages`), their conference matrix C with C² = 5I and triangle cubic Z, the Clebsch hexagon over F₁₁ with
   Paley matrix B and support cubic C (`clebsch-rigidity`), and the six frame points with conference cubic c_B
   (`chordal-conference-reconstruction`) are one object; `clebsch-rigidity`'s hexagon is the reduction of I_t at a prime
   above 11. State it once, in characteristic zero (natural home: `clebsch-passages`), and cite it from the others.
2. **The Segre cubic.** `clebsch-passages` identifies it as the target of the six signed Joubert coordinates
   (Σz = Σz³ = 0); `chordal-conference-reconstruction` needs it as the τ-fixed member s = Σx³ of the A₅ pencil;
   `clebsch-rigidity` and `clebsch-factorization` never mention it. In `clebsch-passages` the Segre cubic lives on the
   coordinates of the six outer translates (the outer-automorphism-dual six-set); in the pencil it lives on the same
   augmentation module. How the two occurrences correspond under the outer automorphism of S₆ is not stated anywhere
   and should be checked before either paper asserts it.
3. **One golden operator.** P_± = (I ± C/√5)/2 appears in `clebsch-passages` (`thm:operator-shadows`,
   `thm:balanced-exchange-rigidity`), in `chordal-conference-reconstruction` (W_{±√5}, cross-frame determinants, the
   lattice operator φ_B), and implicitly in `clebsch-rigidity` (the hexagon is the image of the frame in W_{±√5}).
   Constants 4√5, 10√5, −8000 = −20³, "8 = 2√5" and α² = 20 are normalizations of the same √5.
4. **The F₁₁ constant 8 is overloaded.** In F₁₁, 8 = φ (`clebsch-rigidity`, l.1876) and 8 = 2√5
   (`chordal-conference-reconstruction`); φ = 2√5 holds only at p = 11. Write every constant in characteristic-free
   form (φ, √5) and state the F₁₁ value once.
5. **The catalecticant link.** `clebsch-factorization`'s μ₃ has top part the catalecticant (q = 7) / J₃ of octics
   (q = 11); `chordal-conference-reconstruction`'s Hankel cubic is the catalecticant, a chordal member of the pencil.
   With finding 2 this places the cubics of all four geometric papers in one classical picture: Segre cubic, conference
   cubic, chordal (catalecticant) pair, Clebsch diagonal surface as hyperplane section.
6. **Duplicated two-graph identity.** The closed-walk count tr(A⁴) = … + 8Σw(K) behind
   `thm:balanced-exchange-rigidity` (`clebsch-passages`, l.695) and `chordal-conference-reconstruction`'s
   `lem:six-point-alignment-recognition` (16·#aligned = Σm²) are the same identity; the order-six "no aligned four-set"
   statement is proved in both. Prove it once (in `clebsch-passages`) and cite it.
7. **Verb inflation is series-wide.** Titles: "Reconstructing" (`clebsch-rigidity`, `q13-passant-code`), "Rigidity"
   (`clebsch-factorization`, `clebsch-passages`, the series title). Defects of the M3 type (assumed data contains the
   answer) occur in `clebsch-rigidity` (`thm:conference-two-graphs`) and `clebsch-factorization` ("orientation");
   `clebsch-passages`' aligned faithfulness and `q13-passant-code` earn their reconstruction verbs.
8. **Self-containment is good outside Paper V.** Papers I–IV keep companions in codas and remarks. The defect in
   `chordal-conference-reconstruction` is specific to it.
9. **Codas need a coordinated update.** Every coda's programme map describes `chordal-conference-reconstruction` as
   "marked transports and returns", "common-carrier reconstruction" and "a hidden twist"; under the C1418 revision plan
   these descriptions go stale. Update all five codas (and README series lists) in one pass after the revision lands.
10. **Notation across the series.** The conference matrix is B (`clebsch-rigidity`), C (`clebsch-passages`), S or B
    (`chordal-conference-reconstruction`); its triangle cubic is C (`clebsch-rigidity`, clashing with the conic C), Z
    (`clebsch-passages`), c_B (`chordal-conference-reconstruction`). Adopt one notation series-wide.
11. **Shared hygiene defects.** "load-bearing" (`clebsch-rigidity` l.1856, l.1872); ordinals in identifiers or body
    (`ClebschPaperIIStructural`; "Paper-IV q=13 evidence: PASS"); README ledes saying "The paper proves"
    (`clebsch-rigidity`, `q13-passant-code`); process residue ("original", "old", "earlier", "now") in three of four papers.

## Suggested priority

1. `clebsch-rigidity`: retitle/reverb, add the icosahedral-axes and Segre-pencil identifications, fix the abstract's
   trust sentence, remove "load-bearing".
2. `clebsch-factorization`: prove μ₃ = λJ₃ − 3cI₂r and replace "orientation"; demote clauses (iii)–(v).
3. `clebsch-passages`: demote `thm:marked-sheet-comparison` to a remark; add the shared-carrier remark.
4. `q13-passant-code`: the ζ₇ remark and hygiene fixes.
5. After `chordal-conference-reconstruction` is revised: one coordinated coda and notation pass across all five.
