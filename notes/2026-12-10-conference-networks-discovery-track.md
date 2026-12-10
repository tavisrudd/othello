# conference-networks discovery track

**Lane**: `conference-networks`

Append-only companion for incidental observations (conventions: `notes/discovery-track-conventions.md`).

### 2026-12-10 — off-torus kappa >= 6 ground states are fixed points of a Galois-twisted real structure

**Provenance:** C1417, exact sign-case solve on the hexagon spaces (`notes/C1417/c1417_hex_trivial.py`,
`notes/C1417/hex_trivial.out`; report Sec. 7.2, Mystery 5).
**Was I looking for this?:** no — the solve was deciding whether real `kappa >= 6` points on the
hexagon spaces are only vertices and fully degenerate arcs.
**Observed / musing:** the 12 non-unimodular solutions have block values in `{±u^k : k = ±1, ±2}`,
`u = 2 + sqrt3`, with `x y = -1` (type I) or `y = -x^2` (type II). Since `N(u) = 1`, Galois conjugation
`sigma` acts as inversion on them, so every one is fixed by `c -> 1/sigma(c)`: the real structure
`z -> 1/conj(z)` of the ground locus with complex conjugation replaced by `sigma` of `Q(sqrt3)`.
That explains norm `±1`; integrality (being units, not just norm-one elements of `Q(sqrt3)`) is not
explained.
**Why it may matter / strongest question:** Conjecture U (C1403) predicts algebraic-unit coordinates
for ground states. Are all `kappa`-jump ground states of `X_C` with coordinates in a real quadratic
field fixed by such a twisted real structure, and does integrality come from the integral shape of
the ground equations?
**Evidence:** CHECKED (exact solve output, by inspection)
**Status:** open lead

### 2026-12-10 — a possibly new SRG(50,21,8,9) with automorphism group D14

**Provenance:** C1403 combinatorics audit (`notes/C1403/2026-12-10-novelty-audit-combinatorics.md`,
Secs. 2.3 and 8; scripts copied to `notes/C1403/scratch-replay/`, uncertified).
**Was I looking for this?:** no — the audit was checking whether the counts 6, 130, 5726 are known.
**Observed / musing:** the 5726 binary +7 states of Paley(49) form three PSigmaL(2,49) orbits,
350 + 1176 + 4200, giving three SRG(50,21,8,9) with groups of order 336, 100, 28. The order-28
(`D14`) one is not in Spence's 18 nor in Maksimović 2023 Table 8.
**Why it may matter / strongest question:** a new strongly regular graph is a table entry for the
SRG-enumeration community; low relevance to this lane. Needs an independent recount and adjacency
comparison before any claim.
**Evidence:** CHECKED (one auditor scratch computation, nauty canonical forms)
**Status:** open lead (assessed low priority on 2026-12-10: small audience)

### 2026-12-10 — counterexample to Bras's Remark 6 (non-coercive g with e^{-g} integrable)

**Provenance:** C1403 theory audit (`notes/C1403/2026-12-10-novelty-audit-theory.md`, Sec. 6.4 item 1).
**Was I looking for this?:** no — the audit was checking pre-emption of C1404 Theorems A-C.
**Observed / musing:** Bras (arXiv:2101.11557v2, Remark 6) says coercivity is necessary for
`e^{-g}` in `L^1`. `g = (y1^2+y2^2) y3^2 + (y1^2+y2^2)^2` on `R^3` vanishes on the `y3`-axis yet
`int e^{-g} < infinity`; it is in the C1404 Theorem A class (`kappa = 3 < 2 r~ = 4`).
**Why it may matter / strongest question:** sharpens the positioning of the non-coercive results
against Bras, the closest predecessor.
**Evidence:** REASONED (closed-form integral)
**Status:** open lead

### 2026-12-10 — templates for Conjecture T (order-26 hop timescale)

**Provenance:** C1403 theory audit, Sec. 6.4 items 4-5.
**Was I looking for this?:** no — pre-emption check of the statics theory.
**Observed / musing:** Hsu arXiv:2511.21548v3 condition (1.2) (vertex-volume dominance gives a
vertex Markov chain at entropic time scales) and Berglund-Gentz arXiv:0807.1681v2 Thm 3.5 (quartic
transverse direction in a capacity) are the two ingredients C1404's Conjecture T needs.
**Evidence:** abstract/partial reads only (see the audit's read-depth fields)
**Status:** open lead
