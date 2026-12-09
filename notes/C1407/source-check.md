# C1407 — verification of the packet's three key (P0) sources and the attribution edits

**Date:** 2026-12-09. Of the 4 sources below, 2 were read at full text in the parts relied on.
This is attribution work, not a novelty negative, so it adds no new "no predecessor" claim.

| Source | Cache key / SHA-256 | Read depth | Finding |
|---|---|---|---|
| Moessner–Chalker, PRB 58 (1998) 12049 | `arXiv:cond-mat/9807384` / `fc64d1f115f179a9…` | partial: §IV opening, §IV A through Eq. (4.3), start of §IV B | Eq. (4.3): a subspace is selected iff ∫ v^{D−S−M−1} dv diverges, where M stiffnesses vanish as v². Confirmed. **Packet error:** the equation closes §IV A (single tetrahedron), not §IV B. |
| Holmes-Cerfon–Gortler–Brenner, PNAS 110 no. 1 (2013), DOI 10.1073/pnas.1211720110 | `arXiv:1210.5451` / `196805a2bc48d114…` | partial: transition-rate section, Eqs. (24)–(29) | Eq. (28) Q_k = ∫(h_α I)^{-1} ds along the k-th line; Eq. (29) rate = κ^{-1}(D/d²) Z₀^{-1} Σ_k Q_k^{-1}. Confirmed direct precedent. Pages E5–E14 (packet) not confirmed by Crossref; omitted from the bibliography. |
| Hsu, *Metastability of diffusion processes in narrow tubes* | `arXiv:2511.21548` / `8d2bf74d6430f649…` | partial: §1 (setup (1.1)–(1.2), Thms 1.1–1.2) | arXiv API: v1 2025-11-26, latest update 2026-11-17. Reflected BM in tubes of radius ε with vertex balls r_j(ε), r_j^d ≫ ε^{d−1}; Thm 1.2 needs a uniquely smallest r_j. Packet description confirmed. |
| Hsu, *Asymptotic analysis on narrow tubes* | `arXiv:2508.15060` / `8499649a614c178f…` | abstract/metadata only (arXiv API) | v1 2025-08-20, updated 2026-11-16; title matches. Not cited in the paper. |

## Edits made (papers/conference-noise-metastability)

- Abstract (`main.tex`, `main_illustrated.tex`) and the README lede: the general-theorem sentence
  now names the hypotheses (geodesic ground-state arcs, nondegenerate quartic junctions, d>2) and
  ties the threshold to harmonic mode counting.
- `body.tex`, intro: the Moessner–Chalker Eq. (4.3) dichotomy, the Holmes-Cerfon et al. Eqs.
  (28)–(29) network rule and Hsu Thm 1.2, plus one contrast sentence (prescribed vs emergent
  geometry).
- `sec:general` opening: the substitution D=1, S=0, M=d−1 and what the theorem adds; d=2 remark
  identified with D−S−M=0.
- Bibliography entries `holmescerfon` and `hsu`, with metadata from Crossref and the arXiv API only.
- `claim-ledger.md`: novelty column of the `thm:cap`, `thm:time` and `thm:general` rows updated.
  Confirmed by Tavis 2026-12-09.

Surfaces that repeat these verdicts: the manuscript (updated), the ledger (updated), README
(lede updated; README body not otherwise changed), the mirror `~/src/math-papers/conference-noise-metastability`
(not synced; still at `v0.8.0`), and the portfolio summary `papers/summary/ABSTRACTS.md` (abstract sentence updated; `papers/summary/README.md` carries no general-theorem or priority wording for this paper).

Validation: `nix develop . --command make verify verify-formal manuscript illustrated` passed with
exit 0. The final LaTeX passes have no warnings; both PDFs are 19 pp.
