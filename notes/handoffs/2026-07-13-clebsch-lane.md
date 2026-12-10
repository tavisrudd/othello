# Clebsch: Rigidity from Sparse Shadows

**Lane:** `clebsch`

**Date:** 2026-12-10

> **LIVE MAP ONLY.** This is the routing and state surface for the active
> six-paper numbered series plus its research-only successor tracks.
> Per-task detail belongs in the task cards under `notes/clebsch-tasks/`;
> proof-level detail belongs in the dated notes those cards link to;
> completed and superseded detail belongs in the archives linked below.
>
> **ROUTING AUTHORITY.** No dated planning note, fallback-paper verdict, task
> report, or archive overrides the order and boundaries stated here.

## Formal standard for the whole series

Every numbered paper meets the same Lean standard. Paper III is held to exactly
what Papers I and II are held to, with no per-paper exception and no clause
exempted for being classical, cited, or expensive:

- no `sorry` anywhere in a paper's closure;
- no `native_decide` and no compiled-evaluation axiom at any terminal, checked
  by replays that refuse it rather than declared as a boundary;
- no project axiom and no assumed hypothesis standing in for a proof, the way
  the Dye inputs once stood in for Paper I's order-eleven classification;
- every mathematical assertion of the manuscript maps to a kernel-checked
  declaration, so no ledger row may sit permanently at partial coverage.

A manuscript step whose proof is a literature citation is not outside this
standard. It is closed by proving the statement in the form the manuscript uses
it, in whatever weaker form suffices, rather than by importing the cited theorem
in full generality. Gaps are closed by strengthening the Lean side; no
manuscript claim is narrowed to make the formal surface agree with it.

Each split paper owns its statement identity, claim manifest, aggregate gate,
replay entry point, toolchain pins, adequacy appendix, and AI/provenance
disclosure. Shared Lean sources stay in the pinned standalone Lean repository.
An immutable public locator and fresh isolated replay are release requirements,
not substitutes for a paper's local gates.

## Numbered series decision

The public series is *Clebsch: Rigidity from Sparse Shadows* and has exactly
six numbered papers (Paper VI added 2026-12-09 by Tavis's decision; C1422):

1. Paper I — `clebsch-rigidity`;
2. Paper II — `clebsch-factorization`;
3. Paper III — alias `passages`, rooted at `clebsch-passages`;
4. Paper IV — alias `q13-passant-code`, rooted at `q13-passant-code`;
5. Paper V — *Chordal and Conference Cubics: Golden Frame Determinants of the
   Icosahedral Pencil*, rooted at `papers/chordal-conference-reconstruction/`;
6. Paper VI — *Equivariant Pfaffian Presentations of the Icosahedral Cubic
   Pencil*, rooted at `papers/icosahedral-cubic-pencil/`, the capstone. Poem line
   VI: "in one line of forms, every shadow comes to rest." (line V then ends with
   a semicolon).

The numbered-paper streams are concurrent. An explicit selector such as
`go clebsch paper I`, `go clebsch paper III`, `go clebsch paper IV`, or
`go clebsch paper V`, or `go clebsch paper VI` selects only that paper's stream; it does not pause,
reorder, or absorb work in the other papers. An unqualified `go clebsch` with
no carried task or paper selection must ask which paper stream the user wants.

`golden` is a separate source-development lane and unnumbered companion, not
Paper V (the C704–C710 post-700 development moved there by explicit
2026-07-31 decision; entry handoff `notes/handoffs/2026-07-31-golden-operator-paper.md`).
The MDS–CSS and Paper-I computational companions are likewise unnumbered. The
37-page mega-paper (`papers/clebsch-code/`) is a preserved fallback only,
reactivated solely by explicit user decision (C552).

## Program state

| surface | root | current state | owning task |
|---|---|---|---|
| Paper I — *Reconstructing the Clebsch Code from Its Deep-Hole Syndrome Locus* | `papers/clebsch-rigidity/` | GitHub/DOI v1 and v2 remain under the former title; C943 is complete locally: the retitled authority and clean mirror `302f1cb` pass the same 27-check release with refreshed pins and attestation; C855 retains the broader theorem-completeness and scholarly-artifact audit; C929/C932 own characteristic generalization | [C943](../clebsch-tasks/c943-series-conference-terminology.md); [C855](../clebsch-tasks/c855-paper-i-lean-referee-artifact-remediation.md); [C929](../clebsch-tasks/c929-node-classification-characteristic-generalization.md); [C932](../clebsch-tasks/c932-golden-cubic-hessian-characteristic-generalization.md) |
| Paper II — *Quadratic Trade Rigidity and Cubic Orientation in Conic Matching Quotients* | `papers/clebsch-factorization/` | GitHub/DOI v1 and v2 remain under sentence-case metadata; C943’s conventional-terminology authority revision, complete release/evidence/Lean gate, warning-free 47-page PDF, and sealed cold-referee reread pass; the terminology mirror is exported and verified (C943 closed); C892 owns remediation of the separate formal/trust audit before any public forward release | [C943](../clebsch-tasks/c943-series-conference-terminology.md); [C892](../clebsch-tasks/c892-paper-ii-lean-trust-boundary-review.md) |
| Paper III (`passages`) — *Hitchin’s Icosahedral Incidence Double Cover and Operator Realizations of the Clebsch Cubic* | `papers/clebsch-passages/` | GitHub/DOI v1 and v2 remain under the former title; C943’s authority revision, deterministic PDF, complete release gate, all three Lean source-closure replays, and sealed cold-referee reread pass; the terminology mirror is exported and verified (C943 closed); remaining route work is the arithmetic, marked-sheet-transport, and harmonic gap-class rows before C823 | [C943](../clebsch-tasks/c943-series-conference-terminology.md); [C815](../clebsch-tasks/c815-four-shadow-lean-formalization.md); [C897 dossier](../clebsch-tasks/c897-paper-iii-reviewer-dossier.md) |
| Paper IV — *Reconstructing \(\operatorname{PG}(2,13)\), Its Conic, and Polarity from the Minimum Words of a Binary Conic Code* | `papers/q13-passant-code/` | C943’s cross-reference/coda revision has a sealed cold-referee ACCEPT and green warning-free 16-page deterministic manuscript gate; the aggregate evidence gate remains pre-existingly blocked by C834’s missing shared Lean `StructuralUpgrade.lean` source; manuscript-only standalone pre-release published 2026-08-03, DOI `10.5281/zenodo.21783971`; the terminology mirror is exported and verified (C943 closed) | [C943](../clebsch-tasks/c943-series-conference-terminology.md); [C834](../clebsch-tasks/c834-paper-iv-full-lean-release-closure.md), then [C857](../clebsch-tasks/c857-paper-iv-lean-standards-closure.md); [C901](../clebsch-tasks/c901-paper-iv-reviewer-dossier.md) |
| Paper V — *Chordal and Conference Cubics: Reconstruction and a Residual \(C_2\)-Torsor* | `papers/chordal-conference-reconstruction/` | C943’s conventional-terminology authority revision has a sealed cold-referee ACCEPT and green 23-page `make check`; it distinguishes the residual chordal-line torsor from the global-negation/Frobenius torsor explicitly, and the terminology mirror is exported and verified (C943 closed); original relative Chow crown remains quarantined as C908; Lean remains deferred by user instruction; the Zenodo record still needs a forward release to replace its former title | [C943](../clebsch-tasks/c943-series-conference-terminology.md); [C904](../clebsch-tasks/c904-paper-v-publishable-round-trip.md); [C918](../clebsch-tasks/c918-summary-paper-v-links-and-series-epigraph.md); [C926](../clebsch-tasks/c926-paper-v-conference-node-completeness.md); [C927](../clebsch-tasks/c927-determinantal-node-count.md) |
| Paper VI — *Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil* | `papers/icosahedral-cubic-pencil/` | v0.1.0 released 2026-12-10: concept DOI `10.5281/zenodo.25031479` (v1 `10.5281/zenodo.25031480`); mirror `~/src/math-papers/icosahedral-cubic-pencil` tags v0.1.0, v0.1.1 (DOI badge); two Fable cold reads (R&R → accept after minor revision), visual check, style-guide first-release check, release gate green in authority and mirror; no Lean development (see the formal-standard decision below); its own series coda carries the six-line poem and a hexagon programme map | [C1422](../C1422/index.org) (done); successors C1428, C1431–C1436 (C1436 = Lean) |
| 37-page mega-paper | `papers/clebsch-code/` | preserved unchanged as fallback only | C552 if explicitly reactivated |

All six manuscripts carry the same front matter and closing apparatus (Papers
I–V since C919, 2026-08-19; Paper VI from its first release): no series banner, Roman number, or epigraph on page 1, and
an unnumbered `Clebsch: Rigidity from Sparse Shadows` coda after the
mathematical conclusion holding the poem, the programme map, and the paper's
place in the programme. The convention is recorded in `papers/style-guide.md`;
the per-paper detail is in `../2026-08-19-c919-series-apparatus-completion.md`.
Every forward release of any of the six must carry it. Papers I–V still show the
five-line poem and a five-paper list until C1420's joint series-map pass adds
Paper VI (decision recorded on C1420 and C1422).

**Formal standard and Paper VI (decided by Tavis 2026-12-10).** Paper VI was
released without Lean (exact SymPy/PARI certificates plus cited instanton-bundle
results). It owes a formalization under the series standard: card C1436, which
starts with a scoping report and stops for an author decision on scope.

Local aggregate replay per paper root:

```sh
cd papers/clebsch-rigidity && nix develop --command python3 verification/verify_release.py --lean-root /absolute/path/to/finitegeom-clebsch-q11-certificates
cd papers/clebsch-factorization && python3 verification/verify_release.py
cd papers/clebsch-covers && ./scripts/verify-all.sh   # Paper III
```

### Deterministic Paper III route

`go clebsch paper III` means: take the first unfinished task in this exact
conflict-safe sequence — C799 (freeze aligned-design API) → C815 (four-shadow
recognition) → C823 (robustness/distance/moment) → C800 (remaining operator
identities, manifest reconciliation) → C816 (integrate four-shadow into
manuscript) → C824 (integrate robustness, final trust/release pass). Skip
completed tasks, do not bypass an unfinished predecessor. Paper I and Paper IV
continue concurrently under their own explicit selectors.

## Research-only successor tracks

**C907, C908, C909, C910, C911, and C914 moved to the new `cubic-threefolds`
lane on 2026-08-15** (entry handoff `notes/handoffs/2026-08-15-cubic-threefolds.md`,
task cards under `notes/cubic-threefolds-tasks/`). C908 is a direct successor
of C904's Annals-upgrade frontier (below) — expect the two lanes' research to
stay in close contact even though they route separately.

- **C904 — Paper V Annals-upgrade frontier, active.** The relative Shen-cycle
  descent gate (fixed-fibre lifting is closed; Shen's cycle is existential
  rather than horizontal) is the exact obstruction. Many routes are now
  closed dead (six-axis norms, Bridgeland/anticanonical `M9`, EFS/Kunneth
  shortcuts, genus-one support, cohomological shortcuts); the live exits are
  an intrinsic relative cycle, an odd-degree complete half relation, the
  exact even descent index, or a non-tautological correspondence
  geometry/proper boundary theory for `M_9`. Card:
  [`c904-paper-v-publishable-round-trip.md`](../clebsch-tasks/c904-paper-v-publishable-round-trip.md).
- **C905 / C906 — closed.** C905 (cross-series reconstruction-profile
  theorem) closed in `../2026-08-10-c905-reconstruction-profile-theorem.md`.
  C906 (exceptional-tower judo, research-only) closed in
  `../2026-08-10-c906-exceptional-tower-judo.md`: the unmarked fold/tower is
  classical, the surviving theorem is an exact sparse marked entry through
  the `E_6` carrier; its arithmetic-lift frontier is literature-gated and not
  promoted to any manuscript or Lean source.

No C904, Chow, manuscript, PDF, mirror, or Lean promotion
between these tracks or into the numbered series follows automatically from
any of the above.

## Active and queued task cards

| task | state | next gate |
|---|---|---|
| [C855 — Paper I Lean referee-artifact standards remediation](../clebsch-tasks/c855-paper-i-lean-referee-artifact-remediation.md) | active; current formal pins, guarded replays, statement map, 27-check authority/mirror release, and bridge safety repairs pass | resume theorem-completeness, correspondence, scholarly-artifact, and distribution closure; keep the frozen Q11 certificate unchanged for metadata work |
| [C800 — Paper III operator and formal-release closure](../clebsch-tasks/c800-paper-iii-operator-formal-release-closure.md) | fourth Paper III route task; wait for C799/C815/C823 source freezes | formalize retained identities, reconcile Paper III formal maps onto one source closure |
| [C815 — four-shadow Lean formalization](../clebsch-tasks/c815-four-shadow-lean-formalization.md) | reopened; all three existing gates green with no compiled-evaluation axiom; four-shadow recognition and aligned-design faithfulness formalized; HARM-2 coefficient collapse and the reusable ARITH-1 trace-split algebra are now kernel-checked | close the analytic sphere bridge, paper-specific arithmetic/fibre/orientation interfaces, and reduced weighted-Jacobian bridge; then attach the new API to the gates and hand it to C823 |
| [C816 — Paper III recognition audit and Theorem D promotion](../clebsch-tasks/c816-paper-iii-four-shadow-integration.md) | rescoped 2026-08-19; the C809 integration and the table (5.1) correction are landed in the manuscript; all five work items closed 2026-08-20; the paper-local gates and the release aggregate pass at thirty-eight pages | run the review gates the card lists: theorem-level red team, Milnor--Serre pass, fresh cold read and regrade, then downstream synchronization |
| [C823 — aligned-certificate robustness Lean](../clebsch-tasks/c823-aligned-certificate-robustness-lean.md) | next Paper III route task; C799/C815 APIs and C822 human compression frozen | formalize distance polarization, parity, bowtie equality, conference balance, moment recurrence in the shared API |
| [C824 — Paper III aligned-certificate upgrades](../clebsch-tasks/c824-paper-iii-aligned-certificate-upgrades.md) | sixth and final current Paper III route task; begin after C816; manuscript promotion authorized | select smallest A/B architecture, integrate robustness/order-26 results, final trust reconciliation and release gates |
| [C880 — aligned-design query complexity](../clebsch-tasks/c880-aligned-query-complexity.md) | active; math/computation only; adaptive constant closed exactly at 1/2; nonadaptive bracket narrowed 2026-08-19 to 0.616n^2 against (9/8)n^2; `g(8)=17` proved by checked finite certificates on 2026-08-30 | extract the size-16 three-cut-stratum incompatibility theorem from orbit-classified near-misses; separately, the asymptotic lower frontier remains the alignment code's distance distribution |
| [C862 — Paper III ceiling and theorem-upgrade research](../clebsch-tasks/c862-paper-iii-ceiling-upgrade-research.md) | active advisory research; theorem packet delivered, no manuscript edit | test characteristic three against the split Mukai–Umemura model over `Z[1/10]`; keep open |
| [C761 — Paper IV q13 passant code](../clebsch-tasks/c761-paper-iv-q13-passant-code.md) | active; structural manuscript and local release green; public release blocked on C834 | after C834, pin the public package, run isolated replays, seek publication authority |
| [C901 — Paper IV reviewer dossier and cold-review programme](../clebsch-tasks/c901-paper-iv-reviewer-dossier.md) | active standing programme until explicit author closure | layered-exposition pass, then a C894-style pre-draft matrix for the four core frame-correspondence claims |
| [C834 — Paper IV full Lean release closure](../clebsch-tasks/c834-paper-iv-full-lean-release-closure.md) | active; 77 of 88 audit terminals clean | close remaining native decisions (weight-ten profile shards, automorphism anchors, fixed-point exhaustion), then build release surfaces |
| [C857 — Paper IV Lean standards closure](../clebsch-tasks/c857-paper-iv-lean-standards-closure.md) | queued after C834 | consume C834's API, close every trust/statement/transcript/provenance gap, run the rejecting release verifier |
| [C892 — Paper II Lean and trust-boundary review/remediation](../clebsch-tasks/c892-paper-ii-lean-trust-boundary-review.md) | reopened by explicit user instruction; prior MAJOR/NO-GO report is the acceptance baseline | close cheap trust-boundary defects, freeze manuscript-level formal interfaces, prove every remaining assertion |
| [C682 — Hitchin–Clebsch exploration](../clebsch-tasks/c682-hitchin-structural-exploration.md) | active; exact optimal finite code ladder `E_8:[120,9,56] -> E_7:[28,7,12] -> E_6:[27,6,12]`; Paper-IV reconstruction ladder complete; first unrestricted column-completion gate is impossible | user decision: signed 56-root phase fold, affine `E_9/E_10` transfer lift, optional preprojective successor, or promote the code ladder |
| [C756 — all-k conic-filling classification](../clebsch-tasks/c756-all-k-conic-filling.md) | active open math; `k=12,13,14` layers impossible over every finite field; `q=25,27,81` closed by an exhaustive coherence census through `q<=127` and `q=169` | compute the `AGL(1,q)` coherence spectrum in closed form and attack its 4/3 clique-bound shortfall, or prove the determinantal/quadratic saturated gates |
| [C894 — unnumbered saturated-exterior/local-Paley companion](../clebsch-tasks/c894-saturated-exterior-paley-companion.md) | active; claim–proof–citation matrix frozen; no manuscript exists | send narrowed institutional-index and external-specialist packets, record verdicts, decide title/venue |
| [C811 — quadratic-twist specialization](../clebsch-tasks/c811-quadratic-twist-specialization.md) | queued; math only, paper promotion excluded | stress-test the fibre-recovery claim, delimit standard Kummer precedence |
| [C813 — harmonic restriction generalization](../clebsch-tasks/c813-harmonic-restriction-generalization.md) | queued; math only, paper promotion excluded | compute bounded `A_5`-branching, Petersen-channel eigenvalues, exact restriction scalars |
| [C896 — corrected universal finite-group socle theorem](../clebsch-tasks/c896-corrected-universal-socle-theorem.md) | queued future mathematics; independent of Paper II | run `q=9,25` and exponent-three reconnaissance, then attempt a carry/borrow theorem only if the data support one |
| [C968 — sparse-shadow reconstruction and canonicalization](../clebsch-tasks/c968-sparse-shadow-reconstruction-canonicalization.md) | Papers I, II, IV, and V canonicalization, full automorphism, reconstruction, independent replay, zero-allocation, golden/backend gates green; Paper III remains at its exact source gate | the owning Paper-III stream must freeze its complete named export; then resume that adapter's action/arithmetic and reference-orbit gates |
| [C1102 — cubic-phase codes companion note (writing task)](../clebsch-tasks/c1102-cubic-phase-codes-companion-note.md) | 12-page draft exported to `~/src/math-papers/clebsch-cubic-phase` (`5ab613c`); clean; standalone checks/PDF identity pass; report `notes/2026-09-07-c1102-export-preparation/REPORT.md` | blind audience comparison and author publication decision; no public release yet |
| [C1422 — Paper VI: icosahedral cubic pencil](../C1422/index.org) | DONE 2026-12-10; released v0.1.0/v0.1.1 | none; the card records reports, decisions and export |
| [C1436 — Paper VI Lean formalization](../C1436/index.org) | todo | scoping report (claim inventory, coverage, route per tier), then author decision on scope; read lean/AGENTS.md first |
| [C1420 — Clebsch series repairs and joint series-map pass](../C1420/index.org) | todo; now also owns adding Paper VI and poem line VI to Papers I–V | after C1418; one forward release per paper |
| [C1419 — clebsch-rigidity release chain](../C1419/index.org) | todo; owns the uncommitted AI-disclosure edit in `papers/clebsch-rigidity/` (Tavis's text; untouched) | author decision on the disclosure edit, then the chain |
| [C1428 — universal section of R over Q(h)](../C1428/index.org) | started; ξ = ±κ(P₂) is now Paper VI Thm B(iii) | generic Mordell–Weil lattice; why P₂ (Paper VI open problem 1) |
| [C1431 — equivariant Torelli for the pencil](../C1431/index.org) | todo | arithmetic group Γ; Aut(X_t) = A₅ off Fermat/Klein; point counts determine z? |
| [C1432 — Klein's cubic at 11; collision primes](../C1432/index.org) | todo | PSL₂(11) → conic stabilizer of the Clebsch hexagon; A₁₀ vs DLR's A₂; B₃/𝔽₇ at the Klein/(−8) collision prime 7 |
| [C1433 — instanton reconstructs the icosahedron](../C1433/index.org) | todo | uniqueness of the invariant twisted quintic; Hitchin full-text read |
| [C1434 — cubic-phase magic via a_p(R_z)](../C1434/index.org) | todo | dictionary from clebsch-cubic-phase observables to point counts; closed forms at p ≡ 2 mod 3 |
| [C1435 — Bring's curve and the Segre cubic](../C1435/index.org) | todo | explain Braden–Disney-Hogg's two unexplained quotient isomorphisms by S₆; correspondence with the member z = −2 (shared 50a) |
| [C1006 — extremal-shell publication routing](../clebsch-tasks/c1006-extremal-shell-publication-routing.md) | queued; C1005/C1008 plus C1010 parity and universal one-bit packets frozen; decision only | test one-bit coherent generation against C968 and banked families, then choose Paper IV strengthening, series synthesis, spinoff, or reusable-lemma status |

C756 optional stuck-state/review reading:
[`c756-proof-expert-dossier.md`](../clebsch-tasks/c756-proof-expert-dossier.md).
C682's dense working record is a separate lookup surface, not this table:
`2026-07-13-clebsch-c682-archive.md`.

C321 remains conditional and is not triggered: the final Paper I review found
no missing proof obligation.

Every card in `notes/clebsch-tasks/` not listed above (C577, C713, C714,
C751–C753, C762–C764, C703–C712, C721–C726, C730, C733, C744–C750, C792,
C797–C803, C809–C810, C812, C822, C831–C832, C856, C860, C863, C875,
C895–C898, C902–C903, C905–C906, C911) is complete or superseded; see the
card itself or the archive for closure detail — none is a live frontier.

C943 closed on 2026-09-12: all terminology mirrors verified, including Paper I’s
matching 27-check authority/mirror release. Report:
`../2026-09-12-paper-i-release-continuation.md`.

## Released-paper corrections and novelty tracks (C866–C878, need cards)

The exceptional-code-ladder cluster below still has no task card of its own — a
lane-hygiene gap, not a routing decision. Until a card exists, the pointer is
authoritative; do not re-derive it from git history.

- **Released-paper corrections (C876, C877, C878) — applied and verified
  2026-08-19; nothing owed in any manuscript.** Paper III's benchmark sentence
  and two-graph attribution landed in `efc76fb98` and `a9f14ebf6`
  (`papers/clebsch-passages/sections/05-golden-operator.tex`), the same
  attribution repair landed in Paper I, and Paper IV now credits Madison–Wu's
  module theorem at the published pinpoints Theorem 5.1(i) and Corollary 5.4
  (C877's report quotes the arXiv preprint numbering 6.1(i)/6.3; C901's
  2026-08-09 audit reconciled the two). Two residuals, neither a manuscript
  edit: the C878 certificate pins a SHA-256 of `05-golden-operator.tex` that
  drifted in `b19233879`, so
  `notes/2026-08-05-c878-aligned-faithfulness-independence.py --write` plus a
  refreshed `.sha256` is owed once C919's page-1 de-branding settles — its
  mathematics replays green; and C876's "biangular tight frame" citation and
  `2-(10,5,16)` enumeration items belong to the golden-operator programme, not
  to any Clebsch manuscript. The standing bounded negative is unchanged: the two
  Seidel two-graph surveys remain unobtained, as `literature-boundaries.md`
  records.
- **Exceptional code ladder (C865–C875).** Research track, no manuscript.
  Novelty is largely dissolved — do not start a manuscript on this track; the
  tower `120-56-28-27` is classical (Gosset/Schlafli/E6 graphs), and the fold
  is Brouwer–Shult 1990. Two narrow live frontiers remain: the parabolic
  deficit (unexplained, grows 0 at rank five to 4 at rank nine) and whether
  120 points of `PG(8,4)` sit in four-general position under a large proper
  subgroup of `O_8^+(2)` (not expected to work). Reports:
  `../2026-08-05-c682-e8-root-pair-ladder.md`,
  `../2026-08-05-c865-e9-affine-level-code.md`,
  `../2026-08-05-c867-ladder-record-attack.md`,
  `../2026-08-05-c866-exceptional-code-ladder-literature-audit.md`,
  `../2026-08-05-c869-paper-iv-series-literature-audit.md`,
  `../2026-08-05-c871-fold-tower-literature-audit.md`.

Next lane-hygiene step: allocate one card for the exceptional-code-ladder
cluster — do not split it into one-line cards — and retire this section.

## Companion-export chain

The previously recorded four-path base-manifest blocker is cleared:
`TARGET_MANIFEST.json` matches every listed source at finitegeom `f7b9743`
(verified 2026-09-12). Paper I's 96-module human-gate closure is unchanged from
`b871c10`, and a fresh guarded current-head receipt passes. See
`../2026-09-12-paper-i-release-continuation.md`. Check each area's current
export gate when exporting; the old base-reseal diagnosis is not a live blocker.

## Lane boundaries

This lane owns the six Clebsch paper roots, the preserved mega-paper
fallback, Clebsch checkers/reports, the top-level `sparse-shadow/` Cargo project
under C968, and exact Clebsch queue rows. It does not
own Baer, alternate-orbit, gem-mining, golden, crowns, or (as of 2026-08-15)
`cubic-threefolds` work. Cross-lane results are
read-only until an owning split-paper task explicitly admits them.

The companion discovery log is `notes/2026-07-14-clebsch-discovery-track.md`.
Logging an observation neither allocates work nor adds it to a paper.

## Working and historical indexes

- Trilogy venue strategy:
  `../2026-07-30-clebsch-trilogy-venue-strategy.md`.
- Live task detail: `notes/clebsch-tasks/`.
- C682 thematic lookup and chronology: `notes/handoffs/2026-07-13-clebsch-c682-archive.md`.
- Full accumulated handoff history: `notes/handoffs/done/2026-07-13-clebsch-lane-archive.md`.
- Retired mega-paper planning redirect: `notes/2026-07-20-clebsch-paper-planning.md`;
  full superseded record: `notes/2026-07-20-clebsch-paper-planning-archive.md`.
- Mega-paper independent cold read: `notes/2026-07-23-c320-independent-cold-read.md` — fallback only.
