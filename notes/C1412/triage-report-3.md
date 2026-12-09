# C1412 — triage of the third cold referee read (2026-12-09)

Report: `notes/C1412/cold-referee-report-3.md` (fresh Fable agent, with §7 style-guide
conformance). Recommendation: **minor revision**. No error invalidates any theorem. The exponents
specialize correctly. All eight steps of `thm:general-markov` were checked by hand; the referee
calls the fixed-δ argument the best idea in the proof.

Fixed before the v0.11.0 export:
- `thm:general` role paragraph: says why "edges join distinct vertices" is used (the
  hitting-time sum is over arcs leaving P_i; a loop carries no flux).
- `thm:general` Step 2: the shell estimate is now self-contained (fast factor bounded; soft Gaussian
  tube around 𝓛 via Step 1), instead of citing Step 3, which did not cover it.
- `thm:markov` now uses the δ₀ of `thm:general-markov` (single δ₀); digest refreshed after review.

Remaining in C1412 (priority order):
1. Introduction architecture (style guide, default opening sequence): state the main results
   precisely on page 1–2, then a key-idea paragraph, a proof strategy and literature. The current
   intro is one long paragraph with no theorem.
2. Capacity in dimension N: state and prove it once (the referee notes `lem:tube-limit` and
   `lem:profile`(ii) already give a rigorous proof); prove balls are plateau sets; make the δ₁
   condition precise; N_i disjoint from the profile tubes; justify the tubular Gaussian integration.
3. Positioning against Landim–Marcondes–Seo and Hsu in Section 8; restate the remark after
   `thm:general-markov` at the strength part (i) implies; separate the text proof from computation
   in `thm:six-census`.
4. Notation reuse (δ₀ as a constant and as a Dirac mass, κ, N, τ, a); near-synonyms
   (vertex / junction / valley / binary state); semantic labels in place of `eq:s8-*`; toolchain
   versions and an artifact archive in the verification section; a one-sentence mention of the Lean
   formalization in the rendered text.
5. **For Tavis:** the referee and the style guide both flag the second sentence of the
   Acknowledgments ("The mathematical question answered here was not among the questions posed at
   the outset.") as process narration, and the administrative ending. The Acknowledgments are the
   author's words, so I left them unedited; your call.

## Round-3 fixes applied (2026-12-09, after v0.11.0)

1. Introduction restructured per the style guide's default opening sequence: main results (A)–(F)
   stated with theorem pointers, a key-idea paragraph, a strategy of proof naming the difficulty,
   related work split by topic, explicit positioning against Landim–Marcondes–Seo and Hsu, then the
   six-versus-ten arithmetic and a roadmap. The abstract's general-theorem sentence now includes the
   Markov-chain limit (main.tex, main_illustrated.tex, README lede, summary ABSTRACTS.md).
2. Capacity: δ₁ made precise; balls proved to be plateau sets (ρ² = ηδ); 𝒩_i disjoint from the
   profile tubes; tubular Gaussian integration justified by dominated convergence with U ≥ c|y|²;
   a general-N pointer to `lem:tube-limit` and `lem:profile`.
3. Census proof opens with a "Division of labour" paragraph listing the four computational inputs.
4. Notation: the Dirac-mass δ₀ is replaced by words; N_i becomes 𝒩_i; κ in the appendix is
   disambiguated from Section 9's κ; the vertex/junction/valley vocabulary is fixed in one
   sentence. Labels: `eq:s8-*` → `eq:junction-*` (paper and claim map); label-only digests refreshed.
   Not done: τ (arc parameter vs hitting time) and a (cos α in Section 9) remain overloaded.
5. Verification section: Python ≥ 3.11 and SymPy 1.14.0, the pinned Nix TeX toolchain, the concept
   DOI archive, and one sentence on Lean coverage (complete: `thm:graph`; fragments: `lem:comparison`,
   `thm:bridge`, `thm:time`, `thm:markov`, `thm:six-census`).
6. The remark after `thm:general-markov` now says correctly that part (i) is stronger than the
   Step 5 bound.
7. README: method items 3–5 and the verification row are updated (plateau sets, general-d Markov,
   Appendix A lemmas, census moved to Appendix B).
Acknowledgments left unedited (Tavis).
