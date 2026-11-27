# Cold referee report: "Exact MDS–CSS transversal logical groups" (papers/mds_css_transversal_groups)

Scope of this read: LaTeX sources under `sections/`, `main.tex` (abstract), `refs.bib`, and the
supplement script `supplement/evidence/2026-11-26-additive-mds-conductors.py`. No project notes or
git history were consulted. Paths below are relative to the paper directory.

## 1. Summary and contribution

The paper studies the one-logical-qudit quantum MDS codes obtained from a linear
`[2m,m,m+1]_q` MDS code `C` via the equal-phase CSS (AME) state, and determines the exact projective
group of logical unitaries implementable by fixed-coordinate, site-dependent tensor products.

1. Over odd prime fields (Theorem `thm:diagonal-isodual-transversal-group`), the group is
   `F_q^2 ⋊ T` or `F_q^2 ⋊ SL_2(q)` according as the conductor `Cond(C,C^⊥) = (C^{⋆2})^⊥` is zero
   or a line. The MDS property makes every nonzero conductor element full-support and the conductor
   at most one-dimensional (Prop. `prop:diagonal-multiplier-line`); the CSS endomorphism algebra
   is `F_q × F_q` or `M_2(F_q)`. Exactness is imported from a companion product-unitary rigidity
   theorem.
2. New in this version (Section 3.x `subsec:additive-labels`): over `q = p^e`, local Cliffords act on
   labels by arbitrary trace-symplectic `F_p`-linear maps. The authors decompose additive conductors
   into Galois sectors (Prop. `prop:additive-conductor`), introduce the cross-ratio field `K_C`
   (Lemma `lem:cross-ratio-field`), and prove a trichotomy (Theorem `thm:additive-label-groups`):
   the fixed-coordinate label group is `GL_d(K)`, `Sp_{2d}(K)` or `GU_{2d}(K_0)` (zero, Euclidean,
   Hermitian type, `d = [F_q:K]`). Corollary `cor:prime-power-transversal-group` lifts this to the
   exact transversal group as a full preimage in `PCliff(q)`. The hexacode is the worked Hermitian
   example (`GU_2(2)`, order 18).
3. Appendix 13 applies this to an explicit non-GRS pencil: `K_{C_t} = F_p(y(t))`, the Hermitian
   locus is cut out exactly by `D_τ(t) = 0`, and on the locus `K = F_q`, zero type, every additive
   local-Clifford intertwiner is semilinear for a single automorphism.

## 2. Significance and scope

The prime-field theorem is a clean, short, and complete answer for a natural family; the
conductor/Schur-square test is computable and well motivated. The prime-power extension is the
substantive addition: it explains precisely when extension fields produce label symmetries beyond
the `F_q`-linear sector (subfield structure of `K_C`, or a Hermitian relation `C^⊥ ~ τC`), and it
identifies the group in every case. The trichotomy mirrors the classical symplectic/linear/unitary
types (the paper points to Dasu–Burton for an analogous classification in a different setting;
that citation was not checked in this read). The scope is clearly limited to fixed coordinates
(no permutations) and to the half-rate MDS family; the paper says so. The results are of interest to
both the quantum-codes and finite-geometry audiences.

## 3. Correctness

Overall: every targeted argument is complete and correct; I found no mathematical error. The items
below record what I checked and where a step is terse.

### 3.1 Scope caveat, 03-diagonal-isoduality.tex:9-17
Correct. By Theorem `thm:additive-label-groups`, `G^add_C` equals the `F_q`-linear group exactly
when `K_C = F_q` and the type is not Hermitian; the two exceptions listed are precisely `K_C ≠ F_q`
and the Hermitian type. "Unless" is in fact "if and only if".

### 3.2 Definitions, 03:256-285
Correct. Minor inconsistency: `N_E` is defined only for `2 ≤ k ≤ n−2` (03:275-281) while Lemma
`lem:cross-ratio-field` item 1 is stated for all `1 ≤ k < n` (03:288-292). The formula
`A_ij A_11/(A_i1 A_1j)` makes sense for `k ∈ {1, n−1}` too (it gives an all-ones matrix and
`K_E = F_p`), so the restriction can simply be dropped; the separate convention at 03:283-284 is
then a consequence, not a definition.

### 3.3 Lemma `lem:cross-ratio-field`, 03:286-320
Complete and correct. Row/column scalings of the systematic block realize diagonal equivalence,
and `N_E` is the unique orbit representative with first row and column equal to one; Galois
equivariance, the minimal-field characterization, item 3 and the duality item 4 follow as written.
(Implicit but harmless: every `k`-set is an information set for MDS codes, and an `L`-form `E_0`
of `E` is itself MDS with the same systematic matrix.)

### 3.4 Prop. `prop:additive-conductor`, 03:322-412
Complete and correct.
- Galois decomposition (366-382): Dedekind independence gives the unique expansion
  `α = Σ s_τ τ`; the operators `α ↦ α m_a − m_{ρ(a)} α` act on the `τ`-sector by
  `τ(a) − ρ(a)`, so the product over `ρ ≠ τ` projects onto one sector up to a nonzero constant.
  Correct.
- Full support (item 1): follows from uniqueness of the expansion and Prop.
  `prop:diagonal-multiplier-line` applied to each `(τE, F)`. Correct.
- Dimension (item 2): nonzero sectors form one coset of `Gal(F_q/K_E)` by Lemma item 3, each an
  `F_q`-line; `K_F = τ(K_E) = K_E`. Correct.
- Normal form (item 3): `F_0 = t ⋆ σ(E_0)` over `K`; the span of `{c τ'}` over the coset lies in
  `End_K^σ(F_q)` and has the same `F_p`-dimension `e·d`. I verified
  `dim_{F_p} End_K^σ(F_q) = d^2 [K:F_p] = e d`. Correct.
- `σ^2 = 1` (408-411): `C = s^{-1} τ(s) ⋆ τ^2 C`, hence `τ^2` fixes `K_C`. Correct.

### 3.5 Adriaensen–Ball attribution, 03:414-419 (and 01:134-137)
Checked against arXiv:2209.09767v1 (lit cache, sha256 `ca9ac5db…fe6cc`). Lemma 5.2 characterizes
equivalence of an additive code in standard form to a linear code via one invertible linearised
`g` with `f_ij(x) = g(a_ij g^{-1}(x))`; Lemma 5.6 states that `f(a f^{-1}(X))` is linear iff `f`
is `F_q(a)`-semilinear. The description "semilinearity over the field generated by the entries of a
standard-form generator matrix … for invertible coordinate maps" is accurate. One overstatement:
the sentence "the proposition adds … the Galois-sector decomposition" (03:418-419) is too strong,
since Adriaensen–Ball work throughout with linearised polynomials `Σ c_i X^{p^i}`, which *is* the
Galois-sector expansion. Suggested wording: the proposition applies that expansion to the whole
conductor, including its noninvertible elements, and computes its exact dimension. Their
Theorem 5.7 (equivalence to an `F_{q^s}`-linear code) is also adjacent to Lemma item 2 and could be
cited there. Classical "field of definition up to monomial equivalence" results (Galois invariance
and subfield subcodes) may also merit a pointer.

### 3.6 The three types and `G^add_C`, 03:421-434
Correct. In the Hermitian type `K_C` has a unique involution and `|K_C| = |K_0|^2`.

### 3.7 Theorem `thm:additive-label-groups`, 03:436-553
Complete and correct. Step by step:
- Reduction (466-476): `(x,z) ↦ (D^{-1}x, Dz)` preserves `ω` and maps `L_C` to `L_{C_0⊗F_q}`.
  Injectivity of projection follows since differences of label maps are conductor elements and
  item 1 applies. Correct.
- Zero type (478-488): both off-diagonal blocks vanish (dualization argument correct); the
  trace-form argument with `λ ∈ K` shows `μ' = (μ^*)^{-1}`; group `GL_K(F_q)`. Correct.
- Hilbert 90 normalization (490-502): `C_0^⊥ = σ(t) ⋆ σ(C_0)` (I rederived it), so `σ(t) = λt`,
  `λσ(λ) = 1`, `λ = κ/σ(κ)`, and `κt` is `σ`-fixed. Replacing `t` by `κt` preserves both relations
  `C_0^⊥ = t⋆σ(C_0)` and `C_0 = t^{-1}⋆σ(C_0^⊥)`. Correct.
- Twisted `K`-structure (507-515): with `λ·(x,z) = (λx, σ(λ)z)`, `K`-linearity of `h` is
  equivalent to `K`-linear diagonal blocks and `σ`-semilinear off-diagonal blocks (uses
  `σ^2 = 1` for the `z→x` block). `h` ranges over all of `End_K(W) ≅ M_{2d}(K)` because the four
  conductors are independent full spaces. Correct. (See question 3 below for the `i`-independence.)
- Form `H` (516-530): I rederived `K`-linearity in the first slot, `σ`-semilinearity in the
  second, `H(w',w) = −σ(H(w,w'))`, and `ω(Δ_i w, Δ_i w') = Tr_{K/F_p}(t_i H(w,w'))` using
  `σ(t_i) = t_i` and `Tr∘σ = Tr`. The "`λ·w` substitution" step is valid because `t_i ≠ 0`.
  Correct.
- Hermitian classification (532-541): `ε` with `σ(ε) = −ε` exists (and `ε = 1` in characteristic
  2); `εH` is Hermitian. The phrase "not identically zero has an anisotropic vector, by
  polarization" silently uses `σ ≠ 1` (surjectivity of `Tr_{K/K_0}`); it holds in this branch, but
  a clause saying so would help, since the same claim fails for alternating forms. Uniqueness of
  nondegenerate Hermitian forms over finite fields then gives `GU_{2d}(K_0)`. Correct.
- The `2(q−1)` semilinear count (543-552): I rederived the matrix `(a b; σ(c) σ(d))`, the
  isometry conditions `ad = 1` (diagonal) and `bc = −1` (antidiagonal), and the fact that any
  element with both a nonzero identity-sector and a nonzero `σ`-sector block is semilinear for no
  automorphism. Correct.

### 3.8 Corollary `cor:prime-power-transversal-group` and hexacode, 03:555-594
Complete and correct (see the three explicit questions below). The hexacode numbers agree with the
replayed certificate: label group order 18 = `|GU_2(2)|`, 3 linear + 3 Frobenius-semilinear
elements (= `2(q−1)` = 6), 12 sector-mixing. Wording issue: 03:589 "For `q` prime the corollary is
Theorem …" should read "odd prime", matching that theorem's hypothesis (for `q = 2` the family is
empty, so this is cosmetic).

### 3.9 Prop. `prop:pencil-hermitian-gale`, 13:178-236
Complete and correct.
- I recomputed all nine entries of `H_s diag(w) H_t^T` from the columns of `H_t` (04:13-14);
  each displayed entry is right, and the elimination gives `w = w_3(−uv,−uv,1,1,−1,−1)` with last
  entry `−2w_3((uv)^2 + st) = −2w_3 D_τ(t)`. Correct.
- The normalized matrix `N_{C_t}`: I verified it independently by my own script over
  `F_7, F_11, F_13, F_17, F_19, F_23` (65 regular parameters, 0 mismatches); the supplement
  script asserts it at every regular point over eight extension fields.
- Item 3 follows from item 2 and Prop. `prop:additive-conductor`. Correct.

### 3.10 Prop. `prop:pencil-semilinear-intertwiners`, 13:247-278
Complete and correct. Each nonzero block is `ρ`-semilinear for one `ρ` because `d = 1`; the
diagonal pair and the off-diagonal pair share automorphisms via `K_{C_t^⊥} = F_q`; a
diagonal/off-diagonal mixture would force `C_t^⊥ ~ ρC_t`, excluded by `D_ρ(t) ≠ 0` and item 2.
The adjective "additive local Clifford" is redundant (every local Clifford is additive in this
sense).

### 3.11 "Both hypotheses are needed", 13:280-292
Correct. `a^2+6a+3` is irreducible over `F_7` (discriminant 3, a nonsquare); `N(2a+1) = 15 ≡ 1`,
so `t^7 = t^{-1}` and `E_Frob(t) = 0`; `K_{C_t} = F_7`, zero type, label group
`GL_2(7)` of order `48·42 = 2016`. The count 96 is right: semilinear elements have `μ = cτ`
(`c ∈ F_49^×`, `τ ∈ {1, Frob}`), and the inverse adjoint of `cτ` for `Tr(xz)` is again
`τ`-semilinear, giving `2·48 = 96`. However, the certificate only checks the conductor dimensions
(4 and 0) at this point; neither 2016 nor 96 is replayed, and the paper gives no derivation of 96.
Add the one-line inverse-adjoint argument. Hermitian point counts 4 (`F_9`) and 12 (`F_49`) match
the replay, each with `K = F_q`; at `F_9` the replay finds order 96 = `|GU_2(3)|` and 16 = `2(9−1)`
semilinear elements.

### 3.12 Consistency of summary statements
- 01:92-108: consistent with the theorem and corollary. The claim "The hexacode … is the smallest
  Hermitian example" (01:106-107) is true but unjustified: Hermitian type needs `[K_C:F_p]` even,
  so `q ≥ 4`; for `m = 2` every `[4,2,3]_q` code is GRS and therefore Euclidean; and the hexacode
  is the unique `[6,3,4]_4` code. One sentence would settle it.
- 01:128-137: consistent; Adriaensen–Ball description accurate (see 3.5). The Dasu–Burton
  attribution was not checked against the source in this read.
- 07-conclusion.tex:20-27: "on the Hermitian branch most of them mix Galois sectors" is proved
  only for `K_C = F_q` (via the `2(q−1)` count). For `K_C ≠ F_q` (e.g. the eight `F_81` pencil
  points with `K = F_9` in the replay), no count is given. Either restrict the sentence or add the
  count.
- 07:35-39 and 04:124-132: consistent with Appendix 13 (no complete extension-field orbit
  classification claimed; the semilinear locus is identified).

### 3.13 Replay
`python3 -I evidence/2026-11-26-additive-mds-conductors.py --check` from `supplement/`:
`PASS additive conductors; 9218 bytes` (about 10 s, standard library only). Summary of the
certificate: hexacode 18/6/12 as above; four `F_9` Hermitian pencil points with order 96 and
16 semilinear elements; `D·GRS[4,2]_9` Euclidean of order 720 = `|SL_2(9)|`; an `F_25` zero-type
point of order 24; Hermitian pencil counts 4, 0, 0, 12, 8 (with `K ≠ F_q`), 12, 0, 8 for
`q = 9, 25, 27, 49, 81, 121, 125, 169`; and the `F_49` subfield point as stated. All consistent with
the text.

## 4. Answers to the editor's specific questions

1. **Is the Choi-twist and Clifford-lift argument in the corollary complete for `p = 2`?** Yes.
   The input factor `A` of the state symmetry implements the logical unitary `A^{-T} = Ā`. Complex
   conjugation fixes `X(a)` and sends `Z(b)` to `Z(−b)`, which in characteristic 2 is `Z(b)`
   because `χ` is real-valued. So the twist `(x,z) ↦ (x,−z)` is the identity and the logical label
   map equals the input block. The exact sequence `eq:projective-clifford-sequence` is stated
   explicitly for `p = 2` (02:20-26), so every element of `G^add_C` has a Clifford lift at each
   site. The imported Pauli-correction lemma carries no parity restriction. The proof is terse here
   (03:583-585): a sentence noting that the twist is trivial when `p = 2`, and that the full
   preimage may be a nonsplit extension (which is why no `⋊` is written), would make this explicit.
2. **Is "full preimage in `PCliff(q)`" the right object?** Yes. By the imported Corollary
   `cor:transversal-clifford`, the logical group lies in `PCliff(q)`. It contains the whole Pauli
   kernel `F_p^{2e} = F_q^2`, because logical Paulis have physical Pauli representatives. A subgroup
   containing the kernel is the full preimage of its image. Its image is
   `K·π_j(G^add_C)·K` with `K = diag(1,−1)`, where `π_j` is the projection to the input
   coordinate; it is isomorphic to `G^add_C` because `π_j` is injective. For odd `p` the preimage
   splits (Weil), which recovers the `⋊` of the prime theorem. For `p = 2` it need not split, and
   the "full preimage" wording correctly avoids claiming a semidirect product. Suggestions: name
   the subgroup `K π_j(G^add_C) K` in the statement rather than "a subgroup isomorphic to"; state
   that it is taken for each choice of input coordinate `j`; and replace "Its kernel" (03:567)
   with "The kernel of its map to `Sp_{2e}(F_p)`".
3. **Is `h` independent of `i` for every block, given `t_i ∈ K_0`?** Yes. I computed
   `Δ_i h Δ_i^{-1}(x,z) = (μx + ν(t_i^{-1}z), t_i ν'(x) + t_i μ'(t_i^{-1}z))`. The `x→x` block
   (`μ`) needs nothing. The `x→z` block gives `t_i ν'`, which is the actual block. The `z→z` block
   gives `μ'` because `μ'` is `K`-linear and `t_i ∈ K`. The `z→x` block gives `t_i^{-1}ν` because
   `ν` is `σ`-semilinear and `σ(t_i) = t_i`. This is the only place where `t_i ∈ K_0`, rather
   than just `t_i ∈ K`, is needed for `i`-independence; the trace identity at 03:522-525 uses it
   as well. All four blocks match the label map at coordinate `i`.

## 5. Exposition and organization

- The abstract (main.tex:68-100) mentions only odd prime fields. The prime-power trichotomy and
  corollary are now among the paper's main results and should appear in the abstract.
- The prime-power material is a subsection inside Section 3 but contains a lemma, a proposition, a
  theorem and a corollary. It would read better as its own section, or with the corollary promoted
  to a headline theorem in the introduction next to the prime theorem.
- Notation clashes: `t` denotes the normal-form multiplier vector (03:351, 493ff), the propagation
  ratios `t_i = s_i/s_j` (03:228), and the pencil parameter (Appendix 13); `s` is a multiplier in
  Section 3 and `s = τ(t)` in 13:213. `K` is both the cross-ratio field and `diag(1,−1)` (03:204).
  Renaming the Choi sign matrix (for example `J`) and the normal-form multiplier would remove
  ambiguity.
- Theorem `thm:additive-label-groups` packs five assertions into one statement. Splitting off the
  `K = F_q` specialization and the `2(q−1)` count as a corollary would help readers.
- The proof of the corollary (03:571-587) is a sketch by reference ("the argument is the proof
  of …"). Because that proof constructs explicit shears and uses generation of `SL_2`, while the
  corollary instead lifts arbitrary elements of `G^add_C`, a self-contained three-step version
  (forward inclusion, lift plus Pauli correction, Choi twist and injectivity) costs only a few
  lines.

## 6. Major comments

None that affect correctness. The most substantive request is presentational: bring the
prime-power results into the abstract and introduction headline (Section 5, first two bullets), and
make the corollary proof self-contained, with the `p = 2` remark (question 1).

## 7. Minor comments

1. 03:275-284 versus 03:288-292: drop the `2 ≤ k ≤ n−2` restriction on `N_E` (see 3.2).
2. 03:418-419: soften "adds … the Galois-sector decomposition" (see 3.5); consider citing
   Adriaensen–Ball Theorem 5.7 at Lemma `lem:cross-ratio-field` item 2.
3. 03:537: say that the polarization argument uses `σ ≠ 1`.
4. 03:567: "Its kernel" should say the kernel of which map.
5. 03:589: "For `q` prime" should be "For `q` an odd prime".
6. 01:106-107: justify "smallest Hermitian example" (see 3.12).
7. 07:25-27: restrict "most of them mix Galois sectors" to `K_C = F_q`, or prove it in general.
8. 13:285-287: add the inverse-adjoint derivation of the count 96; optionally extend the replay
   to enumerate the `GL_2(7)` label group, which has 7^8 candidate algebra elements and is
   feasible.
9. 13:251: "additive local Clifford" is redundant.
10. Notation clashes listed in Section 5.

## 8. Recommendation

**Minor revision.** The results are correct as far as I can verify by hand derivation, independent
recomputation (the nine-entry system, the normalized pencil matrix, the `F_49` arithmetic, the
`2(q−1)` and 96 counts), and replay of the supplied certificate. The prime-power trichotomy is a
clean and worthwhile extension, and the attribution to Adriaensen–Ball is substantially accurate.
The requested changes are expository: abstract and headline placement, a self-contained corollary
proof with the `p = 2` remark, and a few unjustified side claims ("smallest", "most", the count
96) that each need one sentence.

Correctness defects: none. The minor unjustified or overstated side claims are minor comments 2, 6,
7 and 8.
