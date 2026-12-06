# Referee report (cold read): "An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve"

Author of manuscript: Tavis Rudd. Version read: sources and built PDF in
`papers/sym5-griffiths-tower/` as of 6 December 2026 (PDF, all `\input` files, appendix,
bibliography, `README.md`, `verification/`). Companion consulted read-only:
`~/src/math-papers/sym5-fano-selmer` (text and verification package) and, for one sentence,
`sym5-fano-family`. No drafting history, earlier review or response was read.

Recommendation: **minor revision, with acceptance conditional on the refereed status of the
companion [24]** (reasoning in Section 7).

---

## 1. Summary and contribution

Let `E` be the non-CM curve `176c2` and `Π` the idempotent correspondence on `E^5` cutting out
`Sym^5 H^1(E)` in degree five. The paper proves (Theorem 1.1) that the `Π`-part of the rational
Griffiths group `Griff^3(E^5_k)_Q` is infinite-dimensional for `k = Q-bar` and `k = C`, by
exhibiting classes `B, β_3, β_6, ...` that are linearly independent, with `β_N` defined over a
field of degree at most `2·3^N` with solvable Galois closure.

The construction and proof run as follows.

1. A companion paper [24] attaches to each marked member of an `A_5`-invariant pencil of cubic
   threefolds a cycle `Z_s` on `R_z^5` (the Fano surface pushed forward by five "edge maps" to an
   elliptic curve `R_z`, antisymmetrised by `[-1]` and projected by `Π`). The parameter `z` is a
   coordinate on `X_0(3)`. The half-trace `X_z` over the two markings is defined here for every
   "admissible" `z`; at `z = w = -729/11`, transported to `E`, it is the companion's cycle `B`.
2. Walking along non-backtracking 3-isogeny paths from `E' = E_w` gives parameters `t_n` generating
   fields `K_n` of degree `3^n` (Proposition 4.1: the 3-adic image of `E'` is the full Iwahori
   subgroup; Lemma 4.2). Modulo a fixed prime over 23 the parameters cycle `9, 1, 13, 9, ...`.
3. When `3 | n`, at the chosen prime `P_n` the cycle `X_{t_n}` has the same special fibre as `X_w`,
   so its 7-adic Abel–Jacobi localisation is the (injective) inflation of one fixed class over
   `F_23` (Proposition 3.7, Lemma 3.8). That class is nonzero because `loc_23 cl(B) ≠ 0`, the single
   essential import from [24]. At the other prime `Q_n` of `K_n` above `P_{n-1}` the root curve has
   `493` points over `F_529`, and the whole local group `H^1` vanishes (Lemma 3.6).
4. A Galois element fixing the field of definition of all earlier cycles moves a prime above `Q_n`
   to one above `P_n` (irreducibility of the forward cubic over that field), hence moves the
   integral class of `β_n`. Torsion-freeness of global `H^1` over fields with solvable closure
   (surjectivity mod 7, Lemma 3.2–3.3) makes this a rational statement, and a Hodge-type argument
   (Lemma 5.1) shows algebraically trivial cycles have zero rational class. Independence follows by
   induction on the largest index; spreading out transfers it to `C`.
5. Proposition 5.3: `Π ∘ Γ_*` kills Abel–Jacobi classes of homologically trivial cycles on `E^m`,
   `m ≤ 4`, so the span of the new classes meets the span of such images trivially.

The contribution of this paper proper is items 2–5 together with the specialization statement of
item 3; item 1 and the nonvanishing at 23 are imported.

## 2. Significance and scope; literature positioning

**What is new.** To my knowledge of the cited literature, infinite-dimensionality of a Griffiths
group for a *fixed* variety over `Q-bar` was previously available for elliptic modular
threefolds / Kuga–Sato varieties and their products with CM powers (Schoen, Lilienfeldt), and,
since 30 November 2026, for `E^3` for 100% of a Legendre family (Shnidman–Sweeting). The present
result concerns a different summand (`Sym^5` on `E^5`, codimension three), a non-CM curve, and
cycles that are not diagonal/Ceresa-type but come from Fano surfaces of cubic threefolds. The
separation device (two primes of the tower field over one prime, one with nonzero and one with
identically vanishing local cohomology, exchanged by Galois) is simple and seems reusable. The
manuscript makes no priority claim and credits Shnidman–Sweeting for the idea of moving a cycle
along an isogeny tower; that positioning is fair.

**Limits of scope that the reader should be told more plainly.**

- One curve, one coefficient prime (7), one auxiliary prime (23), one isogeny degree (3). Nothing
  is said about which features are forced and which are accidents of the example (see Major
  comment 3).
- The result is unconditional only relative to [24], an unrefereed preprint by the same author.
  The entire infinite family rests on one residue `4 ∈ F_7` computed there.
- The family companion [25] already proves Griffiths rank at least two for density-one members of
  the family; this paper upgrades two to infinity at one member. That relation deserves one
  sentence more than the current "two Fano classes persist as the elliptic curve varies".

**Literature.** The related-work section is accurate as far as I could check. I confirmed on arXiv
that 2612.00332 and 2612.00336 exist with the stated authors and titles, and that the abstract of
2612.00336 announces infinite-dimensionality of `Gr_1(E^3) ⊗ Q` over `Q-bar` for many `E`; I did
not verify the pinpoints "Theorem C, Theorem 13.2, Remark 13.6" or the description of their proof
("Nori's character eigenspaces ... and a norm computation"). The other classical citations
(Griffiths, Clemens, Voisin, Ceresa, Nori, Bardelli, Colombo–Pirola, Fakhruddin, Bloch, Zelinsky,
Schoen, Lilienfeldt, Gao–Zhang, Kerr–Tayou) are used only for attribution; I checked them against
memory, not against text. Missing from the discussion and worth a sentence: Schoen's and
Rosenschon–Srinivas-type results on Griffiths groups modulo `n` / torsion phenomena are not
needed, but the *Bloch–Beilinson prediction* for this specific motive is: infinite-dimensionality
predicts unbounded growth of `ord_{s=3} L(Sym^5 E / F_n, s)` along the tower; a remark on root
numbers or on why growth is expected in the Iwahori tower would place the result.

## 3. Correctness

I separate (a) what is proved in the manuscript, (b) what is imported and how exactly, and
(c) what is computation only.

### 3(a) Proved here — checked step by step

| Statement                                  | Verdict                                                                                   |
|--------------------------------------------|-------------------------------------------------------------------------------------------|
| Lemma 2.2 (transport under isogeny)        | Correct. Standard.                                                                        |
| Lemma 3.1 (local `H^1`)                    | Correct. Weights, self-duality `V^∨(1) ≅ V`, Euler characteristic all check.              |
| Lemma 3.2 (mod-7 image `GL_2(F_7)`)        | Correct. Recomputed `Δ = -2^8·11^3`, `c_4 = 3712`, `#E(F_3) = 5`, `-11 ≡ 3` nonsquare.    |
| Lemma 3.3 (torsion-freeness)               | Correct (perfectness of `SL_2(F_7)`, `-I` acts by `-1` on `Sym^5(-2)` mod 7).             |
| Lemma 3.4 (moduli, Fricke, forward cubic)  | Correct; `J_1(729/t) = J_3(t)` rechecked symbolically. Wording needs repair (Minor 6).    |
| Lemmas 3.5, 3.6 and the vanishing remarks  | Correct. All eigenvalue lists recomputed by hand (see 3(c)).                              |
| Proposition 3.7 (specialization)           | Correct in substance; the Gysin map needs a sharper reference (Minor 9).                  |
| Lemma 3.8 (return)                         | Correct given the import. Admissibility, Néron extension, density argument all hold.      |
| Proposition 4.1 (3-adic image)             | Correct. I re-derived every matrix identity (see below).                                  |
| Lemma 4.2 (transitivity, degrees)          | Correct.                                                                                  |
| Construction of `ψ_n`, `β_n`, `F_n`        | Correct; `ψ_n` contains a redundant factor `[3]` (Minor 8).                               |
| Lemma 5.1 (algebraically trivial ⇒ 0)      | Correct.                                                                                  |
| Proposition 5.2 (moving)                   | Correct. I checked the prime bookkeeping `v`, `P_n`, `Q_n`, `𝔓`, `𝔔` and the conjugation.  |
| Theorem 1.1, both fields                   | Follows. The spreading-out paragraph is standard; one phrase is confusing (Minor 12).     |
| Proposition 5.3 (lower powers)             | Correct *as stated in the proposition*; misquoted in abstract/intro/README (Major 2).     |

Details worth recording.

- *Proposition 4.1.* `F_7` has trace `-2`, so characteristic polynomial `(X+1)^2` mod 3 and
  discriminant `-24`, not divisible by 9, hence non-scalar mod 3; its square and cube give the
  unipotent generator and `-I`; with complex conjugation the mod-3 image is the full Borel. For
  `F_13 = I + 3M`: `tr M = -2`, `det M = (13 - (-4) + 1)/9 = 2`, discriminant `≡ 2` mod 3, a
  nonsquare, so `M-bar` has no invariant line. With `U = 1 + e_12`: `U f U^{-1} - f = D - e` and
  `U D U^{-1} - D = e` (mod 3; exactly `-2e`), as printed. The Lie-type subspace `W` is therefore
  all of `M_2(F_3)`, and the cubing lemma lifts. The division quartic `3x^4-4x^3+18x^2+12x-13` is
  the correct `ψ_3` of `y^2 = x^3 - x^2 + 3x + 1`, and the scaling `h = 1512/11` is exact.
- *Proposition 5.2.* The delicate point is handled correctly: at `𝔔` the group
  `H^1(L_𝔔, T_E)` need not vanish (over `F_{529^2}` the eigenvalue 1 reappears), but the class is
  the restriction of an element of the zero group `H^1((K_n)_{Q_n}, T_{R_{t_n}})`, taken on the
  root model before the quadratic twist to `E'/C_{n+1}`. The paragraph "Where the local groups
  vanish" makes exactly this point and is valuable.
- *Lemma 3.8.* Nonvanishing of `cl(X-bar_9)` is obtained by applying the specialization identity to
  `t = w` and quoting `loc_23 cl(B) ≠ 0`. So the paper needs from [24] only this nonvanishing, not
  the value `(0,6)`; this robustness should be stated (it means sign and unit normalisations in
  [24] are irrelevant here).

I found no error in the arguments of this paper.

### 3(b) Imported — exactness of each import

Checked against the companion text in `~/src/math-papers/sym5-fano-selmer` (label numbers read
from its `.aux`; the checkout carries no version tag, so I could not confirm it is the cited
v0.6.0, but every cited number resolves to the intended statement).

| Cited item of [24]                          | Used for                                    | Exact?                                                                 |
|---------------------------------------------|---------------------------------------------|------------------------------------------------------------------------|
| §2.2, Lemma 2.2                             | models `R_z`, `E_z`, `κ_w`, `κ_0`, twist    | Exact. Also re-verified numerically. Not listed in Table 1 (Minor 1).  |
| Def. 2.3, Prop. 2.4(1)                      | edge maps and their relations               | Exact; the manuscript adds explicit hypotheses the companion leaves to "general `L`". |
| Def. 2.5, Prop. 2.6                         | projector, `Π H^6 = H^1(k, T_R)`            | Exact.                                                                 |
| Def. 2.7, Def. 2.10, Prop. 2.11             | `Z_s`, `D_w`, `B`                           | Exact (`X_w = D_w`; coefficients).                                     |
| Def. 3.1, Thm. 3.2(1), Step 7               | `Λ_p`, factorisation through `loc_p`        | Exact. Step 7 also uses Prop. 4.1(1) of [24] (not cited here).         |
| Thm. 3.2(2)                                 | transport `(deg ψ)^2 ψ(λ_p)`                | Exact.                                                                 |
| Lemma 3.7                                   | smoothness etc. at `±3` mod 23              | Exact.                                                                 |
| Lemma 3.8, Table 2                          | `h_23 = (5,5,2,0,1)`, rows, value 4         | Exact; arithmetic `8·46 ≡ 8·25 ≡ 4` rechecked.                         |
| Prop. 3.9, Table 3                          | `Λ_23(cl B) = (0,6)`                        | Exact; `T_1 = 15(0,9) = (5,14)`, `κ(T_1) = (4,12) = 2(0,6)` recomputed. |
| Prop. 4.4, Prop. 5.3                        | mod-7 image; Hodge argument                 | Exact; both are reproved here.                                         |
| **Thm. 3.2(3)** and its proof (Steps 1–6)   | passage from fixed-line sums to `λ_23`      | **Used but not named** in the dependency paragraph or Table 1 (Major 1). |
| **Lemma 3.3** (calibration, computer-assisted) | scale `γ^2 = 4` inside Thm. 3.2(3)       | **Used but not named**; contradicts "proofs, not computations" (Major 1). |

Companion statements I did **not** check: the proof of Theorem 3.2 beyond Steps 1 and 7 (Steps
2–6, Lemmas 3.4 and 3.5, the derivation of the linear system (6) and of formula (8)); Proposition
4.1(1); the companion's programs line by line. The companions `sym5-fano-heights`,
`sym5-fano-second-fibre` and `sym3-bst-comparison` are not cited by the manuscript and were not
consulted; `sym5-fano-family` was consulted only for its abstract and the Fricke statement.

### 3(c) Computation only

*This paper's package.* `bash verification/replay.sh` passes (well under a second). Independently
of the package I recomputed with my own script: `R_9: y^2 = x^3 + 21x + 12` and `#R_9(F_23) = 21`;
counts `21, 21, 27` at `t = 9, 1, 13`; `w ≡ 9 (mod 23)`; `F_23`-roots of the three quartics
(`{1,12}`, `{13,16}`, `{3,9}`, forward root and Fricke point as printed); `j(R_w) = j(E) =
-199794688/1331`; `#E(F_23) = 21`. By hand: eigenvalue multisets `{3,5,6}` twice (sibling, trace
37), `{1,...}` with eigenvalue 1 twice for the twist (trace −37, `567 = 3^4·7`), `{3,5,6}` twice
at residue 13 (trace −3). The `493` count over `F_529` I did not recompute independently; it is
produced by two programs with different field models in the package.

*Companion package (the import at 23).* With SageMath via `nix shell nixpkgs#sage`, each compared
byte-for-byte with the archived output: `detector_rows` (gives `(5,5,2,0,1)` and the relation
`(1,3,3,3,0)` at `p = 23`, `ℓ = 7`), `twist_fixed_lines` (counts `555, 530, 530, 588` at all four
markings at 23), `k1_marked_sums 23 w ±3 --enumerator k1 --chords --cross-check` (the printed rows
`(3,3,5,5,6)`, `(0,3,2,2,6)` after reduction mod 7), `transport_table`, `reciprocal_pair`,
`frobenius-intersection`. All match. Both printed rows satisfy the companion's relation
`r_1 + 3r_2 + 3r_3 + 3r_4 = 0`, a non-trivial consistency check. So the computational half of the
import reproduces; the theoretical half (Theorem 3.2(3)) is the part a referee of [24] must certify.

## 4. Exposition and organization

The paper is short and the logical skeleton is clear from the abstract, the paragraph after
Theorem 1.1 and Table 1. Section 2 is a careful restatement of the import and is the right idea.
Weaknesses:

- **Abstract and README lede.** Both state the object (the `Sym^5` summand of the rational
  Griffiths group of `E^5`, `E = 176c2`), the result (infinite-dimensional over `Q-bar` and `C`),
  the mechanism (3-isogeny tower, two primes over 23, Galois conjugation) and one boundary (the
  nonzero value is imported and rests on a computer enumeration). They agree with each other; the
  README adds the `493`-point detail. Two defects: (i) the last sentence of both misstates
  Proposition 5.3 (Major 2); (ii) neither says that the theorem is for one curve only and that
  minimal fields of definition are not determined, which the introduction does say.
- **The paragraph after Theorem 1.1** uses "marking", "tower parameters", "root elliptic curve",
  "excluded value `s = 1`" before any definition and repeats itself ("One prime returns ... At the
  other ..."). A reader meets the mechanism more clearly in the abstract than here.
- **Section 2.1** reproduces the incidence recipe in full although, as the section itself says,
  only `X_z`, `B`, Lemma 2.2 and the value at 23 are used. Since the recipe is needed solely to make
  "admissible" checkable, say so, or move the formulas to an appendix.
- **Notation collisions.** `E`, `E_z`, `E'` (= `E_w`), `E'` again as a generic curve in the
  companion's theorem; `R'` generic vs. `R_z`; `D` is a discriminant curve `D_s`, the companion's
  cycle `D_w`, a matrix in Proposition 4.1 and a field in Proposition 5.2; `L` is a line, a local
  field and a global field; `T`, `T_R`, `T_1` (a point); `F` (Frobenius) vs. `F_n` (fields);
  `κ`, `κ_0`, `κ_w`; `U` (matrix) and the companion's `U`. Several of these occur within one page.
- **Section 4** has no label and its opening does not say which curve the tower starts from until
  one decodes `E' = E_w`; a small diagram of the path
  `E' → E'/C_1 ≅ R_{t_0} = R_w ≅ E → R_{t_1} → ...` with the fields `K_n ⊂ F_n ⊂ L` and `D` would
  remove most of the bookkeeping burden in Proposition 5.2.

## 5. Major comments

1. **The dependency statement omits part of what the theorem rests on.** The dependency paragraph
   and Table 1 say the value at 23 "rests on the detector theorem [24, Theorem 3.2(1)–(2)] and on
   two exact computations". In fact the passage from the enumerated fixed-line sums to
   `λ_23(Z-bar_s)` is [24, Theorem 3.2(3)], formula (8), whose proof (Steps 1–6, Lemmas 3.4, 3.5)
   is the longest argument of that paper and uses the *computer-assisted* calibration Lemma 3.3
   (certificate `frobenius-intersection`, giving the scale `γ^2 = 4`). [24, Lemma 3.8] only solves the
   linear system that Theorem 3.2(3) sets up. Consequently the appendix sentence "The detector
   theorem [24, Theorem 3.2] and the remaining imported geometry are proofs, not computations" is
   not accurate. Please (i) cite Theorem 3.2(3) and Lemma 3.3 (and Lemma 2.2, Proposition 4.1(1))
   in the dependency paragraph and Table 1, with Lemma 3.3 and Lemma 2.2 marked computer-assisted;
   (ii) correct the appendix sentence; (iii) align the README table and
   `verification/imported-sources.json` (whose `detector` pinpoint already says "Theorem 3.2"
   without restriction). Also state explicitly that only the *nonvanishing* of
   `loc_23 cl(B)` is used, so unit scalings and sign conventions of [24] do not matter, but the
   *shape* of the detector vector `(5,5,2,0,1)` does.

2. **The lower-powers claim is misstated in the abstract, the introduction and the README.**
   "Correspondences from `E^m` with `m ≤ 4` have zero Abel–Jacobi image in this summand, so the
   classes do not come from lower powers of the curve" is false without the hypothesis, present in
   Proposition 5.3, that the correspondence is applied to a *homologically trivial* cycle. For any
   codimension-three cycle `Y` on `E^5` and a point `ζ` on `E^m`, the correspondence
   `Γ = E^m × Y` has `Γ_* ζ = Y`; more to the point, `Π` itself is a correspondence that is zero on
   `H^6` yet produces nonzero Abel–Jacobi classes from non-homologically-trivial surfaces, which is
   how `B` arises. State the hypothesis wherever the result is quoted, and rephrase "the part of
   the Griffiths group not reached from lower powers of `E`" (first paragraph of Section 1): what is
   shown is that the span of the new classes meets trivially the span of
   `Π Γ_*(CH(E^m)_hom)`. It would also help to say what the proposition is for: it rules out that
   the classes are images of the Shnidman–Sweeting-type classes on `E^3` or of any Griffiths class
   on a lower power.

3. **Conditionality and generality.** (a) Theorem 1.1 is a theorem only once [24] is; the single
   mod-7 residue it uses sits at the end of a 60-page preprint by the same author with a
   computer-assisted core. I reproduced the computations, but the editor should tie the decision
   on this paper to the refereeing of [24, Sections 2–3], and the introduction should say in one
   plain sentence that the theorem is conditional on that unpublished input. An independent check
   of `loc_23 cl(B) ≠ 0` that does not pass through Theorem 3.2(3) (for instance a direct
   evaluation of the graph functional of Definition 3.1 on a small model, or a second prime) would
   considerably strengthen this paper. (b) The paper gives no indication of what is special about
   `(176c2, 7, 23, 3)`. Please add a remark listing the conditions actually used — full mod-7
   image; Iwahori 3-adic image; a prime `p` at which the forward walk is periodic through a residue
   with a known nonzero class; a sibling residue whose *root model* has no Frobenius eigenvalue 1
   on `T/7T`; admissibility at the return — and say whether a search over other primes or curves
   of the family [25] was made and how often these hold. Related: at depths `n ≡ 2 (mod 3)` the
   roles could be reversed (zero at `P_n` by the 27-point count, possibly nonzero at the siblings
   `9 ± 6i`); the text says "only depths divisible by three occur", which is a statement about the
   method, not about the classes, and should be worded so.

## 6. Minor comments

1. Table 1: add [24, Lemma 2.2] (model identities, certificate `reciprocal_pair`) used in (10),
   and [24, Proposition 4.1(1)] used inside Step 7 for unramifiedness.
2. Appendix A, "Raw rows": the rows with the printed signs are the output of the companion's K1
   programs (`marked-sums-k1/23-w-±3.json`, logs to base `G_R = (0,9)`); `twist_fixed_lines.json`
   records their negatives on a rescaled model with base point `(0,3)`, as the companion's
   verification README explains. Attribute the rows accordingly.
3. Section 1, second paragraph after Theorem 1.1: "forcing the entire local cohomology group to
   vanish" — say of which module over which field (`H^1` of `T_R` over the unramified quadratic
   extension of `Q_23`).
4. Section 2, eq. (5): `k_s = 18(s^2+3)/(s-1)`; the companion writes `18(z+3)/(s-1)`. Same thing;
   use one form.
5. Definition 2.1: "a cycle on `R_z^5` over `k(s)`; proper pushforward includes its multiplicity"
   — say that `(f_s^♭)_*[S_s]` is zero if `f_s^♭` is not generically finite onto its image, and
   that this does not occur (isogeny `Alb(S_s) → R_z^5`, [24, Prop. 2.4(2)], or simply because the
   class is nonzero).
6. Lemma 3.4: "the three non-backtracking order-three subgroups on the quotient of the modular
   pair" does not say on which curve. Say: a root `X` of `g_t` is the coarse point of
   `(R_t, C)` with `C ≠ ker φ_t^` ... i.e. fix the convention "`t` is the point
   `(E_t, ker φ̂_t)`, `R_t = E_t / ker φ̂_t`, and the roots `X` of `J_1(X) = J_3(t)` are the
   pairs `(R_t, C)`", and note that the next root curve is `R_X = R_t / C`. The proof invokes
   "birationality of `t ↦ (J_1(t), J_3(t))`" without justification; it follows from `μ` being an
   isomorphism and `X_0(3) → P^1 × P^1` being birational onto its image.
7. Section 4, tower paragraph: "Each `t_n` is integral" is not true globally (`t_0 = -729/11`;
   `g_t` has `J_3(t)` with denominator `t`); say integral at `P_n` and at every prime above 23 of
   the Galois closure.
8. Section 4: `φ̂_w ∘ q̂_{n+1} = [3] ∘ r̂`, where `r: E'/C_w → E'/C_{n+1}` is the degree-`3^n`
   quotient. So `ψ_n` is `[3]` times the natural isogeny; harmless, but the dual `r̂` composed with
   `κ` is the natural map and has degree `3^n`.
9. Proposition 3.7: the Gysin map for a proper, not necessarily finite or flat, morphism of
   smooth `S`-schemes is not literally in SGA 4 XVIII §2 (which treats the trace for flat/smooth
   morphisms). Add one line: `f^! Λ = Λ(-3)[-6]` because source and target are smooth over `S`,
   and `f_*` is the adjunction `Rf_* f^! → id`; cite SGA 4 XVIII 3.2.5 and, for the identification
   with the cycle class of `f_*[S]` on fibres, [Cycle, 2.3.8] or Laumon. State also that
   cohomology of `R^5` is torsion-free, which is what lets `Π` kill the rows `b ≠ 5` with
   `Z/7^μ`-coefficients.
10. Lemma 3.8: give the pinpoint in Altman–Kleiman for geometric integrality; and say explicitly
    that the reduced cycle `X-bar_9` depends only on the residues `±3` of the markings and on
    `R_9`, which is why the same class appears for `t = w` and `t = t_n`.
11. Section 3, first paragraph: the sentences on the crystalline condition at 7 and Nizioł are not
    used ("the argument below does not"); delete them or move them to a remark.
12. Proof of Theorem 1.1, complex case: "up to simultaneous conjugacy by an embedding of that
    residue field ... Applying the inverse conjugation recovers the excluded relation." Since `A`
    is a `k_0`-algebra and all cycles are defined over `k_0`, specialisation at a closed point is a
    base change along `k_0 → κ`; no conjugation occurs. Drop the phrase or explain it.
13. Proposition 4.1: "the abscissae of the lines in its 3-torsion" — say "the `x`-coordinates of
    the points of order three, one for each subgroup of order three". Define "exact congruence
    level". A cross-reference to the LMFDB 3-adic image label of the isogeny class would be a
    welcome independent check.
14. Lemma 3.6 proof: write `530 - 493 = 37` explicitly. The Frobenius discriminant `-83` is
    stated in Lemma 3.5 but never used.
15. Proposition 5.2: "Functoriality under conjugation gives `loc_𝔓(σy) = 0`" — write the one-line
    identity `loc_{σ𝔔}(σy) = σ_*(loc_𝔔 y)`.
16. Section 5.1, last paragraph: "So their theorem does not apply to it" is correct for
    `t ∈ Q`, but since Griffiths groups over `Q-bar` depend only on the `Q-bar`-isomorphism class,
    say that `E` is a Legendre curve only for `t ∉ Q`.
17. Related work: "The fields constructed here do have unbounded degree: ... contains a subfield
    of degree `3^N`" — add that this is the field of the construction, as the next sentence
    concedes; consider merging the two sentences.
18. Verification package: `tower23.json` and its README carry quantities the manuscript never
    uses (reduced forms of discriminant `-83`, `norm_3_principal`, `alpha_norm`) and a vocabulary
    ("crater", "descending") different from the manuscript's ("return chain", "sibling"). Either
    explain or remove; and name the script `serre-level.py` consistently with the manuscript's
    "Proposition 4.1".
19. README: "cited at version v0.6.0" — give the version DOI as the bibliography does; the link
    shown is the all-versions DOI.
20. Bibliography: [15] Gao–Zhang is cited as "2026, arXiv:2407.01304v4"; [7], [13], [2] lack
    pinpoints in the list although the text gives them, which is fine; [28] is cited in the text
    only once ("deduce nonvanishing in families") — check the two Shnidman–Sweeting keys are not
    swapped in the sentence carrying "Theorem C, Theorem 13.2 and Remark 13.6" (it points to [29],
    the semistable-reduction paper, which matches that paper's abstract).
21. This paper's Proposition 3.7 and Lemma 3.8 are cited within lines of [24, Lemmas 3.7, 3.8];
    in Lemma 3.8 and Appendix A always write the bracketed reference in full to avoid misreading.

## 7. Recommendation

**Minor revision; acceptance conditional on [24].**

Reasons. I checked every argument of this manuscript and every printed number that enters the
proof, and found no mathematical error; the delicate points (integral versus rational classes,
the twist at the sibling prime, restriction of a zero class to a field where the local group is
no longer zero, specialization with multiplicity) are handled correctly. The computations of this
paper replay, and so do the companion's computations behind the value at 23. The requested
changes are textual: an accurate dependency statement (Major 1), a corrected statement of the
lower-powers result in the abstract and lede (Major 2), and a plain statement of conditionality
and of what is special about the example (Major 3), plus local repairs.

What keeps this from "accept": the paper tells the reader that the imported theory is "proofs,
not computations" and that the value rests on Theorem 3.2(1)–(2), neither of which is accurate,
and its abstract overstates Proposition 5.3. What keeps it from "major revision": none of these
affects the validity of Theorem 1.1 relative to [24]. The result is a narrow but genuine addition
(a non-CM, non-modular-threefold, `Sym^5` example over `Q-bar` with an elementary separation
mechanism); it suits a specialised journal in arithmetic geometry, provided the companion's
Sections 2–3 pass review. If the editor cannot wait for [24], the theorem should be stated as
conditional on the displayed input (15).

---

## Separate list: process detail and AI-assistance disclosure

AI-assistance disclosure: **present**, as an unnumbered section of the manuscript before the
bibliography and, with identical wording, in `README.md`.

Process detail found in public-facing files (none in the PDF body):

1. `literature-audit.md` (tracked in the paper directory): refers to
   `notes/literature-audit-conventions.md`, to a "claim-proof-novelty ledger" that "does not
   exist", to a shared literature cache with keys, and states that no cited external work was read
   at full text and that MathSciNet was not reached. This is internal audit material; if the
   directory is published as is, decide deliberately whether this file belongs in it.
2. `README.md` table: the rows "Statement map, import registry, abstract and README ledes — source
   consistency only" and "Published PDF equals a clean build" describe internal tooling
   (`make check`, `make release-check`), not mathematics.
3. `verification/README.md`: "No Lean proof ... is claimed", "trust boundary", "load-bearing";
   `check-claims.py` prints "matching ledes and disclosures".
4. TeX sources: invisible annotation macros `\coverage{absent}`, `\uses{...}`, `\imports{...}`,
   `\evidence{...}` on every statement, with `verification/claim-map.json`,
   `imported-sources.json`, `evidence.json`. Harmless in the PDF; visible to anyone reading the
   source.
5. Appendix A refers to "the control K1 of that paper", an internal label of the companion; it is
   defined there, so acceptable, but a reader of this paper alone cannot resolve it.
6. `tower23.json` leftovers noted in Minor 18.
7. PDF metadata creation date (3 December 2026, fixed source epoch) precedes the latest source
   edits (5 December 2026); immaterial.
