# C1407 — triage of the packet's proof-polish items T1–T5 (`intake/TECHNICAL_REVIEW.md`)

**Date:** 2026-12-09. Source: `papers/conference-noise-metastability/body.tex`, §7–8. No theorem's
content changed. The statement of `thm:markov` was reworded (mode of convergence made explicit).
Its claim-map row was re-examined: it describes only limit-chain facts, and its cautions already
exclude the finite-dimensional-distribution limit. The statement digest was then refreshed with
`refresh_claim_digests.py thm:markov` (single label, after review).

| Item | Verdict | Change (by label / location) |
|---|---|---|
| T1 subsequence in resolvent proof | Accepted: exposition gap | `thm:markov` proof: the bound \|a^{ε,δ}\| ≤ ‖g‖∞/λ gives a convergent subsequence; every limit point satisfies (λM+G_δ)a = Mg + O(δ²). Coercivity λM+G_δ ≥ λ min m̃ (uniform in δ) gives limsup_ε \|a^{ε,δ} − (λM+G_δ)^{-1}Mg\| ≤ Cδ² for the whole family, then δ→0. Checked Q = −M^{-1}G_0 against `eq:chain`. |
| T2 iterated limits | Accepted (scope wording) | The final f.d.d. display and the autocorrelation remark now use lim_δ limsup_ε \|error\| = 0 (the inner limit was never shown to exist). The theorem statement says so and adds "no path-space or holding-time convergence is claimed". The optional fixed-δ strengthening was **not** attempted. |
| T3a "scales as" | Accepted | §8 opening: "spectral gap is at least of order ε/δ²" (only a lower bound is proved). |
| T3b uniform range | Accepted, with a correction to the packet | Step 2: c₀ ≤ (4R₀)^{-4} gives 2r₀ ≤ δ/2, so the core and collar fit and horns have length ≥ δ/2. The packet's c₀ ≤ (2R₀)^{-4} only gives r₀ ≤ δ/2, which is not enough for the core of radius 2r₀ plus a collar. |
| T3c `horn-deriv` in the resolvent proof | Accepted | One sentence added: Step 1 (Y-average gradient bound) followed by `eq:horn-deriv` (ω-average) gives ∫\|f̄_e'\|²ρ_e ≤ Cε^{-1}D(f) with the same weight. Scaling rechecked: (ε^{-4}δ⁴)(ε^{-1}D) = δ⁴ ε^{-5}D. |
| T3d Hardy gluing | Reviewed, no change | Step 3 already states the overlap fraction p₀ and the elementary overlap variance bound; the off-horn anchoring to the collar is explicit. |
| T3e citations | Accepted | Added `muckenhoupt` (Studia Math. 44), `bakryemery` (Sém. Probab. XIX, LNM, 1985), `holleystroock` (J. Stat. Phys. 46). Metadata from Crossref only; the LNM volume number was not confirmed, so it is omitted. Not registered as `\imports` (optional; follow-up). |
| T4 general Markov extension | Accepted as explicit substitutions | "Extends verbatim" replaced by: common d, f at all vertices; time ε^{-(d+2)/4}; valley variance Cδ²ε^{(d-2)/4}; collar error O(ε^{d/4}); ρ_e ≍ ε^{(N-1)/2} r^{-(d-1)}; horn bound Cδ^{d/2}. Each exponent was rederived from mass ε^{f/2+d/4} and Dirichlet scale ε^{(N+1)/2} (f+d = N). |
| T5 terminology | Reviewed, no change | U is the shifted energy throughout; "exact" in the abstract is attached to the leading conductance coefficient; selection is stated as a weak limit; the global spectral gap stays open (the `thm:time` ledger row). |

Ledger: the `thm:markov` conclusion column now notes the iterated-limsup sense. This is not a
novelty change.

Validation: `make verify verify-formal manuscript illustrated` exits 0 after the digest refresh;
the final LaTeX passes have no warnings.

## T7 — order-six census literature (2026-12-09)

Sources (2 of 2 read in the parts relied on):

| Source | Cache key / SHA-256 | Read depth | Finding |
|---|---|---|---|
| Mehta, Daleo, Dörfler, Hauenstein, Chaos 25 (2015) 053103 | `arXiv:1412.0666` / `447360c1b3fc…` | partial: abstract, model Eq. (1), complete-graph results section (via targeted text search) | Couplings a_ij ∈ {0,1} (unsigned) with natural frequencies; numerical homotopy counts. Does not treat signed couplings. |
| Chen, Korchevskaia, Lindberg, SIAM J. Appl. Algebra Geom. 10 (2026) 412–449 | `arXiv:2210.00784` / `6f820a5bd2a1…` | partial: §1 introduction and questions, §3 opening, §5 opening (positive-dimensional sets) | General k_ij. Generic C*-root count = adjacency-polytope volume; exceptional coefficients characterized by balanced subnetworks; positive-dimensional sets for homogeneous networks. No conference-matrix count in the parts read. |

Manuscript: one paragraph opening `app:six` cites both. It says signed conference couplings are
exceptional in their sense and that the census is an exact count, not a generic bound. Inference
(ours): positive-dimensional equilibria at order ten imply the coupling is not Bernshtein-general.
This uses their stated dichotomy (exceptional ⇒ fewer isolated roots or non-isolated
components); the converse direction "non-isolated ⇒ exceptional" is our reading of "generic =
finite, isolated count", which their §1 states. No novelty or absence claim was added to the ledger.

Open / cheap follow-up (not done): compare the paper's complex count at order six with the generic
adjacency-polytope count for K₆ from Chen et al. This needs matching formulations (common-phase
quotient, projective vs C* count). It would say whether the order-six conference coupling is
itself exceptional.

Validation: `make verify verify-formal manuscript illustrated` exits 0; the final LaTeX passes
have no warnings.

## Cold referee read (2026-12-09)

Report: `notes/C1407/cold-referee-report.md` (fresh Fable agent, no drafting context). Major
revision, expository; no false step. The read started before the social-balance sentence and the
Section 8 Kuwae–Shioya paragraph were added, though the referee's minor comment 31 shows the
paragraph was seen. Applied now: minor comments 1, 13, 20, 21, 22, 27, 29, 31, 33, 37, and major 4
in part. The `thm:general` claim row was updated to the new hypothesis wording and its digest
refreshed after review. Everything else goes to C1411.
