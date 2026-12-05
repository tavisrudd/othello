# Local ternary diagonal identities and generic raw bases

Run from this directory:

```sh
bash replay.sh --check
```

Portable replay needs Python 3.10 or later, `bash` and SymPy 1.14.0.
If `uv` is installed it selects that pinned dependency; otherwise install
SymPy 1.14.0 in the Python environment. Python 3.14.8 was used originally.
All paths resolve relative to the bundle. Existing paper sources are read
directly and pinned in `source-manifest.json`; none is copied. The bundle
needs its surrounding paper tree, but no private source tree or notes.
Replay recomputes the exact certificate and the finite transcript, compares
both byte for byte and verifies source and bundle hashes and byte counts.

## Actual input formulas

`inputs.py` extracts the root A, B and both raw point coordinates directly
from `../stage4-marking/marking.rs`, the assignments in `marking`.
`check.py` reads the existing short Gauss coefficients from
`../frames/denominator.org` and applies its stated short-model scale
`h^2=(z-5)(z+27)`, with coordinate factors `(6h)^2,(6h)^3`, to get C.
The polynomial-incidence convention is the one printed in
`../../sections/marked-source-proof.tex`.

The two small generic line recipes in `incidence-inputs.json` are the only
vendored geometric input formulas. Coordinates are ordered `(a,b,x,y,w)`:

| Raw point | Transport matrix over F5 | Line in parameter n |
|---|---|---|
| A | `(1,1,3,4)` | `(1-n,n,n+1,n,1)` |
| B | `(0,2,2,3)` | `(-n,1,n,-1,n+1)` |

The checker reconstructs these two lines from the recorded label
permutations and base edges. It substitutes each into the generic pencil
and verifies that its cubic restriction vanishes identically.

## Generic incidence certificate over Q(s)

The generic computation is stronger than checking the displayed points
on R at two markings. In the function field Q(t), `incidence.py` forms
`q=Ly*Lw-t^2*x^2`, inverts Lw modulo q, and uses the actual positive
ordinate convention

```text
u=t*x/Lw
r=(w+u*y)/Lw
X=alpha*u^2+beta/3
Y=alpha*r.
```

Here alpha and beta come from the residual incidence cubic defined in the
printed construction. The checker reduces X and Y modulo q, computes
the chord slope and the sum of its two endpoints, then applies
`t=6/(s-1)` and scales by `k^2,k^3`, with `k=18(s^2+3)/(s-1)`.
The result equals each corresponding point formula extracted from Rust
identically over Q(s), including the ordinate sign. It independently
checks the incidence endpoints on the root curve modulo q and the
summed point on R.

The output records q, the generic point sum, and factored nonzero
numerators and denominators for the leading coefficient, discriminant,
resultants with Lw and the ordinate numerator, linear chord abscissa,
incidence normalization and root scale. It also records the cleared
bivariate rational coordinates u and r for both recipes. Each denominator
is a nonzero polynomial, not an assertion of validity at all special
parameters. No new evaluation at exceptional denominator zeros is made.

SymPy is used because this stage requires inversion and reduction in a
quadratic incidence algebra over the rational function field Q(t).
The preceding finite native and Evolve interfaces do not supply those
identities. Exact rational polynomial equality and nonzero polynomial
checks use no numerical tolerance or random specialization.

## Curve identities, unit charts and finite rotation

The same certificate verifies:

- both displayed generic points lie on R;
- the short discriminants factor as
  `2^12*3^12*z*(z+27)^2*(z-5)^6` for R and
  `2^12*3^12*z^3*(z+27)^2*(z-5)^6` for C;
- `j_R=(z+3)^3*(z+27)/z` and
  `j_C=(z+243)^3*(z+27)/z^3`, by clearing denominators;
- on the unit z chart their F3 residues are `z^3,z`, respectively;
  on `z=729*h` they are `1/h,1/h^3`; at residue z or h equal to
  one, both invariants equal one;
- the explicit bivariate marking substitutions `s=a/b` and `s=27a/b`
  clear as `b^8*A`, `b^12*B` in Z[a,b], for both curves. The root
  point equations also clear as polynomial identities, using
  `b^4*X` and `b^6*Y`. These are homogeneous substitutions for the
  two unit marking charts, with b nonzero;
- on `y^2=x^3-x` over F3 the three nonzero two-torsion points
  `(0,0),(1,0),(2,0)` are rotated by x to x+1;
- arithmetic on the given input gives `2*537477120=1074954240`
  and `1074954240/243=4423680`.

The unit-chart residues are rational-function reductions, not special
values of the singular raw short equations modulo three. They neither
construct a universal good model on a fine node nor establish that a
particular twist or based map extends there.

## Integral short-root model at the reciprocal endpoint

The checker also substitutes `x_old=9X+3(Z-5)(Z+27)`, `y_old=27Y`
into the actual root equation and verifies, with no specialization,

```text
Y^2 = X^3+(Z-5)(Z+27)X^2+8(Z-5)^2(Z+27)X+16(Z-5)^3(Z+27)
Delta = 2^12*Z*(Z-5)^6*(Z+27)^2.
```

Here `Z=1/h` is a unit near -11. It additionally checks the coefficient
relation between `R_(1/h)` and `C_(729h)`: the respective A and B ratios
are the square and cube of
`delta=-81*h^2*(729*h-5)/(1-5*h)`. This records the existing reciprocal
quadratic-twist relation algebraically. It makes no claim that a twist
identification or model extends across the supersingular fine node.

## Native-first and bounded holdout checks

The original order was native Ergodis, then Evolve, then exact algebra.
Repeat that order optionally with existing pinned artifacts:

```sh
ERGODIS_RLIB=/path/to/libergodis.rlib EVOLVE_RUNNER=/path/to/runner bash replay.sh --native
```

The native driver includes the actual shared `marking.rs`. At s=2,3,4,5,6
in each of F23 and F47 it evaluates both root points, discriminants and
j identities. Ergodis reduces the one-by-one point residual matrices.
The correct curve gives rank zero; changing its B coefficient by one
gives rank one. These are forty recorded cases. The F3 three-cycle has
permutation-matrix rank three. Portable exact evaluation reproduces all
forty rows and the rotation summary independently of the native routine.

Evolve trains on twenty rows at 23 and passes all twenty held-out rows
at 47, with ten controls in each partition. It learns the bounded
predicate that the B coefficient was not corrupted. This checks both
outcomes of the runner, not a general incidence or smoothness rule.

Optional mode requires Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, library SHA-256
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`,
and runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
There are no machine-specific default paths or workspace builds.
Compilation has a 120-second timeout, Evolve a 30-second timeout and
replay a 4 GiB virtual-memory limit. Temporary files are removed on exit.

The trust boundary includes the chosen line recipes, extracted shared
source formulas, exact SymPy rational arithmetic and the stated chord
sum convention. Generic algebra certifies the two raw formulas from
those recipes; it does not settle the geometric identification of all
specializations or the fine-chart trait problem. The native finite
checks do not decide that problem either.

`SHA256SUMS` and `sizes.txt` pin every new source, input and output,
including this README and the replay. New Python files are formatted
with Black 25.1.0 for Python 3.10. After a deliberate regeneration,
`python3 manifest.py --write` refreshes the manifests.
