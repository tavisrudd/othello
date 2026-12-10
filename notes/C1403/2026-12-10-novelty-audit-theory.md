# C1403 novelty audit: the general theory of C1404 Sec. 2 (stratified Laplace selection)

- Date: 2026-12-10. Card `C1403`, lane `conference-networks`. Protocol:
  `notes/literature-audit-conventions.md`. Cache: `/tmp/persistent/tavis/lit-search/`.
- Claims audited: `notes/C1404/2026-12-08-report.md` Sec. 1-2 (lines 43-155), Sec. 4 (lines
  242-260), Sec. 5 Conjecture T (lines 261-281). Context only: `papers/conference-noise-metastability/body.tex`
  was not opened (not needed for the verdicts).
- Builds on, and deepens, the theory rows (7-11) of `notes/C1404/2026-12-08-literature-audit.md`,
  which read 0 sources at full text. Sources that audit recorded are re-read here where load-bearing.
- **Opening count.** Sources named: 33. Read at `full text`: **0**. `partial` (cached bytes,
  sections listed): **11**. `secondary only`: 1 (Athreya-Hwang 2010, via Bras). `review only`
  (zbMATH Open): 2. `abstract/metadata only`: 19. Every verdict rests on partial reads of the
  named theorem statements and the surrounding definitions; proofs were not read end to end.
  MathSciNet NOT COVERED; Google Scholar not used; Semantic Scholar refused (HTTP 429).

## 0. Summary of findings

1. The exponent `r/2 + kappa/4` and its role as an upper bound on the local Laplace exponent are
   known: Lin's Corollary 4.15 (arXiv:1003.5338v3) is exactly `lambda(p) <= r/2 + kappa/4` (in
   Lin's ideal convention, `RLCT_0 I <= ((r+d)/2, 1)`).
2. The **mass law of Theorem A in the coercive case** (`Z~ = {0}`, `r~ = infinity`), including the
   constant `c_p = int e^{-g}` with `g = |Lv + Q(y)|^2`, the anisotropic `(1/2, 1/4)` rescaling and
   the limit law of the rescaled point, is a special case of the Athreya-Hwang (2010) theorem as
   restated by Bras (arXiv:2101.11557v2, Thms 3 and 5), and Bras's Theorem 4 with `p = 2`
   (quartic order) computes exactly this `g`. The exponent alone (with a Morse-Bott direction
   allowed) is Kurumadani's Main Theorem 2 (arXiv:2408.13030v1) with `m = 2`:
   `lambda = (d1 - r + rm)/(2m) = r/2 + (d1 - r)/4`.
3. The **multi-point selection with weights** (Theorem B) is the Athreya-Hwang multiple-well
   theorem when the zero set is finite; Watanabe's RLCT theory gives the min-of-local-exponents
   principle in general (without constants); Hwang 1980 covers zero sets that are unions of smooth
   manifolds (highest dimension wins).
4. Not located in any source read: (a) the non-coercive case `Z~ != {0}` with the checkable
   condition `kappa < 2 r~` (Bras explicitly leaves non-coercive `g` outside his scope, and his
   Remark 6 even asserts coercivity is necessary for `e^{-g}` in `L^1`, which this class
   contradicts, see Sec. 6); (b) the two-level exponent `min(r/2 + kappa/4, (r + r~)/2)` with the
   log factor exactly at `kappa = 2 r~`; (c) Theorem B with an infinite zero set and a finite
   minimal-exponent set; (d) Theorem C (realized rays); (e) the `kappa > 2m` criterion as a theorem.
5. The physics of T5 is known as heuristics: Moessner-Chalker (1998) Sec. IV gives the
   "quartic mode counts 1/4" rule and a divergence criterion (their eq. 4.3) for selection of a
   soft-mode subspace of a smooth ground manifold, which is the same shell-integral mechanism.
6. T6: capacity with quartic transverse directions at an isolated saddle is known
   (Berglund-Gentz Thm 3.5), as is graph-shaped entropic metastability in narrow tubes (Hsu 2025).
   No rigorous treatment of barrierless small-noise Gibbs metastability along a degenerate ground
   stratum with quartic transverse modes was located (weak negative).

## 1. Sources read at `partial` depth (cached bytes)

| Key (SHA-256)                                                                        | Source, version read                                                                                                                                         | Sections relied on                                                                                                                                                                                                                      |
|--------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `arXiv:2101.11557` (`7f2e77420e86dd43feeaf0c7b7ba5d145aeb6698f1d758a655ca8f6deb5be179`) | P. Bras, *Convergence rates of Gibbs measures with degenerate minimum*, arXiv v2 (3 Feb 2021). Published Bernoulli 28(4) 2431-2458 (2022), DOI `10.3150/21-BEJ1424` (OpenAlex); published version not read | Abstract; Sec. 1 (incl. the paragraph on [Hwa80], [Hwa81], [AH10]); Definition 1 and remarks; Theorem 3 and Theorem 5 (restatements of Athreya-Hwang 2010); Theorem 4, Algorithm 1 and Remarks 1-6; Sec. 4.10 "Non coercive case" (opening, eq. (27), Prop. 3 statement, eq. (28)); reference list entries [AH10], [Hwa80], [Hwa81] |
| `arXiv:2408.13030` (`b600d329a0d258845221943cf3ab7c81d01c1729a1dc79a4c74bb1c6663af5a9`) | Y. Kurumadani, *Real Log Canonical Thresholds at Non-singular Points*, arXiv v1 (23 Aug 2024)                                                               | Abstract; Sec. 1.2 (bound (1.2), attributed to Watanabe 2009 Thm 7.3); Sec. 2.2 Assumption 1 (0)-(3) and Main Theorem 2 statement (weighted blow-up, normal crossing off `S`, `lambda_O = (d1 - r + rm)/(2m)`); Remarks 2.4-2.5; reference to Kurumadani 2024 |
| `arXiv:1003.5338` (`a162cf4eab3bdd41f6651a9c420413968288b6788141556b117fc0b1c6909765`) | S. Lin, *Ideal-theoretic strategies for asymptotic approximation of marginal likelihood integrals*, arXiv v3. Published J. Algebraic Statistics 8(1) (2017) per prior audit (Crossref); published version not read | Thm 1.1 (Watanabe's asymptotic, as restated), Thm 1.3 (Newton-polyhedral bound, equality for sos-nondegenerate ideals), Prop. 4.5 (sos-nondegeneracy), Cor. 4.14, Cor. 4.15 and its proof. Prop. 3.7 (additivity; factor-two convention) taken from the prior C1404 audit's reading, not re-read |
| `arXiv:0707.2308` (`df77a11410e289dd01905c5ed7c4d5b31fd5ed31fa733f017120b95b8341c012`)  | M. Saito, *On real log canonical thresholds*, arXiv v3                                                                                                       | Sec. 3.1-3.3 (Definition 3.1, Remarks 3.2, Proposition 3.3: leading form with no real zero off 0 gives `rlct = n/d`); theorem list of Sec. 1                                                                                            |
| `arXiv:1208.6338` (`6f7e85fceeff1bfcbdc253f8d4899139b0f5318bac901df84f1a9379a54bfde0`)  | S. Watanabe, *A widely applicable Bayesian information criterion*, arXiv v1                                                                                   | Definition of RLCT as a min over local coordinates (eqs. (18)-(19)); definition of essential local coordinates; the proof passage using `Gamma(lambda) = int t^{lambda-1} e^{-t} dt` (text lines 1290-1345)                              |
| `arXiv:2012.08338` (`1f17ca17b6f40a3b1537fcf7ede5858a220d23abef6769362c82f72bff4ae745`) | S. Nagayasu, S. Watanabe, *Asymptotic behavior of free energy when optimal probability distribution is not unique*, arXiv v1 (15 Dec 2020)                 | Abstract; Sec. 1 opening; the passage around eq. (37) (component with smallest RLCT, then largest multiplicity, dominates)                                                                                                                |
| `arXiv:2308.12108` (`e3217285aa69d1d1e6968460638f3278b8a595ac579f125a93c70078b4863a62`) | E. Lau, Z. Furman, G. Wang, D. Murfet, S. Wei, *The local learning coefficient*, arXiv v2                                                                    | Definition 1 (local exponent and multiplicity at a minimum) and the following paragraph (global coefficient = Watanabe 2001)                                                                                                            |
| `arXiv:cond-mat/9807384` (`fc64d1f115f179a917c3eccb97722ea5dbea99633df8971cc083556e99e47e58`) | R. Moessner, J. T. Chalker, *Low-temperature properties of classical geometrically frustrated antiferromagnets*, arXiv v1 (published PRB 58 (1998) 12049 per prior audit; published version not read) | Sec. IV opening, IV.A (single tetrahedron; "order by disorder is just such a concentration of statistical weight on a submanifold of ground states ... can occur in a finite system"), IV.B (eq. 4.1, criterion eq. 4.3, `n < (q+2)/(q-2)` rule); heat-capacity passage "each quartic mode `k_B/4`" |
| `arXiv:math-ph/0310001` (`acbee86e1a7ab07d19f86fa0c21a7444e1255a9436c3dc27a84007eed614a8b2`) | M. Biskup, L. Chayes, S. A. Kivelson, *Order by disorder, without order, in a two-dimensional spin system with O(2) symmetry*, arXiv v3 (7 May 2004); zbMATH 1162.82307 | Abstract; Sec. 1.1 opening                                                                                                                                                                                                             |
| `arXiv:0807.1681` (`aae5caff5e746e4e2e1736f70ad7485634b5d741540b1a956bf52aa07bd97a13`)  | N. Berglund, B. Gentz, *The Eyring-Kramers law for potentials with nonquadratic saddles*, arXiv v2 (30 Oct 2009)                                             | Abstract; Sec. 3.2 normal forms (3.10), (3.16); statements of Theorem 3.2, Corollary 3.3, Theorem 3.5                                                                                                                                    |
| `arXiv:2511.21548` (`8d2bf74d6430f649f85a30bb496306d5e2289f716410af7d93f23f6429987bb6`) | W.-T. Hsu, *Metastability of diffusion processes in narrow tubes*, arXiv v3                                                                                  | Abstract; Sec. 1 opening (graph `Gamma`, vertex neighbourhoods, condition (1.2) `r_j(eps)^d >> eps^{d-1}`); reference list [15], [19], [22], [23]                                                                                       |

## 2. Sources at `secondary only`, `review only`, `abstract/metadata only`

| Source                                                                                                                                                                                 | Depth                                                                                                                                                                                                                                                          |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| K. B. Athreya, C.-R. Hwang, *Gibbs measures asymptotics*, Sankhya Ser. A 72(1) 191-207 (2010), DOI `10.1007/s13171-010-0006-5` (OpenAlex; zbMATH 1209.60004)                           | `secondary only`: Bras arXiv:2101.11557v2 (partial, above), Theorems 3 and 5 and Sec. 1. zbMATH review text "unavailable due to conflicting licenses"; OpenAlex has no abstract; no OA copy. Not read                                                         |
| C.-R. Hwang, *Laplace's method revisited: weak convergence of probability measures*, Ann. Probab. 8(6) 1177-1182 (1980), DOI `10.1214/aop/1176994579` (OpenAlex; zbMATH 0452.60007) | `abstract/metadata only`: OpenAlex abstract ("When N is a union of smooth compact manifolds ... P can be written in terms of the intrinsic measures on the highest dimensional manifolds in N"); plus Bras Sec. 1 secondary description of its multiple-well result. Full text: Project Euclid PDF URL returned an HTML bot page (HTTP 200, `text/html`) |
| C.-R. Hwang, *A generalization of Laplace's method*, Proc. AMS 82(3) 446-451 (1981), DOI `10.2307/2043958` (Crossref)                                                                   | `abstract/metadata only` (OpenAlex abstract: Gaussian measures on Hilbert space, quadratic `H`). Dismissed: not about degenerate finite-dimensional minima                                                                                                    |
| A. I. Karol', *Newton polyhedra, asymptotics of volumes, and asymptotics of exponential integrals*, AMS Transl. Ser. 2, 228, 13-30 (2009) (zbMATH 1188.41019)                         | `review only` (zbMATH Open, reviewer J. L. López): sublevel volume `~ a t^{1/s} |ln t|^k` with `s` the Newton distance and `a` "a certain geometrical quantity"; Laplace integral as corollary. Whether a nondegeneracy hypothesis is imposed is not stated in the review |
| M. Dostal, B. Gaveau, *Comportement asymptotique d'intégrales de Fourier-Laplace avec points critiques dégénérés de la phase de type 1 ou 2*, C. R. Acad. Sci. Paris Sér. I 307(20) 981-984 (1988) (zbMATH 0662.42008) | `review only` (zbMATH Open, one-line unsigned review: degenerate critical point "of type <= 2", explicit asymptotics). Possibly relevant to two-level data; content unknown; open gap                                                                         |
| S. Watanabe, *Algebraic Geometry and Statistical Learning Theory*, CUP 2009, DOI `10.1017/CBO9780511800474` (Crossref)                                                                  | `abstract/metadata only` (Crossref record). Content known here only through Lin Thm 1.1 restatement and Kurumadani's citation of its Thm 7.3                                                                                                                  |
| V. I. Arnold, S. M. Gusein-Zade, A. N. Varchenko, *Singularities of Differentiable Maps, Volume 2*, Birkhäuser, DOI `10.1007/978-0-8176-8343-6` (Crossref, 2012 record)             | `abstract/metadata only` (Crossref record and one chapter record). Not read                                                                                                                                                                                    |
| A. N. Varchenko, *Newton polyhedra and estimation of oscillating integrals*, Funct. Anal. Appl. 10(3) 175-196 (1976), DOI `10.1007/BF01075524` (Crossref)                            | `abstract/metadata only` (Crossref record)                                                                                                                                                                                                                    |
| V. N. Kolokoltsov, *Semiclassical Analysis for Diffusions and Stochastic Processes*, LNM (2000), DOI `10.1007/BFb0112488` (Crossref)                                                   | `abstract/metadata only` (Crossref record)                                                                                                                                                                                                                    |
| S. Lin, *Algebraic methods for evaluating integrals in Bayesian statistics*, PhD thesis, UC Berkeley (2011) (OpenAlex W2103606110)                                                     | `abstract/metadata only` (OpenAlex record). eScholarship PDF returned HTTP 403; recorded in cache as `not-a-pdf` under key `escholarship:qt6r99035v`                                                                                                          |
| Y. Kurumadani, *Learning coefficients in semi-regular models*, arXiv:2406.02646 (v4 listed)                                                                                           | `abstract/metadata only` (arXiv API abstract): linear independence of log-likelihood-ratio derivatives used to build blow-ups uniformly                                                                                                                       |
| I.-K. Kim, M. Saito, *Subtlety of oscillation indices of oscillatory integrals of real analytic functions*, arXiv:2511.16257v3                                                         | `abstract/metadata only` (arXiv API abstract): oscillation index can differ from RLCT. Dismissed: C1404 uses positive (Laplace) integrals, governed by the RLCT                                                                                                |
| T. Jaudon, *Real log canonical thresholds and real log canonical thresholds with signs*, arXiv:2611.17004v2                                                                            | `abstract/metadata only` (arXiv API abstract): computations incl. the Newton non-degenerate case                                                                                                                                                              |
| B. Avelin, V. Julin, L. Viitasaari, *Geometric characterization of the Eyring-Kramers formula*, arXiv:2206.13206v1; cached (`d467761f48697f3d5fa0133d36813e74aa99b78531190470a97be3454fa30491`) | `abstract/metadata only` (arXiv API abstract; cached text not opened in this audit): upper bound on mean transition time with degenerate (flat) minima and saddles, capacity via separating surface and geodesic distance; energy barrier present |
| L. Delande, *Sharp spectral gap for some degenerate Witten Laplacians*, arXiv:2410.21899v2                                                                                             | `abstract/metadata only` (arXiv API abstract): Eyring-Kramers for non-Morse potentials via degenerate Gaussian quasimodes                                                                                                                                      |
| A. Bovier, M. Eckhoff, V. Gayrard, M. Klein, *Metastability in reversible diffusion processes I*, JEMS, DOI `10.4171/JEMS/14`; cached (`2d015e365407e98cef1bb819f6018536baaa0c32f917b154483cd751de84f9f3`) | `abstract/metadata only` in this audit (cache title; not opened)                                                                                                                                                                                              |
| A. Bovier, F. den Hollander, *Metastability: A Potential-Theoretic Approach*, Springer (2015)                                                                                         | `abstract/metadata only` (Crossref returned only a chapter record, DOI `10.1007/978-3-319-24777-9_23`, 2015)                                                                                                                                                    |
| M. I. Freidlin, A. D. Wentzell, *Diffusion processes on graphs and the averaging principle*, Ann. Probab. 21 2215-2245 (1993), DOI `10.1214/aop/1176989018` (Crossref)                | `abstract/metadata only` (Crossref record; also cited as Hsu ref. [19])                                                                                                                                                                                      |
| J. T. Chalker, P. C. W. Holdsworth, E. F. Shender, *Hidden order in a frustrated system: properties of the Heisenberg kagomé antiferromagnet*, PRL 68(6) 855-858 (1992), DOI `10.1103/PhysRevLett.68.855` (Crossref) | `abstract/metadata only` (Crossref record)                                                                                                                                                                                                                   |
| C. L. Henley, *Ordering due to disorder in a frustrated vector antiferromagnet*, PRL 62(17) 2056-2059 (1989), DOI `10.1103/PhysRevLett.62.2056` (Crossref)                              | `abstract/metadata only` (Crossref record)                                                                                                                                                                                                                    |
| Z. Nussinov, M. Biskup, L. Chayes, *Orbital order in classical models of transition-metal compounds*, arXiv:cond-mat/0309692v2                                                         | `abstract/metadata only` (arXiv API title/authors)                                                                                                                                                                                                            |
| M. Drton, S. Lin, L. Weihs, *Marginal likelihood and model selection for Gaussian latent tree and forest models*, arXiv:1412.8285v2                                                   | `abstract/metadata only` (arXiv API title). Dismissed: model-specific RLCT computation                                                                                                                                                                       |

## 3. Per-claim analysis

### T1. Lemma 1 (stable rank bound) and Lemma 2 / 2' (two-level shell bound)

- `lambda(p) <= r/2 + kappa/4` (Lemma 1's lower bound on `I_B`): **pre-empted** by Lin Cor. 4.15:
  "suppose the Jacobian matrix has rank `r` at 0. Then `RLCT_0 I <= ((r+d)/2, 1)`", proof via the
  Newton polyhedron lying in `alpha_1 + ... + alpha_r + (alpha_{r+1} + ... + alpha_d)/2 >= 1`.
  With `d = r + kappa` and Lin's factor-two convention (sum-of-squares RLCT is half the ideal RLCT)
  this is `lambda(p) <= r/2 + kappa/4` (auditor's translation).
- `lambda(p) >= r/2` (rank bound) is elementary (auditor's inference: integrate out `r` submersion
  coordinates). The **stability** clause (uniform over `C^1`-close `F'` that need not vanish) was
  not stated in any source read. Kurumadani's Assumption 1 is uniform in the Morse-Bott parameter
  `tau`, which is the nearest analogue, but it is a different statement.
- Lemma 2's exponent `min(r/2 + kappa/4, (r + r~)/2)`:
  - case `r~ = infinity` (`Z~ = {0}`): **known**. Kurumadani Main Theorem 2 with `m = 2` gives
    `lambda_O = (d1 - r + 2r)/4 = r/2 + kappa/4` when every soft direction satisfies Assumption
    1(3)(ii) (the order-`m` term together with the `r` first derivatives is linearly independent,
    i.e. `Q~(y) != 0`, auditor's translation), with the Morse-Bott parameter `tau` playing the role
    of `Sigma` in Lemma 2'. Saito Prop. 3.3 is the homogeneous special case (`rlct = n/d` when the
    leading form has no real zero off 0).
  - case `Z~ != {0}`: Kurumadani's Main Theorem 2 gives normal crossings only off the set `S` of
    directions where the order-`m` term vanishes, and states no value of `lambda_O` there. The
    min-formula with `(r + r~)/2` and the log factor exactly at `kappa = 2 r~` was **not located**.
    Auditor's inference: it is the outcome of one weighted blow-up (weights 2 on `v`, 1 on `y`)
    followed by the rank bound on the strict transform, so a referee in singularity theory would
    likely call it standard; no written source for the real two-level statement was found.
  - Lin Thm 1.3 gives equality with the Newton distance only for sos-nondegenerate ideals
    (Prop. 4.5: no compact face's variety meets the torus). When `Z~` has torus points in the
    chosen coordinates, the C1404 situation is degenerate in Lin's sense (auditor's inference).
- **Verdict T1: partly known.** Upper bound pre-empted (Lin); coercive two-level exponent
  pre-empted (Kurumadani, Saito); stability clause and the non-coercive min/log formula not
  located.

### T2. Theorem A (junction mass law, constant `c_p`, Gamma law)

- Athreya-Hwang 2010 (as restated in Bras Thm 3, secondary): for `f >= 0` with isolated zero,
  scaling weights `alpha_i` with `f(t^{alpha} h)/t -> g(h)`, and an integrable envelope
  `int sup_{0<t<1} e^{-f(t^alpha h)/t} dh < infinity`, the rescaled point converges in law to
  density `∝ e^{-g}`. With `alpha = (1/2 on v, 1/4 on y)` and `g = |Lv + Q(y)|^2`, integrating `v`
  out gives `int e^{-g} = pi^{r/2} det(L^T L)^{-1/2} int e^{-q~}` (auditor's computation), so the
  form of `c_p` and the conditional limit law in Theorem A is this theorem, **provided** the
  envelope hypothesis holds.
- Bras Theorem 4 (`p = 2`) constructs exactly this `g` by Algorithm 1 (`E_1` = range of the
  Hessian, weight `1/2`; `E_2` = kernel, weight `1/4`) and proves the envelope hypothesis when
  `g` is coercive and the minimum is strict polynomial (isolated). Coercive `g` here means `Z~ = {0}`.
- Bras Sec. 4.10 treats non-coercive `g` only for the example `(x - y^2)^2 + x^6` and the form
  (28) (`g` a sum of two-variable squares vanishing on curves plus a coercive part), and states
  that "dealing with the general case where g is not coercive goes beyond the scope of our work".
- Theorem A's hypothesis `kappa < 2 r~` is a sufficient condition for the envelope (and for
  `e^{-q~}` in `L^1`) when `g` is **not** coercive, and the theorem is local (no isolation of the
  zero of `F` at `p` is assumed). Neither was found in the sources read.
- Gamma law: Watanabe's WBIC proof integrates `t^{lambda-1} e^{-t}` against the state density
  (WBIC text lines 1290-1345), i.e. the Gamma(`lambda`) law of the scaled energy is implicit in
  the SLT state-density method when the multiplicity is 1 (auditor's reading of a proof passage,
  not a stated theorem there). Moessner-Chalker's equipartition count (quartic mode `k_B/4`) is the
  physics form of `E[beta U] -> r/2 + kappa/4`.
- **Verdict T2: partly known.** Known: the coercive case including the constant and limit law
  (Athreya-Hwang via Bras; Bras Thm 4 for `p = 2`), the exponent (Kurumadani), the Gamma law
  (implicit in Watanabe). Not located: the non-coercive case under `kappa < 2 r~`, and the
  non-isolated (local) form.

### T3. Theorem B (selection on minimal local exponent, weights `c_p e^{-V(p)}`)

- Athreya-Hwang 2010 multiple-well theorem (Bras Thm 5, secondary): finite minimum set, local
  scalings `alpha_ij`; the limit is supported on the wells with minimal `sum_j alpha_ij`, with
  weights `int e^{-g_i}`. This is Theorem B when `X` is finite (and `V` is absorbed into `f`).
- Hwang 1980 (abstract): when the minimum set is a union of smooth compact manifolds, the limit
  lives on the highest-dimensional ones with intrinsic measures; this is the smooth-stratum case
  of C1404's rule (exponent `(N - m)/2`).
- Watanabe: the global RLCT is the min over local coordinates, and "essential local coordinates"
  are where it is attained (WBIC eqs. (18)-(19)); Nagayasu-Watanabe eq. (37): smallest RLCT, then
  largest multiplicity, dominates; Lau et al. Def. 1: local exponent at a point.
- Not located: the combination "infinite zero set `X` (graph, strata), finite set `J` of minimal
  exponent, explicit weights `c_p` from 2-jet data, all under a resolution-free condition".
- **Verdict T3: partly known** (principle known in three literatures; the stated version with
  infinite `X` and explicit resolution-free constants not located).

### T4. Theorem C (three-level vertex criterion, realized rays)

- Nearest: Kurumadani's set `S` (directions where the order-`m` term vanishes) is where his
  normal-crossing statement stops; Bras Sec. 4.10 handles only two-variable curve-type
  degeneracies by explicit computation. No criterion of the form (a)-(c) was located.
- **Verdict T4: no predecessor located** (within the recorded search; MathSciNet not covered).

### T5. `kappa > 2m` / `d > 2` criterion; noise selects vertices of a graph-shaped zero set

- Physics: Moessner-Chalker Sec. IV.B: near a subspace of dimension `S` of a `D`-dimensional ground
  manifold on which `M` harmonic stiffnesses vanish quadratically, the subspace is selected iff
  `int v^{D-S-M-1} dv` diverges at small `v` (eq. 4.3), and Sec. IV.A states that this "order by
  disorder" can occur in a finite system. Their "quartic mode counts `k_B/4`" equipartition rule is
  the exponent arithmetic behind `kappa > 2m` (auditor's inference). Chalker-Holdsworth-Shender
  1992 and Henley 1989: metadata only.
- Rigorous order by disorder (Biskup-Chayes-Kivelson 2004): lattice, infinite volume, selection by
  spin-wave (harmonic) spectra; not the finite-dimensional singular-zero-set setting.
- The geometry differs: Moessner-Chalker assume a smooth ground manifold with a degenerating
  transverse Hessian; C1404's ground locus is singular (strata meeting at junctions), and the
  competition is between a junction's own exponent and the strata through it. The shell sum
  `sum t^{kappa - 2 r~}` in Lemma 2 plays the role of their eq. 4.3 integral (auditor's
  inference).
- **Verdict T5: partly known** (heuristic and smooth-manifold analogue known; the junction-vs-stratum
  criterion `kappa > 2m` as a theorem, and selection of the vertices of a graph-shaped zero set,
  not located).

### T6. Conjecture T (barrierless metastability through flat channels with quartic transverse modes)

- Berglund-Gentz Thm 3.5: capacity across an isolated saddle with one quartic stable direction,
  prefactor with `Gamma(1/4)` and power `eps^{d/2 - 1/4}` (energy barrier present).
- Avelin-Julin-Viitasaari, Delande: degenerate (flat) minima/saddles, still with barriers
  (abstracts).
- Hsu 2025: diffusion in narrow tubes around a graph; when vertex volumes dominate edge volumes
  (condition (1.2)), metastable hopping between vertices on polynomial (entropic) time scales,
  limiting Markov chain on vertices. Closest structural analogue of Conjecture T, but with uniform
  measure and reflecting boundary, not a small-noise Gibbs measure with quartic transverse modes.
  Freidlin-Wentzell 1993 (graphs, averaging): metadata only.
- **Verdict T6: partly known** in ingredients; no rigorous treatment of the C1404 setting located
  (weak negative: abstract-level screening in metastability, no forward-citation sweep).

## 4. Search log (load-bearing queries, verbatim)

Empty vs error: arXiv API, the helper printed the HTTP code and the parsed `opensearch:totalResults`
(`ERR` if absent); a first batch over `http://` returned 0 bytes and was treated as an error and
re-run over `https://`. zbMATH Open API: HTTP code and `nr_total_results`; one query returned HTTP
404 (syntax, hyphenated phrase) and was rephrased, not counted as empty. Crossref: `EMPTY` vs
`ERROR` printed. Semantic Scholar: HTTP 429 (error, not empty); not retried.

| Service        | Query                                                                                                                                                         | Result (set size / provenance)                                              |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| arXiv API      | `abs:"real log canonical threshold" AND abs:Newton`                                                                                                           | 2 (Jaudon, Kim-Saito)                                                       |
| arXiv API      | `abs:"Laplace integral" AND abs:degenerate AND abs:asymptotic`                                                                                                | 1, title screened, off-topic                                                |
| arXiv API      | `abs:"Eyring-Kramers" AND (abs:degenerate OR abs:non-Morse OR abs:nonquadratic)`                                                                              | 8, titles screened (Delande 2410.21899 and Avelin et al. promoted)          |
| arXiv API      | `abs:"log canonical threshold" AND (abs:"sum of squares" OR abs:ideal) AND abs:Laplace`                                                                       | 1 (Drton-Lin-Weihs)                                                         |
| arXiv API      | `abs:"order by disorder" AND (abs:rigorous OR abs:theorem)`                                                                                                   | 37 total, first 10 screened by title (BCK, Nussinov-Biskup-Chayes relevant) |
| arXiv API      | `abs:"Laplace's method" AND (abs:degenerate OR abs:"non-isolated") AND (abs:Gibbs OR abs:"weak convergence")`                                                 | 1 (off-topic)                                                               |
| arXiv API      | `au:Watanabe_Sumio`                                                                                                                                           | 22, all titles screened                                                     |
| arXiv API      | `au:Lin_Shaowei AND (abs:integral OR abs:threshold)`; `ti:"real log canonical threshold"`                                                                     | 6; 8, all titles screened (Kurumadani found here)                           |
| arXiv API      | `ti:"Gibbs measures with degenerate minimum"`                                                                                                                 | 1 (Bras)                                                                    |
| arXiv API      | `abs:"order by disorder" AND abs:quartic`                                                                                                                     | 5, none relevant                                                            |
| arXiv API      | `abs:metastability AND abs:entropic`                                                                                                                          | 67 total, first 15 screened by title (Hsu relevant)                         |
| arXiv API      | `abs:metastab* AND abs:entropic AND ...`; `abs:metastab* AND (abs:"polynomial time scale" OR ...)`                                                            | 0 and 0; the wildcard form was suspected unreliable and re-run without it   |
| zbMATH Open    | `ab:"order by disorder"`                                                                                                                                      | 11, all titles screened                                                     |
| zbMATH Open    | `ab:"Gibbs measure*" & ab:"degenerate minim*"`                                                                                                                | 1 (Hopfield models, off-topic)                                              |
| zbMATH Open    | `ab:metastab* & ab:"entropic barrier*"`                                                                                                                       | 4 (Hsu relevant)                                                            |
| zbMATH Open    | `ab:"real log canonical threshold*"`                                                                                                                          | 27, first 12 screened by title                                              |
| zbMATH Open    | `ab:Laplace & ab:"Newton polyhedr*"`; `ab:"Laplace integral*" & ab:degenerate`; `ab:"Laplace method" & ab:"degenerate critical"`                              | 4; 6; 2 (Karol' 2009, Dostal-Gaveau 1988 promoted)                          |
| zbMATH Open    | `ab:metastab* & ab:"degenerate" & ab:"saddle*"`                                                                                                               | 3, none relevant                                                            |
| OpenAlex       | DOI lookups `10.1214/aop/1176994579`, `10.2307/2043958`, `10.1007/s13171-010-0006-5`; title search "Gibbs measures asymptotics" (found Bras)                  | as cited                                                                    |
| Crossref       | `query.bibliographic` for CHS 1992, Henley 1989, Varchenko 1976, Watanabe 2009, AGZV v2, Freidlin-Wentzell 1993, Kolokoltsov 2000, Hwang 1981, Bovier-den Hollander | one hit each, as cited                                                      |

Fetched and cached this session: `arXiv:2408.13030`, `arXiv:0707.2308`, `arXiv:0807.1681`,
`arXiv:math-ph/0310001`, `arXiv:2012.08338`, `arXiv:2101.11557` (hashes in Sec. 1). Already cached:
`arXiv:1003.5338`, `arXiv:1208.6338`, `arXiv:2308.12108`, `arXiv:cond-mat/9807384`,
`arXiv:2511.21548`, `arXiv:2206.13206`, `10.4171/JEMS/14`.

## 5. Coverage statement

- **Searched and found nothing** (licenses the "not located" verdicts above, weakly): arXiv API and
  zbMATH Open queries in Sec. 4 for a non-coercive / two-level Laplace mass law, realized-ray
  criteria, junction-vs-stratum selection, and barrierless metastability with quartic transverse
  modes.
- **Could not access** (licenses nothing; open gaps): MathSciNet (no institutional access, NOT
  COVERED); Google Scholar (blocks automated access, not used); Semantic Scholar (HTTP 429);
  Hwang 1980 full text (Project Euclid bot page); Athreya-Hwang 2010 full text and zbMATH review
  (license block); Lin's 2011 thesis (HTTP 403); Watanabe 2009 book, AGZV Vol. 2, Varchenko 1976,
  Kolokoltsov 2000 (not attempted beyond metadata; paywalled books/journals); Dostal-Gaveau 1988
  and Karol' 2009 full texts.
- **Highest-risk gaps for the verdicts:** AGZV Vol. 2 and Varchenko 1976 could contain
  quasi-homogeneous Laplace asymptotics with leading coefficients beyond the nondegenerate case;
  Athreya-Hwang 2010 may contain examples with non-coercive `g`; Lin's thesis may contain
  two-level RLCT computations; Dostal-Gaveau 1988 ("type 1 or 2") is a possible two-level
  predecessor. Every "not located" verdict keeps "to our knowledge".
- No citing-set enumeration was performed, so no three-graph count is required or claimed.

## 6. Verdicts, assessment, incidental gems

### 6.1 Per-claim verdict table

| Claim                                                    | Verdict                    | Closest source(s), depth                                                                                                                                                                  |
|----------------------------------------------------------|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T1a `r/2 <= lambda <= r/2 + kappa/4`                      | pre-empted (upper), elementary (lower) | Lin Cor. 4.15 (partial)                                                                                                                                                       |
| T1b stability of the rank bound under `C^1` perturbation | no predecessor located     | Kurumadani Assumption 1 uniform in `tau` (partial) is only an analogue                                                                                                                   |
| T1c Lemma 2/2' exponent, `r~ = infinity`                  | pre-empted                 | Kurumadani Main Theorem 2, `m = 2` (partial); Saito Prop. 3.3 (partial)                                                                                                                  |
| T1d Lemma 2 min-formula with `r~` finite, log iff `kappa = 2 r~` | no predecessor located (auditor expects a referee to call it a standard weighted blow-up) | Lin Thm 1.3 / Prop. 4.5 (partial: degenerate case excluded); Kurumadani (stops at `S`)            |
| T2a Theorem A, coercive case, `c_p`, limit law            | pre-empted                 | Athreya-Hwang 2010 (secondary via Bras); Bras Thm 4, `p = 2` (partial)                                                                                                                   |
| T2b Theorem A, non-coercive case under `kappa < 2 r~`, local/non-isolated | no predecessor located | Bras Sec. 4.10 declares the general non-coercive case out of scope (partial)                                                                                           |
| T2c Gamma law of `beta U`                                  | partly known (implicit)    | Watanabe WBIC proof passage (partial); Moessner-Chalker equipartition (partial)                                                                                                          |
| T3 Theorem B                                              | partly known               | Athreya-Hwang multiple-well (secondary via Bras Thm 5); Hwang 1980 (abstract); Watanabe WBIC defs, Nagayasu-Watanabe eq. (37), Lau et al. Def. 1 (partial)                             |
| T4 Theorem C (realized rays)                              | no predecessor located     | none close; Kurumadani's set `S`, Bras Sec. 4.10 adjacent (partial)                                                                                                                       |
| T5 `kappa > 2m`; vertices of a graph-shaped zero set      | partly known (heuristic, smooth analogue) | Moessner-Chalker Sec. IV eq. 4.3 and `k_B/4` rule (partial); BCK 2004 (partial); CHS 1992, Henley 1989 (metadata)                                                       |
| T6 Conjecture T setting                                   | partly known in ingredients; setting not located | Berglund-Gentz Thm 3.5 (partial); Hsu 2025 (partial); Avelin et al., Delande (abstract); Freidlin-Wentzell 1993 (metadata)                                             |

### 6.2 Overall verdict

C1404 Sec. 2 cannot carry a novelty claim for the exponent `r/2 + kappa/4`, for the selection
principle, or for the mass law with constant `int e^{-g}` in the coercive case: these are Lin
(Cor. 4.15), Watanabe/Hwang/Athreya-Hwang, and Athreya-Hwang/Bras/Kurumadani respectively. A
reduced claim survives, stated "to our knowledge" and pending the open gaps of Sec. 5:
**explicit, resolution-free sufficient conditions for the Athreya-Hwang envelope hypothesis in the
non-coercive quartic case** (`kappa < 2 r~`, with the log case `kappa = 2 r~` identified), **valid
locally at non-isolated zeros, the resulting selection theorem for infinite (stratified) zero
sets with finitely many minimal points, and the three-level realized-ray criterion**. The
manuscript should cite Athreya-Hwang 2010 and Bras for the mass-law framework and constant, Lin
Cor. 4.15 for the upper bound, Kurumadani 2024 for the coercive exponent, Watanabe for RLCT
selection, and Moessner-Chalker for the physics heuristic.

### 6.3 What a standalone paper could still claim

A standalone paper could present "Laplace asymptotics at non-isolated quartic zeros of a sum of
squares" as a contribution to the Athreya-Hwang/Bras programme: Bras computes the rescaled limit
`g` for quartic order but stops where `g` is not coercive, and that is exactly the case that
graph-shaped and stratified ground loci produce. The new content would be (i) the shell estimate
turning the 2-jet quantity `r~` into a verifiable envelope bound, giving the mass law and Gamma
law whenever `kappa < 2 r~` and a log correction at equality; (ii) its transversal form along
constant-rank strata; (iii) the selection theorem for compact zero sets that are infinite but have
finitely many minimal-exponent points, with explicit weights; (iv) the three-level realized-ray
criterion for junctions where the two-level test is inconclusive; (v) the conference-matrix
networks as a natural family where all of this is computable, with the `kappa > 2m` rule as the
rigorous counterpart of the Moessner-Chalker order-by-disorder count. Before submission, the
AGZV Vol. 2 Laplace chapters, Athreya-Hwang 2010, Dostal-Gaveau 1988 and Lin's thesis must be read
(each is a plausible pre-emptor of (i)), and MathSciNet remains NOT COVERED.

### 6.4 Incidental gems (exact provenance; for the discovery track, not logged here)

1. Bras arXiv:2101.11557v2, Sec. 2, Remark 6 after Algorithm 1: "The hypothesis that g is
   coercive is a necessary condition for `e^{-g}` in `L^1(R^d)`." Auditor's own counterexample from
   the Theorem A class: on `R^3`, `g(y) = (y1^2 + y2^2) y3^2 + (y1^2 + y2^2)^2` (`Q~ = (y1 y3, y2 y3,
   y1^2 + y2^2)`, `kappa = 3`, `r~ = 2`) vanishes on the `y3`-axis, so is not coercive, yet
   `int e^{-g} = 2 pi^{3/2} int_0^infinity e^{-rho^4} d rho < infinity`. Theorem A's
   `kappa < 2 r~` is precisely a sufficient condition for this. Strengthens the positioning in 6.3.
2. Kurumadani arXiv:2408.13030v1, Main Theorem 2: the iterated blow-up along `{theta_1 = ... =
   theta_r = theta_i = 0}` is the algebraic twin of C1404's anisotropic shell rescaling; it may give
   the multiplicity (log power) at `kappa = 2 r~` and a route to C1404 Mystery 3 (semicontinuity).
3. Moessner-Chalker arXiv:cond-mat/9807384v1, Sec. IV.B eq. 4.3: the divergence test
   `int v^{D-S-M-1} dv` is the physics form of Lemma 2's shell sum; the `n < (q+2)/(q-2)` rule is a
   worked "selection iff" criterion of the same arithmetic type as `kappa > 2m`.
4. Hsu arXiv:2511.21548v3, Sec. 1, condition (1.2): vertex-volume dominance on a graph gives a
   vertex Markov chain at entropic time scales; a template for proving Conjecture T (vertex mass
   over channel capacity).
5. Berglund-Gentz arXiv:0807.1681v2, Thm 3.5: a quartic transverse direction contributes a factor
   `Gamma(1/4)`-type constant and `eps^{1/4}` to capacity, the local ingredient Conjecture T needs
   for its transverse partition function `eps^a c(s)`.

Surfaces repeating these verdicts: none checked or edited (write scope is this file). The C1404
report Sec. 2 closing paragraph ("No novelty claim is made here") remains consistent with this
audit; any manuscript novelty sentence in `papers/conference-noise-metastability/` must first get a
ledger row quoting 6.2.

## Addendum (2026-12-10): AGZV vol. II read

AGZV vol. II was supplied by Tavis and read at partial depth (cache key `ISBN:0817631852`, SHA-256
`c52e3913…8ca303`; report `notes/C1412/agzv-read.md`). Changes to the verdicts above: T2b (Theorem A,
non-coercive) is partly pre-empted for the exponent only, by Varchenko's Theorem 8.6 (p. 256), and only
in charts where the principal part is R-nondegenerate (analytic phase); it gives no constant `c_p` and
no limit law, and excludes curved zero cones. T1b, T1d (instance overlap only, pp. 200-201) and T4 are
not pre-empted by AGZV. Watanabe 2009 remains unread (not obtainable, Tavis 2026-12-10).
