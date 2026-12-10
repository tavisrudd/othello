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
