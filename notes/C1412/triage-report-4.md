# C1412 — triage of the fourth cold referee read (2026-12-09)

Report: `notes/C1412/cold-referee-report-4.md` (fresh Fable agent, with the style-guide section).
Recommendation: **minor revision**. No mathematical error; all twelve appendix lemmas were checked
line by line, plus numerical spot checks.

Fixed before v0.12.0:
- (F) now cites `eq:sixgap`. The census-based non sequitur in Section 9 is repaired (absence of
  higher minima comes from `thm:six-census`). The census proof's evidence pointer now names the
  bundle file in prose.
- (C) now says conductances are truncated at δ and tend to full-arc conductances as δ → 0.
  A paragraph reconciles `thm:time` (truncated g_{e,δ,V}, hitting-time observable) with
  `thm:markov` (full g_{e,V}, δ-independent occupation limit); they differ by O(δ⁴).
- `thm:poincare` test function f → ψ (fast dimension is f); digest refreshed after review.
- The appendix opening now points to `thm:general-markov` (was `thm:markov`).
- The companion paper is named by title at first mention. "Load-bearing" (an architectural metaphor)
  is replaced. The Lean sentence now states the axioms (propext, Quot.sound, Classical.choice; no
  admitted declarations; per `lean/verification/expected_axioms.txt`).

Deferred (C1412 remainder):
- Notation: y, κ, α/β, τ, h overloads; δ₁ alongside δ₀; δ₀ forward-defined in
  `thm:general-markov`; "horn" used before it is defined; circular pointers between `thm:cap` and the
  appendix lemmas; the redundant second clause of (P2).
- A numbered statement for the order-six Arrhenius law (currently `eq:sixgap` in prose).
- Literature (unverified, from memory): singular-Laplace / RLCT asymptotics for the Gamma law
  (coordinate with C1404), diffusion versions of the resolvent approach, Fick–Jacobs entropic
  barriers.
- Style: tables; Lean mention in the introduction.
