# Referee report: "An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve"

Cold read, 2026-12-05. Material read: `sym5_griffiths_tower.tex` and its four input files
(`imported-geometry.tex`, `local-classes.tex`, `tower.tex`, `independence.tex`), `refs.bib`,
`README.md`, `verification/README.md`, `verification/replay.sh`, the built PDF (text extraction,
no unresolved references), and the header of `literature-audit.md` shipped in the paper directory.
I did not open the two companion papers; every statement about them below is about how this paper
states its imports, not about whether the companions prove them. I ran `bash verification/replay.sh`
(passes) and separately recomputed the finite arithmetic with my own script (details in section 3).

## 1. Summary and contribution

Let `E` be the non-CM curve 176c2, `y^2 = x^3 - x^2 - 77x + 289`. A signed-symmetrizer projector
`Pi` on `E^5` cuts out `Sym^5 H^1(E)` in degree five, so every `Pi`-projected codimension-three
cycle is homologically trivial and has a 7-adic etale Abel-Jacobi class in `H^1(k, T)`,
`T = Sym^5 T_7(E)(-2)`. A companion paper supplies one such cycle `B` over `Q`, built from the Fano
surface of lines on a marked cubic threefold mapping to a 3-isogenous "root curve", and a local
detector at 23 that is nonzero on `B`.

The main theorem (Theorem 1.1) states that for every positive multiple `N` of three there is a
cycle `beta_N = Pi beta_N` with `Z_(7)` coefficients, defined over a number field of degree at
most `2*3^N` with solvable Galois closure, such that `B, beta_3, beta_6, ...` are linearly
independent in `Pi Griff^3(E^5_k)_Q` for `k = Q-bar` and `k = C`.

Mechanism. The Fano construction is a family over the `X_0(3)` parameter line. Walking a
non-backtracking chain of 3-isogenies from `E`, the parameter modulo a chosen prime over 23 runs
through the 3-cycle `9 -> 1 -> 13 -> 9` of the 3-isogeny crater (discriminant -83). At depth
`n` divisible by three, the parameter field `K_n` (degree `3^n`) has a prime `P_n` with completion
`Q_23` where the parameter is again congruent to 9, so the new cycle specializes to the same
special-fibre cycle as `B` and has nonzero integral local class; and a prime `Q_n` with residue
field `F_529` where the root curve has 493 points, which forces `H^1` of the local Galois group
with coefficients in the lattice to vanish. The 3-adic Galois image of the isogenous curve `E'`
is shown to be the full inverse image of a Borel subgroup, so the forward cubic stays irreducible
over the field `D` of definition of all earlier cycles; hence some `sigma` in `G_D` carries a prime
over `Q_n` to a prime over `P_n`, and `sigma y - y != 0` integrally for the class `y` of `beta_n`.
Since `E[7]` has image `GL_2(F_7)` and all fields are solvable, `H^1(L, T)` is torsion-free, so
the difference is nonzero rationally; a Hodge-type argument shows rational Abel-Jacobi classes in
this summand vanish on algebraically trivial cycles. A spreading-out argument passes from `Q-bar`
to `C`.

The new content of this paper is the tower, the two-prime local dichotomy at 23, the 3-adic image
computation, and the conjugation argument. The cycle `B`, the family, the specialization formalism
and the nonvanishing at 23 are imported.

## 2. Significance and scope

Infinite-dimensional Griffiths groups of explicit varieties over `Q-bar` are rare: the paper
correctly cites Schoen (Heegner cycles on the elliptic modular threefold), Lilienfeldt (Kuga-Sato
and CM products) and, closest, Shnidman-Sweeting (curves on `E^3` for a Legendre-type family via a
2-isogeny tower). The paper is candid that the idea of moving one cycle along an isogeny tower of
a fixed curve is theirs, and makes no priority claim. I find that positioning accurate and
appropriately modest.

What is new is (a) the summand: `Sym^5 H^1(E)` is the part of the motive of `E^5` that cannot come
from lower powers of `E`, and I know of no earlier example of an infinite-dimensional Griffiths
group in a `Sym^k`, `k >= 5`, piece for a non-CM curve over `Q-bar`; (b) the separation mechanism,
which replaces the quadratic-character eigenspaces of Shnidman-Sweeting by a comparison of integral
localizations at two conjugate primes, one of which has identically zero local cohomology. Point
(b) is a clean idea that should be reusable.

Limits on scope that the paper should state more plainly:

- One curve, one prime (23), one coefficient prime (7), all selected by numerical coincidence
  (crater of length three, 7 exactly dividing 21, 7 not dividing 493). No family statement and no
  indication of how often the coincidences recur.
- The title advertises "an infinite-dimensional Griffiths group on the fifth power of an elliptic
  curve". For any curve covered by Shnidman-Sweeting that statement is immediate from `E^3`
  (`Z -> Z x pt x E` embeds `Griff^2(E^3)` into `Griff^3(E^5)` with an obvious left inverse). The
  content here is the `Sym^5` summand; the title and first sentence of the introduction should say
  so. The paper does say it in the abstract.
- The "does not come from `E^3`" statement is only made for exterior products with divisors and
  only at the level of Abel-Jacobi images. A stronger and cleaner statement is available (major
  comment 4).
- The theorem is unconditional only modulo the companion preprint (major comment 1).

Literature coverage is adequate for the length. I could not verify the pinpoint citations to
Shnidman-Sweeting (Theorem C, Theorem 13.2, Remark 13.6 of a v1 arXiv preprint from the same
month); these should be rechecked against the final version.

## 3. Correctness

### 3.1 Proved in the paper: steps I checked and found correct

- Lemma 3.1 (local `H^1`). Weights: Frobenius on `Sym^5 V_7(R)(-2)` has absolute value `q^{1/2}`,
  so `H^0 = 0`; `V^vee(1) = V` (checked the twists); Euler characteristic zero for `p != 7`; the
  boundary isomorphism `(V/T)^G = H^1(L,T)`; injectivity of restriction; the mod-7 criterion. All
  correct. Good reduction is not needed for the first three assertions; only the unramified
  eigenvalue computation uses it.
- Lemma 3.2 (mod-7 image). Discriminant `-2^8 * 11^3`, `c_4 = 3712 = 2^7 * 29`,
  `j = -199794688/1331` (I recomputed `c_4^3/Delta`); `#E(F_3) = 5` (hand count), Frobenius
  polynomial `X^2 + X + 3` with discriminant `-11 = 3` a nonresidue mod 7; `v_11(j) = -3` prime to
  7 gives a transvection; irreducible plus transvection gives `SL_2(F_7)`. Correct.
- Lemma 3.3 (torsion-freeness). `SL_2(F_7)` perfect, so it survives in the image of `G_L` for `L`
  with solvable closure; `-I` acts by `(-1)^5 det^{-2} = -1`. Correct.
- Lemma 3.4 (moduli coordinate). Degree count, the identity `J_1(729/t) = J_3(t)` (checked), the
  four subgroups and removal of the backtracking factor. Correct; see minor comments on what is
  asserted versus proved (birationality, the eta-quotient).
- Lemma 3.5 (crater). Recomputed independently: `#E(F_23) = 21`; root models at `9, 1, 13` are
  `y^2 = x^3 + 21x + 12`, `x^3 + 8x + 10`, `x^3 + 12x + 19` with `21, 21, 27` points; quartic roots
  over `F_529` are `{1, 1 +- 7i, 12}`, `{13, 9 +- 6i, 16}`, `{9, 3 +- 7i, 3}`, matching the table.
- Lemma 3.6 (sibling). Recomputed: both root models at `3 +- 7i` are nonsingular with 493 points
  over `F_529`; trace 37; eigenvalues 3, 6 on `R[7]`; on `T/7T` the six eigenvalues are
  `3, 5, 6, 3, 5, 6` (I recomputed with `529^{-2} = 4` mod 7). None is 1. Correct. Note that the
  conclusion is twist-sensitive: the quadratic twist has 567 = 81 * 7 points and nonzero
  invariants. The paper is aware of this (the paragraph before the lemma and its last sentence),
  and the argument is right because the class of `X_t` lives on the displayed root model by
  definition. This point deserves more than two terse sentences (minor comment 9).
- Proposition 4.1 (3-adic image). Recomputed: the substitution with `h = 1512/11` carries `E_w`
  to `y^2 = x^3 - x^2 + 3x + 1` exactly; counts 10 and 18 at 7 and 13; the 3-division quartic
  `3x^4 - 4x^3 + 18x^2 + 12x - 13` (rederived from `b_2, b_4, b_6, b_8`) has roots `0, 5, 6, 12`
  mod 13. The group theory: non-scalar Frobenius at 7 with repeated eigenvalue `-1`, order six;
  `-I` and complex conjugation fill the diagonal quotient; `F_13 = I + 3M` with `tr M = -2`,
  `det M = 2`, discriminant 2 mod 3; I redid the matrix identities `U Y U^{-1} - Y = c(D - e)` and
  `U D U^{-1} - D = -2e = e`; the cubing congruence holds for `n >= 1`. Correct.
- Lemma 4.2 (transitivity, degrees). Fixing `t_1, ..., t_n` is equivalent to stabilizing the
  cyclic subgroup `C_{n+1}` (induction using automorphism group `+-1`); the elements `1 + 3^n M`
  fix `E'[3^n]` and permute the three cyclic lifts transitively. Correct.
- Local pair (4.1), definition of `psi_n`, `F_n`, degree `3^{n+2}`. Correct. Integrality of `t_n`
  at `Q_n` follows from monicity and unit `t_{n-1}`; fine.
- Lemma 5.1 (algebraically trivial implies zero rational class). The Hodge-type argument is
  correct: the image of `H^1(C)(-2)` is a sub-Hodge structure of the irreducible `Sym^5 H^1(E)`
  with no `(5,0)` part.
- Proposition 5.2 and the proof of the theorem over `Q-bar`. I followed the choice of primes, the
  existence of `sigma` in `Gal(L/D)`, the vanishing and nonvanishing of the two localizations, and
  the use of torsion-freeness. Correct. The linear-algebra step in the theorem's proof is correct.
- Passage to `C`. Standard and correct; the wording about "simultaneous conjugacy" is unnecessary
  because `A` is a `k_0`-algebra (minor comment 14).
- Imported arithmetic displayed in Section 2: `w = 9` mod 23; `R_9: y^2 = x^3 + 21x + 12`;
  `G_R = (0,9)` has order 21; `15 G_R = (5,14)`; `8 (5,5,2,0,1).(3,3,5,5,6) = 4` and
  `8 (5,5,2,0,1).(0,3,2,2,6) = 4` in `F_7`; the reductions of `kappa_w, kappa_0` carry `(5,14)` to
  `(4,12) = 2 (0,6)` on `E(F_23)`; `(0,6)` has order 7; the twist factor at `z = -11` is
  `(21/11)^2`; both model identities in (2.8) hold exactly over `Q`. All recomputed and correct.

I found no error in the mathematics that is proved in this paper.

### 3.2 Imported, and whether the imports are stated exactly

Everything below is taken from two Zenodo preprints by the same author (versions v0.6.0 and
v0.8.0). None of it can be verified from this paper.

- The marked cubics, five edge maps, the cycles `Z_s`, `X_z`, `B`. Stated with formulas, but
  several imports are variants rather than quotations: `X_z` is "the direct trace construction of
  [Family, section 2], extending [Selmer, Definition 2.7 and section 2.5]"; the smooth locus is
  "the direct version of [Family, section 2, conditions (U2)-(U4)]; only the two direct markings
  are imposed here". A reader cannot tell whether the object used here is literally defined in a
  companion or is a modification made in this paper. This is not exact.
- Isogeny transport (2.7) and the specialization identity (2.9) are cited to "the proof of"
  Proposition 2.11 and "the proof of Theorem 3.2, Steps 1 and 7", with the remark that the argument
  "depends only on the local ring, not on a global field of definition". Identity (2.9) is used
  here for cycles defined over `K_n`, not over `Q`, so what is used is a generalization of a proof
  step, not a stated result. This is the least exact import and it is load-bearing (Lemma 3.7).
- The detector `Lambda_p` (Theorem 3.2(1), (2) of the Selmer paper): stated precisely enough to
  use, and used only for `B` over `Q`, which matches the stated hypotheses. The sentence "its
  construction factors through localization and the inverse of inflation on unramified classes" is
  the property actually needed (nonzero value implies nonzero special-fibre class) and should be
  a displayed part of the imported statement with a pinpoint.
- The value `Lambda_23(cl B) = (0,6)`: the raw rows and the "detector identity"
  `log lambda = 8 (5,5,2,0,1).r` are both computer outputs of the companion. The paper displays
  only the final dot product.

### 3.3 Checked only by computation or consistency

- In this paper: root tables, point counts, the model scaling and the mod-13 roots. These are
  exact, small, replayed by the package, duplicated by a second program, and I reproduced all of
  them independently. They are also hand-checkable as the appendix says. No concern.
- In the companion: smoothness of the two cubics and the incidence curves at `s = +-3` mod 23; the
  raw detector rows; the detector identity over `F_7`. This is the single nonvanishing input on
  which every assertion of the paper (including `B != 0`) rests, and the package of this paper
  does not replay it. The only internal consistency signal visible here is that the two markings
  give the same value 4.
- The verification README is properly careful that sample identities and point-count agreements
  at other primes are consistency tests and not proofs.

## 4. Exposition and organization

The paper is short and the logical skeleton (dependency table, then imports, local, tower,
independence) is good. The dependency table and the appendix separating "computed here" from
"computed there" are exemplary and should be kept.

Weaknesses:

- Section 2 is the hardest part to read and the least useful as written. Section 2.1 reproduces
  incidence formulas that the reader cannot verify and that the argument never uses, while the two
  statements that are used in generalized form (transport and specialization) are given as prose
  with "proof of" citations. I would invert this: cut 2.1 to a paragraph, and state the used facts
  as numbered propositions with hypotheses.
- The main theorem is stated before `Pi` and `B` are defined, and the introduction never says in
  one sentence why only multiples of three occur (the crater has period three, and at residue 1
  the marking `s = 1` is excluded, at residue 13 the local group vanishes). The second reason is
  never stated anywhere.
- Notation is overloaded: the parameter is `z` in Section 2 and `t` afterwards; depth is `N` in
  the theorem and `n` in the body; `B` is the cycle, a polynomial `B(v)` and a Weierstrass
  coefficient; `D` is a field, a diagonal matrix and the curve `D_s`; `L` is a field and a line;
  `w` is a parameter and a plane coordinate; `h` is a scaling and `h_2, h_5` are permutations;
  `M` is a matrix and `M_2` the matrix ring; `T` and `T_1`; calligraphic `O` is an orbit and a
  valuation ring.
- Proofs are compressed to the point of being telegraphic in places (Lemma 3.7 second paragraph,
  the last paragraph of Section 4, the `C` argument).

Abstract and README lede. Both state the object (the symmetric-fifth summand of the rational
Griffiths group of `E^5`, `E` = 176c2), the result (infinite-dimensional over `Q-bar` and `C`,
with degree bound `2*3^N` and solvable closure), the mechanism (3-isogeny tower, two primes over
23 with nonzero and zero integral localization, a Galois element exchanging them) and one boundary
(products of cycles on `E^3` with divisors do not reach the summand). They agree with each other;
the README's first three sentences are the abstract's, and its second paragraph is a slightly more
concrete version of the abstract's mechanism sentences (it names the Fano cycle and the count
493). Two gaps, in both: neither says that the curve is non-CM (the mechanism and the `E^3`
remark both need it), and neither says in the lede that the nonvanishing at 23 is imported from a
companion preprint and rests on a computer enumeration there. The README does say this in its
table; the abstract says nothing. For a result whose validity depends entirely on that input, one
clause in the abstract is warranted. The abstract's final inference ("so the classes do not arise
from cycles on `E^3` in this way") is correct but weaker than it sounds; see major comment 4.

## 5. Major comments

1. **The theorem is conditional on an unrefereed companion, and the decisive input is not
   reproduced.** The nonvanishing `Lambda_23(cl B) != 0` carries the whole paper. It depends on
   (i) the detector theorem, a nontrivial statement that an intersection number with Frobenius
   graphs on the special fibre computes a functional on `H^1(Q, T)` modulo 7, and (ii) two exact
   computer computations (raw fixed-line rows; the detector identity). Both live in a preprint at
   version v0.6.0. A journal cannot accept this paper before that one is refereed, or without the
   input being made verifiable here. I ask for at least: the companion submitted together or its
   status stated; the detector computation at 23 replayed in this paper's package (the README says
   explicitly that it is not); and, if at all possible, a second independent certificate of
   `cl(X-bar_9) != 0` in `H^1(F_23, T/7)` that does not pass through the detector identity.
2. **State the imports as exact statements.** Replace "this is the argument of the proof of
   Theorem 3.2, Steps 1 and 7" and "these facts follow from the proof of Proposition 2.11" by
   numbered propositions with full hypotheses, and either cite a numbered statement of the
   companion that says exactly that, or prove them here. In particular the specialization identity
   (2.9) for a relative `Pi`-projected cycle over an arbitrary henselian discrete valuation ring
   is used beyond the setting in which the companion applies it (global field `K_n`, not `Q`) and
   needs a self-contained proof: cycle class on the regular total space, proper base change,
   compatibility of the cycle class with specialization, and the projector identification. It is a
   page, and it is the hinge of Lemma 3.7.
3. **Say exactly which object is imported and which is new in the "direct" construction.** The
   half trace `X_z`, the "direct smooth locus", and "only the two direct markings are imposed
   here" indicate that this paper uses a variant of the companions' construction. Give the
   definition in full here and state precisely which companion results are being applied to it and
   why their proofs apply. Also state what kind of computation certifies smoothness of the cubic
   threefolds over `F_23`: geometric smoothness is not decided by enumerating rational points, so
   "exact computer enumeration" in the dependency table needs to be made precise.
4. **Upgrade the `E^3` remark to a proposition, and state its limit.** The representation-theoretic
   fact is stronger than what is claimed: for non-CM `E` and every `m <= 4`, the Abel-Jacobi
   targets of `E^m` contain only `Sym^k H^1(E)` with `k <= m`, so no correspondence from any
   `E^m`, `m <= 4`, to `E^5` has a nonzero component into the symmetric-fifth summand; products
   with divisors are one special case. State and prove this (two lines by Schur's lemma for
   `SL_2`). At the same time say plainly that this is a statement about Abel-Jacobi images, and
   that without it the infinite-dimensionality of `Griff^3(E^5)` as a whole would follow from
   `E^3` whenever the Shnidman-Sweeting theorem applies; note whether their hypotheses hold or
   fail for 176c2 (the curve does not have full rational 2-torsion, so their family does not
   contain it). Adjust the title or first paragraph so the summand is in view from the start.
5. **Explain the restriction to depths divisible by three and the role of the twist.** State in
   the introduction that the crater at 23 has period three, that at residue 1 the construction is
   undefined (`s = 1` is excluded) and at residue 13 the root model has 27 points and zero local
   cohomology, so only the return to 9 gives a nonzero local class. Expand the twist discussion
   around Lemma 3.6 into an explicit remark: the vanishing holds for the displayed root model with
   493 points and fails for its quadratic twist with 567 points, and the class of `X_{t_n}` lives
   on the former over `K_n` before any quadratic extension. As written, a reader has to rediscover
   why the two sentences about the "Fricke twist" are there.

## 6. Minor comments

1. Abstract and README lede: add "non-CM"; add a clause that the nonvanishing at 23 is imported
   (see section 4).
2. Section 1, heading "Cycles on one elliptic fivefold": nonstandard term for `E^5`; the heading
   also does not say that this is the introduction.
3. Section 1, Theorem 1.1: `Pi`, `B` and `Pi Griff` are used before definition. Move the two-line
   definitions of `Pi` and of the summand ahead of the theorem.
4. Section 1: "The first new class has a field of definition of degree at most 54" - say "is
   constructed over a field"; the last paragraph of the related-work discussion correctly
   distinguishes construction fields from minimal fields.
5. Dependency table: the row "Fano cycles, projector, `B`, transport and specialization ... proved
   there" overstates exactness given major comments 2 and 3.
6. Section 2, opening: `T_R` is defined here and again at the start of Section 3; keep one.
7. Section 2.1: `calligraphic O` (orbit) clashes with the valuation ring of Section 2.3; `w`
   (plane coordinate) with `w = -729/11`; `B(v)` with the cycle `B`. The phrase "with the sign
   convention used for the detector" is undefined here.
8. Section 2.3, detector: the set `{2,3,5,7,11}` and the scalar 8 in `8 (5,5,2,0,1)` (which is 1
   in `F_7`) are unexplained; either explain the normalization or drop the factor. "Table 2",
   "Table 3" here and "Table 9", "control K1" in the appendix refer to the companion's internal
   labels; a one-line description of each would help.
9. Section 3, paragraph before Lemma 3.6 ("The Fricke twist ... introduces no additional twist in
   the following count"): too terse; see major comment 5.
10. Section 3, first paragraph: the Bloch-Kato / Niziol sentences are, by the paper's own
    statement, not used. Delete or move to a remark.
11. Before Lemma 3.4: `t` is introduced as the eta-quotient but the lemma proves only that `t` is
    a coordinate on `X_0(3)`; the eta-quotient identification is neither proved nor needed. The
    proof also asserts birationality of `t -> (J_1(t), J_3(t))` without argument and uses
    `J_3(729/t) = J_1(t)` implicitly. The parameter is `z` in Section 2 and `t` here; unify.
12. Lemma 3.5, proof: the last sentence about "the verification files" belongs in the appendix.
13. Lemma 3.7, proof: `[Stacks]` and `[RuddSelmer]` are cited without tag or statement number;
    "The incidence open meets the generic fibre by flatness" and "smoothness of the proper flat
    models follows from smoothness of the special fibre" each deserve one more clause. The lemma
    statement says `mathcal K_v = Q_23`; say that `t` lies in `mathcal K`.
14. Proof of Theorem 1.1, `C` case: since `A` is a `k_0`-algebra and the cycles are defined over
    `k_0`, the fibre at a closed point is a relation among the same cycles after choosing a
    `k_0`-embedding of the residue field into `Q-bar`; the "simultaneous conjugacy" and "inverse
    conjugation" sentences can go. A reference for injectivity of `Griff(X_{Q-bar}) ->
    Griff(X_C)` would let the paragraph shrink to two lines.
15. Section 4, Lemma 4.2: the statement indexes roots of `g_{t_{n-1}}`, the proof speaks of
    `C_{n+1}` and `1 + 3^n M`; add one sentence tying `t_n` to `C_{n+1}`. "descent of
    `R_{t_m} = E'/C_{m+1}` itself is treated after this proof" - give the paragraph a label.
16. Section 4, definition of `psi_n`: the route `E'/C_{n+1} -> E' -> R_w` is `[3]` composed with
    a degree-`3^n` isogeny; any isogeny of degree prime to 7 would do, and saying so would remove
    a moment of confusion. `beta_n = Pi (psi_n^{x5})_* X_{t_n}`: the `Pi` is redundant.
17. Section 4, last paragraph: `F_n` depends on the choice of `iota_n`; say that `beta_n` depends
    on this choice only up to sign and that the sign is irrelevant.
18. Proposition 5.2, proof: state the convention for the action of `sigma` on `H^1(L, T)` and on
    primes so that `loc_P(sigma y) = sigma loc_{sigma^{-1} P}(y)` is explicit. "Choose a prime `v`
    of `D` over `P_{n-1}`": note that `D_v` may be a proper extension of `Q_23` and that this is
    why Lemma 3.1's injectivity of restriction is needed.
19. Lemma 5.1: "its Hodge group on `H^1` is `SL_2`" also appears in the introduction; fine, but
    the lemma should say that the map on `H^1(L', -)` is zero because the map of coefficient
    modules is zero, which is what the Hodge argument gives.
20. Theorem 1.1 uses `N`, the body uses `n`.
21. Appendix: "Every value they establish is printed where it is used and can be checked by hand"
    - true for the counts over `F_23`, a stretch for 493 points over `F_529`.
22. Source only: the macros `\uses`, `\coverage{absent}`, `\imports`, `\evidence` are invisible in
    the PDF but ship in the TeX source; harmless, though "coverage absent" will puzzle a reader of
    the source.
23. Bibliography: both companions and both Shnidman-Sweeting papers are version-pinned preprints;
    pinpoint citations into them should be rechecked at proof stage. `ShnidmanSweetingFamilies`
    has no hyperlink while `ShnidmanSweeting` has one.

## 7. Recommendation

**Major revision.**

The idea is good and, as far as I can check, the arguments that belong to this paper are correct:
I verified every proof step in Sections 3-5 and reproduced every finite computation of this paper
independently, and found no error. The result, an infinite-dimensional Griffiths group in the
`Sym^5` summand of `E^5` for an explicit non-CM curve over `Q-bar`, is of real interest and the
two-prime integral localization argument is a neat contribution.

The revision is "major" for reasons of verifiability rather than of error. The theorem stands or
falls with one nonvanishing input from an unrefereed companion, that input is not replayed here,
and several imports are cited to proofs or to variants of constructions rather than to exact
statements, one of them (specialization over a general henselian base) in a generality the
companion does not state. Once the imports are made exact (major comments 2, 3), the decisive
computation is made checkable from this paper (major comment 1), and the scope statements are
sharpened (major comments 4, 5), I would expect to recommend acceptance, contingent on the
companion paper's detector theorem surviving its own refereeing.

## Process detail and AI disclosure (separate list)

- AI assistance disclosure: **present** in the manuscript (unnumbered final section) and in the
  README, with identical wording.
- Manuscript text (PDF): no mention of reviewers, referees, drafts, forecasts, registration
  timing, corrected-mistake history or internal task identifiers. Borderline items: "the control
  K1 of that paper" and the program names `twist_fixed_lines`, `rational_pair_97`,
  `detector_rows` in the appendix are internal labels of the companion's package.
- TeX source only: the annotation macros `\uses`, `\coverage{absent}`, `\imports`, `\evidence`
  on every statement are internal tooling metadata.
- README: "cited at version v0.6.0" (a version pin, acceptable); the table rows "Statement map,
  import registry, abstract and README ledes - source consistency only" and "Published PDF equals
  a clean build" describe internal tooling (`make check`, `make release-check`); not harmful, but
  they are process, not mathematics.
- `literature-audit.md`, tracked in the paper directory and therefore part of the public package,
  is process detail throughout: read-depth bookkeeping per source, "MathSciNet was not reached",
  "no forward-citation screen was run", "the paper's own claim-proof-novelty ledger does not exist
  and no row was created", and a discussion of whether a priority sentence is warranted. It also
  records that none of the external works was read at full text, while the manuscript cites
  several with pinpoints (Jannsen (3.23), Bosch-Lutkebohmert-Raynaud section 1.2, Niziol Theorem
  3.2, Shnidman-Sweeting Theorem C / Theorem 13.2 / Remark 13.6) and the AI disclosure says the
  author "checked ... cited sources". The author should either reconcile these or decide whether
  this file belongs in the public package.
- No internal task identifiers found in the manuscript, README or verification README.
