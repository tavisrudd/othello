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

## Export (2026-12-09)

- Pre-export gates: the AI-disclosure text equals the `sym5-griffiths-density` reference (formatting
  only differs); process-word grep empty; exporter audit `findings=0`; all 13 files listed in the
  evidence manifest are tracked.
- Pinning (step 1): the mirror's prior exported-content SHA-256 `ff4c4695…` equals the packet's
  reported source digest, so the packet reviewed `v0.8.0`.
- Synced to the mirror as commit `417b1de` (public message, no internal IDs), content SHA-256
  `57ca0844c10da08357f8f9d7722878c69ffa2d2f4ddd80baac34db582eec0472`, 69 tracked files.
  In the mirror, `make check` exits 0 and the tree stays clean afterwards; both PDFs are
  byte-identical to the authority; exporter `verify` passes.
- Tagged `v0.8.1` (lightweight, local): patch release, attribution and abstract wording only, no
  theorem change.
- The mirror reflog shows `origin/main` "update by push" to `417b1de`; this session did not push.
  The tag push, GitHub release and Zenodo deposit remain Tavis's.

## Marvel–Strogatz–Kleinberg (added 2026-12-09)

| Source | Cache key / SHA-256 | Read depth | Finding |
|---|---|---|---|
| Marvel, Strogatz, Kleinberg, PRL 103 no. 19 (2009) 198701, DOI 10.1103/PhysRevLett.103.198701 | `arXiv:0906.2893` / `170857a9b30441379f15dfb8e593b06507d5f6db3097f1e4cc6e0e879b22a377` | partial: abstract, opening, Eq. (1), the Paley zero-energy jammed-state construction | Computer searches found zero-energy jammed states on 6 and 10 nodes; their positive edges were Paley(5) and Paley(9). The general construction puts every edge in (n−2)/2 balanced triangles. Not shown to be the only zero-energy jammed states, so the manuscript says "give", not "are the". |

Inference (ours, one line): for i≠j, (C²)_ij = C_ij(b_ij − u_ij), where b and u count the balanced and
unbalanced triangles on edge ij. So "every edge in equally many balanced and unbalanced triangles"
⇔ C² = (n−1)I. Their apex is negative and ours positive; switching at the apex relates the two,
and the triangle products are switching-invariant. Suggested by Astra (ChatGPT); verified here.

## Export v0.9.0 (2026-12-09)

Gates passed: the AI disclosure is identical to the reference; the process-word grep is empty;
exporter audit `findings=0`; manifest files are tracked. Synced to mirror commit `8808a9e`,
content SHA-256 `d97b8a948599e101d545bfbfef33b3c10311fd7c79a788215064e06da7687f84`. In the mirror,
`make check` exits 0 and the tree stays clean; both PDFs are byte-identical to the authority;
exporter `verify` passes. Tagged `v0.9.0` (minor bump: proof text changed). The summary mirror's
ABSTRACTS.md was copied from the authority and committed. Pushing remains Tavis's.
