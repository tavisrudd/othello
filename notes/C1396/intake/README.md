# Conference networks — consolidated research dossier

**Release 2026-12-08 · corrected reading editions and immutable provenance**

This archive consolidates the five research packets, the four-page visual proof, the literature and red-team audits, all delivered verification programs and outputs, and additional recoverable working scripts. It is a research dossier, not a single paper or an independently refereed result. The four early manuscripts have been editorially updated to reflect the subsequent results and the priority findings; the final noise manuscript and visual proof are carried forward unchanged. Original delivered archives and standalone PDFs remain intact, so every historical source-line citation and audit hash remains meaningful.

## Start here

1. [Overview (PDF)](00_overview/overview.pdf) — the mathematical narrative and publication strategy in three pages.
2. [Visual proof](02_visual_proof/noise_visual_proof.pdf) — a four-page explanation of the flat energy landscape, singular thermal volume, and resistance law.
3. [Noise chooses six states](01_noise_chooses_six_states/main.pdf) — the current lead paper, with the exact stochastic asymptotics.
4. [Disposition](DISPOSITION.md) — what to retain, publish, attribute, defer, or still prove, including the precise restrictions on the hitting-time result.
5. [Contents](CONTENTS.md) — map of all papers, source code, certificates, audits and original versions.
6. [Consolidated claim ledger](MASTER_CLAIM_LEDGER.tsv) — claim-level mathematical and priority assessments, with original TeX locators and dispositions.
7. [Revision history](CHANGES.md) — what was corrected and how to inspect the changes.

## Central mathematical story

The real signed conference condition `C²=(n−1)I` creates sharply different energy landscapes at two low orders. At order six, exact algebraic enumeration and invariant flows produce a dodecahedral transition graph with 20 isolated minima and 30 index-one saddles. At order ten, the rook-graph eigenspace geometry produces fifteen circles of ground states joining six binary configurations; their union is a doubled complete graph on six vertices. A cut's normalized exchange spectrum gives the exact transverse Hessian along a binary spectral ground-state circle. This creates an optical-to-dynamical bridge.

The noise paper exploits the order-ten junctions. In the nine-dimensional rotation quotient, five quadratic and four quartic directions give a mass scale of ε^(7/2) per junction, whereas fixed compact regular arcs have mass O(ε^4). The Gibbs probability selects the six binary configurations. The two-sided capacity proof identifies edge conductances on the doubled K6, giving an ε^(−3/2) mean transition time **for the specified capacitary initial law, first at fixed small balls and then as their radii shrink**. Unlike the order-six Arrhenius mechanism, this bottleneck is entropic rather than energetic. The full process convergence to a six-state chain is still open.

## Integrity and reproduction

`SHA256SUMS` covers every file in this release except itself. From the extracted bundle, run `python 07_reproducibility/reproduce.py verify`. See [reproduction guide](07_reproducibility/README.md) for exact checks, PDF rebuilds and optional experiments. Historical execution records are kept distinct from this consolidation's build and replay records. The numerical scripts are illustrative, not substitutes for the analytic proofs. No Lean project or formal proof-assistant certificate was produced.

## Editorial and evidence policy

The master ledger distinguishes proofs written in the drafts, exact finite certificates, numerical observations, reported external claims and open conjectures. The red-team audit was internal; it did not read every cited paper in full. The later noise-specific audit has its own read-depth ledger. No new web searches were undertaken merely to consolidate this dossier. The original public repositories were context, not fully mirrored or independently refereed; their URLs and the historical source-reading records are retained. Detailed autumn AI-assisted claims are conjectural historical context, not dependencies. No authorship, priority, submission or contact with Steven Strogatz is implied.
