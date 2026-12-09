# conference-noise-metastability export log (continuing from notes/C1407/source-check.md)

## v0.10.0 (2026-12-09)

Content: the C1411 referee revision (Section 8 lemmas in Appendix `app:poincare`; Markov limit at
every fixed δ; `thm:general` in steps; census by counting; Michel hypotheses; methods literature;
notation; scope remarks). Gates: the disclosure is identical to the reference; the process-word grep
is empty; manifest files are tracked; exporter audit `findings=0`. Mirror commit `6702b87`, content
SHA-256 `01c1d0989814964b15168d14f428faac60d22f6e6f354cae50d9b3ad9d724345`. In the mirror,
`make check` exits 0 and the tree stays clean; both PDFs are byte-identical to the authority;
exporter `verify` passes. Tagged `v0.10.0` (minor: proof content and a strengthened
statement). The summary mirror needed no change (abstract unchanged). Pushing remains Tavis's.

## v0.11.0 (2026-12-09)

Content: the general-d Markov theorem (`thm:general-markov`), the plateau-set capacity, the
`thm:general` additions, spin-glass and ground-state literature, and the third-read fixes.
Gates as before (disclosure identical, process grep empty, manifest files tracked, audit
`findings=0`). Mirror commit `3f56540`, content SHA-256
`cf92b032a30163bcf99c4827807dd098a05f79e6002719890cb006726361d28c`. In the mirror `make check`
exits 0 and the tree stays clean; PDFs are byte-identical; `verify` passes. Tagged `v0.11.0`. The
summary mirror needed no change. Pushing remains Tavis's.

## v0.12.0 (2026-12-09)

Content: the introduction restructure (main results A–F, key idea, strategy, grouped related work),
the abstract mentioning the general Markov limit, capacity, census and notation fixes, and the
fourth-read fixes. Gates as before. Mirror commit `fbfaba5`, content SHA-256
`736cdd70cf00b7d82e8c24242e31713c86cc0400d8bc636cf7fbd48503616b7a`. In the mirror `make check`
exits 0 and the tree stays clean; PDFs are byte-identical; `verify` passes. Tagged `v0.12.0`.
Summary mirror commit `e4e0bd7` (ABSTRACTS.md copied from the authority). Pushing remains Tavis's.

## v0.13.0 (2026-12-09)

Content: dynamics-reader framing (oscillator-first opening, conventions, scope, order-parameter
remark, entropic trap, heat capacity) and the synchronization/entropic-channel literature. Exported
at Tavis's request **without a fresh cold read** of these changes; that read is scheduled with the
simulation-figure round. Gates as before. Mirror commit `a9ab831`, content SHA-256
`522e18a52bac3e814e597b3433b3f345f1093c044b5bc31a5286380b05739163`. In the mirror `make check`
exits 0 and the tree stays clean; PDFs are byte-identical; `verify` passes. Tagged `v0.13.0`.
The summary mirror is unchanged (abstract unchanged).

## v0.14.0 (2026-12-09)

Content: switching-simulation figure, paragraph and evidence bundle; conditioned-start corollary
(with uniformly integrable starts); three-torus example; full general-theorem hypotheses in the
abstract and item (E); resolvent-approach, RLCT and Wang–Zhu literature; Landim–Lee–Seo pinpoint
Thm 2.2; MSK contrast sentence; zero-gap and invariant-circle proofs; disclaimers consolidated;
verification moved to Appendix C; "load-bearing" removed. Cold reads 5 (Bovier persona, accept
after revision) and 6 (Landim persona, accept after moderate revision) triaged in
`triage-report-5.md`; the round-6 fixes (from report 6's own suggestions) were not re-read cold.
Gates: disclosure standard wording, no process words, audit findings=0, bundle files tracked.
Mirror commit `eeeeb45`, content SHA-256
`d7a34c45250d4fb3ce2b5d35e7cbb32003287139afb1200ac8916e508460472b`. In the mirror `make check`
exits 0 and the tree stays clean; both PDFs byte-identical; `verify` passes. Tagged `v0.14.0`.
Summary mirror commit `1cf17d9` carries this abstract and the released chordal v0.4.0 abstract,
built from the authority at f6038e17a plus the 715d6faad abstract change, so the unreleased
C1418 Paper V text stays out of the public summary.
