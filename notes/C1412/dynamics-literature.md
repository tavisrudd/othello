# C1412 dynamics literature verification (conference-noise-metastability)

Date: 2026-12-09. Scope: bounded verification of a supplied candidate list for
`papers/conference-noise-metastability`; no open-ended search, no novelty verdict.

## Summary

- Candidates checked: 11 records (Daido x2, van Hemmen–Wreszinski, Wiley–Strogatz–Girvan, Taylor,
  Ling–Xu–Bandeira, Kassabov–Strogatz–Townsend, Zwanzig, Reguera–Rubí, Hong–Strogatz x2). All 11
  exist; metadata from Crossref (DOI records) and, where present, the arXiv API.
- Read at full text: **0**. Partial text read: 5 (arXiv PDFs, cached). Abstract only: 3 (Daido PRL,
  Daido PTP, Wiley et al.). Metadata only: 2 (van Hemmen–Wreszinski; Zwanzig, whose content is known
  here only through Reguera–Rubí Sec. 3.2). The Hong–Strogatz PRL is metadata only (the PRE
  companion was read instead).
- Could not access (paywall/redirect, not "not found"): van Hemmen–Wreszinski (Springer auth
  redirect; Semantic Scholar abstract elided), Zwanzig (ACS 403; abstract elided), Wiley et al. full
  text (AIP redirect; abstract obtained from Crossref).
- Nothing in the list was "not found". Bibliographic details below are copied from consulted
  metadata; relation sentences are my reading, and those resting on title/abstract only are marked
  *(inference)*.
- The existing bibliography already cites Abdalla–Bandeira–Kassabov–Souza–Strogatz–Townsend
  (`strogatz`), so the dense-network items below would sit beside it.

## Cache

Cached with `litcache.py add` (PDF magic checked; pdftotext extraction stored):

| Key                     | SHA-256                                                            |
|-------------------------|--------------------------------------------------------------------|
| arXiv:1109.4451         | 7ae8492cdfb06834c97d7418806699781ec0826154149a487e81b1ac92322af8   |
| arXiv:1809.11083        | e9545189087e353b84932d5c06dac282bf2ad576b4e55d388af83f1f53fad1bd   |
| arXiv:2105.11406        | cb25a266410f4be91663f2ba0e515164fb55e1c3170a83bd5b8984cbfad9223d   |
| arXiv:1108.6117         | 1c9620a380162d7cf754a5a4f83f4359159587f48e885ad130f5aa3e1ecae4e6   |
| arXiv:cond-mat/0110442  | f9803a1373646411710df94ef320555033d5f51fe6c9c0f7d81f3845c87ad26d   |

## Recommended (verified, relevant)

### 1. Zwanzig 1992 (Fick–Jacobs reduction) — Section 6, and Section 5 near the arc conductances
Read depth: metadata only (Crossref); content via Reguera–Rubí Sec. 3.2 (read).
```
\bibitem{zwanzig} R. Zwanzig, Diffusion past an entropy barrier, \emph{J. Phys. Chem.} 96 (1992), 3926--3930, \href{https://doi.org/10.1021/j100189a004}{doi:10.1021/j100189a004}.
```
Relation: Zwanzig reduces a diffusion in a potential to one coordinate by integrating out transverse
directions, giving an effective free energy $F(x)=-kT\ln\int e^{-\beta U}\,dy$ (per Reguera–Rubí
eqs. (22)–(24)); the paper's arc conductance $g_e=(\int e^{V}/w_e\,ds)^{-1}$ is the reciprocal
integral of $e^{\beta F}$ for exactly this kind of transverse weight *(inference: assumes $w_e$ is the
transverse Gaussian partition function, as the $\sqrt{\det H_\perp}$ formula suggests)*.

### 2. Reguera–Rubí 2001 — Section 6 (entropic discussion)
Read depth: partial (abstract, Secs. 3.1 Fick–Jacobs, 3.2 Zwanzig's derivation). Cache arXiv:cond-mat/0110442.
```
\bibitem{reguerarubi} D. Reguera, J. M. Rub\'{\i}, Kinetic equations for diffusion in the presence of entropic barriers, \emph{Phys. Rev. E} 64 (2001), 061106, \href{https://doi.org/10.1103/PhysRevE.64.061106}{doi:10.1103/PhysRevE.64.061106}.
```
Relation: it frames narrow-geometry diffusion as motion in an entropic free-energy landscape
(Fick–Jacobs), which is the physics language for the paper's statement that narrow barrierless arcs
act as resistors and wide quartic junctions act as entropic traps; the paper adds rigorous
capacities and a junction (vertex) analysis that the Fick–Jacobs channel picture does not address.

### 3. Taylor 2012 — introduction, related work
Read depth: partial (abstract, Sec. 1, Theorems 4.1–4.2 statements, Sec. 4.3 comparison with Wiley et al.). Cache arXiv:1109.4451.
```
\bibitem{taylor} R. Taylor, There is no non-zero stable fixed point for dense networks in the homogeneous Kuramoto model, \emph{J. Phys. A: Math. Theor.} 45 (2012), 055102, \href{https://doi.org/10.1088/1751-8113/45/5/055102}{doi:10.1088/1751-8113/45/5/055102}.
```
Relation: for unsigned networks with degrees at least $0.9395(n-1)$ the only stable equilibrium is
the synchronous one; the conference coupling is complete but signed, so the theorem does not apply,
and the minimizing set becomes a degenerate graph instead of a point.

### 4. Ling–Xu–Bandeira 2019 — introduction, related work (and the open problem on nonground minima)
Read depth: partial (abstract, Sec. 1, Sec. 2 Hessian/local-minimum condition, density-threshold statements). Cache arXiv:1809.11083.
```
\bibitem{lingxubandeira} S. Ling, R. Xu, A. S. Bandeira, On the landscape of synchronization networks: a perspective from nonconvex optimization, \emph{SIAM J. Optim.} 29 (2019), 1879--1907, \href{https://doi.org/10.1137/18M1217644}{doi:10.1137/18M1217644}.
```
Relation: it studies the same energy $\tfrac12\sum a_{ij}(1-\cos(\theta_i-\theta_j))$ as a nonconvex
landscape and proves no spurious local minima for $a_{ij}\ge0$ on dense graphs (degree
$\gtrsim0.7929(n-1)$); this is the natural reference for the paper's open question whether the
signed order-ten energy has higher-energy local minima, where nonnegativity fails.

### 5. Kassabov–Strogatz–Townsend 2021 — introduction, same sentence as Taylor
Read depth: partial (abstract, introduction page). Cache arXiv:2105.11406.
```
\bibitem{kst} M. Kassabov, S. H. Strogatz, A. Townsend, Sufficiently dense Kuramoto networks are globally synchronizing, \emph{Chaos} 31 (2021), 073135, \href{https://doi.org/10.1063/5.0057659}{doi:10.1063/5.0057659}.
```
Relation: it sharpens the density threshold to $\mu_c\le0.75$ for unit nonnegative coupling, so
together with Taylor and the already cited expander result it fixes what "unsigned and dense" buys,
which the signed conference model does not have. Optional if space is tight (Taylor + Ling suffice).

### 6. Wiley–Strogatz–Girvan 2006 — introduction, related work
Read depth: abstract only (Crossref abstract); secondary description in Taylor Sec. 4.3.
```
\bibitem{wiley} D. A. Wiley, S. H. Strogatz, M. Girvan, The size of the sync basin, \emph{Chaos} 16 (2006), 015103, \href{https://doi.org/10.1063/1.2165594}{doi:10.1063/1.2165594}.
```
Relation: on $k$-nearest-neighbour rings, isolated stable twisted states compete with sync for basin
volume below $k/n\approx0.34$; there the competition is between isolated attractors of the noiseless
flow, whereas in the paper noise selects among points of one connected zero-energy set
*(inference beyond the abstract: none needed for this contrast)*.

### 7. Hong–Strogatz 2011 (PRE, identical frequencies) — introduction, one clause, as contrast
Read depth: partial (abstract, Sec. I incl. model and asymmetry discussion). Cache arXiv:1108.6117.
```
\bibitem{hongstrogatz} H. Hong, S. H. Strogatz, Conformists and contrarians in a Kuramoto model with identical natural frequencies, \emph{Phys. Rev. E} 84 (2011), 046202, \href{https://doi.org/10.1103/PhysRevE.84.046202}{doi:10.1103/PhysRevE.84.046202}.
```
Relation: mixed-sign coupling there is attached to the receiving oscillator, hence asymmetric, and the
authors state the model is non-variational with no energy function; the symmetric conference coupling
is a gradient flow, which is what makes a reversible measure and capacities available.
PRL companion (metadata only): *Phys. Rev. Lett.* 106 (2011), 054102, doi:10.1103/PhysRevLett.106.054102
(heterogeneous frequencies, so the PRE is the closer contrast).

### 8. Daido 1992 (PRL, frustrated couplings) — introduction, optional
Read depth: abstract only (APS landing page).
```
\bibitem{daido} H. Daido, Quasientrainment and slow relaxation in a population of oscillators with random and frustrated interactions, \emph{Phys. Rev. Lett.} 68 (1992), 1073--1076, \href{https://doi.org/10.1103/PhysRevLett.68.1073}{doi:10.1103/PhysRevLett.68.1073}.
```
Relation: an early numerical report that random frustrated (mixed-sign) couplings in large
oscillator populations give a glassy quasientrained state with algebraic relaxation; the paper is a
finite, deterministic-coupling, noise-driven case with a proved polynomial timescale
*(inference: whether Daido's couplings are symmetric was not checked beyond the abstract)*.

## Verified but not recommended

- H. Daido, Order function and macroscopic mutual entrainment in uniformly coupled limit-cycle
  oscillators, *Prog. Theor. Phys.* 88 (1992), 1213–1218, doi:10.1143/ptp/88.6.1213. Read depth:
  abstract summary (OUP landing page). Uniform coupling and an order-function bifurcation theory of
  entrainment onset; no frustration or signed coupling in the abstract, so not relevant here.
- J. L. van Hemmen, W. F. Wreszinski, Lyapunov function for the Kuramoto model of nonlinearly coupled
  oscillators, *J. Stat. Phys.* 72 (1993), 145–166, doi:10.1007/BF01048044. Read depth: metadata only
  (could not access). Only usable as a citation for the gradient (Lyapunov) structure of eq. (1)
  *(inference from title alone)*; the paper already cites Strogatz 2000 for that, so citing it
  needs a text check first.

## Process notes

- Sources queried: Crossref, arXiv API, Semantic Scholar (abstracts elided), publisher pages (APS, OUP
  ok; Springer, AIP, ACS refused). A guessed OUP URL gave an unrelated abstract and was discarded.

## Integration (main session)

Cited: taylor, kst, lingxubandeira, wiley, hongstrogatz (PRE 84), daido (PRL 68) in the introduction's
signed-coupling paragraph; zwanzig and reguerarubi at the entropic-trap sentence (Section 6);
taylor, lingxubandeira, kst in open problem 2. Zwanzig's read depth is **secondary only**, via
Reguera–Rubí §3.2 (read in part). The sentence cites both and claims only what Reguera–Rubí
state, plus our own structural remark (reciprocal integral). Not cited: van Hemmen–Wreszinski
(paywalled; would only back the gradient structure, already cited), Daido's 1992 PTP paper.
