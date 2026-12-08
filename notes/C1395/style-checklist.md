# Style-Guide Checklist — `conference-noise-metastability` (C1395)

Item-by-item check of `papers/conference-noise-metastability/main.tex` and
`papers/conference-noise-metastability/README.md` against `papers/style-guide.md`
(revision `d9f31651a`, 2026-12-08):

| `papers/style-guide.md` section | Status | Verification notes |
|---|---|---|
| Stylistic model & governing principles | PASS | Leads directly with the conference-matrix model, main theorems, and exact mechanisms; calm tone, no advertising ("remarkable", "surprising", "pivotal", "delve"). |
| Layered exposition & two-track architecture | PASS | Concrete $n=10$ mechanism (§§2–6) precedes general local criterion (§7), local mixing & Markov limit (§8), $n=6$ Arrhenius contrast (§9 & Appendix A), and verification boundary. |
| Introductions & abstracts | PASS | Abstract opens with "We prove"; states object, principal theorems (`thm:graph`, `thm:mass`, `thm:cap`, `thm:time`, `thm:poincare`, `thm:markov`, `thm:general`), mechanism, and boundaries. README lede matches abstract in substance. |
| Programme papers | PASS | Standalone title page (`Noise Chooses Six States: Barrierless Metastability in a Conference Network`); no ordinal programme banners or internal packet labels. |
| README math | PASS | Checked for GitHub rendering: standard Unicode (`ε`, `ℚ`, `ℝ`, `π`, `√30`, `Bézout`), braced multi-token subscripts/superscripts, no `\operatorname` or custom macros. |
| README DOI & citation hygiene | PASS | Pre-deposit Citation section names `tavisrudd/conference-noise-metastability`; no stale version DOI badge or pre-deposit disclaimer. |
| Theorem & proof architecture | PASS | Stable semantic `\label`s (`thm:graph`, `thm:bridge`, `lem:comparison`, `thm:mass`, `thm:cap`, `thm:time`, `thm:general`, `thm:poincare`, `thm:markov`, `thm:six-census`) and `\eqref`s throughout; no hard-coded `\tag` numbers; proofs uninterrupted by hashes/filenames. |
| Computational & formal evidence | PASS | Dedicated `Computational verification` section + `verification/EVIDENCE.md` distinguish human proofs, exact SymPy certificates, independent stdlib rational replays, and non-load-bearing numerical diagnostics. |
| AI assistance disclosure (mandatory) | PASS | Unnumbered `\section*{AI assistance disclosure}` in `main.tex` (before bibliography) and `## AI assistance` in `README.md` diff-verified character-for-character verbatim against `papers/conference-cut-spectra/` and `papers/sym5-griffiths-density/`. |
| No process details | PASS | Process-word grep (`reviewer|referee|red team|forecast|registered|fixed before|\bdraft\b|Packet [IVX]`) returns **CLEAN** across `main.tex`, `README.md`, and `visual_proof/`; `export-paper-repos.py audit` returns `findings=0`. |
| Literature, novelty & tone | PASS | Classical precedents (Villain, Henley, Moessner–Chalker, BEGK, Halmos, Michel) attributed accurately; single-home novelty rows in `claim-ledger.md` backed by `notes/C1395/literature-audit.md`; permanent Zenodo DOI `10.5281/zenodo.21766747` for `conference-cut-spectra`. |
| Terminology & notation | PASS | Title Case title; `December 2026` month-year date; `\dvol` separated from perturbing potential $V$; $\Delta E$ separated from Witten Laplacian $\Delta_{\phi,h}^{(0)}$; `G(10,2)` defined on first use. |
| Figures, tables & exact data | PASS | Cover comparison (`landscapes.pdf`) and Figure 1 (`tube.pdf`, referenced in §3) have clear mathematical captions stating exact scopes. |
| Conclusions & open problems | PASS | Ends mathematically (§10 Open problems: Skorokhod tightness + deterministic starts, and nonground-trap exclusion for spectral lower bound), followed by self-contained Appendix A, Computational verification, AI disclosure, and Bibliography. |
| Revision & review protocol | PASS | Three independent isolated cold referee reports (`referee-cold-1.md`, `referee-cold-2.md`, `referee-cold-3.md`) completed and all major/minor findings resolved across Sections 1–10 and Appendix A. |
