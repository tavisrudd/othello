# C1412 draft notes: general-d Markov-chain limit

Companion to `general-markov.tex` (same directory). Target manuscript:
`papers/conference-noise-metastability/body.tex`, line numbers as of commit `50ed6fbc8`.
Nothing in `body.tex` was edited. The draft was not compiled (no builds); a script check
confirms balanced braces/environments, no duplicate labels, and that every `\ref`/`\eqref`
resolves to a label in `body.tex` or in the draft.

## 1. What the draft contains

- Block A1: general definitions for Section `sec:poincare` (vertex set `\mathcal I`, arc
  lengths `L_e`, `\mathcal E_\delta`, `\widetilde m_i = m_i e^{-V(i)}`, `Z_0`, `\pi`,
  `\iota_\delta`, generator `Q` on `\R^{\mathcal I}`, label `eq:chain` kept).
- Block A2: `thm:general-markov` (resolvent, semigroup and finite-dimensional-distribution
  convergence at every fixed `\delta \in (0,\delta_0]`, timescale `\varepsilon^{-(d+2)/4}`), a
  strategy paragraph, and a full eight-step proof.
- Block A3: replacement proof of `thm:markov` as the order-ten case (statement, label and Lean
  annotations untouched).
- Block B0/B1: appendix text replacing the order-ten lemma block: chart relation
  `eq:s8-charts`, new `lem:general-cyl`, then `lem:slice`, `lem:tube-limit`, `lem:trace`,
  `lem:profile` for general `(d, f, N)`; all `eq:s8-*` labels kept.

## 2. Hypotheses of `thm:general-markov`

Exactly those of `thm:general` (flat compact `N`-torus; `\M` a finite graph of embedded
geodesic arcs; positive normal Hessian on open arcs; edges join distinct vertices; common
kernel dimension `d > 2`, positive fast block of dimension `f = N-d`; (a), (b)); smooth `V`;
plateau sets taken to be the sheared cylinders. Not needed:

- connectivity of the graph (`\lambda - Q` is invertible for `\lambda > 0` and the stationary
  chain with initial law `\pi` is defined for reducible `Q`; `\pi` is then one invariant law
  among several, and it is the one selected by the limit);
- any exclusion of critical points of `U` off `\M` (same reason as at order ten);
- equal arc lengths, equal masses, or symmetry among vertices.

The common value of `d` is needed: with vertex-dependent `d_i` the vertex masses scale as
`\varepsilon^{N/2 - d_i/4}`, only the vertices of maximal `d_i` keep mass, and the chain on all
vertices degenerates. That case is outside `thm:general` already.

Two choices of constants are made explicit in Block B1: `\delta_0` is halved so that (J1)-(J3)
and `lem:cap-geometry` hold on `B^d_{2\delta_0}(0)` (the chart relation `eq:s8-charts` is used
at points with `|x|` slightly larger than `\delta`), and `\delta_0 \le \min_e L_e / 4`.

## 3. Audit: what was special to d = 4 in the order-ten lemmas

Every literal number in the four order-ten lemmas and in the proof of `thm:markov` has one of
three origins. Only the first two change.

| Order-ten expression                                                                  | Origin                        | General form                                      |
|---------------------------------------------------------------------------------------|-------------------------------|---------------------------------------------------|
| `r^3` in `\rho_e`, `\dd x = r^3 \dd r \dd\omega`                                      | polar Jacobian, `d-1`         | `r^{d-1}`                                         |
| `S^3`, `\nabla_{S^3}`, `z \in \R^3`                                                   | sphere/cap dimension          | `S^{d-1}`, `z \in \R^{d-1}`                       |
| `\varepsilon^4` in `\rho_e`, `\dvol`, `I_\varepsilon`                                 | tube mass scale `(N-1)/2`     | `\varepsilon^{(N-1)/2}`                           |
| `\R^8`, `B^8_R`                                                                       | transverse dimension `N-1`    | `\R^{N-1} = \R^{d-1} \times \R^f`                 |
| `\varepsilon^{-5}`                                                                    | Dirichlet scale `(N+1)/2`     | `\varepsilon^{-(N+1)/2}`                          |
| `\varepsilon^{7/2}`                                                                   | vertex mass scale `f/2 + d/4` | `\varepsilon^{f/2+d/4}`                           |
| `\varepsilon^{-3/2}`                                                                  | timescale `(d+2)/4`           | `\varepsilon^{-(d+2)/4}`                          |
| `\varepsilon^{1/2}` in `eq:val-var`                                                   | `(d-2)/4`                     | `\varepsilon^{(d-2)/4}`                           |
| `r^3 (r-r')` in `eq:s8-holder`                                                        | `\int t^{d-1} \dd t`          | `r^{d-1}(r-r')`                                   |
| `\delta^4` (horn bound, squared)                                                      | `\delta^d`                    | `\delta^d`, i.e. `\delta^{d/2}` unsquared         |
| `16 r_0^4 = 16 R_0^4 \varepsilon` (collar)                                            | `(2r_0)^{d-1} r_0`            | `2^{d-1} R_0^d \varepsilon^{d/4}`                 |
| `\varepsilon^4 r_0^{-2} = R_0^{-2}\varepsilon^{7/2}`                                  | collar mass                   | `\varepsilon^{(N-1)/2} r_0^{2-d}`                 |
| `\delta^3 \vartheta` (trace Step 4)                                                   | `\delta^{d-1}\vartheta`       | `\delta^{d-1}\vartheta`                           |
| six states, thirty arcs, common `L`                                                   | the order-ten graph           | `\mathcal I`, finitely many arcs, `L_e`           |
| `K e^{-V(s_i)}`                                                                       | `m_i = K` at every vertex     | `\widetilde m_i = m_i e^{-V(i)}`                  |
| `1/w_e` vanishes cubically (`\sin^3 2\tau`)                                           | `d-1` soft transverse modes   | `1/w_e(s) = O(s^{d-1})` (Step 4 of `thm:general`) |
| `r^4/\varepsilon`, `\varepsilon r^{-4}`, `R_0^{-4}`, `c_0\delta^4`, `c_2(\delta/2)^4` | degree of the quartic         | unchanged: these fours do not depend on `d`       |

Step-by-step findings:

1. `lem:slice` (i)-(iii): only bookkeeping changes. The covariance estimate in (ii) uses
   `\operatorname{Var}_{\lambda_r} \le \kappa\varepsilon r^{-4}\int|\nabla_{S^{d-1}}\cdot|^2` and
   `\operatorname{Var}(S_r) \le \kappa r^{-2}`; both come from `lem:cap-measure`, which is already
   general, and their exponents are those of the quartic. A sentence in the draft says so,
   because a reader generalizing from `d = 4` could mistake that 4 for `d`.
2. `lem:slice` (iv): the order-ten proof integrates `r^{-3}` to get `r_0^{-2}`. The draft uses
   the cruder lower bound `\int_{r_0}^{2r_0}\rho_e \ge \kappa^{-1}\varepsilon^{(N-1)/2} r_0 (2r_0)^{-(d-1)}`,
   which avoids the case distinction in `\int r^{-(d-1)}`. The hypothesis `d > 2` enters only
   through the upper bound `Z_i \le \kappa\varepsilon^{f/2+d/4}` of `eq:s8-Z`; the exponent
   identity `(N-1)/2 - (d-2)/4 = f/2 + d/4` makes the collar a fixed fraction of the cylinder.
3. `lem:tube-limit`: no `d`-dependence beyond the transverse dimension and the scale. "Thirty
   arcs" becomes a finite diagonal argument; arc lengths `L_e` may differ. The Gaussian integral
   is identified with the `w_e` of `thm:general`(2).
4. `lem:trace`, Step 1: one implicit step is made explicit, namely that the thin tube meets the
   cylinder only where `s \le \delta` (chart inequality `|x| \ge s` near the vertex, compactness
   beyond). The order-ten text used this silently. Slab volume now carries `(\sqrt\varepsilon R)^{N-1}`.
5. `lem:trace`, Step 2: the order-ten proof integrates over `(z, Y) \in \R^3 \times \R^5 = \R^8`
   and rescales by `\sqrt\varepsilon` to cancel `\varepsilon^{-4}`. In general `(z, Y) \in
   \R^{d-1}\times\R^f = \R^{N-1}`, and the cancellation is the identity `(N-1)/2 = f/2 + (d-1)/2`.
   The bound `\dd\omega \le \dd z` is `\sin^{d-2}\theta \le \theta^{d-2}`. The constant `c_\delta`
   keeps its fourth power (quartic).
6. `lem:trace`, Step 4 and the Hölder bound: exponent `\delta^{d-1}\vartheta`.
7. `lem:profile`: unchanged apart from the scale, `b \in \R^{\mathcal I}`, `L_e`, and the
   capacity input, which is now `lem:general-cyl`(iii) instead of `thm:cap` for the cylinders.
   The Lipschitz-gluing paragraph gets one extra clause for tube points outside the vertex chart.
8. Proof of the theorem: the second term of the four-term estimate becomes
   `(\kappa\Lambda_\D)^{1/2}\delta^{d/2}`, the third `(\kappa\Lambda_\D\varepsilon^{d/4})^{1/2}`,
   and the valley variance `\kappa\Lambda_\D\delta^2\varepsilon^{(d-2)/4}`. The linear-algebra
   error constant is written out: `4 n_\M \bar g (\kappa\Lambda_\D)^{1/2} / (\lambda \underline m)`.
9. Nothing in the order-ten lemmas uses the specific form `\sin^{-3}` of the weight, the
   `S_5` symmetry, evenness of `U`, or `O(|x|^6)` (hypothesis (b) with `O(|x|^5)` suffices,
   through (J1)).

A consistency observation, recorded as one sentence after `lem:slice` and one after the proof:
`\varepsilon^{-(N-1)/2}\rho_e(r) \asymp r^{-(d-1)} \asymp w_e(r)`, so the horn bound `\delta^{d/2}`
is the square root of the arc resistance `\int_0^\delta \dd s / w_e \asymp \delta^d`, the same
quantity that gives `g_{e,\delta,V} - g_{e,V} = O(\delta^d)`.

## 4. Changes in proof organization relative to the order-ten proof

- The order-ten proof derives the semigroup and finite-dimensional statements in the iterated
  sense `\lim_\delta \limsup_\varepsilon` and upgrades all three at the end. The draft upgrades
  the resolvent first (Step 6) and then derives semigroups and finite-dimensional distributions
  at fixed `\delta` (Steps 7-8). Same ingredients, one fewer iterated limit to carry.
- The polynomial approximation is stated with the function it is applied to
  (`\sigma \mapsto e^{-t(1/\sigma-1)}` on `[0,1]`), and the last step from product expectations
  to joint probabilities on `\mathcal I \cup \{0\}` is written out.
- The semigroup limit is now part of the theorem statement, item (ii).

## 5. Specialization check: d = 4, f = 5, N = 9

| Quantity               | General                                         | At (4, 5, 9)                   | Current text          |
|------------------------|-------------------------------------------------|--------------------------------|-----------------------|
| radial weight          | `\varepsilon^{(N-1)/2} r^{-(d-1)}`              | `\varepsilon^4 r^{-3}`         | `lem:slice`(i)        |
| Dirichlet scale        | `\varepsilon^{(N+1)/2}`                         | `\varepsilon^5`                | `eq:cap`, lemmas      |
| vertex mass scale      | `\varepsilon^{f/2+d/4}`                         | `\varepsilon^{7/2}`            | `eq:Z`                |
| timescale              | `\varepsilon^{-(d+2)/4}`                        | `\varepsilon^{-3/2}`           | `thm:markov`          |
| valley variance        | `\kappa\Lambda_\D\delta^2\varepsilon^{(d-2)/4}` | `C\delta^2\varepsilon^{1/2}`   | `eq:val-var`          |
| Hölder bound           | `r^{d-1}(r-r')`                                 | `r^3(r-r')`                    | `eq:s8-holder`        |
| horn bound             | `\delta^{d/2}`                                  | `\delta^2`                     | proof of `thm:markov` |
| collar error (squared) | `\kappa\varepsilon^{d/4}`                       | `\kappa R_0^4\varepsilon`      | `lem:slice`(iii)      |
| tube dimension         | `N-1`                                           | `8`                            | `lem:tube-limit`      |
| vertex mass constant   | `(2\pi)^{f/2}\det H_f^{-1/2}\int e^{-q}`        | `(\pi/3)^{5/2}\int e^{-q} = K` | `eq:K`                |

All current exponents are recovered. The substitutions listed in the remark sentence after the
proof of `thm:markov` (line 395) agree with the draft.

## 6. Replace or keep alongside

Recommendation: replace. Reasons:

1. `lem:neumann` through `lem:exterior` and `thm:poincare` are already general; the appendix
   currently changes generality halfway. With the replacement every appendix lemma holds under
   the hypotheses of `thm:general`.
2. The general proofs are the same length as the order-ten ones; nothing is gained by keeping
   both, and two copies would have to be kept in step.
3. `thm:markov` stays in place as the order-ten statement (label, `\coverage{fragment}`, `\lean`
   list, `eq:resolvent` all unchanged) with the short proof of Block A3. The abstract, the
   introduction, the six-state corollary sentence and the open-problems paragraph keep citing
   `thm:markov`.

Alternative with a smaller diff, if preferred: keep `thm:markov` and its present proof verbatim,
install Blocks B0/B1 in the appendix (the order-ten proof then cites the general lemmas, whose
bounds at `d = 4` are the ones it quotes), and insert Block A2 after line 395 in place of the
remark sentence, with its proof. This duplicates the eight-step argument and is not recommended.

## 7. Insertion points (recommended variant)

| Block | Action                                                                                                          | Location in `body.tex`                       |
|-------|-----------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| A1    | replace the paragraph "Write `\mathcal E_\delta=\bigcup_{i=1}^6` ... invariant distribution `\pi`."             | lines 331-335                                |
| A2    | insert theorem, strategy paragraph, proof                                                                       | between line 335 and `thm:markov` (line 337) |
| A3    | replace the proof of `thm:markov`                                                                               | lines 346-393                                |
| A3    | delete the sentence "We record as a remark, without a written proof, ... `C\delta^{d/2}`."                      | end of line 395                              |
| B0    | replace the second sentence of the appendix opening                                                             | line 431                                     |
| B1    | replace from "The proof of Theorem `thm:markov` compares averages ..." to the end of the proof of `lem:profile` | lines 725-922                                |

Small accompanying edits outside the blocks:

1. Line 317 (cylinder paragraph of Section `sec:poincare`): "the six cylinders" should read
   "the cylinders", and "Their masses have the asymptotics of Theorem `thm:mass`" should also
   point to `lem:general-cyl`(ii). The paragraph's (P1)/(P2) verification is reproved in
   `lem:general-cyl`(i); a forward reference can replace it.
2. `thm:markov` statement: "`\delta_0` as in Theorem `thm:poincare`" should read "as in Theorem
   `thm:general-markov`" (the halved `\delta_0`).
3. Line 397 ("Theorem `thm:markov` is analogous to strong resolvent convergence ...") can cite
   `thm:general-markov` instead; the content is unchanged.
4. Line 267 (opening of Section `sec:general`) and the intro sentence listing contributions may
   mention that the Markov limit holds for the general graphs; optional.
5. `claim-ledger.md` needs a row for `thm:general-markov` and for `lem:general-cyl`, and the
   annotation layer (`\coverage`, `\uses`, claim map) must be updated per
   `notes/formal-annotation-conventions.md`. I did not read that file; the `\coverage{absent}`
   and `\uses{...}` lines in the draft imitate the surrounding text and need checking against it.

## 8. Gaps and soft spots

Stated plainly; none is a gap in the new arguments, but three are inherited inputs that the
manuscript proves only by reference.

1. Capacity asymptotics for plateau sets in the general setting. `thm:general`(2) is stated for
   the ambient balls `A_i^\delta`, and its proof (Step 4) transfers `thm:cap` by the sentence
   "the proof uses only the tubular Gaussian structure ...". The Markov proof needs the limit
   for the sheared cylinders. `lem:general-cyl`(iii) records this, and its proof is again by
   reference to the proof of `thm:cap` (which is written for plateau sets (P1)-(P2)) with `N-1`
   transverse coordinates. I checked that the proof of `thm:cap` uses nothing else from order
   ten (eight transverse coordinates, thirty arcs, straight arcs in the horizontal lift), but no
   line-by-line general proof is written anywhere. Cleanest fix: state `thm:general`(2) "for
   every family of plateau sets" and keep `lem:general-cyl`(iii) as a pointer.
2. Total mass. `lem:general-cyl`(ii) proves the cylinder mass limit directly (dominated
   convergence in the sheared, rescaled variables) but takes `Z_{\varepsilon,V} \sim
   Z_0\varepsilon^{f/2+d/4}` from `thm:general`(1), whose statement gives vertex-neighbourhood
   masses and concentration but does not display the total-mass asymptotic as a formula.
   Suggest adding the analogue of `eq:Z` to `thm:general`(1).
3. The bound `1/w_e(s) \le \kappa s^{d-1}` and `g_{e,\delta,V}-g_{e,V} = O(\delta^d)` are taken
   from Step 4 of the proof of `thm:general` (Schur-complement argument). Only `g_{e,\delta,V}
   \to g_{e,V}` and the uniform upper bound `g_{e,\delta,V} \le g_{e,\delta_0,V}` are needed
   for the theorem; the rate is used only in the closing remark.
4. No rate in `\varepsilon`, no uniformity in `\delta`, no path-space or holding-time statement,
   no eigenvalue convergence. The theorem says so. The quantitative by-product is the fixed-`\delta`
   bound of Step 5 (cylinder means within an explicit multiple of `\delta^{d/2}` of the truncated
   network solution, in the `\limsup` as `\varepsilon \downarrow 0`).
5. Classical inputs: Weierstrass approximation, the spectral theorem for self-adjoint
   non-negative operators, existence of the constrained Dirichlet minimizer, the Markov property
   of the stationary reversible diffusion on a compact manifold. The current manuscript uses the
   same facts without citation. No work outside the bibliography is cited in the draft, so there
   is no "citation to verify" item.
6. Not done: compilation, a cold read, and any Lean or claim-map work. Under the repository
   rules a new theorem needs a cold referee read by a fresh agent before release.

## 9. Possible follow-ups (not drafted)

- General analogue of `eq:gapupper`: `\limsup \lambda_j / \varepsilon^{(d+2)/4} \le` the `j`-th
  eigenvalue of `-Q` at `V = 0`, by the same min-max argument with `lem:general-cyl`.
- A corollary sentence for the spectral measures of valley indicators, as at order ten.
