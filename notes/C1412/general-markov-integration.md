# C1412 — general-d Markov theorem integration, 2026-12-09

Draft: `notes/C1412/drafts/general-markov.{tex,notes.md}` (fresh Fable agent; not compiled by it).
Spliced by text anchors: A1 (general definitions of the vertex set, masses, chain Q), A2 (new
`thm:general-markov` with its proof), A3 (the `thm:markov` proof is now a specialization; the
statement and Lean annotations are unchanged), B0 (appendix opening), B1 (`lem:slice`,
`lem:tube-limit`, `lem:trace`, `lem:profile` rewritten for general (d, f, N), plus the new
`lem:general-cyl`). The sentence "We record as a remark, without a written proof ..." is deleted.

Bookkeeping: claim rows were added for `thm:general-markov` and `lem:general-cyl` (absent). The
rows of the four rewritten lemmas were updated to general d and their digests refreshed after
review. The snapshot is now 23 claims / 17 absent (`lean/README.md`, `verification/README.md`).
The `lean/README.md` absent list was extended, the dependency graph regenerated, and the evidence
manifest refreshed. Four overfull displays were split.

Inherited gaps closed (agent's notes §8.1–8.2): `thm:general` item 1 now states
Z_{ε,V} ~ ε^{f/2+d/4} Σ m_i e^{−V(i)}, and item 2 now holds "for every family of plateau sets".
Its claim row was updated and its digest refreshed.

Validation: `make verify verify-formal manuscript illustrated` exits 0 and both PDFs have no
warnings (main PDF is 37 pp.). A fresh cold read is required before release: this is a new
theorem.
