# C1412 literature round 7: Kramers–Smoluchowski / Γ-convergence predecessors, dumbbell domains, a survey

**Card**: C1412 · **Paper**: `papers/conference-noise-metastability` · **Date**: 2026-12-10
**Scope**: deferred item 1 of `notes/C1412/handoff.md`, from cold referee report 6, major comment 2
(`notes/C1412/cold-referee-report-6.md`, lines 250–263). Identify, verify and pin the
diffusion-to-reaction PDE literature, the dumbbell-domain literature and one survey; propose
bibitems and placements. No file under `papers/` was edited; nothing was committed.

## Opening summary

- Sources named: 16 works. **Read at full text: 0.** Directly consulted in cached bytes, `partial`: 6
  (sources 1, 2, 3, 5, 9, 12). `secondary only`: 4 (sources 4, 6, 7, 8). `abstract/metadata only`:
  6 (sources 10, 11, 13, 14, 15, 16).
- No verdict here rests on the absence of prior work; this is a citation-verification report. The
  read-depth field is nevertheless given on every source per `notes/literature-audit-conventions.md`.
- Publication fields come from Crossref `api.crossref.org/works/<DOI>` (consulted 2026-12-10), the
  arXiv API `journal_ref`/`doi` fields, and where stated OpenAlex. Every characterisation of a
  published paper below is of the arXiv version unless stated, and is marked so.
- Corrections to the task list (which was from memory):
  1. Peletier–Savaré–Veneroni: SIAM J. Math. Anal. 42 (2010) confirmed. A second, SIAM Review
     2012 paper by the same authors exists (source 10, metadata only).
  2. Arnrich et al.: Calc. Var. 44 (2012) confirmed.
  3. Herrmann–Niethammer: Commun. Math. Sci. 9 (2011).
  4. Evans–Tabrizian: SIAM J. Math. Anal. 48 (2016) confirmed. **Seo–Tabrizian is Seo and Tabrizian
     only (no Landim)**, Calc. Var. 59 (2020), Paper No. 11.
  5. Dumbbells: the intended works are Jimbo (JDE 1989; J. Math. Soc. Japan 1993), Jimbo–Morita
     (Comm. PDE 1992, several thin channels) and Arrieta (Trans. AMS 1995). None was reachable in
     full text (publisher walls); characterised through a 2026 arXiv secondary.
  6. Survey: Landim, *Metastable Markov chains*, Probab. Surveys 16 (2019) confirmed; it contains a
     section on the resolvent equation (Sec. 9.2). Bovier–den Hollander: metadata only.
- **Main findings.**
  1. **Closest method predecessor: Peletier–Savaré–Veneroni (source 1).** Theorem 4 there is a
     Γ-convergence of `b_ε + κ a_ε` (the Dirichlet form plus `κ` times the `L²(γ_ε)` norm) on the
     ε-dependent spaces `L²(γ_ε)`, embedded in measures with the weak-* topology, which the authors
     present (Sec. 1.8) as the varying-space version of resolvent / Mosco convergence; Theorems 1–2
     then give weak-* and "strong" convergence of the evolution. This is the same architecture as
     `thm:markov` (Mosco convergence on varying Hilbert spaces, Kuwae–Shioya), in a two-well
     **barrier** setting with an exponential time scale `τ_ε = ε e^{1/ε}`. It does not pre-empt
     `thm:markov` (no barrierless junction, no degenerate minima, reaction coordinate is a single
     interval) but it should be cited as the PDE precedent of the method.
  2. Arnrich et al., Herrmann–Niethammer: same limit (two wells, one dimension in the reaction
     variable), re-derived through the Wasserstein gradient structure. Background.
  3. Evans–Tabrizian / Seo–Tabrizian: test-function-plus-capacity route; Seo–Tabrizian Theorem 2.1
     covers several wells of **equal depth** with Morse saddles and nondegenerate minima, limit a
     linear reaction–diffusion system. Background, closest in output shape (many wells → chain).
  4. Jimbo–Morita: deterministic spectral counterpart of "volume of bulbs over conductance of
     channels" for **several** channels: the first M Neumann eigenvalues tend to zero at rates given
     by a weighted graph Laplacian (secondary only). Background; closest in spirit to Hsu.
  5. Ledger: no novelty statement changes. Recommended (Tavis's decision) additions to the
     *framework/prior* wording of the `thm:markov` row (source 1) and the `thm:time` row (source 7).

## Sources

### 1. Peletier, Savaré, Veneroni — From diffusion to reaction via Γ-convergence

- **Key**: `arXiv:0912.5077` · sha256 `3cace91ca3109f1a6061af68f3ee2a0a47e43ef810749f52f5d5b270b14d51bd`
  (18 pp., fetched 2026-12-10 from `https://arxiv.org/pdf/0912.5077`).
- **Read depth**: partial. Version: arXiv v1 (2009). Read: abstract; Sec. 1.4–1.5 (rescaling, choice
  of `τ_ε`); Sec. 1.7 statements of Theorems 1, 2 and Corollary 3; Sec. 1.8 discussion of
  resolvent/Mosco/Γ equivalences; Sec. 3 statements of Theorem 4, Lemma 5, Corollary 6.
  Proofs not read.
- **Published**: Crossref `10.1137/090781474`: *SIAM J. Math. Anal.* 42 (2010), no. 4, 1805–1825
  (online 2010-08-04). Published version not read.
- **Setting**: Kramers–Smoluchowski equation on `D = Ω × [-1,1]` (space `x`, reaction coordinate `ξ`),
  potential `H(ξ)/ε` with two wells at `ξ = ±1` and a barrier at 0; time sped up by
  `τ_ε = ε exp(1/ε)`; Neumann conditions.
- **Statements relevant to the paper**:
  - Theorem 1: under `sup_ε ∫|u⁰_ε|² dγ_ε < ∞` and weak-* convergence of initial data, for every
    `t ≥ 0` the solution `ρ_ε(t)` converges weakly-* to `½u⁻(t) λ_Ω⊗δ₋₁ + ½u⁺(t) λ_Ω⊗δ₊₁`, where
    `u^±` solve the two-species reaction–diffusion system with rate `k`.
  - Theorem 2: with well-prepared data (`b_ε(u⁰_ε,u⁰_ε) → b(u⁰,u⁰)`), convergence of `b_ε` and
    `a_ε` along the solution ("strong" convergence).
  - Theorem 4 (Sec. 3): Γ-convergence (liminf + recovery) of the quadratic forms `a_ε`, `b_ε` in
    `M(D)` with the weak-* topology; Lemma 5: hence Γ-convergence of `q^κ_ε = b_ε + κ a_ε`.
  - Sec. 1.8 (running text): for a fixed Hilbert space, pointwise resolvent convergence, Mosco
    convergence and Γ-convergence of `b + κ a_ε` are equivalent; Theorem 4 is presented as the
    varying-space extension.
- **Relation to `thm:markov`**: **close predecessor in method** (Γ/Mosco convergence of Dirichlet
  forms on ε-dependent weighted spaces, giving a jump-process limit of a reversible diffusion, weak
  convergence from well-prepared `L²` data). Different regime: energy barrier, exponential time,
  two nondegenerate wells, one-dimensional reaction coordinate. (Auditor's inference.)
- **Bibitem**:
  `\bibitem{psv} M. A. Peletier, G. Savar\'e, M. Veneroni, From diffusion to reaction via $\Gamma$-convergence, \emph{SIAM J. Math. Anal.} 42 (2010), no.~4, 1805--1825, \href{https://doi.org/10.1137/090781474}{doi:10.1137/090781474}, \url{https://arxiv.org/abs/0912.5077}.`

### 2. Arnrich, Mielke, Peletier, Savaré, Veneroni — Passing to the limit in a Wasserstein gradient flow

- **Key**: `arXiv:1102.1202` · sha256 `ee381b136ce580b17159a32a2a511f84ab773653b1dcccffba2436c4fb9fd135`
  (29 pp.).
- **Read depth**: partial. Version: arXiv v2 (16 Apr 2011). Read: abstract; Sec. 1.6 "Our main
  results"; statements of Theorems 3.1, 3.2, 4.1, 5.4, 6.1 (headers and first lines). Proofs not read.
- **Published**: arXiv `journal_ref` and Crossref `10.1007/s00526-011-0440-9`: *Calc. Var. Partial
  Differential Equations* 44 (2012), no. 3–4, 419–454. Published version not read.
- **Statement**: re-proves the Peletier–Savaré–Veneroni limit (one-dimensional double well,
  concentrating to a pair of ODEs for the well masses) using only the Wasserstein gradient-flow
  structure: compactness (Theorem 3.2), Γ-liminf of the action functional (Theorem 4.1), recovery
  sequence (Theorem 6.1); convergence of solutions follows (Sec. 1.6).
- **Relation**: background (same barrier limit, different structure).
- **Bibitem**:
  `\bibitem{ampsv} S. Arnrich, A. Mielke, M. A. Peletier, G. Savar\'e, M. Veneroni, Passing to the limit in a Wasserstein gradient flow: from diffusion to reaction, \emph{Calc. Var. Partial Differential Equations} 44 (2012), no.~3--4, 419--454, \href{https://doi.org/10.1007/s00526-011-0440-9}{doi:10.1007/s00526-011-0440-9}, \url{https://arxiv.org/abs/1102.1202}.`

### 3. Herrmann, Niethammer — Kramers' formula for chemical reactions in the context of Wasserstein gradient flows

- **Key**: `arXiv:1008.3658` · sha256 `5624805c82b1e8ba379ca30f39303274c22815ce055925ccefd75f70106ae93f`
  (12 pp.).
- **Read depth**: partial. Version: arXiv v2 (5 Nov 2010). Read: abstract, Sec. 1 incl. statement of
  Theorem 1.1 and the paragraph after it.
- **Published**: arXiv `journal_ref`, Crossref `10.4310/CMS.2011.v9.n2.a15`: *Commun. Math. Sci.* 9
  (2011), no. 2, 623–635. Published version not read.
- **Statement**: Theorem 1.1: Fokker–Planck equation on R with double-well potential `H/ε²`, time
  rescaled by `τ_ε`, well-prepared initial data; the mass in the right well converges to the solution
  of the Kramers two-state ODE with rate `k` of (1.2). The authors state that the result was already
  derived by Peletier–Savaré–Veneroni in greater generality; their contribution is the proof via the
  Rayleigh principle of the Wasserstein structure.
- **Relation**: background.
- **Bibitem**:
  `\bibitem{herrmannniethammer} M. Herrmann, B. Niethammer, Kramers' formula for chemical reactions in the context of Wasserstein gradient flows, \emph{Commun. Math. Sci.} 9 (2011), no.~2, 623--635, \href{https://doi.org/10.4310/CMS.2011.v9.n2.a15}{doi:10.4310/CMS.2011.v9.n2.a15}, \url{https://arxiv.org/abs/1008.3658}.`

### 4. Evans, Tabrizian — Asymptotics for scaled Kramers–Smoluchowski equations

- **Read depth**: secondary only, via source 5 (partial), Sec. 1, paragraph beginning "In [3], Evans and
  Tabrizian". Not on arXiv (arXiv API `au:Tabrizian` query, 2026-12-10); OpenAlex
  `oa_status: closed`; no copy on L. C. Evans's Berkeley homepage (checked 2026-12-10).
- **Published**: Crossref `10.1137/15M1047453`: L. C. Evans, P. R. Tabrizian, *SIAM J. Math. Anal.* 48
  (2016), no. 4, 2944–2961 (online 2016-08-30).
- **Characterisation (Seo–Tabrizian's, unverified against the paper)**: a direct approach to the
  scaled Kramers–Smoluchowski limit through a test function solving an elliptic PDE plus capacity
  estimates from BEGK; works in higher dimensions for a **symmetric** double-well potential.
- **Relation**: background. No theorem number can be pinned; cite without pinpoint.
- **Bibitem**:
  `\bibitem{evanstabrizian} L. C. Evans, P. R. Tabrizian, Asymptotics for scaled Kramers--Smoluchowski equations, \emph{SIAM J. Math. Anal.} 48 (2016), no.~4, 2944--2961, \href{https://doi.org/10.1137/15M1047453}{doi:10.1137/15M1047453}.`

### 5. Seo, Tabrizian — Asymptotics for scaled Kramers–Smoluchowski equations in several dimensions with general potentials

- **Key**: `arXiv:1808.09108` · sha256 `f630dfc4599d9bcddcbaf6d14b406099432ea82cf94e274e4e57e9b6b82106cd`
  (21 pp.).
- **Read depth**: partial. Version: arXiv v1 (28 Aug 2018). Read: abstract, Sec. 1, Sec. 2.1
  (assumptions on Φ), Sec. 2.2 (scaling), statement of Theorem 2.1 and its initial-data hypotheses,
  reference list entries [2], [3], [12].
- **Published**: Crossref `10.1007/s00526-019-1669-y`: I. Seo, P. Tabrizian, *Calc. Var. Partial
  Differential Equations* 59 (2020), no. 1, article number 11 (online 2019-11-29). Published version
  not read.
- **Statement**: Theorem 2.1: Φ smooth on R^d with finitely many critical points; valleys
  `W_1,…,W_K` of `{Φ < H}` with minima of **equal height** `h`; saddles at height `H` with one negative
  Hessian eigenvalue; nondegenerate minima; time scale `τ_ε = ε^{-1} e^{-(H-h)/ε}` multiplying `∂_t` (the text extraction drops the ε glyphs; their
  positions are the auditor's reconstruction, check the PDF before quoting);
  initial densities converging locally uniformly on each valley. Then `∫ρ_ε dξ ⇀ Σ α_i δ_{m_i}`
  with `α_i` solving a linear reaction–diffusion system whose rates are Kramers constants at the
  saddles over Hessian factors at the minima. Generalises source 4 (non-symmetric, more than two wells).
- **Relation**: background; closest of the Kramers–Smoluchowski group in output shape
  (several equal-mass wells → chain), but Morse and barrier-driven. (Auditor's inference.)
- Also flagged by source 5 as reaching "a similar result" via semiclassical analysis: Michel–Zworski
  (source 13).
- **Bibitem**:
  `\bibitem{seotabrizian} I. Seo, P. Tabrizian, Asymptotics for scaled Kramers--Smoluchowski equations in several dimensions with general potentials, \emph{Calc. Var. Partial Differential Equations} 59 (2020), no.~1, Paper No.~11, \href{https://doi.org/10.1007/s00526-019-1669-y}{doi:10.1007/s00526-019-1669-y}, \url{https://arxiv.org/abs/1808.09108}.`

### 6. Jimbo — Perturbation formula of eigenvalues in a singularly perturbed domain

- **Read depth**: secondary only, via source 12 (partial), Sec. 1 paragraph "This spectral degeneration
  is well understood at leading order". Fetch attempts: OpenAlex lists a bronze OA copy on Project
  Euclid; the request returned an Incapsula bot-protection HTML page (not cached); J-STAGE URLs 404.
- **Published**: Crossref `10.2969/jmsj/04520339`: S. Jimbo, *J. Math. Soc. Japan* 45 (1993), no. 2,
  339–356 (agrees with source 12's reference [17]).
- **Characterisation (source 12's, unverified)**: with Arrieta (source 8), identifies the limiting
  Neumann spectrum of a dumbbell and the leading behaviour of eigenfunctions as the neck collapses.
- **Bibitem**:
  `\bibitem{jimbo} S. Jimbo, Perturbation formula of eigenvalues in a singularly perturbed domain, \emph{J. Math. Soc. Japan} 45 (1993), no.~2, 339--356, \href{https://doi.org/10.2969/jmsj/04520339}{doi:10.2969/jmsj/04520339}.`

### 7. Jimbo, Morita — several thin channels

- **Read depth**: secondary only, via source 12 (partial), Sec. 1 paragraph on chain domains (text
  around reference [18]). OpenAlex `oa_status: closed`; not fetched.
- **Published**: Crossref `10.1080/03605309208820852`: S. Jimbo, Y. Morita, Remarks on the behavior of
  certain eigenvalues on a singularly perturbed domain with several thin channels, *Comm. Partial
  Differential Equations* 17 (1992), no. 3–4. **Page conflict**: Crossref and OpenAlex give 189–226;
  source 12's reference [18] gives 523–552. Unresolved (publisher page not reachable). Crossref's
  record also swaps given/family names, so it is not clean. Recommend omitting pages in the
  bibitem until a page image is seen.
- **Characterisation (source 12's, unverified)**: for M subdomains joined by thin necks, the first M
  Neumann eigenvalues converge to zero at rates determined by a weighted graph Laplacian whose
  weights reflect neck and subdomain geometry, and the graph eigenvectors give the limiting constant
  values of the eigenfunctions on the subdomains.
- **Relation**: background; the deterministic spectral counterpart of "volume of the bulbs over
  conductance of the channels", on a graph. Closest in spirit to Hsu (prescribed geometry).
  (Auditor's inference.)
- **Bibitem**:
  `\bibitem{jimbomorita} S. Jimbo, Y. Morita, Remarks on the behavior of certain eigenvalues on a singularly perturbed domain with several thin channels, \emph{Comm. Partial Differential Equations} 17 (1992), no.~3--4, \href{https://doi.org/10.1080/03605309208820852}{doi:10.1080/03605309208820852}.`

### 8. Arrieta — Rates of eigenvalues on a dumbbell domain. Simple eigenvalue case

- **Read depth**: secondary only, via source 12 (partial), Sec. 1 and the opening of its Sec. 2
  ("We begin with Arrieta's estimates [1]"). AMS PDF request returned 403.
- **Published**: Crossref `10.1090/S0002-9947-1995-1297521-1`: J. M. Arrieta, *Trans. Amer. Math. Soc.*
  347 (1995), no. 9, 3503–3531 (agrees with source 12's reference [1]; a JSTOR DOI
  `10.2307/2155021` also exists).
- **Characterisation (source 12's, unverified)**: leading-order behaviour of dumbbell eigenvalues and
  eigenfunctions (end-domain modes converge to end-domain eigenfunctions).
- **Bibitem**:
  `\bibitem{arrieta} J. M. Arrieta, Rates of eigenvalues on a dumbbell domain. Simple eigenvalue case, \emph{Trans. Amer. Math. Soc.} 347 (1995), no.~9, 3503--3531, \href{https://doi.org/10.1090/S0002-9947-1995-1297521-1}{doi:10.1090/S0002-9947-1995-1297521-1}.`

### 9. Landim — Metastable Markov chains (survey)

- **Key**: `arXiv:1807.04144` · sha256 `ba848ed2c3cf2be693e6ff42b6870947e618016bcac82bb47dd9bdc299c399a9`
  (80 pp.).
- **Read depth**: partial. Version: arXiv v1 (11 Jul 2018). Read: abstract, table of contents,
  opening of Sec. 1 (random walk on four cubes glued at corners), Remark 5.5 (entropic
  metastability needs the approach of Secs. 8–9), header of Sec. 9.2 "The resolvent equation"
  and Theorem 9.3 header.
- **Published**: Crossref `10.1214/18-PS310`: *Probab. Surveys* 16 (2019), 143–227. Published version
  not read.
- **Content**: survey of the martingale approach (trace process, local ergodicity, coarse-grained jump
  rates, Poisson and resolvent equations, potential theory, examples). Sec. 1's motivating example
  is an entropy-driven, barrierless metastable random walk (auditor's reading of Sec. 1 and
  Remark 5.5).
- **Relation**: survey; fits the referee's request for readers from the oscillator side.
- **Bibitem**:
  `\bibitem{landimsurvey} C. Landim, Metastable Markov chains, \emph{Probab. Surv.} 16 (2019), 143--227, \href{https://doi.org/10.1214/18-PS310}{doi:10.1214/18-PS310}, \url{https://arxiv.org/abs/1807.04144}.`

### 10. Peletier, Savaré, Veneroni — Chemical reactions as Γ-limit of diffusion

- **Read depth**: abstract/metadata only (Crossref record `10.1137/110858781`): *SIAM Rev.* 54 (2012),
  no. 2, 327–352. Not read; not recommended for citation unless read (likely the SIGEST version of
  source 1 — unverified inference from the title).

### 11. Bovier, den Hollander — Metastability: A Potential-Theoretic Approach

- **Read depth**: abstract/metadata only (Crossref `10.1007/978-3-319-24777-9`): Springer, Grundlehren
  der mathematischen Wissenschaften, 2015; ISBN 978-3-319-24775-5. Series volume number not in the
  Crossref record; omit it. Not reachable as text. If cited, cite as a book without pinpoint:
  `\bibitem{bovierdenhollander} A. Bovier, F. den Hollander, \emph{Metastability: A Potential-Theoretic Approach}, Grundlehren der mathematischen Wissenschaften, Springer, Cham, 2015, \href{https://doi.org/10.1007/978-3-319-24777-9}{doi:10.1007/978-3-319-24777-9}.`
  (Place "Cham" is from the publisher name "Springer International Publishing"; drop it if unwanted.)
  Recommendation: prefer source 9, which was read.

### 12. Beck, Canzani, Marzuola — Eigenfunction asymptotics and nodal domain estimates for dumbbell domains (secondary for 6–8)

- **Key**: `arXiv:2609.31856` · sha256 `49053433d71dfa38d93c0bb4f88ba74a4c1550a54b91f2530649305493595b08`
  (39 pp.).
- **Read depth**: partial. Version: arXiv v1 (dated 29 Sep 2026). Read: Sec. 1 to Definition 1.1; the
  chain-domain paragraph citing [18]; opening of Sec. 2; reference entries [1], [17], [18].
- Used only as the secondary for sources 6–8; not proposed for citation.

### 13. Michel, Zworski — A semiclassical approach to the Kramers–Smoluchowski equation

- **Read depth**: abstract/metadata only (arXiv API: `arXiv:1703.07460`, v2, no `journal_ref`), plus
  source 5's remark that it reaches a similar result. Not proposed; optional if the paragraph is
  meant to list all routes to the Seo–Tabrizian limit (publication data would need verifying first).

### 14–16. Other dumbbell items screened by metadata

- 14: Jimbo, J. Differential Equations 77 (1989), no. 2, 322–350, `10.1016/0022-0396(89)90147-2`
  (Crossref); abstract/metadata only (Elsevier and CORE requests returned 403).
- 15: Arrieta, Hale, Han, J. Differential Equations 91 (1991), no. 1, 24–52,
  `10.1016/0022-0396(91)90130-2` (Crossref); abstract/metadata only.
- 16: Arrieta, J. Differential Equations 118 (1995), no. 1, 54–103, `10.1006/jdeq.1995.1067`
  (Crossref); abstract/metadata only.
None of 14–16 is proposed; Jimbo–Morita (7) plus one of Jimbo (6) / Arrieta (8) suffices.

## Proposed placement and wording (all in `body.tex`, Related work, line 46)

Wording follows `papers/style-guide.md` § "Literature, novelty, and tone": neighbours at their
strongest accurate level, one sentence each, no manufactured contrast.

1. **Survey**, in the sentence "Metastability has been characterized through capacities~\cite{bovier,
   beltranlandim} and, for Markov chains, through the resolvent equation~\cite{lms}": append
   "; see~\cite{landimsurvey} for a survey of the martingale approach, including the resolvent
   equation~\cite[Sec.~9]{landimsurvey}".
2. **PDE predecessors**, new sentence immediately after the Landim–Lee–Seo sentence and before
   "Section~\ref{sec:poincare} follows the resolvent route":
   > On the partial-differential-equation side, the high-activation-energy limit of the
   > Kramers--Smoluchowski equation, a reversible diffusion concentrating on two wells and converging
   > to a two-state reaction, was proved by $\Gamma$-convergence of the Dirichlet forms on the
   > $\varepsilon$-dependent weighted spaces, the varying-space form of resolvent convergence
   > \cite[Thms.~1 and~4]{psv}, then through the Wasserstein gradient structure~\cite{ampsv},
   > \cite[Thm.~1.1]{herrmannniethammer}, and by a test-function and capacity argument~\cite{evanstabrizian},
   > extended to several wells of equal depth with Morse saddles~\cite[Thm.~2.1]{seotabrizian}; like
   > Theorem~\ref{thm:markov}, these are weak or $L^2$ convergence results from well-prepared data.
   Then the existing "Section~\ref{sec:poincare} follows the resolvent route at quartic junctions with
   no energy barrier" sentence carries the contrast once (barrier vs none) without further text.
3. **Dumbbells**, in the "Barrierless switching on a graph" paragraph, after the Hsu sentence:
   > Deterministically, for domains joined by thin channels the lowest Neumann eigenvalues tend to zero
   > at rates given by a weighted graph Laplacian built from the channel conductances and the volumes
   > of the pieces~\cite{jimbomorita}, refining the dumbbell analysis of~\cite{jimbo,arrieta}.
   Caveat: this characterisation is secondary only (source 12); verify against Jimbo–Morita before
   release, or soften to "Neumann eigenvalues of dumbbell domains and of domains joined by several
   thin channels have been analysed in detail~\cite{jimbo,jimbomorita,arrieta}". The soft form rests
   only on titles and the secondary's attribution and is safe as is.
4. Bovier–den Hollander and Michel–Zworski: not proposed.

Net new bibitems: 9 if items 1–3 are adopted (`landimsurvey`, `psv`, `ampsv`, `herrmannniethammer`,
`evanstabrizian`, `seotabrizian`, `jimbomorita`, `jimbo`, `arrieta`).

## Claim-ledger impact (`papers/conference-noise-metastability/claim-ledger.md`)

No novelty verdict changes. Neither recommendation below is applied; changing a ledger row is
Tavis's decision.

- **`thm:markov` row** (novelty: "Rigorous finite-dimensional Markov-chain convergence for the
  barrierless order-10 conference diffusion. Framework is Kuwae–Shioya …; the contribution is
  verifying both Mosco halves at quartic junctions."). Peletier–Savaré–Veneroni (source 1) is a
  direct precedent of *proving a diffusion-to-jump-process limit by Γ/Mosco convergence of Dirichlet
  forms on varying weighted spaces*. Recommend adding to the framework sentence: "the same route was
  used for the two-well Kramers–Smoluchowski limit with a barrier (Peletier–Savaré–Veneroni 2010,
  Thms 1, 4; arXiv:0912.5077v1 partial, sha256 `3cace91c…`)". The claim "barrierless … at quartic
  junctions" stands.
- **`thm:time` row** (prior: "Barrierless entropic metastability on graphs is prior: Hsu …").
  Recommend adding Jimbo–Morita as the deterministic spectral analogue (rates from a weighted graph
  Laplacian of thin channels, prescribed geometry), read depth secondary only via arXiv:2609.31856.
  The polynomial `ε^{-3/2}` prefactor claim is unaffected: all Kramers–Smoluchowski sources (1–5) are
  exponential-timescale barrier results.
- Surfaces repeating these rows (manuscript Related work, any results snapshot / public summary):
  none needs a change from this report, since no verdict changes.

## Coverage statement

- Searched and found: all six requested items (with corrections above).
- Could not access (licenses nothing; carried forward): Evans–Tabrizian full text (closed); Jimbo
  1989, Jimbo 1993, Jimbo–Morita 1992, Arrieta 1995 full texts (publisher bot walls / closed);
  Bovier–den Hollander (book); Project Euclid bronze copy of Jimbo 1993 (Incapsula).
- Open discrepancy: Jimbo–Morita page range (Crossref/OpenAlex 189–226 vs secondary 523–552).
- Queries used: arXiv API `au:Peletier AND au:Savare AND au:Veneroni`, `au:Herrmann AND au:Niethammer`,
  `au:Tabrizian`, `au:Tabrizian AND ti:Kramers`, `au:Seo AND au:Tabrizian`, `au:Arnrich AND au:Mielke`,
  `ti:Kramers AND ti:Smoluchowski`, `ti:metastable AND ti:Markov AND ti:chains AND au:Landim`,
  `ti:dumbbell AND abs:Neumann AND abs:eigenvalue`, `abs:dumbbell AND abs:Jimbo` (empty, valid feed);
  Crossref `query.bibliographic` with title + authors, top hit checked against title and surnames.
- Cache additions (2026-12-10): `arXiv:0912.5077`, `arXiv:1102.1202`, `arXiv:1008.3658`,
  `arXiv:1808.09108`, `arXiv:1807.04144`, `arXiv:2609.31856`. No non-PDF bytes were cached.
