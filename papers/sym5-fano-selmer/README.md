# Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve

**Status: draft scaffold, December 2026.** The section files hold theorem
statements, their source reports and review status, and proof outlines as
comments. No proof is written out yet and no PDF is released.

For the elliptic curve `y^2 = x^3 - x^2 - 77x + 289` (Cremona label 176c2),
the Fano surfaces of two cubic threefolds with icosahedral symmetry give two
homologically trivial cycles on the fifth power of the curve. The paper proves
that their Abel–Jacobi classes form a basis over the seven-adic integers of
the integral Bloch–Kato Selmer lattice of the twisted symmetric fifth power
of the Tate module. The proof is computer-assisted and assumes no Riemann
hypothesis. The order of vanishing of the symmetric-fifth L-function at the
central point is shown to be zero or two; exact order two appears only as a
conditional remark.

Not in this manuscript: the mirror-field descent, the Fricke-seed family and
the Heegner-point computations of the source task.

## Build

From this directory, run:

```text
make
```

`make check` additionally fails on LaTeX warnings; the scaffold does not pass
it yet.

## Where things are

- `claim-proof-novelty-ledger.md`: one row per claim with proof source,
  review verdict, v1 and v2 proof routes and computational supplement. No
  novelty statement exists yet.
- `literature-audit.md`: audit skeleton and the searches still required.
- `verification/README.md`: the certificates the paper cites, with hashes and
  replay commands.

## Source task cards

- C1308 (`notes/C1308/`): start with `2026-12-01-research-summary.md`,
  `report--176c2-basis-reader.org`, `2026-12-01-fable-cold-referee-report.md`
  and `2026-12-01-referee-response.md`.
- C1305 and C1307: the cycle construction and the Frobenius-graph calibration.
- Lane outline: `notes/cubic-threefolds/findings.org`, anchors `#basis` and
  `#analytic`.
- C1314 (`notes/C1314/`): this scaffold.
- Companion manuscript: `papers/elliptic-integral-hodge/`.
