# Dyadic diagonal formula and leading-coefficient checks

Run from this directory in the exported paper tree:

```sh
bash replay.sh --check
```

This portable mode needs Python 3.10 or later, `bash` and SymPy 1.14.0.
If available, `uv` selects the pinned SymPy dependency; otherwise install
it in the active Python environment. Python 3.14.8 was used originally.
All paths resolve relative to this bundle. Replay regenerates the exact
certificate and finite transcript, compares them byte for byte, and
checks source and bundle hashes and byte counts.

## Shared inputs and scope

No mathematical input file is copied. The root coefficients and both base-point
ordinates are read from the actual assignments in
`../stage4-marking/marking.rs` through the existing sibling
`../ternary-diagonal/inputs.py`. The quotient coefficients and dual
three-line abscissa are extracted from the assignments in
`../dyadic-mixed/identities.py`, function `torsion_check`. Those sources
are pinned by relative path, SHA-256 and byte count in
`source-manifest.json`. The sibling torsion and incidence experiments
are not rerun; only their stated formula inputs are reused. The generic
implementation utilities `native-env.sh` and `manifest.py` were copied
and adapted from `../diagonal-anchors/`. They are implementation files
in this bundle, covered by its manifests; their origin is separate from
the three shared mathematical input files pinned above.

All results here concern equations, polynomial degrees, leading
coefficients and specified valuations. They establish no geometric
extension, finite-flat kernel comparison or trait statement.

## Exact checks

The actual raw ordinate formulas give, identically with `z=s^2`,

```text
y(A)/(-108) = (z+27)(z+8s+3)-128s
y(B)/108 = 128+(z+27)(z-5).
```

For both R and C the checker verifies the actual short discriminant
`Delta=-16(4A^3+27B^2)`. It then reduces the cleared numerators modulo
`U^6-Delta`, with `a=A/U^2` and `b=B/U^3`, obtaining

```text
-16(4a^3+27b^2) = 1
(1+64a^3)/(-27) = 16b^2.
```

The ordinate substitution `y_old=Y+h/2`, with `h^2=4b`, gives exactly
`Y^2+hY=X^3+aX`. A finite nonzero two-torsion point has `Y=-h/2`.
With `T=-X/Y`, hence `X=hT/2`, the full substituted equation yields

```text
T^3+(4a/h^2)T+2/h = 0.
```

Its degree is three and leading coefficient one. The opposite parameter
`T=+X/Y` instead gives monic constant `-2/h`; the sign-control difference
is `4/h`, a nonzero rational function. Thus the stated minus sign and
positive constant agree.

For C the actual dual abscissa is `x3=-9(z-5)(z+27)`. The checker factors
its three-division polynomial by `3(x-x3)`, leaving a monic cubic,
and verifies the squared ordinate is not the zero polynomial. The
normalized abscissa is `x3/U`; substitution into the normalized
three-division polynomial also vanishes. These are generic division-
polynomial identities, not a finite-flat comparison.

The same source polynomials give, by rational cancellation before either
anchor specialization,

```text
(x3/U)^6 = (z+27)^4/(4096*z^3) = 16*T_base^4/z^3,
T_base=(z+27)/16.
```

`T_base` is distinct from the two-torsion parameter above. The cancelled
expression has value `256/125` at the chordal anchor and value zero at
type II. On `z=-27+t^6` its first term is
`-t^24/(4096*19683)`; on `z=5+t^2` its order is zero with leading
coefficient `256/125`. This checks both anchor limits despite the raw
numerator and discriminant vanishing there.

## Covers, targets and leading data

`certificate.json` records polynomial degree, lowest nonzero order and
its exact leading coefficient for A, B and Delta on both covers:

| Cover | A orders, R/C | B orders, R/C | Delta orders, R/C | U order |
|---|---|---|---|---|
| `z=5+t^2` | 4 / 4 | 6 / 6 | 12 / 12 | 2 |
| `z=-27+t^6` | 6 / 6 | 6 / 6 | 12 / 12 | 2 |

Consequently the recorded normalized a orders are 0 / 0 at the chordal
cover and 2 / 2 at type II; normalized b has order zero in both.
The dual abscissa has raw order 2 or 6 and normalized order 0 or 4.
Leading coefficients of normalized a and b depend on the chosen root
of the leading unit of Delta; no numerical branch is chosen here.

At both ordinary target parameters `z=-11` and `z=-729/11`, both curves
have `v2(A)=15`, `v2(B)=20`, `v2(Delta)=44`. Thus the normalization data
are `v2(U)=22/3`, `v2(a)=1/3`, `v2(b)=-2`, `v2(h)=0`.
For C, `v2(x3)=8` and `v2(x3/U)=2/3`. These are exact rational valuation
calculations at the two fixed parameters. In particular,

```text
-729/11+27 = -432/11,     v2(-432/11)=4.
```

The two-torsion cubic's linear and constant coefficients have valuations
`7/3` and `1`. After `T=pi*q`, `pi^3=2`, and division by `pi^3`, the
linear coefficient has valuation `5/3` and the constant is `1/h`, of
valuation zero. No reduction statement outside these supplied inputs
is asserted.

At the two anchor values and two ordinary targets the output also
reduces each raw ordinate to `c+d*s`, records its rational norm
`c^2-z*d^2`, and checks norm valuation 18. The parameter has residue
5 modulo 8 in each case; the recorded half-norm value is 9. This is
explicit conjugate-coordinate norm data, not a uniform assertion about
all parameters in the disk.

## Native first, Evolve next, symbolic algebra last

The actual initial calculation used native Ergodis before the bounded
Evolve holdout, then SymPy only for algebra those interfaces do not
supply: rational polynomial identities with `U^6=Delta`, denominator
clearing, leading coefficients and rational 2-adic valuation data.
Finite-field evaluations alone cannot establish these identities.
No SageMath or numerical tolerance is used.

Repeat the full order from this bundle directory in a compatible
Ergodis shell. Set the three variables to absolute paths; the command
runs the bundle-relative replay inside the core's pinned shell:

```sh
export ERGODIS_SOURCE=/path/to/ergodis
export ERGODIS_RLIB=/path/to/libergodis.rlib
export EVOLVE_RUNNER=/path/to/runner
nix develop "path:$ERGODIS_SOURCE/nix" -c bash ./replay.sh --native
```

The native driver includes the actual marking source. For s=2,3 in
F23 and F47, it evaluates both raw identities, both normalized curve
identities, the two-torsion substitution at four distinct parameter
values and the dual three-line equation. Sixth roots and nonzero h are
chosen by deterministic ascending enumeration. Ergodis reduces the
residual rows. Correct equations have rank zero; perturbing one right
side by one gives rank one. For the cubic this changes its constant,
so all four evaluation residuals are perturbed. There are 56 recorded
cases. Their seven formula types are numbered 0–6 in that order.
Portable exact evaluation independently reproduces all rows.

Evolve trains on twenty-eight cases at 23 and passes all twenty-eight
withheld cases at 47, including fourteen perturbed controls. It learns
`perturbed_equation == 0`. This is a bounded runner/control check,
not a general algebraic or geometric rule.

Optional mode requires Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, library SHA-256
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`,
and runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
There are no machine-specific default paths or workspace builds.
Compilation has a 120-second timeout, Evolve a 30-second timeout and
replay a 4 GiB virtual-memory limit. Temporary work stays here and is
removed on exit.

The trust boundary includes the pinned shared formulas, SymPy exact
polynomial arithmetic, standard-library Fraction valuations and the
stated local coordinates. Independent checks are native construction
and Ergodis residual ranks versus portable rational evaluation.
The bundle contains no geometric argument or closure decision.

`SHA256SUMS` and `sizes.txt` cover the README, scripts, exact output,
finite transcript and manifests. New Python files are formatted with
Black 25.1.0 for Python 3.10. After a deliberate regeneration,
`python3 manifest.py --write` refreshes the manifests.
