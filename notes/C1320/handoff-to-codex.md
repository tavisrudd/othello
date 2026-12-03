# Hand-off from the Claude session to Codex (2026-12-02)

The Claude session is low on quota. The work below was planned for Claude
sub-agents and now passes to Codex. Ownership changes accordingly: Codex may
write under `notes/C1318/`, `notes/C1320/`, `notes/C1313/` and
`papers/elliptic-integral-hodge/` for these items.

## State

- Paper A v1: `papers/elliptic-integral-hodge/`, commit `d5d1daefa`, 31 pp,
  `make check` passes. Title: "The Integral Hodge Conjecture in Codimensions
  Two and Three for Products of Elliptic Curves". Theorem 1.1 (codimension
  2/3 on all elliptic products) and Theorem 1.2 (all powers of four curves,
  with `lem:straightening`, `lem:merge-kernel` and a complete Prop 6.1).
  Ledger: `claim-proof-novelty-ledger.md` (novelty rows N1–N7; A18 = four-curve
  theorem). Fallback for Prop 6.1 (unused): `sections/05a-four-curve-powers-fallback.tex`.
- Cold referee report (major revision, now answered): `notes/C1318/cold-referee-report.md`.
- Independent reviews: `notes/C1320/report--four-five-type-review.org`
  (four/five-type verified; merge-kernel equality proved),
  `notes/C1320/report--octet-association-test.org` (control passes; two-generator
  octet generated; detection needs second-order jets; no undetected functional).
- Literature audit: `notes/C1314/literature-audit-paper-a.md` (follow
  `notes/literature-audit-conventions.md`).

## Items, in order

1. **Focused cold re-read of Paper A Section 6** with a fresh `gpt-6-astra`
   sub-agent, PDF only, journal-style: the new `lem:straightening`,
   `lem:merge-kernel`, the δ^j simultaneous-basis induction and the ballot-path
   multiplicities in Prop 6.1. Note: the draft uses the leading-monomial
   independence argument; the C1320 review recommended a dimension count.
   Save as `notes/C1318/cold-referee-report-section6.md`; fix what it finds.
2. **Audit addendum for Theorem 1.2's novelty sentence** in
   `notes/C1314/literature-audit-paper-a.md` (read-depth on every source,
   triple citation counts if a citing set is enumerated, MathSciNet NOT
   COVERED), then a ledger row before any manuscript text. Re-screen rStation
   on release day.
3. **Bibliography**: complete the UNVERIFIED fields in Paper A's `refs.bib`
   (Imai, Grabowski, Milne, Totaro, Murota, Sauer) only from consulted sources.
4. **Release prep for v1** (ask the user before any mirror, push or DOI):
   per `notes/export-and-mirror-conventions.md`.
5. **A-minus (C1320, already yours)**: separation mod p for eight slots; next
   independent check suggested by the octet test: characterize the detecting
   locus in the second-order plane family and search for non-cyclic octets
   outside the stretched family.
6. **A-path target 1 (C1313)**: on the very general principally polarized
   fourfold with real multiplication by the integers of Q(ζ16)^+, decide
   algebraicity of θ³/3!. First step: write the monodromy cone at one cusp as
   quadratic forms on Z^4 and compute its matroid (Engel–de Gaay
   Fortman–Schreieder hypothesis check); separately test whether a
   hyperelliptic genus-four subfamily with this real multiplication exists.
7. **A-path target 2**: minimal class on principally polarized abelian
   varieties isogenous to E^g with glued lattices; first step: test the matroid
   theorem's hypotheses on the smallest glued four-dimensional lattice with all
   elliptic degrees even.
8. **Companion card C1321**: integral Tate conjecture for products of elliptic
   curves over finite fields (ordinary via Frobenius torus as the CM case;
   supersingular via a quaternionic analogue). See [C1321](../C1321/index.org).

Other open cards from this session: C1314 (paper scaffolds; Paper B
`papers/sym5-fano-selmer/` needs its source reports read before drafting),
C1315–C1317 (Lean, v2; standard and structural-proof principle in the cards),
C1319 (split the CM threshold note).

## Codex uptake, 2 December 2026

- **Paper A.** The focused fresh Astra report is in `notes/C1318/cold-referee-report-section6.md`. It recommended minor revision. Its mathematical input was text transcribed from the typeset PDF because the reviewer could not open the file directly. The terminal saturation argument, endpoint convention and split injection for the sharp exponent are explicit in the revised Section 6. Both headline statements are unchanged. Theorem 1.2 has an audit addendum and comparison row N8; MathSciNet remains outside coverage. The six requested bibliography records were checked.
- **Release preparation.** At `e90c89d59`, the local 31-page PDF passes `make check`; all four packaged supplementary outputs and the Appendix A certificate reproduced. The native replay verified 262 binary rank jobs. The read-only exporter plan selects 36 files and its audit gives zero findings. Release-day rStation screening and author approval precede any mirror. No mirror, external push or deposit was performed.
- **Eight slots.** `notes/C1320/report--octet-last-row.org` gives the exact functional test on each last-row fibre of the second-order family and computes one explicit detecting disk of measure 1/96. It persists on an octet outside the stretched family, distinguished by the parity distribution of pair distances. Arbitrary finite-depth separation remains open.
- **Minimal classes.** `notes/C1313/report--minimal-class-cusps.org` computes the rational Hilbert modular cusp forms and tests an explicit indecomposable glued elliptic fourfold. Nonzero rational monodromy has rank four in both families, precluding the direct rank-one matroid test. The report constructs a nonconstant genus-four hyperelliptic family with integral real multiplication by the full real cyclotomic order. The two very-general minimal-class questions are still open.
- **Glued fourfolds.** [Proper-support curve lattice](../C1313/report--proper-curve-lattice.org) computes the integral Hodge curve lattice modulo all classes on translates of proper abelian subvarieties. It is the additive group of the field of four elements in the path example and of the field of sixteen elements in a second example. In each field the minimal class maps to one. Any cycle representing it must therefore involve a curve generating the whole fourfold.
- **Five deep slots.** [Five-to-three evaluation](report--five-pinned-associations.org) proves that for five distinct fixed rays and sufficiently large minimum depth, projected abelian subvarieties and proper products generate the entire eight-dimensional pinned image. If the three fixed shallow lattices lie in a common apartment, they generate the full integral multilinear block at every prime. The general branching triple retains a rank-six kernel to address.
- [C1321](../C1321/index.org) owns the finite-field integral Tate companion.
