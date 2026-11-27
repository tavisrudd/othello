# Referee report: "Standard Flips of Discrepancy One: Extremal J-Normalization and the Meijer Aperture at ν=1"

Cold read of `papers/discrepancy-one-flips/` (main `.tex` plus `sections/01`–`05`) as it
stands. Cited statements of Shen–Shoemaker [SS] were checked against arXiv:2502.08762v2
(lit-cache key `arXiv:2502.08762v2`, sha256 `2c1d2549…7f085cce`). Statements of
Coates–Givental [CG] were checked against arXiv:math/0110142v2 (key `arXiv:math/0110142`,
sha256 `5f5ff2b0…2f3bfd78e`). Brown, Balser, Luke and Meijer were not consulted; the report
relies on the statements of their results as quoted by [SS] and by the manuscript.

## 1. Summary and contribution

The note addresses the standard-flip paper [SS]. Four of its results, Theorems 1.4, 9.9 and
9.14 and Corollary 1.5, are stated without a restriction on the discrepancy ν = r − s.
Their printed proofs, however, pass through two steps that assume r − s > 1. The first is
[SS, Theorem 4.4], which identifies the hypergeometric series (35) with the extremal
J-function of the local model T. The second is the Barnes sector (64) after [SS, Lemma 7.4].
[SS, Remark 4.5(3)] also asserts that (35) is not J-normalized when r − s ≤ 1.

The manuscript makes three contributions.

1. **An order count (Lemma `lem:order`).** The degree-d summand of (35) has z-order at most
   1 − s − νd, because the s numerator factors with m = 0 are free of z. At ν = 1 and s ≥ 1,
   every summand with d ≥ 1 therefore has order at most −1. So (35) is J-normalized, and
   [SS, Remark 4.5(3)] is wrong except at the degenerate endpoint (r, s) = (1, 0).
2. **An independent proof of cone membership and of the identification I = J
   (Proposition `prop:IJ`).** The argument runs in four steps. In the split case it uses
   Brown's theorem and the Serre-dual Coates–Givental modification on the λ-twisted theory
   of the compact space P(V). It then applies J-slice uniqueness and passes to λ → 0 using a
   polynomiality lemma. The split assumption is removed by a flag-bundle pullback together
   with a deformation to the associated graded, and the equivariant forms follow by a Borel
   approximation (Corollary `cor:equivariant`). This avoids [SS, Lemma 9.6], which is
   circular at ν = 1 (Remark `rem:circularity`).
3. **An aperture correction (Theorem `thm:aperture`).** At ν = 1, [SS, Theorem A.1] has
   ε = 1/2, so the sector of [SS, Prop. 7.5] is |arg(z/q) + (2m+s)π| < 3π/2, not the 2π
   obtained by substituting ν = 1 into (64). The corrected sector still meets the sector
   (78) in an opening of 2π.

The conclusion (Corollary `cor:repaired` and Theorem `thm:assembled`) is that [SS,
Theorems 1.2, 1.4, 9.9, 9.14 and Corollary 1.5] hold for every standard flip with r = s + 1
and s ≥ 1. In particular they hold for every blow-up along a smooth centre of codimension
two.

## 2. Significance and scope

This is a corrigendum and addendum to one specific preprint. Within that scope it matters:
codimension-two blow-ups are the most natural examples of the theory, and without this note
they are not covered by a complete printed proof. The order count is elementary but
decisive. It also explains cleanly why the naive count 1 − νd gives the wrong conclusion in
[SS, Rem. 4.5(3)].

The cone-membership argument is the most substantive part. It repairs a real circularity:
I confirmed that the proof of [SS, Lemma 9.4] reads "By (35) the J-functions of T and T_sp
agree", so it rests on [SS, Thm 4.4].

The aperture part is correct, but it carries less weight than the manuscript claims (see
Major comment M1). The scope is narrow and the manuscript states it carefully. It would fit
a venue that accepts short notes or addenda. The authors of [SS] should be informed, since
the natural outcome may be a revised version of [SS].

## 3. Correctness

The mathematics appears correct, with one gap that is easy to fix (in `lem:split-reduction`)
and one claim about how [SS] uses the common sector that the source does not support. The
items flagged in the brief are taken in turn below.

### 3.1 `lem:order` (03-normalization.tex:37–57) and the formal setting (03:4–35): complete and correct

- The setting is sound. Each 1/(mz + a) expands in z^{-1}A[[z^{-1}]]. The numerator is a
  polynomial in z over A of degree at most s(d−1). The prefactor z·e^{t̄/z} lies in
  z(1 + z^{-1}R[[z^{-1}]]).
- The count 1 + s(d−1) − rd is correct. Summing over d is coefficientwise in q, so the
  z^0 coefficient of the whole series is the z^0 coefficient of the d = 0 term, namely t̄.
- The bound is unchanged when the m = 0 factors become −λ + σ_j − H (`prop:IJ`, 03:335–338).
  It is also unchanged with equivariant Chern roots, which are not nilpotent: only the
  formal z^{-1}-expansion is used, as 03:25–26 says.
- The descent remark at 03:32–35, which passes from the flag-bundle pullback back to the
  original ring by injectivity, is fine.
- I sanity-checked the simplest case, (r, s) = (2, 1) with Z a point. The d = 1 summand is
  z·(−H)/(H + z)^2 = −H/z + O(z^{-2}), which has order −1 as claimed.
- One slip, in Remark `rem:boundary` (03:88–91). For r = 1 the relation ρ_1 + H = 0 holds
  in H*(P(V)). The displayed term −q(ρ_1 + H)/z is therefore identically zero, and the d = 1
  summand is exactly q·1. The conclusion is unaffected (the z^0 coefficient is still t̄ + q),
  but the display should be simplified.

### 3.2 `lem:jslice` (03:128–134), `lem:cone` (03:147–222) and the order of limits: correct, with presentational gaps

**`lem:jslice`.** This is the standard statement. The cone is the graph of dF_0, so a point
of L with H_+-projection z + τ is J(τ). It needs the twisted genus-zero theory to satisfy the
string, dilaton and divisor equations, which it does by [CG]. The one point needing care is
that τ = t̄ contains ln(q)c_1(T), which is not in the maximal ideal. The manuscript's
treatment of this (03:117–126, "two readings… agree") is asserted rather than shown. It
should say explicitly that the divisor equation, which holds for the twisted theory as well,
makes J(t + ln(q)D) = e^{ln(q)D/z} Σ_d Q^d q^{D·d} J_d(t) a definition. With that,
uniqueness is applied at t, which is formal.

**Split-case cone membership (`lem:cone`).**

- The Serre-dual modification checks out against [CG]. The "On Serre duality" paragraph of
  [CG] (arXiv v2, §10) gives the dual factor ∏_{k=−ρ(d)+1}^{0}(−λ − ρ + kz) for E* concave.
  With ρ = H − σ_j and ρ(d[L]) = d, this is exactly ∏_{m=0}^{d−1}(−λ + σ_j − H − mz), as
  03:197–203 states. The sign change ±Q of [CG, Cor. 3] is absorbed by writing the factor in
  the −λ form, so no sign appears in (`eq:Ilambda`). This is correct.
- The concavity argument (03:177–186) is correct: a section of f*V′(−1) vanishes on every
  component of positive degree and then propagates across contracted components through the
  tree. So does the rank s(k−1) of R^1.
- **Presentational gap (03:205–215).** [CG, Theorem 2] and its Serre partner are statements
  about the J-function over the full Novikov ring of P(V), with integer pairings ρ_i(D) for
  every D. The manuscript applies "the modification" directly to the extremal J-function
  (34). The step is valid, but the order should be stated: apply the modification over the
  full Novikov ring, then specialize Q_Z → 0. The specialization is a homomorphism for the
  twisted theory by the same effective-cone argument as [SS, Prop. 4.1]. The coefficients
  J_D for D ∈ ℕ[L] are exactly those read off from (34).
- **Citation weakness.** The Serre-dual partner of [CG, Thm 2] appears in [CG] only as a
  discussion item ("have Serre-dual partners") with no proof. The argument should also cite a
  source that proves the general twisted-I-function theorem for an arbitrary invertible
  multiplicative class, including e_λ^{-1}. Coates–Corti–Iritani–Tseng, *Computing genus-zero
  twisted Gromov–Witten invariants* (Duke 2009), is the standard such reference.
- **The r ≥ 2 hypothesis** enters only to make (34) J-normalized (order 1 − rd ≤ −1), so that
  the modification is applied to a J-function as [CG, Thm 2] requires. That is correct and
  sufficient.

**Order of limits.** The sequence is correct as stated in `prop:IJ` (03:332–346):

1. I_λ ∈ L_T^λ over the field of rational functions in λ.
2. I_λ = z + t̄ + O(z^{-1}).
3. J-slice uniqueness gives I_λ = J_λ.
4. Both sides are polynomial in λ coefficientwise.
5. Evaluate at λ = 0.

At no point is the cone used at λ = 0. One wording issue: the remark at 03:224, that the
cone "exists only for generic λ", is imprecise. The twisted pairing is nondegenerate over
ℂ(λ), and the theory is defined over that ring (or a 1/λ-adic completion). Nothing is
pointwise in λ.

There is also a sign-convention inconsistency. At 03:104–106, ℂ^× scales the fibres of
V′(−1) "with equivariant parameter λ", which would make the roots σ_j − H + λ. But
(`eq:Ilambda`) and the [CG] dual action use −λ + σ_j − H. The convention should be fixed in
one place. It is harmless for the λ → 0 limit.

### 3.3 `lem:limit` (03:228–262): complete and correct

- For k ≥ 1, R^0 = 0, so the twisting class is e_λ^{-1}(−R^1) = e_λ(R^1), which is
  polynomial.
- The dual basis {e_λ(E)φ^a} is correct.
- In degree zero the factors e_λ(E)^{±1} cancel, leaving z·e^{t̄/z}. This holds for t in all
  of H*(Z), because ∫_{M̄_{0,n+1}} ψ^{n−2} = 1.
- At λ = 0 the expression becomes e(E) ∪ ev_*(e(R^1) ∩ …) = j_T^* j_{T*} ev_*(…), which is
  how [SS] define J^T in positive degree. [SS] use proper evaluation maps, as in the proof
  of [SS, Thm 3.3] and the text after [SS, Cor. 9.7].
- This agrees with the "λ = 0 specialization in positive degree" remark at the end of the
  [CG] Serre-duality paragraph.
- Minor: [SS, Cor. 3.2] is stated for X, not for T. The identification for T is the one used
  inside the proof of [SS, Thm 3.3]. Cite that instead, or note the transfer.

### 3.4 `lem:split-reduction` (03:270–323): correct in substance; one missing step

**Missing step: the canonical class of the flag bundle (03:286–290).** [SS] specialize with
t̄ = t + ln(q)c_1(T), and the prefactor of (35) is q^{c_1(T)/z}. Over the flag bundle Y one
has c_1(T_Y) = φ̃*c_1(T) + c_1(T_{Y/Z}). The two assertions φ̃*J^T = J^{T_Y} and "the
expression for T_Y is the pullback of the expression for T" are therefore each false as
written. Each side differs by the factor e^{ln(q)c_1(T_{Y/Z})/z}.

The identity still transfers. c_1(T_{Y/Z}) is pulled back from Y and pairs to zero with
[L], so the divisor equation multiplies both sides by the same factor. This is exactly the
argument the manuscript gives for c_1(B_N) in `cor:equivariant` (03:392–395), but it is
omitted here. It should be added, or the statement should be made at the level of the
unshifted series.

**The rest of the lemma:**

- *Base change.* The moduli spaces are smooth, M̄(T_Y, d) = Y ×_Z M̄(T, d), obstruction
  bundles pull back, and φ is smooth, so flat base change applies to the proper
  pushforward. Leray–Hirsch injectivity is correct.
- *Deformation.* This is correct. The relative moduli space is a fibre bundle over Z × 𝔸¹
  with fibre M̄_{0,n}(P^{r−1}, k), hence smooth and proper over 𝔸¹. R^1 is locally free of
  rank s(k−1) and commutes with base change because H^0 = 0. The step "push to 𝔸¹, get
  constants" yields numerical invariants. These determine the cohomology-valued J-function
  coefficients once one pairs against classes on P(V) restricted from the family, including
  the factor e(E). A sentence saying so would close the step.
- *An error in [SS] that the manuscript inherits.* As printed in [SS, proof of Lemma 9.4],
  the map g : A ⊕ Q → Q, (a, q) ↦ d(a) − t·q, gives ker(g)_1 = A, not V, because d|_A = 0.
  The intended domain is V ⊕ Q. The manuscript inherits this by citing the construction
  (03:300–302). It should define ker(g) itself.
- *The r ≥ 2 hypothesis.* It is not used in the proof; it only ensures that a line class
  exists. The hypothesis "for every local model whose bundles split" should read "for every
  split local model with the same (r, s) over an arbitrary smooth projective base". That is
  what `prop:IJ` supplies and what the reduction to Y and to the associated graded consumes.

### 3.5 `cor:equivariant` (03:357–402): correct

- *Approximation.* H^k_G(T) → H^k(T_N) is an isomorphism for k < 2N − 1, since E_N is
  (2N−2)-connected. The identity c^G_1(T) ↦ c_1(T_N) − c_1(B_N) is correct, via the vertical
  tangent sequence of T_N → B_N.
- *Do extremal curves stay in fibres over Z?* For T itself, yes: G acts trivially on Z, and
  by Kleiman's criterion any curve of class k[L] lies in a fibre of P(V) → Z. For T_N the
  relevant statement, used at 03:379–382, is that such curves lie in fibres over Z × B_N.
  This holds by the same Kleiman argument on the projective base Z × B_N. The section of
  f*V′_N(−1) vanishes as before, so the curves lie on the zero section. Hence
  M̄(T_N, k[L]) = M̄(T, k[L]) ×_G E_N, and the obstruction bundle descends. The ray [L] is
  extremal in P(V_N), so the extremal specialization of T_N is a homomorphism killing the
  curve classes of B_N.
- *Citations.* The justification cited, [SS, Prop. 3.1], is stated for X. The correct
  reference is the argument of [SS, Lemma 2.6 / Thm 4.2] for fibre bundles.
- *The divisor-equation shift by −ln(q)c_1(B_N)* is handled correctly.
- *Homogeneity (03:398–401).* The grading should be specified: deg z = deg q = 2,
  deg ln q = 0, and deg t^a = 2 − deg φ_a. Better, note that it is not needed: for a fixed
  monomial in q, ln q, z and t, each coefficient is a finite sum of homogeneous components
  in H*_G(T), and each component is detected once N is large.
- *Overbroad statement.* The phrase "defined through the localized pairing" (03:389) needs
  compact fixed loci. For a general torus as in the statement, for example one acting on V
  and V′ with equal weights so that V′(−1) has trivial weight, the localized pairing is
  undefined. The G-equivariant extremal J-function should be defined by the proper-pushforward
  formula, which is what the proof uses. For G = S and G = 𝕋, the tori [SS] need, nothing
  changes. The phrase "every torus" in `thm:normalization` (01:92–93) is correspondingly a
  little overbroad.

### 3.6 Aperture: `lem:center`, `lem:ambient`, `prop:common`, `rem:uniqueness` (04-aperture.tex)

**The computations are correct.**

- [SS, App. A] indeed states ε = 1 for ν > 1 and ε = 1/2 for ν = 1 in Theorem A.1, and the
  hypothesis |arg t| < (ν/2 + 1)π, with no ε, in Theorem A.2.
- The value 3π/2 at ν = 1 matches the classical sector for Kummer's U-function, which is the
  r = 2, s = 1 case.
- Transport through t_m = e^{−πi(2m+s)}(q/z)^ν gives (`eq:center`). The ν = 1 value of (64)
  is 2π, and that of (78) is 3π/2. All of these check against the [SS] text.
- Intersection: the centres (2k − s)π and (1 − s)π are a distance |2k − 1|π apart, the
  overlap has length 3π − π = 2π for k ∈ {0, 1}, and each centre lies in the other interval.
- The blow-up numbers in Remark `rem:blowup` are correct.
- In Remark `rem:uniqueness`, the [SS, Rem. 1.6] window at ν = 1 is −5/4 < k < 9/4. The
  corrected intervals meet if and only if −1 < k < 2, and abut at k = −1 and k = 2. All of
  this is correct.
- At ν = 1, [SS, Thm 1.1] allows k ∈ {0, 1}, with a single Z-component of index m = −k.
  This is correct.

**Defect: the role of the common sector is overstated** (04:148–154, 01:158–162, 05:48–49,
and abstract discrepancy_one_flips.tex:70–73). The manuscript says the comparison in
[SS, §9] "needs both expansions to be valid simultaneously on a sector containing both
rays". [SS] contains no such step:

- "Common sector" occurs only in [SS, Remark 1.6], a side remark.
- [SS, Definition 1.3] defines strong (tame) asymptotic classes along a single ray.
- [SS, Prop. 9.2] proves its first claim from Prop. 9.1 and Cor. 7.8, along the eigenvalue
  ray, and its second claim from Prop. 9.1 and Cor. 8.4, along the tame ray, separately.
- Each ray is the centre of its own sector.
- [SS, Cor. 1.5] is a direct translation of [SS, Thm 1.4] through the functors (3).

What the repair at ν = 1 actually needs is therefore only `lem:center` and `lem:ambient`:
the corrected sector is non-empty and contains its centre ray. `prop:common` is true, but it
is not load-bearing for `cor:repaired`. It rehabilitates [SS, Rem. 1.6] rather than any step
of a proof.

The appeal to Balser and to a "level-one threshold" (04:148–151) is likewise not used. As
phrased it is also imprecise. Uniqueness of a function from its asymptotic expansion on a
sector of opening greater than π (Watson's lemma) requires Gevrey-1 estimates. For flat
sections of a connection of Poincaré rank one it is the standard Sibuya/Balser uniqueness.
Either way it should be stated precisely, or dropped.

This defect changes what the paper claims about [SS], not the validity of its conclusions:
`thm:assembled` survives with a simpler proof.

### 3.7 Assembly (`cor:presentation`, `thm:assembled`): correct, given the above

- I checked that the proof of [SS, Thm 4.6] uses Thm 4.4 only to know that (35) is J^T,
  then applies Cox–Katz 10.3.1 and Pandharipande's Lemma 2.
- [SS, Props 5.1 and 5.2] and Cor. 5.3 carry no restriction on ν.
- [SS, Lemmas 9.4–9.6] need the S-equivariant form of (35) for non-split T. Corollary
  `cor:equivariant` supplies it.
- The T′ I-function (41)/(44) is used in §8 only as an explicit series. Its cone membership
  is explicitly not needed ([SS, Rem. 4.7]), so no hidden ν-dependence enters there.

## 4. Exposition and organization

The note is clearly organized. The table in §2 recording the three ν-constraints and their
consumers is useful, and Remark `rem:circularity` is a model of how to flag a circular
citation.

Two weaknesses:

1. **Repetition.** The order-count mechanism is explained four times: in the abstract
   (lines 50–57), in the introduction (01:133–148), in Lemma `lem:order` with Corollary
   `cor:normalized`, and in the closing paragraph of §5 (05:84–91). The abstract is long for
   a note of this size and could be cut by about half.
2. **Signposting.** The non-load-bearing status of `prop:common` (see 3.6) should be
   reflected in the framing. The abstract and introduction currently present the opening of
   2π as the point of the aperture correction.

## 5. Major comments

- **M1 (aperture framing).** Revise 04:146–154, 01:150–162, 05:48–49 and the abstract
  (lines 66–73). The downstream arguments of [SS, §§7–9] and [SS, Cor. 1.5] use only the
  single-ray expansions, and each ray is the centre of its corrected sector. Present
  `prop:common` as a correction of [SS, Remark 1.6], not as an input to [SS, §9]. Remove or
  state precisely the Balser uniqueness claim.
- **M2 (flag-bundle canonical class).** In `lem:split-reduction` (03:286–290), account for
  c_1(T_{Y/Z}) via the divisor equation, as in `cor:equivariant`, or work with the series
  stripped of the factor q^{c_1/z}.
- **M3 (sourcing of the Serre-dual modification).** The step at 03:191–195 rests on an
  unproved discussion paragraph in [CG]. Add a reference that proves the twisted-I theorem
  for e_λ^{-1}, such as Coates–Corti–Iritani–Tseng 2009. State explicitly that the
  modification is applied over the full Novikov ring of P(V) and then specialized (03:205–215).

## 6. Minor comments

1. 03:88–91: for r = 1, ρ_1 + H = 0, so the displayed z^{-1} term vanishes and the d = 1
   summand equals q·1.
2. 03:104–110 versus 03:156: fix the sign convention for the fibre action on V′(−1).
3. 03:224: "exists only for generic λ" should become "is defined over ℂ(λ); its pairing
   degenerates at λ = 0".
4. 03:117–126: make the ln q convention precise. Define J at t + ln(q)D by the divisor
   equation, for both the twisted and the untwisted theories.
5. 03:178, 03:252, 03:304, 03:379, 03:383: [SS, Lemma 2.6, Prop. 3.1, Cor. 3.2] are stated
   for X. For P(V), T, P(ker g) and T_N, cite the fibre-bundle form ([SS, Thm 4.2] proof) or
   say "the same argument".
6. 03:300–302: define ker(g) via V ⊕ Q → Q, (v, w) ↦ d(v) − t·w. As printed, [SS, Lemma 9.4]
   has domain A ⊕ Q, which makes ker(g)_1 = A.
7. 03:272–274: restate the hypothesis of `lem:split-reduction` as "every split local model
   with the same (r, s) over any smooth projective base". Note that r ≥ 2 is used only for
   the existence of [L].
8. 03:313–317: add the sentence that the constant numerical invariants determine the
   cohomology-valued J-coefficients by pairing against family classes.
9. 03:389 and 01:92–93: define the G-equivariant extremal J-function by proper pushforward,
   or restrict to tori whose fixed loci in T are compact. The localized pairing is undefined
   otherwise.
10. 03:398–401: specify the grading, or replace the homogeneity argument with the
    finite-component remark.
11. 03:288–289: [SS, Rem. 4.5(2)] literally refers to (34). Its extension to (35) is clear,
    but say so.
12. `lem:center`: note that it holds for every m ∈ ℤ, not only m ∈ {0, −1}. [SS, Prop. 7.5]
    and Prop. 9.2 are stated for all m.

## 7. Recommendation

**Minor revision.**

The main claims are correct as far as I can check against the sources:

- (35) is the extremal J-function for r = s + 1 and s ≥ 1.
- [SS, Rem. 4.5(3)] is wrong except at the degenerate endpoint (r, s) = (1, 0).
- The Barnes sector at ν = 1 must use ε = 1/2.
- [SS, Thms 1.2, 1.4, 9.9, 9.14 and Cor. 1.5] therefore extend to discrepancy one,
  including every codimension-two blow-up.

The independent cone-membership proof is careful and correctly avoids the circular route
through [SS, Lemma 9.6]. The order of limits (λ-twisted cone on compact P(V), then J-slice
uniqueness, then λ → 0 via polynomiality) is handled correctly.

The issues are as follows. One gap is easy to fix: the c_1(T_{Y/Z}) shift in
`lem:split-reduction`. One claim about [SS] is unsupported: that [SS, §9] needs a common
sector. That error inflates the significance of `prop:common` without affecting the
conclusions. Several citations should be tightened, notably the unproved Serre-dual
paragraph of [CG]. None of these threatens the result. After revision the note is suitable
for publication as a short addendum. The editor may also wish to suggest that the authors
of [SS] be contacted.
