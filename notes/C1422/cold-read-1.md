# Cold referee report 1: "Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil"

Manuscript: `papers/icosahedral-cubic-pencil/icosahedral_cubic_pencil.tex` (December 2026 build),
with `README.md` and `verification/`. Read cold, against `papers/style-guide.md` and journal norms.
Line numbers refer to the `.tex`. Scratch checks are in
`/tmp/claude-1000/s/468759457735/scratchpad/coldread/` (`a.py`, `b.gp`, `c.gp`, `d.py`, `e.py`).

## 1. Summary and contribution

The paper studies the pencil `X_t = {s + t c = 0}` of `A_5`-invariant cubic threefolds in
`P(H)`, `H` the irreducible five-dimensional representation, and its Pfaffian presentations
equivariant for the binary icosahedral group `2.A_5`.

- Theorem A (Theorem `thm:pfaffian`): `Hom_{2.A_5}(H, ∧²V^∨)` is two-dimensional for
  `V = Sym^5 U`; the Pfaffian map from its projectivization to the pencil is the explicit degree-three
  map `t = 3ρ(ρ²+3)/(5−9ρ²)`, simply branched over the two chordal and the two five-cusp members;
  for a smooth member no other six-dimensional representation gives a presentation, so a smooth
  member has exactly three.
- Theorem B (Theorem `thm:torsor`): for a smooth member in characteristic zero, the three
  presentations are, through `c_2`, the `A_5`-fixed points of `J^{(2)}(X)`, hence a torsor under
  `J(X)^{A_5}`, which therefore has order three; its Galois character is the quadratic character
  of `−3(z−5)(z+27)`, the character of `ker φ̂` for the three-isogeny `φ: R_z → E_z` of the
  companion papers; over `Q(h)` the torsor has the same étale algebra as `φ̂^{-1}(P_2)` for an
  explicit section `P_2`.
- Theorem C (Sections 4 and 5): `J(X_z) ~ R_z^5` over the base field; the `A_5`-fixed locus in
  Siegel space is a half-plane; the Fermat cubic is `z = −3` only, Klein's cubic is
  `z = 5 ± 8√−11` only; a table of class-number-one CM members.

The paper answers the expectation of Ballard–Duncan–Zhang (Rem. 5.6) that every smooth member is
`2.A_5`-equivariantly Pfaffian, and adds a count and an arithmetic description of the
presentations.

## 2. Significance and scope

Theorem A settles a stated expectation in the current literature on equivariant birational
geometry of cubic threefolds, with more than was asked (all members, the explicit map, the branch
locus, completeness for smooth members). This is of direct interest to the primary audience.
Theorem B is the most original part: the fixed-point/torsor argument is short, correct, and gives
`|J(X)^{A_5}| = 3` with no lattice computation; the affine-permutation argument for the Galois
character is elegant. Theorem B(iii) is an exact but so far unexplained coincidence of étale
algebras (see Major 2). Theorem C is mostly consolidation: the isogeny rests on a companion
preprint, the Shimura-locus proposition largely restates Hartlieb's Prop. 5.7 and Rem. 5.8, and
the genuinely new items are the exact locations of the Fermat and Klein members with uniqueness,
and the identification of the elliptic curve with its twist.

Scope is appropriate for a specialist journal in algebraic geometry. The paper undersells one
consequence its primary readers care about (Major 6) and oversells three "mechanism" statements
(Majors 1–3).

## 3. Correctness, item by item

Severity scale: **A** = affects a stated theorem as written; **B** = gap in rigour or a false or
unsupported side statement; **C** = cosmetic. "Verified" means I re-derived it by hand or by an
independent computation, not by replaying the authors' scripts.

### 3.1 Representation-theoretic counts (Theorem `thm:pfaffian`, "Dimension")

Verified. `χ_{Sym^8 U} = (9,1,0,−1,−1) = χ_4 + χ_5`; `∧²Sym^5U = Sym^8 ⊕ Sym^4 ⊕ Sym^0 =
4 ⊕ 5 ⊕ 5 ⊕ 1`. An independent numerical computation (`d.py`: the group from two `SL_2`
generators, the Hom space as a null space) gives `dim Hom = 2` and a two-dimensional space of
invariant cubics. No issue.

### 3.2 The Pfaffian map, branch locus, discriminant, Galois closure (items (1)–(4))

Verified downstream of the binary identity `eq:binary-pfaffian`: substituting
`s = (30/7)(K−10J)`, `c = −(10√5/7)(K+18J)` and `α = (5a+3b)/7`, `β = (a−5b)/7` gives
`eq:pfaffian` exactly; the map, the fibre cubic, its discriminant `972(3t²+1)(5t²−9)`, the
Wronskian `−9(3ρ²+1)(ρ²−5)`, the resultant `2^10·3^2·5` (of numerator and denominator in `ρ`),
`j = 71³/2160`, and the chordal, five-cusp and Klein rows of Table `tab:fibres` all check
(`a.py`). The binary identity itself I did not re-derive symbolically, but `d.py` confirms
independently and without the paper's bases that the Pfaffian map has degree three, exactly four
simple ramification points, that the catalecticant is a branch value, and that the `j`-invariant
of the branch set is `71³/2160` to 12 digits. The `S_3`-monodromy and unramified-triple-cover
statements are correct. No issue.

- **C.** Line 427: "The numerator and denominator have resultant `2^10·3^2·5`" is the resultant
  in the coordinate `ρ`; in `(a:b)` it is `2^10·3^2·5^4`. Say which. The list of constants in the
  characteristic paragraph (line 443) depends on it.
- **C.** Sign normalisation of `M_1, M_2` ("after division by their contents", line 395) is not
  fixed, and the transvectant normalisation is not stated; the constants `80`, `20`, `−8/15` are
  only defined up to these choices. Fix one entry or state the convention.

### 3.3 Classification of presentations of smooth members (item (5))

Verified; the case list is complete (centre `−1`: `6`, `4+2`, `2+2+2`; centre `+1`: `5+1`,
`4+1+1`, `3+3` in three flavours, and sums with at least three trivial summands), every
decomposition of `∧²V'` quoted is right, the `SL_2`-equivariance argument for `Sym³U ⊕ U` is
right (and for `Sym³U ⊕ U'` after noting `Sym³U ≅ Sym³U'` as `2.A_5`-modules, which the text
should say), and the determinantal-cubic-is-singular argument is right.

- **A (statement, not proof).** Theorem A as stated in the introduction (lines 112–117) says
  "Those four members have two equivariant presentations; every other member has three", with
  "equivariant Pfaffian presentation" pointing to Definition `def:presentation`, which allows any
  `V'`. Under that definition the sentence is false for singular members. I checked numerically
  (`e.py`) that (a) `V' = Sym³U ⊕ U` carries a pencil of equivariant skew matrices with non-zero
  Pfaffian equal to the chordal cubic, and (b) `V' = 3 ⊕ 3'` carries an equivariant matrix with
  non-zero determinant equal to a non-branch singular member (a nodal one; presumably the
  conference cubic, in line with the title of the chordal–conference companion). The body
  statement, item (3), is correctly qualified "with `V' = V`". Fix the introduction: either define
  presentations with `V` only there and say so, or qualify the counts. The introduction's inline
  definition (lines 98–102, `V` only) and Definition `def:presentation` (any `V'`) currently
  disagree while one cites the other.
- **C, with a suggestion.** The "centre acts by a scalar" hypothesis in the definition can be
  removed for irreducible cubics by one line: if the centre acts with both signs,
  `V' = V'_+ ⊕ V'_-`, an equivariant `N` is block diagonal, and `Pf N = Pf N_+ · Pf N_-` is zero or
  reducible. This is cleaner than "automatic for presentations arising from instanton bundles".

### 3.4 Remark `rem:branch-forced` and the matching paragraph of "The idea"

- **B.** The remark claims the branch values are "forced by symmetry" once smooth members are
  excluded. Two steps do not hold as written.
  1. "If `t = 0` were a branch value, its fibre would consist of fixed points, so `π` would be
     `t = λρ³`." The parity argument does exclude the fibres `2[0]+[∞]` and `[0]+2[∞]`, but a
     fibre `3[0]` allows `t = cρ³/(a+bρ²)` and `3[∞]` allows `t = c/(ρ³+aρ)`; neither is `λρ³`,
     and both are odd of degree three. "Which it is not" then appeals to the formula the remark is
     meant to explain.
  2. "A symmetric branch divisor of degree four supported on the four remaining singular members
     is then the chordal pair plus the five-cusp pair." Symmetry also allows twice one pair.
  The introduction (lines 173–177) repeats the claim. Either complete the argument (for instance
  with the extra presentations of 3.3, or with the explicit non-fixed presentations `±√−3` of the
  Segre cubic) or weaken both passages to "consistent with".
- **B (circularity).** The parenthesis "which also follows from Theorem `thm:torsor`" is circular
  as written: the proof of that theorem takes the count three from item (5), which uses the absence
  of smooth branch values. There is a correct non-circular argument and it is worth stating,
  because it is the conceptual content: `J(X)^{A_5} ≅ H^1(A_5, H_1(J,Z))` is locally constant over
  the connected smooth locus, the fixed set of `J^{(2)}` is empty or a torsor under it, and by
  Lemma `lem:fixed-instantons` its cardinality is the number of presentations. Hence the fibre
  cardinality of `π` is constant over smooth members and no smooth member is a branch value. This
  proves the "granted" hypothesis from Theorem B's mechanism plus one evaluation.

### 3.5 Lemma `lem:rational-rho` (Galois set of presentations)

Correct. The descent argument (uniqueness of the six-dimensional faithful irreducible, a
projective descent datum, rigidity of an `S_3`-cover) is sound and nicely avoids the Schur index
of `V`. No issue.

### 3.6 Imported results (I1)–(I3) and Lemma `lem:fixed-instantons`

I checked the citations to Beauville's "Vector bundles on the cubic threefold" against the cached
text: Prop. 1.1, Cor. 1.3, Prop. 5.2, Thm. 6.3 and Cor. 6.4 say what the paper uses, for a smooth
cubic threefold over `C`, which is the hypothesis under which the paper applies them. I could not
check the item numbers cited from "Determinantal hypersurfaces", Druel, or Iliev–Markushevich.

The lemma is correct. The three cases (point of `F_2`; a pair of lines; a stable bundle) are
exhaustive by Beauville's Prop. 6.2(a) and Cor. 6.4; no invariant line exists because `H` is
irreducible; a stable pair of lines would force an invariant line because `A_5` has no subgroup
of index two. The linearisation step (`H²(A_5, C^×) = Z/2`, uniqueness because `2.A_5` is
perfect) is right, and "an isomorphism of minimal resolutions can be taken equivariant" is right
(it is automatically equivariant by uniqueness of the linearisation).

- **C.** (I3) as stated blurs two things: the exceptional divisor also contains strictly
  semistable classes (incident line pairs), and what the proof needs is exactly Beauville's
  Cor. 6.4, `c_2: M_0 ≅ J^{(2)} ∖ (F+F)`, plus injectivity of the sum map on `Sym²F` away from
  `F_2`. Quoting Cor. 6.4 directly would shorten the proof.
- **C.** Add one sentence that the skew structure is equivariant: `∧²E ≅ O_X` is unique up to a
  scalar and a perfect group acts trivially on it; and that `O(1)` is `A_5`-linearised because `H`
  is a linear representation.

### 3.7 Theorem `thm:torsor`(i)–(ii): order three and the Galois character

The count is correct: finiteness of `J^{A_5}` from the absence of invariants in `H^3(X,Q)`, the
affine-action lemma, and Lemma `lem:fixed-instantons`. The character argument (every permutation
of a three-element torsor is affine; sign = linear part; sign character of a cubic = character of
its discriminant) is correct, and I verified that `ker φ` has character `(z−5)(z+27)`
(`y_0² = 108² d³ (z+27)`) so that `ker φ̂` has character `−3(z−5)(z+27)`, matching
`eq:discriminant`. Vélu's codomain is the stated `E_z` and both `j`-invariants and discriminants
check (`a.py`).

- **B (gap).** The "Reduction to `C`" paragraph asserts that `J`, `J^{(2)}`, `M_0`, `c_2` are
  defined over `k` and that the Galois action can be "read off from the canonical constructions".
  What the Galois-structure paragraph needs is `σ(p + a) = σ(p) + σ(a)` for `p` a presentation
  and `a ∈ J^{A_5}(k̄)`, that is, Galois-equivariance of the Abel–Jacobi map on differences
  `c_2(E) − c_2(E')` with respect to a `k`-model of `J`. This is true but is a theorem, not a
  formality: cite Achter–Casalaina-Martin–Vial (distinguished models of intermediate Jacobians),
  or, for cubic threefolds, reduce to `J = Alb(F)` and express the classes through lines. The
  verification section already says equivariance under automorphisms is "not stated in the
  sources"; the Galois statement needs the same care and a reference.
- **B (strength of (i)).** `J(X)^{A_5} ≅ ker φ̂` is an isomorphism of abstract group schemes of
  order three, obtained by comparing two quadratic characters. No homomorphism between `J(X)` and
  `E_z` is used. The theorem statement, the abstract ("The mechanism behind the degree is a
  three-isogeny") and "The idea" should say this plainly. See Major 1.

### 3.8 Theorem `thm:torsor`(iii) and Corollary `cor:specialization`

Correct as an identity of étale algebras. The torsor-theoretic step (isomorphic étale algebras
⇒ classes equal up to `−1`) is right for order three. I checked independently (`b.gp`: dual
isogeny by Vélu on `E_z`, preimage polynomial of `x(P_2)`, `nfisisom`) at
`h_0 = 2, 3, −2, 1/2, 7, 4, 5/3` that the two cubic fields are isomorphic, and at `h_0 = −1` that
both algebras split as `Q × quadratic`. `P_1` and `P_2` lie on `R_z` (`a.py`). I also checked
(`c.gp`) that `P_1` does not give the presentation field at `h_0 = 3, 7`, so the statement does
distinguish `P_2`; the paper should say so (Major 2).

- **C.** The exclusion `h_0 ≠ 1` is unnecessary. At `h = 1` the section specialises to the origin,
  `φ̂^{-1}(O) = ker φ̂` is the trivial torsor, and the fibre cubic is
  `3(ρ+1)(ρ²+8ρ−5)`, with quadratic field `Q(√21) = Q(√(−3(z−5)(z+27)))` at `z = 1`. The
  corollary holds there with the natural reading.
- **C.** `δ` denotes both the descent map and the cubic polynomial `δ(Y)` (line 789).

### 3.9 Proposition `prop:isogeny`

The import matches the companion: the "Edge maps" proposition of the Selmer paper gives an isogeny
`Alb(S) → R_z^5` over `k` for smooth `X`, non-singular `D` and `R_z`, and non-constant `f_45`.
The spreading-out argument (generic member, Faltings–Chai extension, constant degree) is correct.

- **B (dependency).** The proposition rests entirely on an unrefereed companion preprint. That is
  acceptable if stated in the trust paragraph of the introduction, which currently says
  "Theorems A and C reduce to polynomial identities" (line 196). They do not: Theorem C contains
  this proposition, the Siegel-locus proposition and two group-theoretic uniqueness arguments.

### 3.10 Proposition `prop:equivariant-siegel`, the following paragraph, Corollary `cor:cm-dense`

Parts (1)–(3) are correct: the invariant alternating forms are `b ⊗ ω`, the centraliser is
`SL(M)`, fixed complex structures are `1 ⊗ j`, Griffiths' residue isomorphism gives
`H^{2,1} ≅ H` equivariantly because `A_5` is perfect. Finiteness in (2) should cite
Jordan–Zassenhaus.

- **B (novelty).** The proposition is announced as sharpening Hartlieb's Prop. 5.7 and explaining
  "why the family is a modular curve rather than merely a curve in `A_5`" (line 606). Hartlieb
  proves the closure is a special subvariety, and his Rem. 5.8 (credited to van Geemen) gives the
  `E^5` isogeny by the same endomorphism-algebra argument and states that members with maximal
  Picard number are dense. A one-dimensional special subvariety with generic point isogenous to
  `E^5` is a modular curve. Parts (1)–(2) are therefore a self-contained re-derivation, not a
  sharpening; Corollary `cor:cm-dense` is essentially in Rem. 5.8. The style guide asks that
  neighbouring results be described at their strongest accurate level. Reframe: "we recall, with
  proof" for (1)–(2), and reserve "new" for the identification of `E` and of the parameter.
- **B.** Lines 662–669. "Zilber–Pink predicts finitely many maximal special subvarieties of the
  ... locus of intermediate Jacobians" is the André–Oort statement, which is a theorem for
  `A_g` (Tsimerman; Pila–Shankar–Tsimerman in general), not a Zilber–Pink prediction. "The pencil
  is one of them" asserts maximality, which is not proved here; cite Hartlieb if he proves it, or
  drop it.
- **B.** "Proposition `prop:hauptmodul` supplies the level structure: the member `X_z` carries the
  three-isogeny ..., a point of `X_0(3)`" suggests that the component of the equivariant locus is
  `X_0(3)`. Nothing in the paper determines the arithmetic group `Γ` of that component or shows
  that the period map `P^1_z → Γ∖𝔥` is compatible with the `X_0(3)` structure. (It is generically
  injective by Torelli, and the Fricke image of the Fermat member is not Fermat, so `Γ` does not
  contain the Fricke element; the six-axis remark suggests a level-two condition as well.) Say
  that `Γ` is not determined, or determine it; it would make a good open problem.
- **C.** Corollary `cor:cm-dense`: of the four excluded points only `z = −27` is a CM point; the
  cusps and `z = 5` are not. Reword.
- **C.** Line 278 calls `z = 5` "the non-modular point". It is an ordinary non-cuspidal point of
  `X_0(3)` (`j(R) = 2^14/5`); what degenerates there is the twist `d`, not the modular datum. This
  will misread for arithmetic geometers.

### 3.11 Proposition `prop:cm-table`

Verified by an independent argument: a point of `X_0(3)` with both orders of class number one
needs conductors in ratio `1` or `3` and, for equal orders, an element of norm three. This leaves
`−3/−3`, `−12/−12`, `−3/−27`, `−27/−3`, `−11/−11` (two points), `−8/−8` (two points), exactly
the table. The values `z`, `t²`, the quadratic `81w²+46w+9`, and the Fricke-conjugation
statement check. The proof in the text is a search description; the two-line argument above
would make the completeness visible.

### 3.12 Proposition `prop:fermat`

Correct. `H|_{A_4} = ω ⊕ ω̄ ⊕ 3`, so the eigenform exists and is unique up to scale. The
complement count is right: `H^1(A_5, F_3^5/F_3) ≅ H^1(A_5, F_3^5) = H^1(A_4, F_3) = F_3` using
`H^1(A_5,F_3) = H^2(A_5,F_3) = 0`; complex conjugation acts by `−1` on this group.

- **C.** The proof does not say why the member depends only on the conjugacy class of the
  complement. Two sentences are missing: by Schur the intertwiner `H → C^5` is unique up to
  scale, so a complement determines a member; and the isomorphism `A_5 → G` is determined only up
  to `Aut(A_5)`, where the outer automorphism replaces `t` by `−t` and so does not change `z`.
  The same remark applies to the proof of Theorem `thm:klein`.

### 3.13 Theorem `thm:klein`

The uniqueness argument is correct: `Aut = PSL_2(F_11)` (Adler), two classes of `A_5`, exchanged
by the outer automorphism induced by complex conjugation (because the two five-dimensional
representations are conjugate and inequivalent). The location is a certificate computation that I
did not replay; I checked consistency: `z z̄ = 729`, `(4−√−11)² = 5−8√−11`, the rational point
`ρ = (−2−√−11)/3` over `t = (4−√−11)/9`, and `z²−10z+729 ≡ (z−5)²` mod `11`.

- **C.** Sign bookkeeping. `t = ±(4∓√−11)/9` with linked signs lists two of the four values of
  `t` over the pair `z = 5 ± 8√−11`; fine as representatives, but "that is" is not an
  equivalence. Line 967 then gives `ρ = (−2±√−11)/3`, which pairs with `t = (4±√−11)/9` (same
  sign in `√−11`, checked), not with the linked-sign list of line 933 or of Table `tab:fibres`.

### 3.14 The member `z = 27`, and the two lattice remarks

- **B.** Lines 979–983 assert that the `A_5`-equivariant endomorphism ring of `J(X_27)` is the
  order of discriminant `−48`, and that it is the maximal order for the Fermat and Klein members.
  The only support is a Smith-form computation in the lattice model of another companion
  (`modular/cm27.py`), under the identification of the actual lattice with a "golden" gluing. This
  is presented as fact, with no proposition, proof, or stated dependency. Either state it as a
  proposition with its exact hypotheses (which statement of the six-axis companion, and that the
  golden choice is the one selected by Theorem B(i)), or mark it as a computation in that model.
  The Fermat/Klein half of the sentence has no support in the paper or its certificates that I
  could find.
- **C.** "Nor is it the cubic with automorphism group `C_3 × S_5`" has no stated reason for being
  raised.

### 3.15 Verification layer

The categories of the style guide are respected in substance: exact SymPy and PARI executions are
called trusted executions, point counts are called evidence, imported results are listed. Gaps:

- **B.** Every program under `verification/` carries process residue in its header: card
  identifiers ("C1422 gate 4"), "transfer-study T7 prediction", "Theorem P", replay directories
  under `notes/`, and `generic.gp` cites `notes/C1426/report.md` as the source of `P_2`. The
  style guide forbids process details in the paper and its artifacts, and the replay paths are
  wrong for a reader of the paper directory.
- **C.** "Checked independently by a second method" (line 197) is true for Theorem A and for the
  Klein location only.
- **C.** The table does not record toolchain versions for SymPy in the manuscript (they are in
  the README), nor the nondeterminism policy for "random points" in `check_modp.py`.

## 4. Exposition and organisation

### Structure

The skeleton follows the house opening sequence well: object, three theorems on page two, "The
idea", "Strategy and trust boundary", "Earlier work". Section openings give roadmaps where the
language changes (the proof of Theorem `thm:pfaffian` tells the reader what to retain and what to
skip, exactly as the guide asks). The paper is sixteen pages and reads at expert speed.

Weak points:

- Theorem C is a bundle of five statements at different scales, citing two sections instead of a
  statement. The guide asks for one conceptual scale per theorem. Split into an isogeny/locus
  statement and a special-members statement, or demote the table.
- The paper ends on the verification table and the disclosure. The guide asks to end
  mathematically; make Section `sec:verification` an appendix or place it before the open
  problems.
- The "Conventions" paragraph of Section 2 runs conventions, the definition of the Paley matrix,
  the invariance of `c`, and the comparison with companion coordinates together in one paragraph.

### Audience fit

Primary audience (equivariant birational geometry, cubic threefolds): well served by Sections 3
and 5. Missing for them: the consequence for `A_5`-unirationality (Major 6); a gloss of
"Hauptmodul" and of "descent map" at first use (one clause each); a statement of what `R_z` is
before it appears with a twelve-term Weierstrass equation in the introduction.

Adjacent audience (arithmetic geometers): conventions for `X_0(3)` (which curve is `j(τ)`, which
`j(3τ)`) and for descent are stated, which is good. Problems: "non-modular point" (3.10); the
abstract isomorphism in Theorem B(i) reads as a canonical one; `J^{(2)}` as a `k`-torsor is used
without a model; "instanton bundle" is glossed, "Fano surface" is not but is standard.

Both audiences will stumble on vocabulary imported from the companions without gloss: "conference
cubic" (first glossed only through the Paley matrix), "triangle cubic of the Paley two-graph",
"rational gluing sheets", "golden points", "golden sheet", "golden gluing", "six-axis model",
"calibrated member", "edge maps", "base line `ℓ_0`", "the untwisted curve". The two comparison
remarks (after Lemma `lem:rational-rho` and after Remark `rem:p2-origin`) and the `z = 27`
subsection are unreadable without the companions. Either gloss each term in one clause or move
these remarks to a short closing section on relations to the companion papers.

### Notation

Several symbols carry two or three roles; the guide asks for one notation per role.

- `X_t`, `X_h`, `X_z`, `X_{h_0}`, `X_{27}`: three indexings of one family with no visual
  distinction. `X_3` is ambiguous. Fix one index (say `t`) and write `X_{z=27}` or `X(z)` for the
  others.
- `J`: the catalecticant invariant and the intermediate Jacobian. `K`: an invariant. `I`: complex
  structure, and the labels (I1)–(I3).
- `δ`: descent map and a polynomial. `S`: Paley matrix, Weyl element, and `S_5`. `M`: the
  two-dimensional space, `M_0`, `\overline M`, and `M_1, M_2`. `L`: the lattice and `STS^{-1}`.
  `U`: the representation and an open set. `R`: the curve and the Jacobian ring. `a, b`:
  coordinates on the pencil of matrices and group elements in the Klein proof. `ℓ_0`: the linear
  form at `ω = 0` and the base line of the companion. `f`: Klein's form, `f_h`, `f_{45}`.
- `2.A_5` (ATLAS) is fine for the primary audience; say once that it is `SL_2(F_5)`.
- "vanishes identically on no line of it" (line 107) is hard to parse; "at no point of its
  projectivization".

### Style-guide conformance

- Tone is calm; no advertising words; no "clearly/obviously". Good.
- "The `Sym^5` papers" (line 121) and "the companion papers" (line 247) are nicknames; the guide
  asks to name a companion by title at first mention.
- Citations by quoted proposition titles (`Prop. "Singular members"`) follow the house
  stable-identifier rule but will need numbers or labels a reader can find; give the section as
  well.
- Abstract: answers the four diagnostic questions; the last sentence is a list. "Over `Q(t)` its
  class is the descent image" omits "up to sign".
- README lede matches the abstract in substance. README mathematics is Unicode-safe. The AI
  disclosure is present in both places in a standard form; I did not assess or propose changes to
  it.
- No process words in the manuscript or README. Process residue is in the verification programs
  (3.15).
- No figure. A single diagram of the `t`-line with its six singular members, the branch points of
  `π`, and the corresponding points of `X_0(3)` (cusps, elliptic point, twist zero, CM points)
  would carry much of Sections 2–5 at a glance and is the kind of conceptual figure the guide
  recommends.

## 5. Major comments

1. **State Theorem B(i) and the "mechanism" at their true strength.** What is proved is: the
   group has order three (conceptual, via fixed points) and its Galois character equals that of
   `ker φ̂` (by comparing the discriminant of the fibre cubic with a Vélu computation). No map
   relating `J(X)^{A_5}` to `E_z` is constructed, although one should exist: `J(X)^{A_5}` is a
   Galois-stable subgroup of order three of `J[3]`, and `J ~ R_z^5`, so the fixed group ought to
   be the image or kernel of an explicit isogeny. Either construct this (it would turn a matching
   of characters into the claimed mechanism, and would explain why `X_0(3)` appears), or say in
   the abstract, in "The idea" and in the theorem that the isomorphism is abstract and that a
   canonical identification is open.

2. **Theorem B(iii) is an identity without a mechanism; Remark `rem:p2-origin` overinterprets
   it.** The statement proved is that two cubic étale algebras over `Q(h)` coincide. The remark
   concludes "the three equivariant presentations are the three-isogeny preimages of the class of
   a rational line". No map from presentations to `E_z` or from lines to presentations is given,
   the identification is up to sign and through the abstract isomorphism of (i), and the paper
   does not say how `P_2` was singled out or what happens for `P_1`. A reader needs: (a) the
   statement that `δ(P_1) ≠ ±δ(P_2)` (true at `h_0 = 3, 7` by my check), or its exact relation;
   (b) the mathematical definition of the candidate set from which `P_2` comes; (c) the remark
   reworded to "has the same class as"; (d) ideally, a conjecture or open problem asking for the
   geometric correspondence. Without these the result reads as a numerical coincidence promoted
   to an explanation.

3. **Repair or weaken the "forced by symmetry" claim** (3.4), in the remark and in the
   introduction, and replace the circular parenthesis by the constancy argument for
   `|H^1(A_5, H_1(J,Z))|`. The latter is the real conceptual reason no smooth member is a branch
   value and deserves a lemma; it also shows the degree of `π` equals `|J^{A_5}|` for a structural
   reason.

4. **Close the rationality gap in Theorem B(ii)** (3.7): give a `k`-model of `J^{(2)}` or avoid
   it, and cite the Galois-equivariance of Abel–Jacobi on the relevant cycle classes.

5. **Correct the headline statement of Theorem A for singular members** (3.3) and reconcile the
   two definitions of presentation. Consider adding the extra presentations (`Sym³U ⊕ U` for the
   chordal pair, `3 ⊕ 3'` for a nodal member) as a remark: they complete the picture for singular
   members and connect to Tschinkel–Zhang's `S_5`-cover presentations.

6. **State the unirationality consequence.** Ballard–Duncan–Zhang's Rem. 5.6 says that the
   Pfaffian property together with their Thm. 3.3 gives `A_5`-unirationality of the smooth
   members. Theorem A therefore yields a second proof of their Thm. 5.4 along the route they
   proposed. The paper mentions only that they proved unirationality "by another route". A
   two-line corollary would make the paper's relevance to its primary audience explicit. On the
   same point, the introduction quotes their remark that no conceptual reason is known; say
   plainly that existence here is by computation and that Theorem B explains the number of
   presentations, not their existence. (The existence question has a clean form the paper could
   record: the fixed set is non-empty iff the class of `J^{(2)}` in `H^1(A_5, J(C))` vanishes.)

7. **Section 4.3: credit, attribution, and what is determined** (3.10). Reframe parts (1)–(2) as
   recalled, fix the André–Oort attribution, drop or prove maximality, and state that the
   arithmetic group of the component is not determined.

8. **Unsupported assertions about endomorphism rings** (3.14) and the dependence of Section 5.4
   and of two remarks on companion lattice models: give statements with hypotheses or remove.

9. **Clean the verification programs of process residue** and stale replay paths (3.15), and
   correct the trust paragraph of the introduction so that it describes Theorem C accurately
   (3.9).

## 6. Minor comments (line numbers in the `.tex`)

- 59–63 (abstract): "these presentations form a projective line": say "the equivariant skew
  matrices on `Sym^5U` form".
- 87: "the Paley conference matrix" appears before its definition at 250; add a forward clause.
- 90–92: cite the unirationality theorem here, not only in "Earlier work".
- 107: "on no line of it": reword.
- 121: "The `Sym^5` papers": use titles.
- 128–130: `z = (η(τ)/η(3τ))^{12}` in the introduction is a convention; the sentence "which
  exchanges the Segre and conference cubics" needs "the cusps, which are".
- 150–152: "isomorphic `Q`-torsors up to sign": define once ("isomorphic after possibly composing
  with `−1` on the group").
- 173–177: see Major 3.
- 196–198: see 3.9 and 3.15.
- 222–223: "the multiplicity-two count": undefined at this point; say "that `H` occurs twice in
  `∧²V`".
- 240: characteristic conventions exclude `2, 3, 5`, while Theorems B and C need characteristic
  zero and Theorem A needs `p ≥ 7`; state once which sections use which.
- 264: `Prop. "Singular members"` is stated "in characteristic zero"; item (5) of Theorem
  `thm:pfaffian` uses singularity of the branch members in characteristic `p ≥ 7`. Add "the four
  branch members are singular in every characteristic `p ≥ 7` by specialisation".
- 278: "non-modular point" (3.10).
- 285–288: say that `Sym³U ≅ Sym³U'` and `Sym^4U ≅ Sym^4U'` as `2.A_5`-modules; the
  classification uses both.
- 342–347: the remark on the sign of `√5` belongs before the theorem or in the proof.
- 364: Klein row, sign conventions (3.13).
- 396–397: "`M_2 ≡ 2M_1` modulo 7" is surprising and unexplained; one clause on why (or "by
  inspection of the certificate") helps.
- 406–409: "The shape is forced" covers the `α³` and `α²β` coefficients only; say so.
- 420–421: "Since `c` lies in the span of `J` and `K`, the labelling of the six pairs is a
  `PSL_2(F_5)`-labelling" is too compressed for a step that carries equivariance. Spell out: the
  group permutes the six axes; `c` built with this labelling is invariant; the stabiliser of the
  triangle-sign partition is `PGL_2(F_5)`; hence the permutation action is the `PSL_2(F_5)`
  action.
- 427: resultant, which coordinate (3.2).
- 444: "the determinant `2^8·5^{10}` of norm of the five forms": garbled.
- 446–448: "`p ≥ 7`, where the character count is ordinary because `p ∤ 120`": also note that
  `Sym^8U` need not be `SL_2`-irreducible in small characteristic, which is why the count is done
  for the finite group.
- 462: "the same with `U'` in place of `U`": add that the Pfaffian is then the other chordal
  cubic.
- 470: "If `V'` has a summand `1` and no `5`, or `V' = 4 ⊕ 1 ⊕ 1`": the second case is included
  in the first.
- 486–501: see Major 3.
- 533–541: comparison remark, undefined vocabulary; also "They live at different primes".
- 554–556: say that the twist statements are as Galois modules over `k(z)` or over `k` at a
  given `z`.
- 571–574: "It does not lift to `P^1_ρ`" is a good observation; add the consequence that the
  torsor is not Fricke-symmetric, which bears on Major 1 (`ker φ̂` versus `ker φ`).
- 597–601: "the untwisted curve": name the model.
- 606–607: see Major 7.
- 618: "this `A_5`-type" is used before being defined.
- 647–649: cite Jordan–Zassenhaus.
- 662–669: see 3.10.
- 672–673: see 3.10.
- 684–685: define `J^{(2)}` precisely (classes of one-cycles of degree two modulo the relation
  used; a torsor under `J` over `C`).
- 707–709: "All three constructions are canonical, so they commute ... with the Galois action":
  see Major 4.
- 763–764: same.
- 789: `δ(Y)` notation clash.
- 798–802: the truncated numerator of `X(ρ)` in a proof serves no purpose; state its degree and
  refer to the certificate, or print it in the appendix.
- 811–816: `h_0 ≠ 1` unnecessary (3.8); also the corollary's last clause should say
  "`R(Q)/φ̂E(Q)`" with the curve subscripts consistent with the first sentence.
- 840–841: "is open" belongs in Section `sec:open` only (it is repeated there).
- 867–870: replace the search description by the norm-three argument (3.11).
- 896: "`j(R_5) = 2^{14}/5`": correct; note that `R_5` here means the `j`-invariant of the point,
  since the model `R_z` is singular at `z = 5`.
- 911–912: "both statements are exact computations": point to the certificate once in Section
  `sec:verification`, not here (the guide asks proofs not to carry audit remarks; this one is
  mild).
- 921–925: add the Schur and outer-automorphism sentences (3.12).
- 962–968: "correspondingly, Klein's cubic has bad reduction at `11` only": give a reference.
- 979–983: see 3.14.
- 995: "The curve `R_z` over the `h`-line is an elliptic K3 surface": correct by my count of
  fibres (`I_2`, two `I_0^*`, two type II, and a fibre of Euler number six at infinity); a
  half-line of justification would help.
- 998–1001: characteristic three and five are excluded by the conventions; rephrase as a
  question about reductions of the integral model.
- 1053–1055: add the Galois-equivariance caveat next to the automorphism-equivariance one.
- Bibliography: five of the author's own preprints carry Propositions `prop:singular`,
  `prop:hauptmodul` and `prop:isogeny`. For a journal submission, say in the introduction which
  results of this paper are independent of them. By my reading Theorem A and Theorem B(i)–(ii)
  depend only on the list of singular members; that is worth stating.

## 7. Passages judged strong

- The proof of Lemma `lem:rational-rho`: a clean rigidity argument that sidesteps the field of
  definition of `V`.
- The "Galois structure" paragraph of Theorem `thm:torsor`: affine permutations of `F_3`, sign
  equals linear part. Short, memorable, and exactly at the point where understanding is won.
- The "Order three" paragraph together with Lemma `lem:fixed-instantons`: the imported results
  are used within their hypotheses and the case analysis is complete.
- The "Classification" paragraph of Theorem `thm:pfaffian`: complete, and each case closes by a
  different one-line mechanism (`SL_2`-equivariance, rank two, determinantal singularities).
- The roadmap sentence before the proof of Theorem `thm:pfaffian` ("The reader may skip the
  transvectant formulas; the outputs to retain are ...").
- "The idea" for Theorem B (lines 179–189), apart from the overstatement discussed in Major 1.
- The uniqueness halves of Proposition `prop:fermat` and Theorem `thm:klein`: the right tool
  (complements and `H^1`; the two classes of `A_5` in `PSL_2(F_11)`), though each needs two more
  sentences.
- "The prime `11` appears twice" paragraph.
- "Earlier work": accurate about Tschinkel–Zhang's criterion (checked against their Prop. 3.7)
  and about Ballard–Duncan–Zhang; neutral novelty statement.
- The verification table's plain labelling of point counts as "evidence, not proof".

## 8. Recommendation

**Revise and resubmit (substantial but bounded revision); the mathematics of the main theorems is
sound.** I found no error in Theorem `thm:pfaffian`, in Theorem `thm:torsor`, or in the location
and uniqueness of the Fermat and Klein members, and I confirmed the central computations
independently (the Hom dimension, the degree-three map and its branch set, the discriminant and
character match, the class-number-one table by a separate argument, and the torsor identification
at eight rational specialisations). Theorem A answers a question raised in the current literature
and Theorem B(i)–(ii) is a short, new and attractive argument.

The revision is needed because several sentences claim more than is proved, and a referee from
either community would stop at them: the introduction's Theorem A is false for singular members
under the paper's own definition; the "forced by symmetry" remark does not hold as argued and its
alternative justification is circular; the "mechanism" (abstract isomorphism with `ker φ̂`, and
the reading of (iii) as "preimages of the class of a rational line") is an identity of characters
and étale algebras, not a constructed correspondence; the Galois-equivariance underlying the
`k`-torsor structure is assumed without reference; Section 4.3 overstates its advance on Hartlieb
and misattributes André–Oort; and the endomorphism-ring claims at `z = 27` are unsupported. None
of these requires new mathematics to repair by weakening, and two of them (the constancy argument
for the fixed group, an explicit isogeny realising `J^{A_5}`) would, if carried out, make the
paper noticeably stronger. The notation overloads and companion vocabulary should be cleaned in
the same pass, the unirationality corollary added, and the verification programs stripped of
process residue.
