# Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve

**Status: revised draft, December 2026.** Tavis Rudd. The manuscript has
complete statements and proofs and has been revised after one referee report.
It is not released.

[Read the draft](sym5_fano_selmer.pdf)

For the elliptic curve `y^2 = x^3 - x^2 - 77x + 289` (Cremona label 176c2),
the Fano surfaces of two cubic threefolds with icosahedral symmetry give two
homologically trivial cycles on the fifth power of the curve. The paper proves
that their Abel–Jacobi classes form a basis over the seven-adic integers of
the integral Bloch–Kato Selmer lattice of the twisted symmetric fifth power
of the Tate module. The proof is computer-assisted and assumes no Riemann
hypothesis. The order of vanishing of the symmetric-fifth L-function at the
central point is shown to be zero or two; exact order two appears only as a
conditional remark.

## How the proof works

- Lower bound. A linear functional on Abel–Jacobi classes is defined at a
  good prime by intersection with two graphs of Frobenius. It is computed
  from the lines fixed by twisted Frobenius maps on the reduced cubic. Its
  values on the two cycles at 23, 97 and 653 are (0,1), (3,0), (5,2) modulo
  seven; every two rows are independent.
- Upper bound. The residual representation is the kernel of a moment map on
  an induced representation, which turns the bound into a Kummer problem in a
  field of degree 48 with four unit directions and one class-group component.
  Two necessary conditions cut the units to rank two. The class-group
  component vanishes by a relative class-number identity, a bound on a unit
  index and a certified value of the L-function of a Hecke character of an
  octic field.

## Proof and evidence boundary

Both theorems depend on certified computations. Section 7 of the manuscript
says, for every computation, whether it produces a result or verifies a
witness, what is exact and what is a rigorous numerical bound, and which
second route exists; it also describes four controls that reach the decisive
numbers by a second route. The computational supplement in `verification/`
contains every program, compact output and replay command; it will be archived
with the article. Bibliographic fields that have not been checked
against a source are marked `UNVERIFIED` in `refs.bib` and appear so in the
bibliography of the draft.

Not in this manuscript: the mirror-field descent, the Fricke-seed family and
the Heegner-point computations of the source task.

## Build

From this directory:

```text
make          # lint and build
make check    # also fails on any LaTeX warning
```

## Where things are

- `sym5_fano_selmer.tex`, `sections/`: the manuscript.
- `claim-proof-novelty-ledger.md`: one row per claim with labels, proof
  status, review verdicts and controls. Novelty verdicts are its rows N1-N3
  only; this README carries none.
- `literature-audit.md`: the literature audit, the imports the draft cites,
  and their read depth.
- `verification/`: the computational supplement. Its `README.md` gives every
  program with its role, replay command and run time; `SHA256SUMS` lists the
  hash of every file.
