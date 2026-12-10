# C1412 round 5: restructure plan against v0.2.0

Status: draft for review (2026-12-10). Governing document: `notes/C1412/paper-brief.md` (primary
reader: Strogatz-type rigorous-synchronization mathematicians; probabilists as verifiers; v0.2.0 as
the reference text). Inputs: v0.2.0 (mirror tag `v0.2.0`), current `body.tex` (v0.14.0 + round 4),
cold referee report 7 (`cold-referee-report-7.md`).

## Diagnosis

v0.2.0 was about 7,000 words with one question (two conference landscapes: energy versus entropy)
and one spine: graph → cut spectra → quartic junction mass → network capacity → hitting time →
general principle → local mixing and Markov limit → order-six contrast. The current text is about
19,000 words. Growth by part (v0.2.0 → now, words): introduction 393 → 2,244; general principle
531 → 1,666; Section 8 + Appendix A 1,582 → 8,454; order six 297 → 997.

- Necessary growth: the Markov limit at fixed δ and its appendix proof, the local Poincaré proof,
  the general theorem's hypotheses. v0.2.0 had real gaps there (δ ↓ 0 after ε ↓ 0, sketched horn
  matching, "extends verbatim").
- Drift: referee-round accretion in the front matter (results list (A)–(F), Scope, Strategy,
  long Related work), defensive caveats, and secondary branches given main-line weight (optical
  vocabulary, three-torus proof, order-26 remark, order-six Michel proof, simulation detail).

Rule from here on (proposed for the brief): a referee request enters the paper only if it fixes a
gap or serves the spine; everything else is answered in the notes or becomes an open problem.

## Order of work

1. Correctness first (report 7, majors 2–4): one δ₀/δ_f/radius pass fixed in dependency order;
   the capacity limit proved once in the generality used; order-six trust labels (trusted
   SymPy executions, or an independent replay).
2. Then the restructure below, one section per commit, gates green after each.
3. Then a cold read against the brief.

## Section plan (budgets are main-text words, excluding displays of proofs moved to appendices)

| Section | Now | Budget | Decision |
|---|---|---|---|
| Abstract | 315 | ≤ 250 | Return to v0.2.0's abstract voice ("We prove"). Add one clause on the true strength: finite-dimensional distributions from stationary and valley-conditioned starts, capacitary hitting time. Keep conductance √30π⁴/96 and the order-six contrast sentence. |
| 1 Introduction | 2,244 | ≤ 900 | Title "Two landscapes, one question" again. Langevin model in Kuramoto language; the question; landscapes figure; **one Main Theorem for ten oscillators** (selection with K, capacity network with g, Markov chain Q on timescale ε^{-3/2}, mean hitting time), its scope inside the statement; key idea (volume, not energy) one paragraph; order-six contrast and general principle two sentences each; related work ≤ 250 words, synchronization first (Strogatz, Abdalla et al., Taylor, Ling–Xu–Bandeira, Kassabov–Strogatz–Townsend), then order by disorder, then one sentence pointing to the metastability-method paragraph in Section 8. Delete (A)–(F), Scope, Strategy paragraphs (their content moves into the theorem statement, Section 8's method remark, or is cut). |
| 2 Graph | 801 | ≤ 800 | Keep. Order-parameter paragraph stays (Strogatz reader). |
| 3 Cut spectra | 554 | ≤ 450 | Keep `thm:bridge`, `eq:rates`, `eq:weight` as tools. Transmission/optical interpretation cut to one remark; `eq:opticalresistance` becomes a remark sentence. |
| 4 Junction mass | 1,073 | ≤ 1,000 | Keep. |
| 5 Capacity | 839 | ≤ 1,000 | State and prove the capacity limit once in general form (dimension N, plateau sets; report 7 major 2); ten oscillators as the corollary with g. Remove the "word for word" cross-references. |
| 6 Hitting time | 515 | ≤ 500 | Keep. |
| 7 General principle | 1,666 | ≤ 1,000 | `thm:general` with proof. Three-torus: statement kept, proof cut to the constant computation. Order 26: one sentence. d = 2 marginal: two sentences. |
| 8 Markov limit | 2,363 | ≤ 1,300 | `thm:poincare`, `thm:markov` (first), `thm:general-markov`, `cor:conditioned-start` statements; one strategy paragraph; method-literature paragraph moved here from the introduction (resolvent route, PDE predecessors); fdd-only paragraph shortened; simulation one paragraph plus figure. All proofs in Appendix A. |
| 9 Order six | 997 | ≤ 400 | Statement of the census (pointer to Appendix B) and of `prop:six-arrhenius`; one paragraph on the contrast. Michel Υ proof moves to Appendix B. |
| 10 Open problems | 306 | ≤ 300 | Keep. |
| App A | 6,091 | as needed | Correctness pass (δ₀ in dependency order). No expansion beyond fixes. |
| App B | 1,192 | as needed | Census + Michel proof; trust labels corrected. |
| App C | 485 | ≤ 500 | Verification, Lean paragraph (drop "reviewer"), simulation bundle. |
| Acknowledgments | 32 | unchanged | Kept as written (brief). |
| AI disclosure | — | unchanged | Mandatory block; not edited. |

Target: main text (Sections 1–10) about 8,000 words, against about 11,300 now and 5,700 in v0.2.0.

## Claim-map consequences

Moving a statement does not change its digest; rewording does. Expected statement changes: the
Main Theorem (new label `thm:main`, a new claim row, coverage `absent`, `\uses` on the theorems it
packages), `thm:cap` (generalised), `prop:three-torus` (unchanged statement), `prop:six-arrhenius`
(unchanged). Each changed row is re-reviewed before its digest is refreshed.

## Open questions for review

1. Is one Main Theorem for ten oscillators the right headline, or should the general principle
   share the top level (two theorems)?
2. Should the order-26 remark go entirely (it is a computation outside the theorem's scope)?
3. Is the three-torus proposition worth its space for the primary reader?
4. Does moving the method literature out of the introduction under-serve the verifiers?
