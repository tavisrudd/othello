# C1412 handoff (2026-12-09, end of session)

**State.** `conference-noise-metastability` is released and pushed as v0.14.0 (mirror `eeeeb45`;
export record in `notes/C1412/export-log.md`). Everything is committed in the monorepo. The card
stays started for the deferred round below.

**v0.14.0 contents.** Switching-simulation figure, paragraph and evidence bundle
(`verification/evidence/simulation/`, used by no proof); conditioned-start corollary with
uniformly integrable starts; three-torus example; full general-theorem hypotheses in the abstract
and item (E); resolvent-approach, RLCT and Wang–Zhu literature; Landim–Lee–Seo Thm 2.2; MSK contrast
sentence; zero-gap and invariant-circle proofs; disclaimers consolidated; verification in
Appendix C; "load-bearing" removed (banned phrase in `papers/style-guide.md`).

**Cold reads.** Report 5 (Bovier persona, accept after revision) and report 6 (Landim persona,
accept after moderate revision), both triaged in `triage-report-5.md` (round 6 appended). The
round-6 fixes came from report 6's own suggestions and were not re-read cold.

**Deferred (next round; each needs claim-row re-review if statements change; a fresh cold read
before the next release):**
1. Γ-convergence / Kramers–Smoluchowski literature (Peletier–Savaré–Veneroni, Arnrich et al.,
   Herrmann–Niethammer, Evans–Tabrizian, Seo–Tabrizian), dumbbell domains, a survey reference.
   Done 2026-12-10 (`literature-round7.md`): Landim survey, a PDE-predecessor sentence and a soft
   dumbbell sentence in Related work; nine bibitems. Open for Tavis: the report recommends adding
   Peletier–Savaré–Veneroni to the `thm:markov` ledger framework wording and Jimbo–Morita to the
   `thm:time` prior-work wording (ledger rows are Tavis's decision; not applied). Jimbo–Morita is
   cited without pages (Crossref and the secondary disagree).
2. Move the proof of `thm:general-markov` to Appendix A; state `thm:markov` first; one δ₀.
   Done 2026-12-10: `thm:markov` stated first, then `thm:general-markov`, whose proof is now the last
   part of Appendix A (`\proves`); δ₀ is fixed once in the Appendix A standing conventions (the
   halving and `δ₀ ≤ ¼ min L_e` moved there) and both Markov theorems refer to `thm:poincare`'s δ₀.
   Claim rows of both re-reviewed (unchanged text), digests refreshed.
3. Three-torus example as a complete statement with explicit constants (∫e^{-q} = Γ(1/4)³/2).
   Done 2026-12-10: `prop:three-torus` (Section 7) with proof; Z ~ 4Γ(1/4)³ε^{3/4}, conductance 2,
   hitting-time limit Γ(1/4)³/24, generator 8Γ(1/4)^{-3}Δ_cube; ∫e^{-q} checked numerically (mpmath).
   New claim-map and ledger rows; coverage snapshots and evidence manifest refreshed.
4. Soft-topology statement (expected time outside valleys → 0).
   Done 2026-12-10 as the referee's second option: a paragraph after `cor:conditioned-start` gives
   t·μ(E_δ^c) → 0, says why the paper stops at fdd (a tightness estimate is not proved) and what a
   pointwise start needs. No soft-topology theorem stated.
5. Error bars for figure panels (b)–(c); Rust version for the simulation data.
   Done 2026-12-10: the simulation now records per-replica standard errors; full deterministic rerun
   (~2 h, 12 cores) reproduced every pooled value bit-for-bit; figure shows ±2 s.e. bands (b) and
   bars (c); README records rustc 1.95.0; SHA256SUMS and evidence manifest refreshed.
6. Notation pass (u, κ, ℓ, τ, "core", s_α vs s_i; spelling).
   Done 2026-12-10 except κ (renamed with item 8): six states indexed s_a/s_j (thm:graph digest
   refreshed after re-review), Weierstrass variable x, lag Δ_r, tail bound b_δ(R), left null vector w,
   simulation "core" → "overlap set" (figure labels and README change with the item-5 rerun). Spelling:
   aspell found no misspellings; unified to Oxford spelling (neighbourhood, analyse, centred; -ize
   kept); lem:comparison, thm:mass, thm:general digests refreshed (spelling-only diffs).
7. Lean companion named in the introduction; formal-terminal ↔ `thm:graph` correspondence sentence.
   Done 2026-12-10: one sentence at the end of the intro's Strategy of proof; a paragraph in Appendix C
   (toolchain, entry point, the two `thm:graph` conventions, fragments, axiom policy).
8. Numbered order-six Arrhenius statement; display Michel's Υ.
   Done 2026-12-10 (`michel-upsilon.md`): `prop:six-arrhenius` with proof displaying Υ = √ϰ Bᵀ (root
   column retained, type II) and Υ*Υ = ϰΔ_G; paper's claim and constant confirmed; the six other
   defects of the old paragraph fixed by the rewrite; prefactor renamed κ → ϰ (notation item 6).
   New claim-map and ledger rows (`eq:sixgap` moved from the thm:six-census ledger row).
9. Unverified literature: Arnold–Gusein-Zade–Varchenko, Watanabe books, Bovier–den Hollander,
   Helffer–Klein–Nier, Landim–Marcondes–Seo print year.
   Status 2026-12-10: none of the first four is cited in `body.tex` (AGZV and Watanabe 2009 enter
   only through Lin, `literature-round5.md` Sec. 4a), so nothing in the paper rests on them; the
   books remain unreachable for agents. Landim–Marcondes–Seo: EMS Press issue page
   `https://ems.press/journals/jems/issues/2262` is titled "Volume 27, No. 4 (2025)"; Crossref
   (`api.crossref.org/works/10.4171/JEMS/1398`) gives vol. 27, no. 4, pp. 1563–1618 with
   published-print 2023-12-12, which is the online date. Bibitem fix: print year 2025, published
   online 2023 (not yet applied). AGZV vol. II supplied by Tavis 2026-12-10 (cache key
   `ISBN:0817631852`); read in `notes/C1412/agzv-read.md`. Watanabe 2009: not obtainable (Tavis,
   2026-12-10); stays cited, if at all, through Lin; closed as not needed.
   Done 2026-12-10: AGZV Thm 7.6 cited beside Lin at the RLCT sentence; LMS year fixed (b3af6be54).

**Cross-lane context from this session.** The ten oscillators are classically the ten nodes of the
Segre cubic, a member of the A₅ cubic pencil (see `papers/summary/THREADS.md`, cards C1421/C1422 in
lane `clebsch`). The junction quartic is not the Igusa quartic (different members of the S₅ quartic
pencil, C1422 transfer study).

Resume with: `go C1412 conference-networks deferred round 4 (literature, structure, notation)`

## Round 5 (from 2026-12-10): the spine rewrite

Governing documents, read first: `paper-brief.md` (audience, core rule, standing decisions),
`spine-plan.md` revision 2 (adopted spine), `off-spine-holding.md` (what leaves), referee report 7
(`cold-referee-report-7.md`). Round 4 items 1–9 are done (see above); report-7 major 3 (choice of
constants) is done (1afccf91b).

Order of work:
1. Correctness: report-7 major 2 (capacity limit proved once in general form, inside the merged
   mechanism theorem), major 4 (order-six trust labels: trusted SymPy executions or a replay).
2. Rewrite section by section along the spine, gates green and committed after each: abstract
   (~200 words) and introduction (Main Theorem for ten oscillators, valleys = cylinders); Sections
   2–6; merged mechanism theorem with hypothesis-check lemma; order six to statements; open problems.
3. New figure (phasors of a binary and a mid-arc state; junction cartoon); simulation panel against
   the chain curve.
4. Fresh cold read against the brief; release only after Tavis's sign-off.

Progress 2026-12-10:
- Audience made explicit for every reviewer at the top of `paper-brief.md` ("The paper is written for
  Steven Strogatz"); voice reference `strogatz-voice.md` (seven of his papers read; the sync-basin
  paper unreachable). Read it before any front-matter or section-opening rewrite.
- Order item 1, major 2 done: `thm:general-cap` (Appendix A, after `lem:tube-limit`) proves the
  capacity limit once for every family of plateau sets, with a full upper-bound test function and a
  summed lower bound; `thm:cap`, `thm:general` Step 4, `lem:general-cyl`(iii) and `lem:profile` now
  cite it; the three "same argument / word for word" proofs are gone; "Arcs and tubes" paragraph
  proves that distinct arcs meet only at endpoints; δ₁ is defined in `thm:general` and (R3) is
  δ₀ ≤ δ₁. Independent check: `general-cap-check.md`.
- Order item 1, major 4 done (trusted-execution option): Appendix B and C and `evidence.json` say
  that the boundary Jacobian ranks and obstructions, the orbit points and the Hessian characteristic
  polynomials are trusted SymPy executions with no replay; only G(10,2) and the rational subset are
  replayed. A replay of the three remains possible (would be an Ergodis-first computation).

- Step 2 started: abstract and Section 1 rewritten for the primary reader (45c665357), with
  `thm:main` (Main Theorem, coverage absent, restates thm:graph/mass/markov/cor:conditioned-start;
  Tavis to decide absent vs fragment). Primary-reader read `front-matter-read.md`; all its items
  applied (exponent count in the key idea, no forward references, synchronization paragraph moved
  up, Verification paragraph split out, lineage moved to a Section 2 "Context" paragraph, local
  search claim checked by rerunning it: 1000/1000 starts end at E = -15). Next: Sections 2-6.
- Sections 2-6 done (a3e7ceb00): thm:bridge is now the order-ten arc theorem (general identity one
  sentence, citing the companion); eq:wgeneral and eq:opticalresistance removed; thm:cap stated for
  the valley balls, plateau sets defined in Appendix A beside thm:general-cap; Section 4 and 5
  openings for the primary reader; RLCT / Wang-Zhu moved to Section 8's metastability paragraph;
  switching time in physical units (Section 6); README lede = new abstract; boxes removed.
  `thm:main` coverage stays absent (Tavis, 2026-12-10). Next: Section 7 (merged mechanism theorem
  with hypothesis-check lemma), Section 8 (switching), order six to statements, open problems.
- Section 7/8 merge done (5f96414a8, fixes 9e431c5c5): Section 7 "Local mixing and switching"
  (ten oscillators; thm:markov includes the conditioned start); Section 8 "The mechanism" with one
  thm:general (items 1-4; thm:general-markov and cor:conditioned-start retired), lem:ten-check, cube
  example; single proof of thm:general at the end of Appendix A (Steps 1-14), prop:three-torus after
  it. Independent check `merge-check.md`: correct with minor issues, all fixed. Next: order six to
  statements (Section 9), open problems (Section 10), new figure, then a fresh cold read.
- Released v0.15.0 (export-log.md). Deferred: R8-7 (stdlib replay of the order-six Jacobian ranks,
  orbit distinctness and Hessian polynomials); the calibrated phase of cold read 8 was not run;
  the README acknowledgment (longer origin narrative) awaits Tavis's decision. The exposition is
  frozen per the editor; reopen only for a demonstrable error.
