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

## v0.15.0 (2026-12-10)

Content: round 5 spine rewrite for the primary reader (Strogatz): abstract and introduction with
the grid construction, Main Theorem `thm:main`, key idea as an exponent count, synchronization
relation; new Figure 1 (phasors along one hop, selection by volume); simulation figure moved
forward (agreement against the chain curve); `thm:general-cap` (capacity once, all plateau sets);
one mechanism theorem `thm:general` with `lem:ten-check` and `lem:static`; order six to statements
with the Michel proof in Appendix B (Weyl step for the O(eps) error); trust labels for order six;
editor's final corrections; cold read 8 minor fixes R8-1 to R8-6 (R8-7, an order-six replay, is
deferred). Exported at Tavis's request after the editor's approval and the cold mathematical read
(report 8: minor revision, no blocking or substantive findings; its calibrated phase was not run).
Gates: disclosure identical to the standard (sym5-griffiths-density); process-word grep empty;
simulation manifest files tracked; audit `findings=0`. Mirror commit `a91a159`, content SHA-256
`f0d3866ad923145538ac7e0a73a593d019af7530d3cbbc93a49930dfc4453365`. In the mirror `make check`
exits 0 and the tree stays clean; both PDFs byte-identical to the authority after one extra
`make manuscript` pass (stale untracked `.aux`/`.out` from v0.14.0 put the old section numbers in
one PDF bookmark on the first two passes); `verify` passes. Tagged `v0.15.0`. Summary mirror
commit `800431f` (ABSTRACTS.md and README.md copied from the authority at ccc20628d; authority and
mirror were identical beforehand). Pushing, the GitHub release and Zenodo remain Tavis's.

## v0.15.1 (2026-12-10)

README-only patch: Method and Verification brought in line with the v0.15.0 paper (arc theorem at
order ten, optical resistance formula removed, order-six trust labels, varkappa, overlap sets).
The README acknowledgment is unchanged pending Tavis's decision. Gates: audit `findings=0`,
process-word grep empty. Mirror commit `22f07fd`, content SHA-256
`d04fb04907128bd6aa0249949e58b742ca54afe61e8b27a46a5db4c77838b13b`. In the mirror `make check`
exits 0 and the tree stays clean; both PDFs byte-identical to the authority; `verify` passes.
Tagged `v0.15.1`. Summary mirror unchanged (abstract unchanged). Pushing remains Tavis's.

## v0.15.2 (2026-12-10)

README-only patch: the acknowledgment sentence "The mathematical question answered here was not
among the questions posed at the outset." removed to match the manuscript (Tavis); the other
README acknowledgment sentences stand. Gates: audit `findings=0`. Mirror commit `6e42864`, content
SHA-256 `e37036255d1f806dda147e4bb3b0ff1d1aaf50b94c5b5f449f562ac7f90d9985`. `make check` exits 0,
tree clean, both PDFs byte-identical, `verify` passes. Tagged `v0.15.2`. Pushing remains Tavis's.

## v0.16.0 (2026-12-10)

Content: visual companion rewritten (literary pass and the editor's corrections; version in the
footer) and shown in the README as 220 dpi PNG pages generated by `make visual`; Figure 4 (exact
quartic slice, finite horn volume) beside the K finiteness argument; Section 5 resistor identity by
Cauchy-Schwarz with the weighted conductivity; final precision corrections from the editor.
Gates: audit `findings=0`, process-word grep empty (paper, README, companion). Mirror commit
`aa63c2d`, content SHA-256 `0a25f62055920724adde66c5a271d7d3d0021c1a6035b582eceeb767b0d58144`.
In the mirror `make check` exits 0, `make visual` reproduces the companion PDF and all four PNG
pages byte for byte (tree clean afterwards); all three PDFs byte-identical to the authority;
`verify` passes. Tagged `v0.16.0`. Summary mirror unchanged (abstract unchanged since v0.15.0).
Pushing remains Tavis's.

## v0.16.1 (2026-12-10)

Visual companion in five pages (new 05 / SWITCHING: the hop along an arc, the waiting time, the
random walk), so no page is crowded and each item sits under its page title; uncropped hop figure
(`figures/model-hop.pdf`); README shows all five pages. Manuscript unchanged. Departs from the
editor's four-page format at Tavis's direction (no cramming, material by page title). Gates: audit
`findings=0`, process grep empty. Mirror commit `5aaf8ef`, content SHA-256
`ce97bc9d63b54501c3ce7f85796a4c2eaf7beaa78933ba0e7983b8f2fddd2fb7`. `make check` and
`make visual` in the mirror leave the tree clean (companion PDF and five PNGs reproduced byte for
byte); all three PDFs byte-identical to the authority; `verify` passes. Tagged `v0.16.1`.
Pushing remains Tavis's.

## v0.16.2 (2026-12-10)

README rewritten per the reader's brief (grid opening, companion first, "The idea in brief" in
place of the method inventory; acknowledgment unchanged at Tavis's direction); companion labels
each panel by kind, page 5 shows the two obstacles to the Markov reduction, final refinements
(horn estimate via the page-4 Cauchy-Schwarz bound, exact ground-state path, asymptotic
statements, manuscript v0.16.0 / companion v0.16.2 in the footers). Manuscript unchanged.
Gates: audit `findings=0`, process grep empty. Mirror commit `66710a4`, content SHA-256
`53692d7e25b1a9d45ecf87a0c07fd9546726c276015f524ef5aad7759b027ef1`. `make check` and
`make visual` leave the mirror clean; all three PDFs byte-identical; `verify` passes. Tagged
`v0.16.2`. Both documents frozen per the editor. Pushing remains Tavis's.

## v0.17.0 (2026-12-11)

Content: exposition tightening for the primary reader, from the triage in
`notes/C1412/exposition-review-triage.md` (forward references out of Section 7; resistor argument
before `thm:cap`; one δ₁; restoring rates; glosses; metastability-method literature moved to the
head of Appendix A; abstract 3-vs-4 fix; illustrated abstract now verbatim from main.tex). An
independent edit-mistake review found three slips (dangling m_i, an ambiguous "these two results",
"one count"), all fixed before export. Statement digests refreshed after row review for
`thm:bridge`, `thm:general`, `lem:ten-check`, `thm:poincare`. Exported at Tavis's request **without
a fresh cold read**; the card gate still requires one before the next release. Gates: disclosure
identical, process grep empty, audit `findings=0`. Authority commit `14ee593ea`. Mirror commit
`77a4bca`, content SHA-256 `2e304ab766f4b016eb637038e58f1748624cedaa6359f7cba972814e33341ee9`; in the
mirror `make check` exits 0 and the tree stays clean; main.pdf byte-identical to the authority;
main_illustrated.pdf identical after a second build (the first mirror build ran on a stale .aux);
exporter `verify` passes. Tagged `v0.17.0`. Summary mirror commit `4ecdcad` (ABSTRACTS.md).
Pushing remains Tavis's.

## v0.17.1 (2026-12-11)

Content: notation pass approved by Tavis after the reader's re-review: vertex mass K → m_⋆ (scheme
chosen by a Fable collision audit; K now only the usual Kuramoto coupling in Section 2; Lean
terminals keep the argument name K, mapped in the thm:time and thm:markov claim rows), overlaps
written as |s_jᵀz|/10, hitting time τ_B → T_B (ledger row approved), three-row neighbourhood table in
Section 7 (cheap version of R13), companion footer stamp. Independent edit-mistake review: none
found. Statement digests refreshed after row review (thm:main, thm:mass, thm:time, thm:general,
prop:three-torus, lem:ten-check). Still no fresh cold read since v0.16.2. Authority commit
`1c3448de5`. Mirror commit `eccfab0`, content SHA-256
`0d4f7133e104c2d365b81308ea51a75dfdb5d9fa5f22e3cd5a35161ae5e2eac6`; mirror `make check` exits 0, tree
clean, main, illustrated and companion PDFs byte-identical to the authority; exporter `verify`
passes. Tagged `v0.17.1`. Summary unchanged (abstract has no K). Pushing remains Tavis's.
