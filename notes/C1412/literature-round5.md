# C1412 literature round 5: resolvent-approach predecessors, singular Laplace (RLCT) context, pinpoint checks

**Card**: C1412 · **Paper**: `papers/conference-noise-metastability` · **Date**: 2026-12-09
**Scope**: verification of citations requested by a referee (diffusion predecessors of the
resolvent approach; real log canonical threshold context) and pinpoint checks for the BEGK,
Michel and Moessner–Chalker citations. No file under `papers/` was edited.

## Opening summary

- Sources named in this report: 16 works — 12 consulted directly in cached bytes (11 `partial`,
  1 `abstract/metadata only`), 2 `secondary only`, 2 books not reachable — plus Crossref and the
  arXiv API as metadata layers for publication fields.
- **Read at full text: 0.** Every directly consulted source except 8b was read `partial`: abstract,
  introduction, and the main theorem statements (plus the specific sections listed per source).
  No verdict here depends on the absence of prior work; this is a citation-verification report,
  and the read-depth fields are given unconditionally per `notes/literature-audit-conventions.md`.
- Publication fields for journal versions come from Crossref `api.crossref.org/works` records
  (consulted 2026-12-09, `query.bibliographic` with title+authors, top hit checked against title
  and author surnames) and, where stated, from the arXiv API `journal_ref` field or the PDF itself.
  In every case where the published version was not read, the characterisation below is of the
  arXiv version and is marked so.
- Main findings:
  1. All three diffusion predecessors exist as stated (IDs verified). Only Lee–Seo II and
     Landim–Lee–Seo use the **resolvent equation**; Rezakhanlou–Seo uses a **Poisson equation**
     route (the precursor). All three are on R^d and assume U Morse; none covers degenerate
     (non-isolated) minima. Lee–Seo I is potential-theoretic (capacities), not resolvent.
  2. RLCT: Lin, Theorem 2.10 is the cleanest arXiv-accessible statement of the deterministic
     Laplace-integral expansion  Z(N) ~ sum c_{α,i} N^{-α} (log N)^{i-1}, α poles of the zeta
     function; Prop. 3.2(a) gives log Z(N) = -λ log N + (θ-1) log log N + O(1) (for sums of
     squares, with λ/2). **Caveat**: Lin requires f real analytic (A_Ω) and φ nearly analytic;
     our U is only assumed smooth, so the citation is context, not a theorem we can invoke.
     Watanabe's WBIC paper restates only the stochastic free-energy version (Theorem 2).
  3. BEGK: the identity is Eq. (2.27), Section 2, stated **for a ball** B_ρ(x) in
     unnormalised form (equilibrium measure on ∂B_ρ(x), no division by capacity). There is
     **no Theorem 1.x in BEGK at all**; "Theorem 1.2" exists only in BGK part II (JEMS 7), and it
     is the small-eigenvalue/capacity formula, not the hitting-time identity.
  4. Michel: eigenvalue statement = Theorem 2.8 (spectrum of Δ_φ = union of σ(M_α) up to
     1+O(e^{-c/h})) with M_α = L^{α,*}L^α and its leading term from Theorem 5.8; Theorem 7.1 gives
     the **singular values** of L^α in the p(α)=1, type II case. Theorem 1.1 (Section 1.2,
     graph example) is stated as "a consequence of Theorem 7.1 below" and gives eigenvalues
     directly (λ_k = h b_k(h) e^{-2S/h}, b_{k,0} = nonzero eigenvalues of the minima–saddle graph).
  5. Moessner–Chalker: XY four-spin weight |sin θ|^{-1} (for sin²θ ≫ T/J; (J/T)^{1/2} below) is
     in Section IV.A "The single tetrahedron", running text, no equation number. Eq. (4.3)
     (Section IV.B) is the D−S−M counting criterion; the paper's current pinpoint
     `\cite[Eq.~(4.3)]{moessner}` for the counting is correct.

## Sources

### 1. Landim, Lee, Seo — parabolic equations with drift 1 (first time scale)

- **Key**: `arXiv:2309.05546` · sha256 `700a58f346c4fe2b1515d8fea1132dbb5239ff5c23d0531a97c07fa175f63850`
- **Read depth**: partial. Version: arXiv v2 (10 Aug 2024). Read: abstract, Section 1 (incl. the
  resolvent-equation outline, eqs. (1.10)–(1.11)), Section 2 statements of Theorems 2.1 and 2.2
  with the definitions (2.12)–(2.14), reference list.
- **Published version**: Crossref: *Archive for Rational Mechanics and Analysis* 248, issue 5,
  article number 78, published 2024-09-05, DOI 10.1007/s00205-024-02031-6. Published version
  not read.
- **Setting**: diffusion `dx = b(x)dt + sqrt(2ε) dW` on R^d, b = −(∇U + ℓ), ℓ divergence-free and
  ⟂ ∇U (Gibbs invariant measure; reversible when ℓ = 0); U Morse. **Treats diffusions: yes.
  Resolvent route: yes** ("based on the resolvent approach to metastability developed in [22]"
  = Landim–Marcondes–Seo).
- **Recommended characterisation**: For diffusions on R^d with Gibbs invariant measure and Morse
  potential, Landim, Lee and Seo show via the resolvent approach that the solution of the
  resolvent equation is asymptotically constant on each well and solves the reduced resolvent
  equation of a limiting Markov chain on the local minima (Theorem 2.2), giving convergence of
  the parabolic solution at the first metastable time scale (Theorem 2.1).
- **Recommended entry**:
  `\bibitem{lls} C. Landim, J. Lee, I. Seo, Metastability and time scales for parabolic equations with drift 1: the first time scale, \emph{Arch. Ration. Mech. Anal.} 248 (2024), no.~5, Paper No.~78, \href{https://doi.org/10.1007/s00205-024-02031-6}{doi:10.1007/s00205-024-02031-6}.`

### 2. Rezakhanlou, Seo — scaling limit of small random perturbation of dynamical systems

- **Key**: `arXiv:1812.02069` · sha256 `9655c5911c06c0e482f7461f223d3f8d31c034de3412ab1781b54ce8bbac50fe`
- **Read depth**: partial. Version: arXiv v2 (28 Feb 2021). Read: abstract, Section 1
  (1.1–1.2 and the method paragraph), statement of Theorem 2.4, Section 3 opening,
  statement of Theorem 4.1 and Remark 4.2.
- **Published version**: Crossref: *Annales de l'Institut Henri Poincaré, Probabilités et
  Statistiques* 59, issue 2, pp. 867–903, published 2023, DOI 10.1214/22-AIHP1275; the same
  volume/pages/year appear as ref. [37] in source 1. Published version not read.
- **Setting**: reversible gradient diffusion `dx = −∇U dt + sqrt(2ε) dw` on R^d, U Morse.
  **Treats diffusions: yes. Route: Poisson equation** (Theorem 4.1 constructs a C² solution φ_ε of
  θ_ε L_ε φ_ε = Σ_i a_ε(i)(L_y f)(i) ζ_ε^i that is asymptotically f(i) on each deepest valley),
  not the resolvent equation; Lee–Seo II (source 3) describe it as the reversible precursor
  that the resolvent approach replaces.
- **Theorem numbering caveat**: main theorem is Theorem 2.4 in arXiv v2; Lee–Seo II cite it as
  "[45, Theorem 2.3]" against an earlier arXiv version. Published numbering not verified — cite
  "the main theorem" or "Theorem 2.4 of the arXiv version".
- **Recommended characterisation**: For reversible gradient diffusions on R^d with a Morse
  potential, Rezakhanlou and Seo prove that the suitably time-rescaled process, observed on the
  deepest valleys, converges in law to a Markov chain (Theorem 2.4 of the arXiv version), by
  reducing the problem to the analysis of an associated Poisson equation (Theorem 4.1).
- **Recommended entry**:
  `\bibitem{rs} F. Rezakhanlou, I. Seo, Scaling limit of small random perturbation of dynamical systems, \emph{Ann. Inst. Henri Poincar\'e Probab. Stat.} 59 (2023), no.~2, 867--903, \href{https://doi.org/10.1214/22-AIHP1275}{doi:10.1214/22-AIHP1275}.`

### 3. Lee, Seo — non-reversible metastable diffusions with Gibbs invariant measure II

- **Key**: `arXiv:2008.08295` · sha256 `b27a16f3d19799ede1cbd64ccdbef468d26d78e4f69f5f106de65e89d9ca5f66`
- **Read depth**: partial. Version: arXiv v3 (19 Jul 2022). Read: abstract, Section 1 (incl. the
  literature paragraph on Poisson vs resolvent equation), statements of Theorems 3.4 and 3.5,
  Section 4 opening (4.1 review of the resolvent approach), reference list.
- **Published version**: Crossref: *Journal of Statistical Physics* 189, issue 2, article
  number 25, published 2022, DOI 10.1007/s10955-022-02986-4; same venue/vol/no. in ref. [29] of
  source 1. Published version not read.
- **Setting**: `dx = −(∇U + ℓ)(x)dt + sqrt(2ε) dw` on R^d, U Morse, ∇U·ℓ = 0, ∇·ℓ = 0.
  **Treats diffusions: yes. Resolvent route: yes** ("Our proof is based on the recently developed
  resolvent approach to metastability"; Section 4). Stated as the first application of the
  resolvent method to a non-reversible model and as a generalisation of source 2 (ℓ = 0).
- **Recommended characterisation**: Lee and Seo prove, via the resolvent approach, that the
  time-rescaled order process of a (possibly non-reversible) diffusion on R^d with Gibbs
  invariant measure and Morse potential converges to a Markov chain on the deepest valleys
  (Theorem 3.5), with negligible time spent outside the valleys (Theorem 3.4).
- **Recommended entry**:
  `\bibitem{ls2} J. Lee, I. Seo, Non-reversible metastable diffusions with Gibbs invariant measure II: Markov chain convergence, \emph{J. Stat. Phys.} 189 (2022), no.~2, Paper No.~25, \href{https://doi.org/10.1007/s10955-022-02986-4}{doi:10.1007/s10955-022-02986-4}.`

### 3b. Lee, Seo — part I (Eyring–Kramers formula)

- **Key**: `arXiv:2008.08291` · sha256 `863cb7d12d68d657a627b8ec8a405df9a2a255c29285088e58331cc362a63b71`
- **Read depth**: partial. Version: arXiv v3 (17 Dec 2021). Read: abstract, opening of Section 1,
  statement of Theorem 3.5.
- **Published version**: Crossref: *Probability Theory and Related Fields* 182, issue 3-4,
  pp. 849–903, 2022, DOI 10.1007/s00440-021-01102-z (matches ref. [28] of source 1). Not read.
- **Diffusions: yes. Resolvent route: no** — potential-theoretic (sharp capacity estimates
  without Dirichlet/Thomson principles). Relevant only as background; **not recommended** as a
  resolvent-approach predecessor.
- Characterisation if cited: proves the Eyring–Kramers formula E_{m0}[τ_U] = (1+o(1)) (ν0/ω0)
  exp((H−h0)/ε) for non-reversible diffusions with Gibbs invariant measure (Theorem 3.5).
- Entry if cited: `\bibitem{ls1} J. Lee, I. Seo, Non-reversible metastable diffusions with Gibbs invariant measure I: Eyring--Kramers formula, \emph{Probab. Theory Related Fields} 182 (2022), no.~3-4, 849--903, \href{https://doi.org/10.1007/s00440-021-01102-z}{doi:10.1007/s00440-021-01102-z}.`

### 4. Lin — ideal-theoretic strategies for marginal likelihood integrals (RLCT)

- **Key**: `arXiv:1003.5338` · sha256 prefix `a162cf4eab3bdd41` (cached before this round)
- **Read depth**: partial. Version: arXiv v3 (13 Feb 2017). Read: abstract, Section 1
  (Theorem 1.1 and the RLCT definition via the zeta function, eqs. (3)–(4)), Section 2 notation
  (definition of A_Ω, nearly analytic), Corollary 2.6, the Laplace/Mellin paragraph, Theorem 2.10
  with its expansion (10)–(12), Proposition 3.2.
- **Published version**: arXiv DOI field and Crossref: *Journal of Algebraic Statistics* 8,
  issue 1, 2017, DOI 10.18409/jas.v8i1.47 (no page numbers in Crossref). Not read.
- **Statement**: Theorem 2.10: for Ω ⊂ R^d compact semianalytic, φ nearly analytic (real
  analytic × positive smooth), f ∈ A_Ω (real analytic at each point of Ω) vanishing somewhere,
  Z(N) = ∫_Ω e^{−N|f|} |φ| dω has expansion Σ_α Σ_{i=1}^d c_{α,i} N^{−α} (log N)^{i−1}, α
  ranging over poles of ζ(z) = ∫ |f|^{−z}|φ|; leading term from the smallest pole λ (RLCT) with
  its multiplicity θ. Proposition 3.2(a) records log Z(N) = −(λ/2) log N + (θ−1) log log N + O(1)
  for f = Σ f_i² (the λ/2 is Lin's convention for ideals). Lin notes Theorem 2.10 generalises
  Arnol'd–Guseĭn-Zade–Varchenko [2, §6–7].
- **Caveat (auditor's inference)**: Lin's hypotheses require real-analytic f. The paper's U is
  smooth, so cite Lin as context for the exponent ("the exponent f/2+d/4 is the real log canonical
  threshold of U at the junction, in the sense of [Lin, Theorem 2.10]"), not as the proof.
- **Recommended characterisation**: Lin states the asymptotic expansion of Laplace integrals
  ∫ e^{−N|f|}|φ| of real-analytic phases, whose leading order N^{−λ}(log N)^{θ−1} is governed by
  the real log canonical threshold λ (the smallest pole of the associated zeta function) and its
  multiplicity θ (Theorem 2.10; see also Proposition 3.2).
- **Recommended entry**:
  `\bibitem{lin} S. Lin, Ideal-theoretic strategies for asymptotic approximation of marginal likelihood integrals, \emph{J. Algebr. Stat.} 8 (2017), no.~1, \href{https://doi.org/10.18409/jas.v8i1.47}{doi:10.18409/jas.v8i1.47}; \href{https://arxiv.org/abs/1003.5338}{arXiv:1003.5338}.`

### 4b. Watanabe — a widely applicable Bayesian information criterion

- **Key**: `arXiv:1208.6338` · sha256 `6f7e85fceeff1bfcbdc253f8d4899139b0f5318bac901df84f1a9379a54bfde0`
- **Read depth**: partial. Version: arXiv v1 (31 Aug 2012). Read: abstract, the RLCT and
  multiplicity definitions (18)–(19), Theorem 2 and the paragraph after it.
- **Published version**: none stated on the arXiv record or in the PDF; Crossref top hits did not
  return it. Cite as preprint only.
- **Statement**: Theorem 2: F = nL_n(w0) + λ log n − (m−1) log log n + R_n, with λ the RLCT, m its
  multiplicity, R_n converging in law — the stochastic Bayes free energy, attributed to earlier
  Watanabe work (2001a, 2009, 2010b). It does **not** state the deterministic integral asymptotic
  directly; Lin (source 4) is preferred for that.
- **Entry if cited**: `\bibitem{watanabe-wbic} S. Watanabe, A widely applicable Bayesian information criterion, preprint, \href{https://arxiv.org/abs/1208.6338}{arXiv:1208.6338} (2012).`

### 5. Bovier, Eckhoff, Gayrard, Klein — metastability in reversible diffusion processes I

- **Key**: `10.4171/JEMS/14` · sha256 `2d015e365407e98cef1bb819f6018536baaa0c32f917b154483cd751de84f9f3`
- **Access**: EMS Press open-access PDF (`https://ems.press/content/serial-article-files/31525?nt=1`,
  reached from the DOI landing page `ems.press/journals/jems/articles/172`).
- **Read depth**: partial. Version: **published** (J. Eur. Math. Soc. 6, 399–424, © EMS 2004;
  header printed on page 1). Read: abstract, Section 1 opening, Section 2 (capacity definition
  (2.13), Dirichlet problem (2.25)–(2.26), the identities (2.27)–(2.28) and the following
  paragraph), statement headers of Theorems 3.1, 3.2, 5.1, 6.2, Section 6 references back to (2.27).
- **Pinpoint**: the identity is **Eq. (2.27), Section 2 ("Some basic background on potential
  theory"), p. 406–407**. It is stated **for a ball**: with B_ρ(x) the ball of radius ρ at x,
  ∫_{∂B_ρ(x)} e^{−F(z)/ε} E_z τ_A e_{B_ρ(x),A}(dz) = ∫_{A^c} e^{−F(y)/ε} h_{B_ρ(x),A}(y) dy.
  It is unnormalised: dividing by cap_{B_ρ(x)}(A) = ∫ e^{−F/ε} e_{B_ρ(x),A} (Eq. (2.13)) gives the
  paper's form E_{ν_{A,B}} τ_B = ∫ h_{A,B} dμ / cap(A,B) with A = B_ρ(x) as the starting set and
  their A as our target B (this normalisation step is the auditor's, not printed in BEGK). The
  text after it notes that in the discrete case the ball can be replaced by a single point.
- **No Theorem 1.2**: the BEGK text contains no "Theorem 1." at all (main results are Theorems
  3.1, 3.2 in Section 3). A "Theorem 1.2" exists in BGK part II (source 8c) and is a different
  statement. Cite as `\cite[Eq.~(2.27)]{bovier}`.
- **Paper's existing entry** (`\bibitem{bovier}`) agrees with the printed header; issue number 4
  is from Crossref if wanted.
- **Characterisation**: For reversible diffusions −εΔ + ∇F·∇ on R^d, BEGK relate mean exit times
  to capacities via the identity (2.27) and compute the capacities sharply, proving the
  Eyring–Kramers formula in dimension larger than one (Theorems 3.1, 3.2).

### 6. Michel — about small eigenvalues of the Witten Laplacian

- **Key**: `arXiv:1702.01837` · sha256 prefix `c14308c41fe7f058` (cached before this round)
- **Read depth**: partial. Version: arXiv v4 (16 Nov 2018). Read: abstract, Section 1.2
  (Theorem 1.1 and lead-in), Theorem 2.8 and the comments after it, Theorem 5.8, Theorem 7.1,
  the N-wells example around (7.5), reference [8].
- **Published version**: arXiv `journal_ref`: "Pure Appl. Analysis 1 (2019) 149-206", DOI
  10.2140/paa.2019.1.149. Not read. Paper's entry may add this DOI.
- **Pinpoints**:
  - **Theorem 2.8** (main result, Section 2.2): σ(Δ_φ) = ∪_α σ(M_α)(1+O(e^{−c/h})), with
    σ(M_α) = ∪_j h e^{−2S_j^α/h} σ(M^{α,j}), the M^{α,j} having classical expansions with
    invertible leading terms "given in Theorem 5.8". **This is the eigenvalue statement.**
  - **Theorem 5.8**: M_α = L^{α,*}L^α; identifies the leading term M_0^{α,j} = J R_{j−1}(Z^α).
  - **Theorem 7.1**: for p(α) = 1 and all points of U_α of type II, gives the **singular values**
    ρ_{α,μ}(h) = h^{1/2} ζ_{α,μ}(h) e^{−S/h} of the interaction matrix L^α, ζ_{α,μ,0} = nonzero
    singular values of an explicit matrix Υ^α. Eigenvalues follow by squaring via
    Theorems 2.8/5.8 (auditor's combination; the source does this in the example yielding (7.5)).
  - **Theorem 1.1** (Section 1.2, single saddle value): introduced as "a consequence of Theorem
    7.1 below"; gives eigenvalues λ_k = h b_k(h) e^{−2S/h}, b_{k,0} = nonzero eigenvalues of the
    graph with minima as vertices and saddles as edges.
  - Recommended pinpoint: `\cite[Thm.~2.8 with Thm.~7.1]{michel}` for eigenvalues, or
    `\cite[Thm.~1.1]{michel}` if the graph-Laplacian form is what is used.

### 7. Moessner, Chalker — low-temperature properties of classical frustrated antiferromagnets

- **Key**: `arXiv:cond-mat/9807384` · sha256 prefix `fc64d1f115f179a9` (cached before this round)
- **Read depth**: partial. Version: arXiv v1 (29 Jul 1998). Read: abstract, Section IV opening,
  IV.A "The single tetrahedron" (W(θ) paragraphs, Fig. 7–8 text), IV.B through Eq. (4.3) and the
  D−S−M/marginal-case discussion.
- **Published version**: arXiv `journal_ref` Phys. Rev. B 58, 12049 (1998), DOI
  10.1103/PhysRevB.58.12049; matches the paper's existing entry. Published version not read.
- **Pinpoint**: Section IV.A, running text (no equation number): for XY spins "the measure
  contributes simply dθ ... while the statistical weight at temperature T ≪ J is proportional to
  |sin(θ)|^{−1} for sin²(θ) ≫ T/J, and to (J/T)^{1/2} for sin²(θ) ≪ T/J", so the weight
  concentrates near collinear states as T → 0. Heisenberg contrast: weight [2cos(θ/2)]^{−1},
  W(θ) = sin(θ/2)dθ/2, no selection.
- **Marginal case**: the source does not use the word "logarithmic" for this example; that
  ∫dθ/|sin θ| diverges logarithmically with cutoff sin²θ ~ T/J, and that the single XY tetrahedron
  is the D−S−M = 0 case of Eq. (4.3), is the auditor's inference. Note the source's own usage:
  in IV.B "the approach reaches no conclusion in the marginal case" (there: three-component spins
  on the pyrochlore lattice), and Fig. 9 marks marginal models separately.
- **Eq. (4.3)** (Section IV.B): Z(u,v) ∝ v^{−M}; the subspace is selected as T → 0 if
  ∫ v^{D−S−M−1} dv is divergent at small v. The paper's `\cite[Eq.~(4.3)]{moessner}` for the
  mode counting is correctly pinpointed.

### 8a. Avelin, Julin, Viitasaari — geometric characterization of the Eyring–Kramers formula

- **Key**: `arXiv:2206.13206` · sha256 `d467761f48697f3d5fa0133d36813e74aa99b78531190470a97be3454fa30491`
- **Read depth**: partial. Version: arXiv v1 (27 Jun 2022). Read: abstract, Section 1 opening
  (motivation paragraph), statement headers of Theorems 1 and 2, the definition of ≃ (constants
  depending on n, ‖∇F‖, δ, R, C0).
- **Published version**: Crossref: *Communications in Mathematical Physics* 404, issue 1,
  pp. 401–437, 2023, DOI 10.1007/s00220-023-04845-z. Not read.
- **Diffusions: yes** (overdamped Brownian particle, smooth potential). **Resolvent route: no**
  (capacity / geometric function theory).
- **Characterisation**: Avelin, Julin and Viitasaari characterise the capacity between two local
  minima as a ratio of the smallest separating surface and the geodesic distance, giving an
  upper bound on the mean transition time when minima and saddles may be degenerate (flat)
  (Theorems 1 and 2).
- **Entry**: `\bibitem{ajv} B. Avelin, V. Julin, L. Viitasaari, Geometric characterization of the Eyring--Kramers formula, \emph{Comm. Math. Phys.} 404 (2023), no.~1, 401--437, \href{https://doi.org/10.1007/s00220-023-04845-z}{doi:10.1007/s00220-023-04845-z}.`

### 8b. Avelin, Julin — capacity estimate for generic configurations

- **Key**: `arXiv:2210.08787` · sha256 `6bcde726be9b9477f3c8a7d99f518216e1d0f6b2f8cfc3666d5bb6f7f8357444`
- **Read depth**: abstract/metadata only (abstract read from the cached v3 PDF, 21 Dec 2023).
- **Published version**: Crossref: *manuscripta mathematica* 175, issue 1-2, pp. 245–266, 2024,
  DOI 10.1007/s00229-024-01555-1. Not read.
- Abstract: extends the geometric-function-theory method of 8a to arbitrary configurations, with
  the capacity pre-factor computed via a graph-theoretic connection and an upper bound via
  Thomson's principle. Not recommended unless the paper discusses generic configurations.

### 8c. Bovier, Gayrard, Klein — metastability in reversible diffusion processes II

- **Key**: `10.4171/JEMS/22` · sha256 `36bde20fdf6734db2384370e3de471f245f824229a28de021493ce9fe1cf54da`
- **Access**: EMS Press open-access PDF (`https://ems.press/content/serial-article-files/31531?nt=1`).
- **Read depth**: partial. Version: published (J. Eur. Math. Soc. 7, 69–99, © EMS 2005, printed
  header). Read: abstract, statement of Theorem 1.2, theorem headers 1.3, 1.4, 4.7.
- **Characterisation**: for reversible diffusions with generic (distinct-depth) minima, the n
  exponentially small eigenvalues satisfy λ_1 = 0 and λ_k = cap_{B_k}(S_{k−1})/‖h_k‖²
  (1+O(e^{−δ/ε})), identified with inverse mean exit times (Theorem 1.2).
- **Entry**: `\bibitem{bgk} A. Bovier, V. Gayrard, M. Klein, Metastability in reversible diffusion processes II: Precise asymptotics for small eigenvalues, \emph{J. Eur. Math. Soc.} 7 (2005), 69--99, \href{https://doi.org/10.4171/JEMS/22}{doi:10.4171/JEMS/22}.`

### 8d. Helffer, Klein, Nier — Witten complex approach (Mat. Contemp. 2004)

- **Read depth**: secondary only — Michel (source 6, partial), reference [8] and Section 1
  paragraph citing it. Not located on arXiv (arXiv API query `au:Helffer AND au:Nier AND
  ti:metastability` returned no entries); no full text fetched.
- Bibliographic data as printed in Michel's ref. [8]: B. Helffer, M. Klein, F. Nier, Quantitative
  analysis of metastability in reversible diffusion processes via a Witten complex approach,
  Mat. Contemp. 26 (2004), 41–85. Unverified against the source.
- Characterisation (Michel's, attributed to Michel): "obtained a full description of the small
  eigenvalues of the Witten Laplacian in a quite general setting" (under a generic assumption).

### Incidental: Landim, Seo — 1D non-reversible diffusions with periodic boundary conditions

- **Read depth**: secondary only — Lee–Seo II (source 3), ref. [31] and Section 1: "a general
  non-reversible metastable diffusion process ... on a one-dimensional torus has been analyzed
  based on the explicit form of the solution to the Poisson equation". As printed there:
  Ann. Henri Poincaré (B) Probab. Stat. 55, 1850–1889 (2019). Not fetched; noted because it is a
  torus diffusion with a Poisson-equation Markov-chain limit, close to the paper's setting.

## Coverage statement

- **Not reachable (books, no legitimate open full text sought further)**: V. I. Arnol'd,
  S. M. Guseĭn-Zade, A. N. Varchenko, *Singularities of Differentiable Maps*, vol. II; S. Watanabe,
  *Algebraic Geometry and Statistical Learning Theory* (2009). Both are cited only through Lin
  (Theorem 2.10 remark, Theorem 1.1 attribution) and Watanabe 2012; any claim pinned to them
  remains unverified.
- **Not fetched**: Helffer–Klein–Nier 2004 (not on arXiv per one API query; secondary only);
  Landim–Seo AIHP 2019 (secondary only); published journal versions of all arXiv sources
  (characterisations are of the arXiv versions listed).
- **Not covered**: MathSciNet / zbMATH (not needed; no absence claim is made).
- No negative ("no such result exists") is asserted in this report.

## Recommended use in the paper (auditor's suggestion)

Cite Rezakhanlou–Seo as the Poisson-equation precursor for reversible diffusions, and
Lee–Seo II and Landim–Lee–Seo as resolvent-approach applications to diffusions; note that all
three assume a Morse potential on R^d, whereas the paper's U has non-isolated minima on a torus.
Cite Lin, Theorem 2.10 for the RLCT form of Laplace asymptotics, flagging that Lin assumes real
analytic phases.

## Addendum (parent agent, 2026-12-09): bibliographic checks for minor comment m15

- Abdalla, Bandeira, Kassabov, Souza, Strogatz, Townsend, *Expander graphs are globally
  synchronizing*: read depth `abstract/metadata only` (Crossref record for
  `10.1016/j.aim.2025.110773`, consulted 2026-12-09: title and six author family names match;
  Adv. Math. volume 488, article number 110773, published 2026-03). Volume and article number
  added to the bibliography from that record.
- Landim, Marcondes, Seo, *A resolvent approach to metastability*: Crossref record for
  `10.4171/JEMS/1398` (consulted 2026-12-09) gives volume 27, issue 4, pages 1563–1618 and an
  online date 2023-12-12, but no print year. The volume year stays unasserted (deferred).

## Round 6 (2026-12-09): pinpoint correction and singular-wells citation

Prompted by `notes/C1412/cold-referee-report-6.md` (major comment 2, minor comment 3). This is a
citation-verification addendum; no verdict depends on the absence of prior work.

### Landim, Lee, Seo: pinpoint corrected to Theorem 2.2

- **Key**: `arXiv:2309.05546` · sha256 `700a58f346c4fe2b1515d8fea1132dbb5239ff5c23d0531a97c07fa175f63850`
  (re-hashed 2026-12-09, unchanged).
- **Read depth**: partial (Section 2: statements of Theorems 2.1 and 2.2 with (2.12)–(2.13), and
  the "Comments and Remarks" after Theorem 2.2).
- **Finding**: Theorem 2.1 is the parabolic-equation statement (limits (1.4)–(1.5) of the
  solution `u_ε` for bounded continuous `u_0`). Theorem 2.2 is the resolvent statement:
  `lim max_m sup_{x∈E(m)} |φ_ε(x) − f(m)| = 0`, with `f` solving the reduced resolvent equation
  `(λ − L_1) f = g`; that is, uniform convergence over starting points in each well. The
  manuscript's pinpoint "Thms. 2.1–2.2" for the resolvent statement is now "Thm. 2.2" (body,
  Related work and the new Scope sentence). The Source 1 entry above stands; its
  characterisation of the paper is unaffected.

### Lee, Seo II: Theorem 3.5 re-read for mode of convergence

- **Key**: `arXiv:2008.08295` · sha256 `b27a16f3d19799ede1cbd64ccdbef468d26d78e4f69f5f106de65e89d9ca5f66`. **Read depth**: partial
  (statement of Theorem 3.5 and the paragraph after it).
- **Finding**: for every `i` and any sequence of initial laws concentrated on the valley `V_i`,
  the law of the order process (the valley index of the trace process) converges to the chain
  started at `i`; the paragraph after the theorem gives an `ε^{1/2} log(1/ε)` rate for
  finite-dimensional marginals. Used for the Scope sentence contrasting their uniform-in-start,
  path-space statement with this paper's `L²(μ_ε)` statement.

### Wang, Zhu, *An Eyring-Kramers Formula for Singular Wells*

- **Key**: `arXiv:2611.14603` · sha256 `49b3d24cf71e1af48b1201e5a5088f26132c9f58e8b5a45321c584bb90afd46d`
  (v1, 10 Nov 2026; 32 pages; fetched 2026-12-08). Authors Yingli Wang (Fudan) and Lingjiong Zhu
  (Florida State), read from the PDF title page (the cache manifest has `authors: null`).
- **Read depth**: partial: abstract, Section 1 setting ((1.5)–(1.9)), Definition 2.1,
  Assumption 2.2, Theorem 2.3 and Remark 2.4.
- **Main theorem (Thm 2.3)**: `L: T^d → [0,∞)` real analytic on a flat torus, zero set exactly two
  disjoint compact connected components `K_A`, `K_B` (possibly singular, nonisolated), sublevel
  volume `Vol{L < s} ~ a_A s^{λ_A} (log 1/s)^{m_A − 1}` near `K_A` (λ_A the real log canonical
  threshold, m_A its multiplicity), unique minimizing gate a nondegenerate index-one saddle `z` at
  height `h`. Then, for the hitting time of the ρ-neighbourhood of `K_B`,
  `E_x τ ~ ε^{λ_A − d/2} (log 1/ε)^{m_A − 1} e^{h/ε} / C_A` with
  `C_A = a_A Γ(λ_A+1) sqrt|det H_z| / (μ_− (2π)^{d/2−1})`, uniformly for `x` in compact subsets of
  the basin below `h`.
- **Placement**: one sentence after the Lin (RLCT) sentence in the Gamma/heat-capacity paragraph
  of Section 3: singular nonisolated wells communicating through a nondegenerate saddle, the
  threshold and multiplicity fixing the powers of `ε` and `log(1/ε)` before the Arrhenius factor.
  Bibliography entry `wangzhu` (preprint, arXiv URL). Not used in any proof; no `\imports` entry.
- **Relation**: barrier-crossing complement of this paper (here the wells are joined by zero-energy
  arcs, no saddle, polynomial timescale). Their setting needs two components of the zero set; the
  order-ten ground-state set is connected, so their theorem does not apply to it.
