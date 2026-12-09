# Revision packet: Noise Chooses Six States

Prepared 2026-12-09 for the conference-noise-metastability agent team.

**Recommendation: revise attribution and scope before claiming novelty; do not withdraw the main results on the basis of this audit.** No located reference was found to directly establish the complete conference-specific result or to directly subsume the entire general quartic-junction theorem. This is not a priority clearance. In particular, the dimensional selection criterion and reciprocal-weight resistance construction have close, identifiable antecedents. Neither should be presented as a new general principle.

## Read first

| File | Purpose |
|---|---|
| `CLAIM_AUDIT.md` | Priority-sensitive assertions, disposition and concrete manuscript edits |
| `LITERATURE.md` | Source-specific comparison, primary links, unresolved priority questions |
| `patches/related-work.tex` | Proposed integration paragraphs, not an automatic patch |
| `patches/bibliography.tex` | Proposed manual bibliography entries, with verification instructions |
| `TECHNICAL_REVIEW.md` | Independent proof-exposition and scope checks |
| `FOLLOWUPS.md` | Optional four-spin benchmark and dynamical information-geometry extension |
| `AGENT_TASKS.md` | Execution plan, acceptance tests and release instructions |

## Scope and provenance

Repository: https://github.com/tavisrudd/conference-noise-metastability

Reviewed the full readable TeX manuscript (`main.tex`, `body.tex`, including the proofs and algebraic appendix), the repository overview, verification documentation and provenance via raw/web views on December 9, 2026. The reviewed source identifies the base release in its provenance as `ff4c46956330f832ef56a0cc8d3ac16e13df80c39aa0deb226836ae9df8ef5cb` (a reported source digest, not an independently checked Git commit or digest). The agent team must pin the actual checkout and match anchors against it. No local repository checkout was possible; this packet has not been applied to the repo. No new PDF was built, Lean proof rerun or source manifest regenerated. This was a targeted literature and proof-reading audit, not an exhaustive proof or priority audit.

The original December 8, 2026 release must remain intact. Add a transparent revision history. Preserve exact algebraic, conditional analytical and numerical verification boundaries; bibliography changes do not magically become new formal dependencies.

## Highest-priority fixes

1. Explicitly instantiate Moessner–Chalker's 1998 harmonic selection criterion, Eq. (4.3), for a graph junction. It gives the same dimensional threshold and marginal logarithm. Distinguish prediction from rigorous quartic regularization and the dynamical theorem.
2. Discuss the reciprocal-weight resistance network of Holmes-Cerfon, Gortler and Brenner (2013), and Hsu's narrow-tube entropic metastability (2025, revised November 2026). These are not merely generic metastability references.
3. State what the general theorem really assumes, what the rates converge to, and what the stationary finite-dimensional convergence does and does not establish. Do not claim arbitrary singular energy landscapes or path convergence.
4. Check general weighted graph-like-space resolvent theorems for possible subsumption of the abstract analytical part. Document the result, even if negative.
5. Compare the exact Kuramoto census to prior algebraic solution-counting literature. The signed conference matrix is a special nongeneric coupling, so distinguish scheme lengths, isolated torus solutions, real equilibria and positive-dimensional components.

The optional research ideas are deliberately separate from the required revision. Do not turn the revision into a broader theorem submission without independently checking their proofs.
