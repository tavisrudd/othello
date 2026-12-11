# C1412: triage of the exposition review (Strogatz-reader brief, mirror v0.16.2 / 66710a4)

Date: 2026-12-11. Source: an exposition review written for Tavis by a chat-app Opus reader
(B−, items R1–R28 plus repetition cuts and a citation check list). Scope set by Tavis: targeted
exposition tightening only; push back where a suggestion hurts clarity. Judged against
`paper-brief.md`, `spine-plan.md` revision 2 and `papers/style-guide.md`. Line numbers below are
the reviewer's (body.tex at 66710a4).

## Applied

| Item | What was done |
|------|---------------|
| R1   | Section 7 no longer verifies (P1)/(P2) inline (it duplicated `lem:general-cyl`(i)); `thm:poincare` now leads with the binary states ("and more generally under `thm:general`"). The Q/ι/π block is defined for the six binary states; `thm:general` item 3 says how to read it for a general vertex set. |
| R2   | Section 7 heuristic written for d = 4 (R^{-2}, ε^{3/2}) with one general-d parenthesis. |
| R3   | "Why arcs are resistors" paragraph moved before `thm:cap`; proof keeps citation and the g computation. |
| R4   | Roadmap sentence added to "Strategy of proof". |
| R9   | Bare all-ones J → J₉ (coupling keeps J). |
| R10  | Rectangle written with cos φ, sin φ; Moessner D, S, M described in words (two places). |
| R11  | δ₁ defined once in Section 5 (arc-length clause added); `thm:general` refers to it; `lem:ten-check` reconciliation sentence removed. |
| R12  | "restoring forces" → "restoring rates" everywhere, glossed at first use. |
| R14  | Glosses: Dirichlet form, ν_{A,B}, resolvent convergence. Finite-dimensional distributions already glossed in the Main Theorem. |
| R16  | Watanabe–Strogatz / Ott–Antonsen sentence moved (not copied) to "Relation to synchronization theory". |
| R17  | Normalization sentence after eq:sde, using J (not K; see R6). |
| R18  | Caption clause only: conditioned and unconditioned agreement share the limit. |
| R19  | Entropic paragraph says what each free-energy number compares. |
| R20  | Valley wording made precise without a new symbol. |
| R21  | All three proof clarifications in `thm:graph`. |
| R22, R23 | Prefactor and 60 = 3·20 conversions explained in place. |
| R24  | `thm:time` titled "Barrierless mean transition time"; "exact leading-order". |
| R25  | "at V = 0"; "on a first reading set V = 0". |
| R26  | Multiplicities spelled out; sentence on the second arc of each circle (conjugation). |
| R28, R27 | Abstract 3-vs-4 fix; illustrated edition now carries main.tex's abstract verbatim (removes "arbitrarily weak noise"); README and `papers/summary/ABSTRACTS.md` synced. README keeps its approved grid opening. |
| Repetition | Order-parameter paragraph trimmed; one "d > 2 a second time" cut; one higher-minima caveat cut; conclusion opening shortened (bridge sentence kept, exponent recap cut). |
| R15 (adapted) | The Kuwae–Shioya and metastability-literature paragraphs moved to the head of Appendix A (not Section 9: the brief puts method literature with the verifiers' appendices), with the duplicated Lee–Seo / Landim–Lee–Seo comparison merged. No citation dropped. |
| R13 (adapted) | No table. Main-text neighbourhoods are now balls, cylinders and overlap sets; one sentence says why cylinders and that they are interchangeable for capacities and masses. |

## Pushed back

- **R5 (split `thm:general`).** Contradicts the adopted spine (step 7: one merged general
  theorem) and would rename a stable label used across the claim map. Item 3 is shortened
  instead (δ₁ and notation by reference).
- **R6 (rename vertex mass K, overlaps m_j → ϖ_j).** A global rename reaching figures, README,
  the visual companion and released text, not a targeted edit; ϖ already denotes the arc weight
  in Appendix A. The collision is real for a Kuramoto reader; the paper never uses K for the
  coupling. Tavis's call whether to run a separate notation pass.
- **R7 (τ_B → T_B).** Cheap in the paper, but the authoritative claim ledger row uses τ_B and
  ledger rows are Tavis's; bundle with R6 if a notation pass happens.
- **R8 (four meanings of B).** Each is defined at its use; the proposed replacements collide
  (S = agreement set, A = ball).
- **R18 (move simulation into the introduction).** The adopted spine places it in the switching
  section; the intro keeps the figure and a pointer.

## Citation checks (reviewer's "check before sending")

- Marvel–Strogatz–Kleinberg: verified against the cached text (arXiv:0906.2893): Paley graphs on
  5 and 9 nodes give the zero-energy jammed states on 6 and 10 nodes; each edge in equally many
  balanced and unbalanced triangles. The equivalence with C² = (n−1)I is the paper's own
  (off-diagonal entries of C² count balanced minus unbalanced triangles).
- Hong–Strogatz: previously verified (`dynamics-literature.md` §7, partial read).
- Townsend–Stillman–Strogatz: quotes in `strogatz-voice.md` (full read) match "four zero
  eigenvalues … linear analysis insufficient" and the O(ε⁻¹) escape; whether TSS's neighbourhood
  is the ε-neighbourhood was not re-read (source not in the cache).
- Wiley–Strogatz–Girvan: abstract-level only (no open copy). KST and Abdalla et al.: claims are
  at title/abstract level.

## Gates

Both PDFs build with no undefined references; `verification/verify.py --check` and
`check_formal_artifact.py --source-only` pass. Statement digests refreshed for `thm:bridge`,
`thm:general`, `lem:ten-check`, `thm:poincare` after row review; the `lem:ten-check` row's
conclusion prose was updated (its δ₁ clause is now true by definition). Not exported. A fresh
cold read is still required before the next release (card gate).
