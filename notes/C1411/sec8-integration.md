# C1411 — Section 8 lemma integration (referee majors 1–3), 2026-12-09

Draft: `notes/C1411/drafts/sec8-lemmas.tex` + `sec8-lemmas-notes.md` (fresh Fable agent; no false
step found; nothing compiled by the agent).

Integration choices:
- Blocks 1–3 go to a new Appendix `app:poincare` ("Proofs for Section 8"), placed before the census
  appendix. The main text keeps the `thm:poincare` statement and gets a strategy paragraph in place
  of the old proof. The detached proof carries `\uses{thm:general}` and `\proves{thm:poincare}`.
- Block 4 replaces the trace-matching passage in the `thm:markov` proof (from the valley-mean
  definition through the δ² endpoint bound). The coercivity / limit-point argument added in C1407
  is kept unchanged after it.
- Eleven new lemmas (`lem:neumann` … `lem:profile`) get `\coverage{absent}` and claim-map rows
  (written from each statement), with single-label digests recorded after writing. The coverage
  snapshot in `lean/README.md` and `verification/README.md` is now 21 claims / 15 absent; the
  absent-claim list in `lean/README.md` is extended; the dependency graph is regenerated; the
  evidence manifest is refreshed (only `verification/README.md` bytes changed).
- Six overfull displays from the draft were split (aligned/gathered); no mathematical change.

Corrections the draft made to the old text (now in the paper): the Neumann form of Bakry–Émery is
needed, because `\cite{bakryemery}` alone does not cover domains with boundary, so `lem:neumann`
proves the version used. Step 1 needs ε ≤ Cδ², which the strategy paragraph states. The old
overlap constant (1+2/γ) is unverified (the agent gets 2+4/γ); it is moot, because the new proof
glues about the core mean. φ̃_η must be the Lipschitz 1D harmonic profile (`lem:profile`).

Citations flagged by the agent but NOT added: Reilly 1977, Kolesnikov–Milman 2017, Escobar 1990,
McShane 1934. The paper proves `lem:neumann` itself and uses Lipschitz extension without a
citation. Muckenhoupt's p = 2 constant (≤ 2B) is not checked against the source; only a generic κ
depends on it.

Open: `lem:profile` relies on `thm:cap` for sheared cylinders ("verbatim", per the main text); the
agent checked that it adapts but did not write it as a lemma. Referee minor 25 asks for one
sentence on the collars; still to do. A fresh cold read is required before release.
