# C1407: abstract-convergence comparison for conference-noise-metastability, Section 8

Date: 2026-12-09. Read-only comparison. Manuscript: `papers/conference-noise-metastability/body.tex`
(labels `thm:general`, `thm:poincare`, `thm:markov`; read in full: lines 258-424).

## Summary

- Sources read at full text: **0**. All three primary comparators were read partially (sections
  listed below); the theorems compared were read in full, together with their definitions and proofs.
- **Bottom line by comparator:**
  1. Post–Simmer, main theorem (Thm 2.10 in arXiv v1): **DOES NOT APPLY as stated.** There are two
     exact obstructions. (a) The error term `2 mu_inf/gamma_0` in (2.17) is the inverse relative
     weight of the *limit* graph. For the fixed limit chain `Q` it is a fixed O(1) number, so the
     estimate never tends to 0. (b) The theorem needs a uniform cell spectral gap
     `lambda_2(X_v, psi_v)`, with cells covering the *whole* torus. Its conclusion
     (norm-resolvent-type closeness plus convergence of each eigenvalue `lambda_k`) would imply the
     sharp spectral lower bound that the paper lists as open (Open problems, "Exclusion of
     nonground traps"). That conclusion is false if a higher-energy local minimum exists.
  2. Kuwae–Shioya, Thm 2.4 (Mosco convergence ⇔ strong resolvent convergence ⇔ strong semigroup
     convergence on varying Hilbert spaces): **APPLIES WITH EXTRA HYPOTHESIS CHECKS.** The framework
     fits exactly, and `thm:markov` is a strong-resolvent statement in its sense. But mass and
     capacity asymptotics supply only the recovery (limsup) half, (F2). The liminf half, (F1'),
     needs `thm:poincare` plus the horn-collar and tube-trace estimates of the `thm:markov` proof.
     Compact convergence, the Kuwae–Shioya counterpart of eigenvalue convergence, fails under the
     same trap obstruction as (1b).
  3. Hsu (arXiv:2511.21548v3): the symmetric equal-mass setting has one vertex scale (`|V'|=1`).
     Neither stated theorem covers it: Thm 1.1 needs `i <= |V'|-1`, and Thm 1.2 needs a unique
     strictly smallest vertex. The case is covered only through his Remark 4.6, which appeals to
     Imtiyas–Koralov Thm 4.4, read here only as cited by Hsu.
- Answer to the question: no existing abstract theorem gives the Section 8 limit from mass and
  capacity asymptotics alone. The paper can, and should, present `thm:markov` as verifying the
  Mosco/strong-resolvent hypotheses of Kuwae–Shioya. The verification needs a local Poincaré
  input, `thm:poincare`, which is not a consequence of mass and capacity asymptotics. Neither
  comparator addresses the mass and capacity parts of `thm:general`. Those parts are *inputs* to
  any such theorem (Laplace-type asymptotics), not outputs of one.

## Sources and read depth

| Source (as consulted) | Version read | Read depth | Cache key / SHA-256 |
|---|---|---|---|
| O. Post, J. Simmer, "Approximation of fractals by manifolds and other graph-like spaces", arXiv:1802.02998v1 (8 Feb 2018) | arXiv v1 (file dated 29 Aug 2018) | partial: §1 (1.1–1.4), §2 (2.1–2.3, incl. Def 2.1, Def 2.3, Lemmas 2.5–2.6, Prop 2.8 + proof, Thm 2.10 + proof, Remarks 2.9, 2.11); §§3–5 and Appendices A–B headings/cross-refs only | `arXiv:1802.02998`, `39799c647884c2c35c7b891f86118c8bec5b40bb006d13f9620c9b1b2bd410ec` |
| O. Post, J. Simmer, "Graph-like spaces approximated by discrete graphs and applications", Math. Nachr. 294(11) (2021) 2237–2278, DOI 10.1002/mana.201900108 | published version of record | abstract/metadata only (Crossref: title, journal, volume, issue, pages, CC BY-NC-ND 4.0 licence, abstract). **Could not access** full text: Wiley `pdf`, `pdfdirect` and `full-xml` all returned HTTP 403; OpenAlex lists no repository copy | not cached |
| K. Kuwae, T. Shioya, "Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry", Comm. Anal. Geom. 11(4) (2003) 599–673, DOI 10.4310/cag.2003.v11.n4.a1 | publisher PDF (OpenAlex bronze OA, intlpress.com) | partial: §1 table of contents; §2.2 (Assumption 2.1, Def 2.4); §2.5 (Def 2.8 (F1)/(F2), Def 2.11 Mosco (F1'), Def 2.12 asymptotic compactness, Lemma 2.15, Def 2.13); §2.6 Thm 2.4; Thm 2.1–2.2 statements | `doi:10.4310/cag.2003.v11.n4.a1`, `baaeb2e2259199d581df85c7d7264e0f7f9d5d9193070482e0e03faa9d442fe2` |
| W.-T. Hsu, "Metastability of diffusion processes in narrow tubes", arXiv:2511.21548v3 (17 Nov 2026) | v3 | partial: abstract, §1 (Thms 1.1–1.2 and discussion), Thm 4.1 statement head, Remark 4.6, §5 opening (definition of `T^i_eps`, `|V'|`), §6 opening (first critical scale (6.1)–(6.2)), §6.3, reference list entries [24], [28] | `arXiv:2511.21548`, `8d2bf74d6430f649f85a30bb496306d5e2289f716410af7d93f23f6429987bb6` |
| I. Imtiyas, L. Koralov, arXiv:2411.04795 (title truncated in extraction, begins "Metastable") | — | secondary only (Hsu ref. [24] and Remark 4.6) | not fetched |
| arXiv:1704.00064 (Post, Simmer, "Approximation of fractals by discrete graphs: norm resolvent and spectral convergence"); arXiv:2503.22611 ("Quasi-unitary equivalence and generalised norm resolvent convergence"); arXiv:2504.20971 ("A distance between operators acting in different Hilbert spaces and operator convergence") | — | abstract/metadata only (1704.00064); title only for the other two (returned by arXiv query `au:Post AND au:Simmer`) | not fetched |

Identification of arXiv:1802.02998 with the Math. Nachr. paper is an **inference**. The titles
differ. The Crossref abstract of the published paper matches the arXiv abstract nearly word for
word (the published one adds pcf fractals to the application list), and the brief's "Thm 2.10"
matches the arXiv numbering. The published Prop 2.8/Thm 2.10 could have been sharpened, and that
was not checkable (403).

Searched and found nothing: arXiv API queries for `ti:"graph-like spaces" AND au:Post`,
`ti:"approximated by discrete graphs"` and `au:Kuwae AND au:Shioya` (the last returned only other
Kuwae–Shioya papers and no arXiv copy of the 2003 paper, which was then obtained from the publisher).

## Post–Simmer Thm 2.10 vs. the paper (arXiv v1 numbering)

Setting used for the check (my mapping; an inference). `X` = flat torus. `nu` = normalized
`mu_{eps,V}`. `E_X = D_{eps,V}/Z_{eps,V}`. `tau = eps^{-3/2}` (general case
`eps^{-(d+2)/4}`). `G` = the vertex graph with `mu(v) = m~_i/Z_0` and `gamma_e = g_{e,V}/Z_0`, so
that `Delta_(G,mu,gamma) = -Q`.

| Post–Simmer hypothesis | What the paper proves | Verdict |
|---|---|---|
| §2.1: `G` simple (no loops, no multiple edges) | doubled `K_6` has parallel edges | implied after merging parallel edges (sum conductances); trivial |
| Measure/form: arbitrary metric measure space, Borel `nu`, closed form `E_X` (footnote: Dirichlet not needed); constants are non-asymptotic, so a family `nu_eps` on fixed `X` is allowed (Remark 2.4(v)) | Gibbs family on fixed torus | **not an obstruction**: weighted, `eps`-dependent measures fit |
| Def 2.3(i): partition of unity `sum psi_v = 1_X` on **all of X**, `X_v = supp psi_v` connected, interiors overlap iff `v ~ v'` | `thm:markov` uses step functions on `A~_i^delta` and harmonic extensions; no partition of unity of the whole torus | needs extra work: choose `psi_v` = equilibrium potentials on tubes and assign the off-graph region to cells (inference: feasible) |
| Def 2.3(ii): `E_X <= sum E_{X_v} <= 2 E_X` | — | implied for local Dirichlet integrals with overlaps only in tubes (inference) |
| Def 2.3(iii): uniform `lambda_2(X_v, psi_v)` with `2/(tau lambda_2) -> 0` | `thm:poincare` gives gap `>= c eps/delta^2` on `A~_i^delta` only; rescaled `eps^{-1/2}/delta^2 -> infinity` | **fails / blocked**: `X_v` must also contain the half-tubes and the off-graph region of the torus. Any higher-energy local minimum in `X_v` makes `lambda_2(X_v)` exponentially small. Trap exclusion is open (Open problems) |
| Def 2.3(iv): `nu(v)/mu(v) ≈ c^{-2}`, `alpha_inf <= 1/2` | `thm:mass`, `thm:general`(1): vertex masses `~ eps^{f/2+d/4} m_i e^{-V(i)}`, tubes lower order by `eps^{(d-2)/4}` | implied (`alpha_inf -> 0`) |
| `delta_b^2 >= 2 mu_inf/gamma_0` (Prop 2.8(ii), entering (2.17)) | limit chain has fixed O(1) rates; `mu_inf/gamma_0 = max m~ / min g` (at `V=0`: `K/g`) | **fails as stated**: fixed, not small. Remark 2.9(i) calls this optimal, but that relies on `O(1)` overlap `<psi_v, psi_v'>/nu(v)`. Here the overlap fraction is tube mass ~ `eps^{(d-2)/4} -> 0`. Keeping `<psi_ve, psi_v>` in the Cauchy–Schwarz step of Prop 2.8(ii) gives a bound ~ `d_inf * eta^2 * mu_inf/gamma_0` with `eta` = overlap fraction, which does go to 0 (**inference**, not in the paper read) |
| Thm 2.10(i) (2.16a): evaluation `Gamma_v` close to the `psi_v`-average | `eq:val-var` (cell variance `<= C delta^2 eps^{1/2}`) | implied with `Gamma_v` = cell average, but only on `A~_i^delta`, not on all of `X_v` |
| Thm 2.10(ii) (2.16b) exact flux identity `c^2 tau E_X(u, psi_v) = sum gamma_e(Gamma_{v,e}u - Gamma_{ve,e}u)` and (2.16b') | `thm:cap`/`thm:general`(2) capacity with `g_{e,delta,V}`; horn-collar bound `|f_e(delta)-f_e(r_0)|^2 <= C delta^4 (eps^{-5} D)` (`thm:markov` proof; `delta^{d/2}` in general) | needs extra work: a Green/flux identity on tubes with `Gamma_{v,e}` = tube-end cross-section average, plus the collar bound for *every* `u`, not only the resolvent solution. That would give `delta_d ~ delta^2` (inference). It is not small at fixed `delta`, so the conclusion only holds in the iterated limit with `g_{e,delta,V} -> g_{e,V}` |

Conclusion (topology): if it applied, Thm 2.10 would give δ-quasi-unitary equivalence. Via the
cited [Pos12, Ch. 4] (Thm 1.2 in the paper read), that yields operator-norm closeness of
`J* eta(Delta) J` and convergence of each eigenvalue `lambda_k`. That is **strictly stronger** than
`thm:markov` (L² convergence for valley step inputs, plus stationary finite-dimensional
distributions). The eigenvalue part would settle the open `lambda_j/eps^{3/2} -> 12g/K` lower
bound. So, beyond the fixable bookkeeping in Prop 2.8(ii), the decisive obstruction is
hypothesis (iii) on whole-torus cells. It is equivalent in strength to the open trap-exclusion
problem: if a trap exists, the conclusion is false (an extra near-zero eigenvalue).

## Kuwae–Shioya vs. the paper

| Kuwae–Shioya ingredient | Paper | Verdict |
|---|---|---|
| Assumption 2.1: `H_eps = L^2(mu_{eps,V})` converges to `H = l^2(R^6, pi)` via `Phi_eps a = a_{pi_delta}` (fixed `delta`), `||Phi_eps a|| -> ||a||` | `mu(A~_i^delta) -> pi_i` from `thm:mass`/`thm:general`(1) | implied |
| Thm 2.4(2): strong resolvent convergence `R^eps_zeta -> R_zeta` for some `zeta<0`. Inputs converging strongly to `g` differ from `g_delta` by `o(1)` in L², and resolvents are contractions | `thm:markov`, eq. `eq:resolvent`, for all `g in R^6`, `lambda>0` | **proved by the paper**; equivalent (Thm 2.4) to Mosco convergence of `eps^{-3/2} D/Z` to the `Q` form and to strong semigroup convergence |
| (F2) recovery sequence: `u_eps -> a` strongly with `E_eps(u_eps) -> E_Q(a)` | harmonic extension `phi_eps`, energy from `thm:cap`/`thm:general`(2), plus a diagonal choice of `delta` | implied by mass and capacity asymptotics |
| (F1') liminf for **weakly** convergent `u_eps` with bounded energy | the `thm:markov` proof: cell Poincaré (`thm:poincare`) makes `u_eps` nearly constant per cell; horn-collar and tube-trace estimates link cell averages to tube-end values; tube lower bound | **not** implied by mass and capacity alone; needs `thm:poincare` + collar estimates (the paper's actual work) |
| Def 2.12/2.13 asymptotic compactness ("compact convergence") | not claimed | fails if a trap exists: a unit-norm function supported in a trap well has rescaled energy `-> 0` and no strongly convergent subsequence (inference). Open problem in the paper |
| Output: strong semigroup convergence (Thm 2.4(3)) | paper derives `e^{tL_eps}` convergence itself (Stone–Weierstrass, cf. KS Thm 2.1 proof) and then finite-dimensional distributions by Markov-property induction | KS replaces the semigroup step; the finite-dimensional-distribution induction stays the paper's (routine) |

Verdict: Kuwae–Shioya is the right abstract frame. `thm:markov` can be stated as Mosco
convergence on varying Hilbert spaces, and its proof is then a verification of (F2), which is
easy, and (F1'), which is substantive. It does not make Section 8 a corollary of mass and capacity
asymptotics.

Incidental (inference, not checked against the manuscript's intent): at fixed small `delta`, the
gaps `||g_delta - g_delta'||` and `||a_{pi_delta} - a_{pi_delta'}||` in `L^2(mu_eps)` tend to 0
with `eps` (tube mass is negligible). So `limsup_eps ||f_{eps,delta} - a_{pi_delta}||` does not
depend on `delta`, and the iterated limit in `eq:resolvent` collapses to a single `eps`-limit at
each fixed small `delta`.

## Hsu (arXiv:2511.21548v3): correspondence of regimes

- Setting: reflecting Brownian motion (uniform measure) in a shrinking tube domain in `R^2` or `R^3`
  with vertex balls of radius `r_j(eps)` and tubes of radius `lambda_k eps`. The metastability
  condition (1.2), `r_j^d >> eps^{d-1}`, is "vertex mass dominates tube mass". The analogue in the
  paper is `(d-2)/4 > 0` (inference: analogy only, different geometry and measure).
- Time scales: `T^i_eps = r_(i)(eps)^d / eps^{d-1}`, i.e. vertex mass over tube conductance. This
  matches the paper's mass-exponent-minus-Dirichlet-exponent rule `eps^{-(d+2)/4}` in form.
- Equal-mass symmetric case: all `r_j` of the same order, so `|V'| = 1`. Thm 1.1 (intermediate
  scales, `T^i << t << T^{i+1}`, `i <= |V'|-1`) is vacuous. Thm 1.2 (first critical scale) assumes a
  unique `r_{j1} << r_j` for all other `j`, giving a chain in which only `O_{j1}` jumps, so it does
  not cover the case. §6.3 calls the other critical scales graph-dependent and leaves them open.
  Remark 4.6 says the assumptions of Imtiyas–Koralov Thm 4.4 hold, giving metastable behaviour in
  that theorem's sense. Whether that covers the equal-scale case was **not verified** (secondary
  only).
- Topology: Hsu's statements are uniform over starting points (`sup_z`), with one-time marginals for
  continuous `F`. That is stronger in the start-point sense but different from the paper's
  stationary finite-dimensional distributions.

## Recommended manuscript wording (Section 8)

> Theorem~\ref{thm:markov} is a strong resolvent convergence statement on the varying Hilbert spaces
> $L^2(\mu_{\varepsilon,V})\to\ell^2(\pi)$; by Kuwae and Shioya~\cite[Thm.~2.4]{kuwaeshioya} it is
> equivalent to Mosco convergence of the rescaled Dirichlet forms to the form of $Q$ and to strong
> convergence of the semigroups. In that language, the capacity asymptotics of
> Theorem~\ref{thm:general} supply the recovery sequences, while the local Poincar\'e inequality of
> Theorem~\ref{thm:poincare} and the horn-collar estimates supply the lower bound. Norm-resolvent
> frameworks for graph-like spaces such as that of Post and Simmer~\cite{postsimmer} would in
> addition give eigenvalue convergence; their uniform local spectral-gap hypothesis on a cover of the
> whole torus is not available here without excluding higher-energy local minima
> (Section~\ref{sec:open}).

(Bib keys are placeholders. The Post–Simmer citation should be to the Math. Nachr. version, whose
theorem numbering was not checked against arXiv v1. Cite it without a theorem number unless the
published text is consulted.)
