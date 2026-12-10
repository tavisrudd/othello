# C1412 / C1403: read of Arnold–Gusein-Zade–Varchenko, Vol. II, Part II (oscillatory and Laplace integrals)

Date: 2026-12-10. Lane: `conference-networks`. Cards: C1412 (paper `conference-noise-metastability`,
citation and characterisation) and C1403 (novelty of the C1404 Sec. 2 general theory).
Binding conventions: `notes/literature-audit-conventions.md`.

## Opening summary

- One primary source was read, at **partial** depth: AGZV Vol. II, Part II, read from page images.
  No source in this report was read at full text (full-text count: 0). The other sources named
  are at `abstract/metadata only` (two entries from the AGZV reference list) or `secondary only`
  (Lin, using the C1412 round-5 report, which read Lin at partial depth).
- **Q1:** AGZV states the real Laplace version explicitly, at a minimum point that need not be
  isolated (Theorem 7.6, p. 230). It states the Newton-polyhedron (Varchenko) version for
  Laplace integrals with an R-nondegenerate principal part (Theorem 8.6, p. 256). That theorem
  needs no remoteness hypothesis, and its log power is the multiplicity of the remoteness.
  Lin's claim that his "Theorem 2.10 generalises AGZV §6–7" matches what AGZV states. AGZV's
  version is local and interior, with the exponent given by the weight of a resolution. Lin's
  version is global on semianalytic sets, with the exponent given by the smallest zeta pole.
- **Q2:** AGZV does not pre-empt T1b or T4. It does not pre-empt T1d or T2b as stated, but it
  partly overlaps them on a sub-class. Varchenko's nondegeneracy condition fails whenever the zero
  cone of the weighted principal part `|Lv + Q(y)|^2` meets the open real torus. For a
  nonnegative phase, R-nondegeneracy forces the zero germ into the coordinate hyperplanes
  (auditor's inference, proof sketch in Sec. 3). Theorem 8.6 therefore covers only those
  non-coercive analytic instances whose zero germ lies in the coordinate hyperplanes of some
  chart in which every compact face is nondegenerate. On those instances it gives the exponent
  and the log power, but not `c_p` and not the limit law. C1403's own counterexample to Bras is
  such an instance (checked in Sec. 3). AGZV II has no result for quasi-homogeneous or
  semi-quasihomogeneous phases with a non-isolated principal part. It has no integrability-of-
  `e^{-f_0}` criterion.

## 1. Source and read depth

**AGZV.** V. I. Arnold, S. M. Gusein-Zade, A. N. Varchenko, *Singularities of Differentiable Maps,
Volume II: Monodromy and Asymptotics of Integrals*, Monographs in Mathematics Vol. 83, Birkhäuser,
Boston · Basel · Berlin, 1988. The title page (PDF p. 1) says "Under the Editorship of V. I.
Arnold". The copyright page (PDF p. 2) says "Translated by Hugh Porteous", "Translation revised by
the authors and James Montaldi", "© 1988 Birkhäuser Boston, Inc.", "ISBN 0-8176-3185-2" and
"ISBN 3-7643-3185-2". The original is "Osobennosti differentsiruemykh otobrazhenii by Nauka,
Moscow, 1984".

- Cache key `ISBN:0817631852`, SHA-256
  `c52e3913ecf69cd713355637230f5eb2a372ca5a6175c0f97adbb7143e8ca303`. The source is an OCR'd scan
  with two book pages per PDF page; book page = 2·(PDF page) − 8 on the left half for Part II.
- Version: the 1988 English translation, the only version consulted.
- **Read depth: partial.** All load-bearing passages were checked against page images (pdftoppm,
  110 dpi). The OCR text was used only to locate passages.
  - Read from images: book pp. 180–205 (§6.1.7–§6.6 start: Theorem 6.3; oscillation and singular
    index; tables; §6.2 Newton polyhedra, nondegeneracy, remoteness, Theorems 6.4 and 6.5; §6.3
    resolution; §6.4 volumes, Theorem 6.7; §6.5 uniform estimates, Theorem 6.8; Theorem 6.9);
    pp. 212–213 (Theorem 6.18, §6.7); pp. 218–219 (Theorem 7.2, Lemma 7.3); pp. 222–231 (Theorems
    7.3–7.6, §7.3 weight of a resolution, Corollary on volumes, start of §7.4); pp. 244–259
    (§8.2.2–§8.3.4: Theorem 8.2, Lemmas 8.8 and 8.9, Theorems 8.3–8.9); pp. 262–267 (Theorem
    8.12; Chapter 9 complete).
  - Front matter: PDF pp. 1–2. References: pp. 484–485 and 487.
  - OCR text only, nothing quoted from it: pp. 171–176.
  - Not read: pp. 169–170, 177–179, 206–211, 214–217, 220–221, 232–243 and 260–261. Part III
    (Chapters 10–15) was only grep-located for "quasihomogeneous" (Sec. 5).

**Other sources named:**

| Source                                                                                                    | Depth                    | Record                                                                                                                                                                        |
|-----------------------------------------------------------------------------------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A. N. Varchenko, "Newton polyhedra and estimates of oscillatory integrals", FAP 1976, 10:3, 13–38; FAA 10, 175–196 | abstract/metadata only   | AGZV reference [358], p. 485 (image-verified). Cited by AGZV for Theorems 6.4, 6.5, 7.3, 7.5, 8.3 and 8.5. Not consulted directly.                                         |
| V. A. Vasil'ev, "The asymptotics of exponential integrals, Newton diagrams and classification of minima", FAP 1977, 11:3, 1–11; FAA 11, 163–172 | abstract/metadata only   | AGZV reference [386], p. 487 (image-verified). Characterised only through AGZV's Remark on p. 257. Not consulted directly.                                                   |
| S. Lin, arXiv:1003.5338 (Theorem 2.10)                                                                     | secondary only           | `notes/C1412/literature-round5.md` Sec. 4, where Lin was read at partial depth (arXiv v3). Not re-read here.                                                                  |

## 2. Q1: locations in AGZV II

### (a) Asymptotic expansion in `tau^alpha (ln tau)^k`

- **Theorem 6.3** (§6.1.8, pp. 181–182), "on asymptotic expansions, see [32, 46, 47, 239, 358]".
  For `∫ exp(iτf(x)) φ(x) dx` with "the phase ... an analytic function in a neighbourhood of its
  critical point x⁰", the integral expands as `exp(iτf(x⁰)) Σ_α Σ_{k=0}^{n−1} a_{k,α}(φ) τ^α (ln τ)^k`.
  The book says "the parameter α runs through a finite set of arithmetic progressions, depending
  only on the phase, and consisting of negative rational numbers" (p. 182). This is the
  oscillatory case only.
- The oscillation index β and its multiplicity K (the log power) are defined in §6.1.9, p. 183.
- **Theorem 7.5** (§7.3.2, pp. 226–228, [358]) is the resolution form. α runs through the
  negative integers and the progressions `−(m+1)/k, −(m+2)/k, …` indexed by the multiplicity set
  of a resolution (pp. 226–227). Section 3 holds "if the weight of the resolution ... is greater
  than −1". Its clause (i) says "the oscillation index ... is equal to the weight of the
  resolution"; clause (ii) says the multiplicity is "one less than the multiplicity of the number
  equal to the weight". Section 4 says: "If the critical point of the phase is a maximum or
  minimum point then the conclusions (i)–(iv) of section 3 of this theorem are true" (p. 227).
- The weight of a resolution is `max{−(m+1)/k | (k,m) ∈ Mu}` (§7.3.1, p. 225).
- The poles are linked by **Theorem 7.2** and §7.2.2 (p. 219). The Mellin transforms
  `F_±(λ) = ∫_{±f>0} (±f)^λ ω` have "poles at the points λ = −(α+1)". The Laurent coefficients are
  `(−1)^k k! a_{k,α}`. This is the zeta-function link in AGZV's own words.

### (b) The real Laplace (non-oscillatory) version is stated

- **Theorem 7.4** (§7.2.4, p. 224) covers the elementary Laplace integral
  `∫ e^{−τ x_1^{k_1}⋯x_n^{k_n}} |x_1^{m_1}⋯x_n^{m_n}| φ dx` with all `k_i` even. For an amplitude
  that is nonnegative and positive at 0, "the numerical coefficient of the leading term ... is
  positive".
- **Theorem 7.6** (§7.3.3, "The asymptotics of the Laplace integral", p. 230) needs only that the
  phase "has a minimum point and that it is an analytic function in a neighbourhood of the minimum
  point", with value 0 there. Then "If the support of the amplitude is concentrated in a
  sufficiently small neighbourhood of the minimum point, then as τ → +∞ the Laplace integral can
  be expanded in the asymptotic series `Σ_α Σ_{k=0}^{n−1} a_{k,α}(φ) τ^α (ln τ)^k`, for which the
  conclusions of Sections 1, 2, 4 of Theorem 7.5 are true." The minimum point is **not required
  to be isolated**. With Section 4 of Theorem 7.5, the leading exponent is the weight of the
  resolution and the log power is one less than that weight's multiplicity.
- **Corollary** (pp. 230–231): the volume `V(t)` of `{f < t}` has the corresponding expansion in
  `t^{−α}(ln t)^k`.
- **Theorem 6.7** (§6.4.2, p. 199, "cf. [386]") covers an **isolated** minimum. Under R-nondegeneracy,
  "the index α of the maximal term of the asymptotic series is equal to minus the remoteness of the
  Newton polyhedron".

### (c) Varchenko's Newton-polyhedron theorem

Definitions:

- Newton polyhedron and γ-parts: §6.2.1, pp. 187–189.
- **R-nondegenerate** (p. 189, "[195, 196]"): "if for every compact face γ of the Newton
  polyhedron of the series the polynomials ∂f_γ/∂x_1, …, ∂f_γ/∂x_n do not have common zeros in
  (R∖0)^n". Its example (p. 189) calls the principal part of `f = (x_1²+x_2²)² + x_1^5`
  R-nondegenerate.
- Distance and remoteness (§6.2.3, pp. 190–191): the coordinate of the point where the bisector
  meets the boundary is the distance; "The remoteness of the Newton polyhedron is the reciprocal of
  the distance, taken with a minus sign". The "multiplicity of the remoteness" is the codimension
  of the open face containing that centre, minus one (p. 191).

Theorems:

- **Theorem 6.4** ([358], pp. 191–192), oscillatory: analytic phase, R-nondegenerate principal
  part, Newton polyhedron "remote" (remoteness > −1). Then "the oscillation index ... is equal to
  the remoteness". Supplement (i) says the multiplicity of the index equals the multiplicity of
  the remoteness (p. 192). Supplements (ii)–(vii) are on pp. 192–193.
- **Theorem 8.3** ([358], pp. 250–252) is the general form. Section 3: the index equals the
  remoteness if "(i) The polyhedron is remote", "(ii) The phase has a maximum or a minimum at the
  origin", or (iii) holds (p. 251). Section 4 then gives multiplicity = multiplicity of the
  remoteness, and a nonzero leading coefficient for an amplitude of fixed sign that is nonzero at
  0. Section 5 gives the coefficient as "the value of the amplitude at the critical point ...
  multiplied by a non-zero constant" only for a critical point of **finite multiplicity**.
- **Theorem 8.6** (§8.3.2, "Generalisation of Theorem 8.3 to the Laplace integral", p. 256)
  covers the **Laplace integral of a nonnegative phase**. The phase is "an analytic function in a
  neighbourhood of the origin and has a local minimum at the origin". Under R-nondegeneracy, "the
  asymptotics of the Laplace integral possess the properties of the asymptotics of an oscillatory
  integral with the same phase, indicated in Theorem 8.3 in Sections 1, 3, 4, 5". There is no
  remoteness hypothesis: Section 3(ii) applies because the origin is a minimum.
  - Therefore exponent = −remoteness, with log power = multiplicity of the remoteness (the
    codimension of the face containing the centre, minus one).
  - Isolatedness of the minimum is not assumed. The statement of Theorem 8.2 (pp. 245–246) also
    has no "convenient" (axis-meeting) hypothesis.
- Remark, p. 257: "The assertion that the leading term ... of the Laplace integral is equal to the
  remoteness ... was proved by V. A. Vasilev in [386] for the case when the principal part ... is
  R-nondegenerate and the Newton polyhedron intersects each coordinate axis. The proof of V. A.
  Vasilev does not use the resolution of singularities."
- **Theorem 8.7** (§8.3.3, pp. 257–258) gives the area of level surfaces at an isolated minimum,
  using the Newton polyhedron of `(df, df)`.

### (d) Quasi-homogeneous phases

- Remark, p. 190: "For any compact face γ the γ-part polynomial is quasihomogeneous". By Euler,
  the common zeros of its partial derivatives in the torus lie on its zero level.
- Homogeneous phase of finite multiplicity (Example, pp. 225 and 229): "If N>n (or f is of definite
  sign), then the oscillation index ... is equal to −n/N, and the multiplicity of the oscillation
  index is equal to 0".
- Theorem 6.4, Example 1 (p. 192): for `x_1^{k_1} + x_2^{k_2}` the index is `−1/k_1 − 1/k_2`.
- Lemma 9.1 (p. 263): the oscillation index and its multiplicity are additive under direct sums.
- Remark 2 (p. 212): simple and parabolic points are quasihomogeneous. This is used only for the
  uniform estimates of Theorem 6.18.
- Every quasi-homogeneous statement in Chapters 6–9 concerns isolated (finite-multiplicity)
  critical points. None treats a quasi-homogeneous principal part with a non-isolated zero set.

### Lin's "Theorem 2.10 generalises AGZV §6–7": does it match?

Yes, in substance (auditor's judgment).

- AGZV's numbering is by chapter (§6 = Chapter 6, "Discussion of results"; §7 = Chapter 7,
  "Elementary integrals and the resolution of singularities of the phase").
- Those chapters contain the local expansion for real-analytic phases (Theorem 6.3; Theorem 7.5
  for the oscillatory case; Theorems 7.4 and 7.6 for the Laplace case). The exponents and log
  powers come from a resolution, and the pole link is Theorem 7.2.
- Lin's Theorem 2.10 (as recorded in round 5) globalises this. It works over a compact
  semianalytic domain with `|f|` and a nearly analytic amplitude, and it names the leading pair
  as the smallest zeta pole and its multiplicity.
- Two nuances:
  - AGZV is local: amplitude supported in a small neighbourhood of an interior minimum point.
  - AGZV names the leading exponent as the weight of a resolution, not as the RLCT. The
    pole/zeta identification is present only through Theorem 7.2.
- Lin's pointer is to Chapters 6–7. The Newton-polyhedron evaluation is in Chapter 8
  (Theorem 8.6), which Lin's pointer does not cover.

### Recommended characterisation and bibitem (C1412)

Characterisation (one sentence), for a real-analytic `U`:

> For a real-analytic phase with a local minimum, the Laplace integral `∫ e^{-τf} φ` expands in
> powers `τ^{-α}(\ln τ)^k` whose leading exponent and logarithmic power are read off a resolution of
> singularities of `f` (AGZV, Thm 7.6), and, when the principal part of the Taylor series is
> R-nondegenerate, off its Newton polyhedron (AGZV, Thm 8.6, after Varchenko).

Caveat (auditor's inference): AGZV's hypotheses require a real-analytic phase. If the paper's `U` is
only smooth, or `C^3` as in C1404, cite AGZV as context ("in the analytic case, …"), not as the proof.

```
\bibitem{agzv} V.~I. Arnold, S.~M. Gusein-Zade, A.~N. Varchenko, \emph{Singularities of
Differentiable Maps, Volume~II: Monodromy and Asymptotics of Integrals}, Monographs in
Mathematics~83, Birkh\"auser, Boston, 1988.
```

Pinpoints: Thm 7.6 (§7.3.3, p. 230); Thm 8.6 (§8.3.2, p. 256); definitions §6.2.2–6.2.3
(pp. 189–191). The scan carries no DOI, so none is given.

## 3. Q2(i): does Varchenko's condition cover the non-coercive case?

Phase `U = |F|^2`, `F = Lv + Q(y) + O(|v||y| + |v|^2 + |y|^3)`, weights 1/2 on `v` and 1/4 on `y`.
The weighted-degree-1 part of `U` is exactly `U_0 = |Lv + Q(y)|^2`. Cross terms such as
`⟨Lv, vy⟩` and `⟨Q, y^3⟩` have weighted degree ≥ 5/4. So the weighted hyperplane supports the
Newton polyhedron (in any chart adapted to the splitting), and `γ_0 = conv(supp U_0)` is a compact
face with `U_{γ_0} = U_0` (auditor's computation).

1. **Degeneracy at `γ_0`.** A sum of squares is critical at its zeros. With Euler (p. 190), the
   common zeros in `(R∖0)^n` of the partial derivatives of `U_0` are exactly `Z_0 ∩ (R∖0)^n`, where
   `Z_0 = {Lv + Q(y) = 0}`. In the non-coercive case `Z_0 ≠ {0}`. The principal part is therefore
   R-degenerate whenever the zero cone meets the open torus, which holds in generic weighted
   coordinates. The modification `v ↦ v + B(y)` with generic quadratic `B` makes the `v`-components
   nonzero (auditor's inference).
2. **General obstruction (auditor's inference, proof sketch).** Let `f ≥ 0` be analytic with an
   R-nondegenerate principal part. Then the germ of `f^{-1}(0)` at 0 lies in the union of the
   coordinate hyperplanes.
   - Suppose zeros of `f` in the torus accumulate at 0. By the curve selection lemma there is an
     arc `x(t) = (c_i t^{a_i} + …)` with all `c_i ≠ 0` and `f(x(t)) ≡ 0`.
   - The positive weight `a` selects a compact face `γ`, and `f(x(t)) = t^d f_γ(c) + …`, so
     `f_γ(c) = 0`.
   - Also `f_γ = lim t^{-d} f(t^a ·) ≥ 0` on the torus. So `c` is a torus minimum of `f_γ`, hence a
     common zero of its partials. This contradicts nondegeneracy.
3. **Consequence.** Theorem 8.6 covers a non-isolated minimum only if some analytic chart puts the
   zero germ inside the coordinate hyperplanes and makes *every* compact face nondegenerate.
   - This excludes zero germs not contained in a normal-crossing hypersurface. Example: a quadric
     cone `Z~` (C1404 Theorem A, Remark (iii), with a curved `m ≥ 2` cone).
   - It does not exclude unions of lines, or zero sets in coordinate subspaces.
4. **An instance it does cover (auditor's computation).** Take C1403's counterexample to Bras
   (C1403 report Sec. 6.4, gem 1): `g(y) = (y1²+y2²) y3² + (y1²+y2²)²` on `R^3`.
   - The compact faces are the quadrilateral `conv{(4,0,0),(0,4,0),(0,2,2),(2,0,2)}` on the plane
     `Σ = 4`, its edges and its vertices.
   - Every γ-part has a nonvanishing partial in the torus. For example, `∂_{y3}` of the full part
     is `2 s y3 ≠ 0` with `s = y1²+y2²`, and `∂_{y1}(s²) = 4 y1 s ≠ 0`. So `g` is R-nondegenerate.
   - The centre `(4/3, 4/3, 4/3)` lies in the open 2-face. The remoteness is −3/4 with
     multiplicity 0.
   - By Theorem 8.6, `∫ e^{-τ g} ~ c τ^{-3/4}` with no log. This matches Theorem A (`r = 0`,
     `κ = 3 < 2 r~ = 4`, exponent `κ/4`).
   - So the exponent in that example is already a consequence of AGZV Thm 8.6. The constant
     `∫ e^{-g}` and the limit law are not.

**Answer to (i):** Varchenko's theorem neither covers the non-coercive case in general nor excludes
it outright. It covers exactly those analytic instances that admit a chart with all compact faces
nondegenerate, which forces the zero germ into coordinate hyperplanes. It is excluded in any chart
where the zero cone of `|Lv + Q(y)|^2` meets the open torus. Whether the conference-network
junctions admit such a chart was not checked; it is an open gap, listed in Sec. 6.

## 4. Q2(ii): quasi-homogeneous or semi-quasihomogeneous phases with a non-isolated principal part

Not present in the pages of Chapters 6–9 that were read (Sec. 1 lists the unread pages).

- All quasi-homogeneous statements (Sec. 2(d)) assume finite multiplicity, or definite sign for a
  homogeneous finite-multiplicity `f`.
- No statement uses integrability of `e^{-f_0}`, or any 2-jet or weighted-jet test, to decide the
  exponent or the log power at a non-isolated minimum.
- Part III, located by grep only: semiquasihomogeneous germs appear in Chapters 11–14 (e.g.
  Theorem 13.6 on spectra, located via OCR around PDF p. 201). These are complex germs with
  isolated critical points. They were not read and are not relevant to the question as posed
  (auditor's judgment from the grep hits).
- The nearest AGZV analogues of the C1404 claims are these:
  - the log rule "multiplicity of the remoteness" (Thm 8.3 §4, Thm 8.6);
  - Theorem 6.9 (p. 204, "see [100]"), on a nondegenerate critical submanifold, for the averaged
    `∫ |I|^2`, a Morse–Bott-type statement;
  - §6.5 uniform estimates (Theorem 6.8, pp. 202–203), oscillatory integrals uniform under
    deformations of the phase.

## 5. Per-claim verdicts (C1403)

| Claim                                                          | Verdict vs AGZV II           | Location in AGZV, and why                                                                                                                                                                                       |
|----------------------------------------------------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T1b stable rank bound under `C^1` perturbation, no zero assumed | not pre-empted               | Nearest is §6.5, Thm 6.8 (pp. 202–203): uniform oscillation index under deformations, for specific singularity classes and oscillatory integrals only. Not the same statement.                                 |
| T1d min-formula `λ_2`, log iff `κ = 2 r~`                       | not pre-empted; partly overlapping instances | Thm 8.6 (p. 256) plus Thm 8.3 §4 (p. 251) give the exact exponent and log for analytic R-nondegenerate phases by a different, chart-dependent rule. §6.4.4 (pp. 200–201) gives the `D_μ` (μ>4) gradient volume with `(α,k) = (1/2,1)`, an instance of the `κ = 2 r~` log (Sec. 7, gem 1). No 2-jet `r~` criterion. |
| T2b Theorem A, non-coercive `κ < 2 r~`, non-isolated zeros      | partly (exponent only, on a sub-class) | Thm 8.6 gives the exponent, no log, and a nonzero coefficient for analytic phases with a nondegenerate chart, which forces the zero germ into coordinate hyperplanes (Sec. 3). The constant `c_p` is not given: Thm 8.3 §5 needs finite multiplicity. Not given either: the conditional limit law, the Gamma law, `C^3` regularity, or a coordinate-free test. Curved zero cones are excluded. |
| T4 Theorem C (three-level, realized rays)                       | not pre-empted               | Nothing comparable in Chapters 6–9.                                                                                                                                                                              |

## 6. Coverage statement

- **Searched and found nothing (within the pages read):**
  - a non-isolated quasi-homogeneous or integrability criterion;
  - any coefficient formula at non-isolated minima;
  - a three-level or ray criterion;
  - a perturbation-stable rank bound for Laplace integrals.
- **Not read / could not cover:**
  - the AGZV II pages listed as unread in Sec. 1, and Part III beyond grep;
  - AGZV Vol. I;
  - Varchenko 1976 and Vasil'ev 1977 themselves (metadata only). Vasil'ev's resolution-free
    proof could contain a non-convenient or degenerate extension that AGZV does not report;
  - whether the conference-network junction germs admit an R-nondegenerate chart. If they do,
    AGZV Thm 8.6 gives the paper's exponent in the analytic category.
- No citation-graph negative is claimed, so the three-service rule does not apply.

## 7. Incidental gems (exact provenance; for the discovery track, not logged here)

1. **AGZV pp. 200–201 (§6.4.4).** Text: "For critical points of types `A_μ, D_4, D_μ(μ>4), E_6, E_7,
   E_8`, the leading term of the asymptotic series of the function V has the form ...
   `const·t^{−α+n/2}(ln t)^k`, where (α,k) equal, respectively, `((μ−1)/2μ,0), (1/2,0), (1/2,1),
   (7/12,0), (5/8,0), (5/8,0)`." Here `V(t)` is the volume of `{|df|^2 < t}`.
   - Auditor's check against C1404 Lemma 2, with `F = df` and `r = 0`, `κ = 2`:
     - `D_4`: `Q = (2xy, x² ∓ 3y²)`, `Z~ = {0}`, exponent `κ/4 = 1/2`, no log.
     - `D_μ`, `μ > 4`: `Q = (2xy, x²)`, `Z~` = the `y`-axis, `rank dQ = 1`, so `r~ = 1`. Then
       `κ = 2 r~` and Lemma 2 predicts exponent `1/2` with a log.
     - `E_6`: `1/4 + 1/6 = 5/12 = −7/12 + 1`.
   - All agree with AGZV's table. This is a published independent instance of the C1404 log case,
     and a ready test case for the C1412/C1404 theory.
2. **Sec. 3 item 2 (auditor's).** For a nonnegative analytic phase, R-nondegeneracy implies the
   zero germ lies in the coordinate hyperplanes. This gives a one-line reason why Varchenko-type
   theorems cannot reach curved non-isolated minima. It sharpens the C1403 positioning: Theorem A's
   class strictly includes germs, such as quadric zero cones, outside every Newton-nondegenerate
   chart.
3. **AGZV p. 203, Remark.** The text says the remoteness "depends in an upper-semicontinuous way
   on the parameter" for families of two-variable functions, and that "It is very likely that this
   result is correct for functions of any number of variables". This is a stated conjecture
   adjacent to C1404 Mystery 3 (semicontinuity of the exponents under perturbation).
4. **AGZV p. 257, Remark.** Vasil'ev [386] proved the Laplace remoteness formula without
   resolution, for convenient nondegenerate polyhedra. That makes [386] the closest
   "resolution-free" predecessor in spirit to C1404's resolution-free conditions. It is worth
   reading before any "resolution-free" wording goes into a manuscript.
