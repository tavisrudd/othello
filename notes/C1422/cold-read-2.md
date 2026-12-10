# Cold referee report 2: icosahedral-cubic-pencil

Manuscript: `papers/icosahedral-cubic-pencil/icosahedral_cubic_pencil.tex`
("Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil", December 2026 build).
Read cold against `papers/style-guide.md` and journal norms. No earlier review was consulted.
Line numbers refer to the `.tex` source.

Severity key: **A** affects a stated theorem; **B** gap, unsupported side claim, or
misstatement of prior work; **C** cosmetic.

## 1. Summary and contribution

The paper studies the pencil `X_t = {s + t c = 0}` of `A_5`-invariant cubic threefolds
(`A_5` acting on `P^4` through its irreducible five-dimensional representation).

- **Theorem A** (`thm:pfaffian`). The space of `2.A_5`-equivariant skew `6x6` matrices of linear
  forms on `Sym^5 U` is two-dimensional; the Pfaffian map from its projectivization to the
  pencil is the explicit cubic map `t = 3ρ(ρ²+3)/(5−9ρ²)`, simply branched over the two chordal
  and the two five-cusp members; a smooth member has exactly three equivariant presentations,
  and none on any other six-dimensional representation. Valid in characteristic 0 or `p ≥ 7`.
- **Theorem B** (`thm:torsor`). For a smooth member in characteristic 0 the three presentations
  are the `A_5`-fixed points of the Abel–Jacobi torsor `J^(2)`, hence a torsor under `J^{A_5}`,
  which has order three and the Galois character of `ker φ̂` for the three-isogeny
  `φ: R_z → E_z` attached to the member (`z = 9/t²`, a Hauptmodul of `X_0(3)`). Over `Q(h)` the
  torsor class is `±κ_φ̂(P_2)` for an explicit section `P_2`.
- **Theorem C**. `J(X_t)` is `k`-isogenous to `R_z^5`; the Fermat cubic is the member `z = −3`
  and Klein's cubic the members `z = 5 ± 8√−11`, with uniqueness; a class-number-one CM table.

The existence half of Theorem A answers an expectation of Ballard–Duncan–Zhang
(Rem. 5.6 there) and yields their second route to `A_5`-unirationality. The conceptual content
is Theorem B(i)–(ii): the count "three" is `|J^{A_5}| = |H^1(A_5, H_1(J,Z))|`, and the Galois
character is read from the sign of an affine permutation of `F_3`.

## 2. Significance and scope

The paper is a focused, concrete contribution to equivariant geometry of cubic threefolds. The
existence statement is a computation (said plainly at lines 129–130); the fixed-point/torsor
mechanism is short, correct and of independent interest, and should transfer to other groups
with `J^G` finite. The arithmetic statement B(iii) is an identification of two cubic étale
algebras, stated at that strength. Theorem C mixes one imported statement (the isogeny, resting
on an unpublished companion) with two clean new locations (Fermat, Klein).

Scope is right for a specialist journal in algebraic geometry. The paper depends on five or six
unpublished companion preprints by the same author for `prop:singular`, the curve `R_z`,
`prop:isogeny`, `prop:golden`, and part of `prop:klein-11`; a journal referee will want the
dependence reduced where it is cheap to do so (see Major 6 and Major 7).

## 3. Correctness, item by item

I checked each item by hand and, where indicated, by independent computation (PARI/GP 2.17,
scratch files under `/tmp/claude-1000/s/468759457735/scratchpad/coldread2/`). I found **no
A-level error**.

### 3.1 Representation counts and Theorem `thm:pfaffian` (1)–(4) — correct

- `∧² Sym^5 U = Sym^8 ⊕ Sym^4 ⊕ Sym^0`; character of `Sym^8 U` on `A_5` is `(9,1,0,−1,−1) = 4 ⊕ 5`
  (recomputed by hand). Multiplicity of `H` is two. Correct.
- The passage from `eq:binary-pfaffian` to `eq:pfaffian` under `α=(5a+3b)/7, β=(a−5b)/7` and the
  stated `s, c` dictionary: verified symbolically modulo `√5² = 5`. `Cat ∝ 5s + 3√5 c`: verified.
- Fibre cubic, discriminant `972(3t²+1)(5t²−9) = −3(z−5)(z+27)(54/z)²`, resultant
  `2^10·3²·5`, Wronskian `∝ (3ρ²+1)(ρ²−5)`, `j = 71³/2160`: all verified.
- Table `tab:fibres`: every row verified, including the Klein root `ρ = (−2±√−11)/3` over
  `t = (4±√−11)/9` (same sign; the opposite sign fails, as the caption implies), irreducibility
  over `Q(√−3)` (Fermat; discriminant `432²`, so cyclic) and over `Q(√3)` (`z = 27`).
- The matrices themselves were not rebuilt by me. I replayed `check_modp.py`; it passes and its
  method (120 explicit matrices, Hom space by elimination, fit to `s, c`) is independent of the
  transvectant route except that it reads the tensors from `theorem_a.json`.
- Monodromy `S_3`, genus-one Galois closure: correct (Riemann–Hurwitz gives genus one).

**C1 (characteristic paragraph, lines 474–480).** The argument is right but the stated reason is
not the operative one: at `p = 7` the dictionary `s = (30/7)(K − 10 Cat)`,
`c = −(10√5/7)(K + 18 Cat)` itself has `7` in the denominator, so "the denominator 7 cancelled by
the choice of `N_0, N_∞`" does not cover it. What makes the paragraph correct is that
`eq:pfaffian` is an identity between polynomials with coefficients in `Z[ζ_5, 1/30]` (matrices,
`λ_ω`, `s`, `c` all integral there), true in characteristic 0 and hence in the ring. Say that,
and add that linear independence of the reductions of `N_0, N_∞` follows from the non-vanishing
of the Pfaffian. Also say what "chordal" and "five-cusp" mean in characteristic `p` (the
members with those `t`-values), since `prop:singular` is stated in characteristic 0 only.

### 3.2 Classification, `thm:pfaffian`(5) — correct

All cases are covered: centre `−1`: `6`, `4+2`, `4+2'`, `2^a + 2'^b`; centre `+1`: `5+1`,
summand `1` without `5`, and `3+3`, `3'+3'`, `3+3'`. Each exclusion is valid (`∧²5 = 3+3'+4`,
`∧²4 = 3+3'`, `3⊗3 = 1+3+5`, `3⊗3' = 4+5`; determinantal cubics are singular by the dimension
count on the Segre variety).

**B1 (Remark "Singular members", lines 516–525).** The remark is weaker than what the
classification gives and its last sentence does not establish an equivariant statement. Since
`5 ⊂ Sym² 3`, the `3⊕3` block `A(x)` is the traceless symmetric matrix and `det A` is the
`SO_3`-invariant cubic, singular along the conic of rank-one matrices embedded as a rational
normal quartic: a chordal member; `3'⊕3'` gives the other. For `3⊕3'` the outer automorphism
exchanges the summands, so the member is fixed by `t ↦ −t` and is `t = 0` or `∞`. Stating which
member each representation presents (and proving it) would complete the picture; "is
determinantal, as the classical form of six-nodal cubics shows" is not a proof that the
conference cubic is the `3⊕3'` member.

### 3.3 Lemma `lem:rational-rho` — correct

The uniqueness-of-isomorphism descent is valid (a degree-three cover with monodromy `S_3` has
trivial automorphism group). The Pfaffian is compatible with the descent datum because the
transport isomorphism `V^σ ≅ V` rescales it.

### 3.4 Lemma `lem:fixed-instantons` — correct

Checked against Beauville, "Vector bundles on the cubic threefold": Prop. 5.2, Thm. 6.3,
Cor. 6.4 are as cited; `F_2 ⊂ F+F` and injectivity of `c_2` on the strictly semistable locus
away from `F_2` are there (text before Cor. 6.4, Rem. 6.5). The linearization argument (Schur
multiplier `Z/2`, perfectness of `2.A_5`, trivial action on `∧²E`) is complete, and the last
sentence correctly bridges Beauville's `GL_6`-equivalence and the paper's equivariant
equivalence.

**C2 (line 756).** "If `y ∈ F+F` lies in `F_2`" should read "if `y ∈ F_2`"; then remark once that
`F_2 ⊂ F+F`.

### 3.5 Proposition `prop:no-smooth-branch` — correct

`J^{A_5} ≅ H^1(A_5, Λ)` from the long exact sequence; no circularity (the proof uses only the
classification half of `thm:pfaffian`(5)).

**B2.** This proposition makes the citation of `prop:singular` unnecessary for Theorem A(5) and
Theorem B in characteristic 0: constancy of the reduced fibre over the smooth locus already
shows that the four branch members are singular. The paper should say so, and line 215–216
("use only the list of singular members") can then be strengthened to "use nothing from the
companion papers". The proposition's statement should also be mathematical only: drop "for a
structural reason" (line 782) and state the equality and its consequence.

### 3.6 Theorem `thm:torsor` (i)–(ii) — correct, with presentation gaps

The sign-of-affine-permutation argument is correct, and the character of `ker φ̂` is as stated
(kernel point `x_0 = 3d(z+27)`, `y_0² = 108² d³(z+27)`; three-torsion verified; Weil pairing
twist by `−3`).

**B3 ("Models over k", lines 823–832).** The use of Achter–Casalaina-Martin–Vial and
Bloch–Srinivas is within hypotheses as far as I can reconstruct them, but the paragraph leaves
the reader to supply four things:
1. ACMV is stated for `K ⊂ C`. Say that the member is defined over `Q(t)`, apply ACMV there,
   and base-change; "a field of characteristic 0" in the theorem then needs one sentence.
2. The `A_5`-action on the ACMV model is defined over `k` (follows from surjectivity and
   equivariance of Abel–Jacobi, or from functoriality of the model); this is what makes
   `J^{A_5}` a `k`-group scheme.
3. `J(X_t)` in `prop:isogeny` is `Alb F(X_t)`; in `thm:torsor` it is the ACMV model. Say that
   they agree over `k`, with a reference.
4. No `k`-structure on `J^(2)` is constructed, and none is needed; say that `Pres(X_t)` is
   defined as the Galois set and that only differences are transported.
Cite ACMV and Bloch–Srinivas at theorem level (the style guide asks for this), and cite
Clemens–Griffiths for "this is all of `J`".

### 3.7 Theorem `thm:torsor`(iii) and Corollary `cor:specialization` — correct

- `P_1, P_2 ∈ R_z(Q(h))`: verified.
- "Equal étale algebras ⇒ classes agree up to `−1`" is correct: a bijection of three-element
  sets carries a simply transitive `Z/3`-action to one of the two such actions.
- Independent test: for `h_0 ∈ {2, 4, 5, 6, 10, 1/2, −2, −3}` I computed `φ̂^{-1}(P_2(h_0))`
  numerically (period lattice, 300 digits, rationalized) and compared fields with `nfisisom`:
  isomorphic to the presentation field in every case. For `P_1` the fields differ at
  `h_0 = 4, 5, 10` (and happen to agree at `h_0 = 2`, which is no contradiction).
- **C3.** The exclusion `h_0 ≠ 1` in the corollary is unnecessary and hides a consistency check:
  `P_2` specializes to `O` at `h = 1`, the torsor is trivial, and the fibre cubic
  `3ρ³+27ρ²+9ρ−15` has the root `ρ = −1`. (At `h_0 = −1` the cubic has the root `ρ = 1` and my
  computation finds `φ̂^{-1}(P_2(−1))` split as well.) Either include `h_0 = 1` via the Néron
  model or mention the check.
- **C4 (line 872).** "differ up to sign" should read `κ(P_1) ≠ ±κ(P_2)`.
- **C5 (line 818).** The theorem refers forward to a remark for the definition of `P_1`. Define
  `P_1` before the theorem or move that sentence to the remark.

### 3.8 Proposition `prop:hauptmodul`, the curves — correct

`j(R_z)`, `j(E_z)`, discriminants, Fricke involution, `t ↦ 1/(3t)`: verified.

### 3.9 Proposition `prop:isogeny` — correct given the companion; description inexact

**B4.** I read the cited proposition ("Edge maps") and lemma ("Calibration") in
`sym5-fano-selmer`. The spreading-out argument is sound. But the manuscript says non-constancy
"holds at one member"; the cited lemma asserts it for every member with `X_s` smooth and the
auxiliary curves nonsingular. Describe the imported hypotheses as they are stated there (and
give the dictionary between that paper's parameter and `h`), so the reader sees that the only
role of the Faltings–Chai extension is to cross the members where an auxiliary curve
degenerates. The first sentence of Theorem C is thereby conditional on an unpublished
computer-assisted lemma; the trust-boundary subsection says this, which is right.

### 3.10 Proposition `prop:equivariant-siegel` and its attribution — correct; attribution inexact

The proof is correct ((1) Schur plus positivity of a tensor product of definite forms; (2)
Jordan–Zassenhaus, with the polarization determined up to sign; (3) Griffiths residues and
perfectness of `A_5`).

**B5 (lines 641–643, 237–240).** I read Hartlieb, arXiv:2304.03214v2, Prop. 5.7 and Rem. 5.8.
The *conclusions* "isogenous to `E^5`" (Rem. 5.8, via Birkenhake–Lange Thm. 13.6.2, credited to
van Geemen in a footnote) and "one-dimensional special subvariety" (Prop. 5.7, via Hartlieb's
own criterion) are there. The explicit half-plane description in (1) and the commensurability
statement in (2) are not "the argument of" those items. Write: "the conclusions of (2) are
Hartlieb's; the proof here is a direct one".

**B6 (lines 698–701 and Open problem 2, lines 1098–1100).** The question "whether the period
map `z ↦ J(X_t)` has degree one" and "does `z` determine the member?" are, as far as I can see,
settled by results in or adjacent to the paper:
- Line 286 already says isomorphism classes depend on `z` alone, so "does `z` determine the
  member" is literally answered there; the intended question is the converse.
- The converse fails at Klein's cubic by `thm:klein` itself: the two points
  `z = 5 ± 8√−11` are the same cubic.
- Elsewhere it appears to hold: an isomorphism `X_t → X_{t'}` conjugates `A_5` into
  `Aut(X_{t'})`; when `Aut(X_{t'}) = A_5` it lies in the normalizer of `A_5` in `PGL_5`, which
  is the image of `PGL_2(F_5)`, so `t' = ±t`. By the Wei–Yu classification (used by Hartlieb),
  a smooth cubic threefold whose automorphism group contains an irreducible `A_5` properly is
  the Fermat or Klein cubic. With Clemens–Griffiths Torelli, `z ↦ [J(X_t)] ∈ A_5` is then
  injective on the smooth locus except for identifying the two Klein points.
The author should verify this and either prove it (it would be a good corollary) or state
exactly what remains open (the group `Γ`).

### 3.11 Corollary `cor:cm-dense` — correct

**C6.** The corollary speaks of "points at which `R_z` has CM" but the justification that
`z = 5` is not such a point appears only in Section 6 (line 975). Move it here. At line 975,
"`j(R_z)` tends to `2^14/5`" should say that the point `z = 5` of `X_0(3)` has that
`j`-invariant; only the Weierstrass model degenerates.

### 3.12 Proposition `prop:golden` and the remark at `z = 27` — trust status unclear

**B7.** I replayed `lattice.py` (byte-identical output). The mathematical issue is the
status of the hypothesis. The statement begins "Assume the six-axis description", which reads
as a conditional result, and the `z = 27` remark says "under the hypothesis of". The cited
companion (`cubic-stabilization-m1/companions/six-axis-cubic-pencil`) states the description as
a lemma and a proposition, and its proposition already asserts that the Jacobian uses the
non-rational pair. So either (a) the description is a theorem there, and this proposition
should say "By" and present itself as an independent confirmation of the selection; or (b) it
is not fully proved there, and the manuscript should say what is missing. In addition:
- the companion calls the pair "exotic"; this paper calls it "golden". Use one term or gloss
  the other once;
- the statement is not readable without the companion ("gluing kernel", "three-primary part",
  "five points of `P^1(F_4)`"): either give a three-line definition of the model or demote the
  proposition to a remark;
- the remark at lines 1084–1090 ("acts unipotently on `E[2]` and does not preserve a golden
  point", endomorphism ring of discriminant `−48`) states a computation without saying what it
  is evidence for. Say what follows, or cut.

### 3.13 Proposition `prop:cm-table` — correct

The case analysis is complete: equal orders need `3 ∤ f` and a principal ideal of norm three
(`−3, −8, −11, −12` among class number one); conductor ratio three gives `−3/−27` only. Values
verified: `j = 54000` at `z = 27`; `0 / −12288000` at `z = −3` and reversed at `z = −243`;
`−32768` at `5 ± 8√−11`; `8000` at `−23 ± 10√−2`; `|z|² = 729` for both pairs; the caption
quadratic `81w²+46w+9`.

### 3.14 Proposition `prop:fermat` — correct

`H^1(A_5, N) = F_3` verified (`H^1` and `H^2` of `A_5` with `F_3`-coefficients vanish; the
normalizer of the Sylow 3-subgroup inverts `H^2(C_3, F_3)`). `H|_{A_4} = ω ⊕ ω̄ ⊕ 3` verified.
The converse is complete. The location `h = −√−3` rests on `fermat.py` (not replayed).

### 3.15 Theorem `thm:klein` — correct

I verified in `SL_2(F_11)` that `g = ulu` has order two, `g' = u²l⁶` order three and `gg'` order
five in `PSL_2`. The uniqueness argument (two classes of `A_5`, exchanged by complex
conjugation, which is outer because it exchanges the two five-dimensional representations) is
correct. The location rests on `klein.py` and the point-count cross-check (not replayed).

### 3.16 Proposition `prop:klein-11` — correct (arithmetic in `F_11` rechecked)

**C7.** The last sentence of the statement (matching-quotient cubic "placed in the Paley model")
is imported from two companions and not addressed by the proof; mark it as a citation, not as
part of what is proved.

### 3.17 Hartlieb's Lemma 5.5 (lines 1079–1082)

**B8.** The manuscript's assertion is correct, and it contradicts the cited lemma, which
states `M_{H_1} ∩ M_{H_2} = {Y_1, Y_6}` with `Y_6` the cubic with automorphism group
`C_3 × S_5`. Since `C_3 × S_5` contains a unique `A_5` and it acts as `4 ⊕ 1`, `Y_6` is not in
the irreducible family. "Places the cubic … in the family; it is not a member of the pencil"
does not tell the reader that a published statement is being corrected. State it directly and
neutrally, and say that Prop. 5.7 and Rem. 5.8, the only items used here, are unaffected.

### 3.18 The unnumbered companion-paper section (lines 1119–1148)

**B9.** The placement follows the style guide (unnumbered coda after the mathematics, no
ordinal numbering). The content overreaches:
- "they sort by the prime at which the structure lives" uses "prime" in two senses: the order
  of a torsor group (rows 2, 3, `ℓ`) and a residue characteristic (row 11);
- the closing sentence ("In each row the structure is an object over `X_0(3)` or its double
  cover, recovered up to a torsor whose group is read off a quadratic or cubic resolvent") is
  not true of the `ℓ` row or the 11 row as described, and is too vague to check for the
  others. Delete it or replace it by a statement that holds row by row;
- `RuddExceptional2026` is cited only here and never named by title (style guide: name a
  companion by title at first mention).

## 4. Exposition and organization

**Audience fit.** The opening sequence follows the house default: object, three theorems, "The
idea", "Strategy and trust boundary", "Earlier work". An algebraic geometer finds the main
theorem on page 1–2 and the mechanism on page 3. The arithmetic interface is handled well:
Hauptmodul and descent map are glossed once, the direction of `φ` versus `j(3τ), j(τ)` is fixed
in `prop:hauptmodul`, and action/projectivization conventions are stated.

Terms used before any gloss, for one audience or the other: "chordal" and "five-cusp" members
(abstract, Theorem A; defined only in `prop:singular`), "instanton bundle" (Theorem B; glossed
in Section 5), "transvectant" (line 412), "two-graph" (lines 225, 538), "six-axis", "gluing
kernel", "golden" (line 908 ff.), "Heegner pairs" (line 973, nonstandard for points that are
simply CM points), "matching-quotient cubic", "Paley model", "Clebsch hexagon" (line 1105).

**Notation: one symbol per role.** Violations:
- `X`: cubic threefold; binary quartic (line 410); rational function `X(ρ)` (line 861).
- `ω`: index in `Ω`; symplectic form (line 670); cube-root character (line 989).
- `N`: presentation; the normal subgroup `μ_3^5/μ_3` (line 995).
- `L` and `Λ` both denote `H_1(J,Z)` (lines 646, 789), and `Λ` is also an `A_5`-lattice of rank
  five (line 680).
- `F_2`: the surface in `J^(2)` (line 739) and the field (line 914).
- `j`: index of `q_j`, complex structure, `j`-invariant.
- Three pencil coordinates `t, h, z` are declared, which is acceptable, but the fibre cubic is
  displayed in both `t`-form and `h`-form; keep one in statements.

**Style-guide conformance.**
- Process words: none found in the paper, README or verification guide (grep for reviewer,
  referee, forecast, registered, draft; the only hit is the disclosure). "We did not find … in
  print" (line 233) is a novelty statement, acceptable, but see Major 2.
- Trust boundary: clear and stated once in Section 1.3. It is then repeated: lines 744–745 and
  lines 1195–1199 say the same thing about equivariance of the imported results. Keep one.
- Proposition statements containing commentary: line 782 ("for a structural reason").
- Citations to companions by quoted proposition title (`Prop. "Singular members"`) are
  robust to renumbering but will not pass a journal copy-edit; cite a pinned version with
  numbers.
- The verification guide (`verification/README.md`) has no rows for `specialize.gp` and
  `prime11.py`, which the appendix table cites, and it refers to "Theorem 3.2" by rendered
  number and writes `δ(P₂)` where the paper writes `κ`.
- Calm tone throughout; no advertising adjectives.
- The paper ends on open problems and the coda; the verification appendix follows. Acceptable.
- AI assistance disclosure is present in the required position; I make no comment on its text.

## 5. Major comments

1. **Open problem 2 is misposed and largely answered (B6).** Fix lines 286, 698–701,
   1098–1100 together; record that Klein's cubic is the member at two values of `z`.
2. **Relation to Tschinkel–Zhang §7 (B).** For the Schur cover `C_2 ⋊ SL_2(F_5)` of `S_5` they
   decompose `∧²V^∨ = V_1 ⊕ V_4 ⊕ V_5 ⊕ V_5'` and identify `V_5` with the six-nodal cubic and
   `V_5'` with the Segre cubic. Restricted to `2.A_5` this is the two-dimensionality of
   `Hom(H, ∧²V^∨)`, and `N_∞, N_0` are (up to scale) their two presentations, which is also
   why `ρ = 0, ∞` are the points fixed by the outer automorphism (Remark
   `rem:chordal-sl2`). "Compare …" (line 523) understates this and "We did not find the
   two-dimensionality … in print" (line 233) is too strong. State the relation, and claim as
   new the Pfaffian map, its branch locus, the count, and the classification.
3. **Hartlieb (B5, B8).** Correct the attribution of `prop:equivariant-siegel`(1)–(2), and state
   the discrepancy with his Lemma 5.5 explicitly.
4. **`prop:golden` and the `z = 27` remark (B7).** Resolve the status of the hypothesis, the
   golden/exotic terminology, and readability without the companion.
5. **"Models over k" (B3).** Supply the four missing sentences and theorem-level citations.
6. **Remove the dependence on `prop:singular` (B2).** `prop:no-smooth-branch` already proves
   that branch members are singular.
7. **`prop:isogeny` (B4).** Describe the imported hypotheses accurately; give the parameter
   dictionary.
8. **Coda (B9).** Remove or repair the unifying sentence; separate the two senses of "prime".
9. **Singular-member remark (B1).** Identify the members presented on `3⊕3`, `3'⊕3'`, `3⊕3'`.

## 6. Minor comments (with line numbers)

- 59–60, 120–121: gloss "chordal" (secant variety of a rational normal quartic) and
  "five-cusp" at first use.
- 97: "they knew no conceptual reason" — quote their wording ("we do not know a conceptual
  reason"); the present phrasing reports on other authors' state of mind.
- 193–196: "Conversely" does not introduce a converse; "Independently" is meant.
- 241–243: the CM of the Klein Jacobian is attributed to Adler 1978, which is the paper on the
  automorphism group; Hartlieb cites a 1981 paper of Adler for the Jacobian. Check which
  source proves what is used.
- 276: citation by quoted title; see Section 4.
- 356–360: good; consider moving before the theorem, since `√5` appears in `eq:pfaffian`.
- 433–436: "have a reason" — fine, but the `αβ²` and `β³` coefficients are then presumably
  certificate-only; say so.
- 450–453: the sentence "Since `c`, built with this labelling …" is hard to parse. Say: the
  group preserves `c`, hence the sign pattern up to a global sign, whose stabilizer in `S_6` is
  `PGL_2(F_5)`; the image is perfect, so it is `PSL_2(F_5)`.
- 474–480: see C1.
- 571–573: "need the field of definition of `V`" — `V` has rational character and Schur
  index two; say "a splitting field of `V`, for instance `k(ζ_5)`".
- 607–610: "So the presentation torsor distinguishes `ker φ̂` from `ker φ`" does not follow
  from non-liftability of the Fricke involution; the distinction is the character computation
  of `thm:torsor`. Reword or move after it.
- 633–637: state the sign convention for `a_p`.
- 756: see C2.
- 782: see B2.
- 818, 872, 876: see C5, C4, C3.
- 857: "cubic of degree 14 in `h`" — say "cubic in `Y`, of degree 14 in `h`".
- 973: "Heegner pairs" — say "the two conjugate pairs".
- 975: see C6.
- 999–1000: the exact sequence `0 → F_3 → F_3^5 → N → 0` is used but not displayed.
- 1027: "The relation `(T_u T_w)^3 =` scalar holds" — say what it is used for (well-definedness
  on `PSL_2`).
- 1044: "As in the proof of Proposition `prop:fermat`" — add that conjugate subgroups give the
  same member.
- 1078: cite Clemens–Griffiths for Torelli.
- 1101–1105: Open problem 3 uses "the conic of the Clebsch hexagon" with no definition.
- 1249–1252, 1349–1353: `DLR2017` and `vanGeemenYamauchi` are published (Hartlieb gives Pure
  Appl. Math. Q. 12 (2016) for the latter); cite the published versions.
- 1282–1284: `OkazakiYamauchi` has no title.
- Bibliography: add Clemens–Griffiths and the Wei–Yu classification if Major 1 is adopted.

## 7. Passages judged strong

- Section 1.2, "The idea", especially the paragraph deriving the Galois character from the sign
  of an affine permutation of `F_3` (lines 198–203). It is the memorable point of the paper and
  is stated without ornament.
- Lemma `lem:rational-rho`: the descent by uniqueness of an isomorphism of covers avoids any
  discussion of the field of definition of `V`.
- Lemma `lem:fixed-instantons`: complete, and the final sentence closes the gap between
  equivariant and non-equivariant equivalence that a referee would test.
- The converse in `prop:fermat` via `H^1(A_5, N)` and the two-class argument in `thm:klein`.
- Remark `rem:chordal-sl2`: explains what a choice of chordal member is.
- Section 1.3 states the trust boundary once and precisely; lines 129–130 and 165–167 state the
  strength of Theorems A and B without hedging or inflation.
- The proof guide at lines 394–399 (what to retain, what may be skipped).

## 8. Editorial recommendation

**Accept after minor revision** (a mandatory revision, no new mathematics required for the
stated theorems).

Reasons. Every stated theorem survived an item-by-item check, including independent
recomputation of the identities behind Theorem A's map and of the torsor identification in
Theorem B(iii) at eight specializations not used by the paper. The cited instanton-bundle
results are used within their hypotheses. The defects are of three kinds, all repairable in
text: (i) the account of prior work is inexact in three places (Tschinkel–Zhang §7 already
contains the two basis presentations; Hartlieb's items are cited for an argument they do not
contain; a correction to Hartlieb's Lemma 5.5 is made without saying so); (ii) an "open
problem" that the paper's own results, with Torelli and the automorphism classification,
appear to settle; (iii) the status and readability of the material imported from unpublished
companions (`prop:golden`, the `z = 27` remark, the coda's unifying sentence, the description
of the edge-map hypotheses). I would want to see the revision, chiefly to confirm items (i)
and (ii).
