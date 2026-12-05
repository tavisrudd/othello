# Exact local algebra of the diagonal Green gauges

From this directory run:

```sh
bash replay.sh --check
```

The portable replay needs Python 3.10 or later and `bash`, with the
surrounding exported paper tree. It uses only the Python standard library;
Python 3.14.8 was used originally. It reads the existing `../green/cusp.py`,
`../green/infinity.py` and `../green/periods.py` directly, and reads the
printed formulas in `../../sections/green-continuation.tex`. Their relative
paths, SHA-256 hashes and byte counts are pinned in `source-manifest.json`.
There are no copied source snapshots or numerical interval dependencies.
Scripts resolve all paths relative to their own location. Replay compares
both generated outputs byte for byte and checks source and bundle manifests.

## Inputs and exact outputs

`check.py` extracts the actual source constants, candidate-polynomial
function, moving-connection function and gauge polynomial prefixes using
Python's abstract syntax tree. It executes those prefixes with the exact
coefficient and polynomial types in `algebra.py`, not with interval types.
Coefficients are pairs of `Fraction` values in `Q(sqrt(27))`, reduced by
`rho^2=27`. Polynomial numerators are untruncated. Division to the first
five series coefficients is exact, with nonzero constant denominator.
The complete source polynomial in the z and X coordinates is recorded
in `certificate.json`.

| Chart | b1 | F0 | g1 slot 2 | (2 pi i) res |
|---|---:|---:|---:|---:|
| `r^6=u-sqrt(27)` | `-15625/39204` | `770301940419/6103515625` | `2673/100` | `-87480` |
| `s=1/u` | `-3125/9` | `-2187/312500000` | `-9/8` | `-135000` |

The certificate includes the denominator constant and the b and forcing
numerator coefficients producing these ratios from the actual polynomials.
It records every entry of the three gauge vectors, their supports and the
source/connection coefficients used by the recurrences:

```text
g5 = F0 e0 / 5
g3 = (Conn1(g5) + F2 e0) / 3
g1 = Conn1(g3) + Conn3(g5) + F4 e0
```

For `g=t^-5 g5+t^-3 g3+t^-1 g1`, the checker verifies all coefficients
through degree five of the exact numerator of `dv+nabla g` vanish. The
vectors have support in slots 0, 0–1 and 0–2 respectively. Changing
`g1[2]` by one is a failing polar-cancellation control in both charts.

The cup convention is checked using the actual `periods.py` flat cup and
`infinity.py` symmetric-column formula on two rational period matrices.
Flat coordinates use binomial coefficients; the normalized moving basis
uses inverse binomial coefficients. In particular its slot 2/3 cup is
`det(Y)^5/10`. With `det(Y)=8 pi i` and the third-Tate normalization,
only slot 2 paired against slot 3 contributes, giving the exact identity

```text
Q_alg(g, D dg + Conn_num(g)) = (3/10) g1[2]^2 t^-2 b_num(t)
(2 pi i) res Q(g,nabla g) = (1536/5) g1[2]^2 b1.
```

The first identity is checked for the full Laurent polynomial numerators,
not just their residue. Thus no omitted lower gauge slot contributes.

## Reflection and logarithm bookkeeping

For the opposite type-II point use `u=-(sqrt(27)+r^6)`, with
`du=-6r^5 dr`. The two signs cancel in the pulled-back connection and
AA forcing. Direct reconstruction gives exactly the same denominator,
three connection numerators and forcing numerator as at the positive
point. The cover residue is therefore `-87480` in both charts; division
by the local degree six gives `-14580` at each base point. Reflection
is holomorphic and does not reverse the complex residue orientation.

The source's real logarithmic supplement is checked literally. Its paired
coefficients are `-14580` for `1-27s^2` and `82080` for `1-5s^2`.
Their local coefficients at either simple root are the same paired
values. The coordinate change has the exact residue relation
`-2*(-14580+82080)=-135000`. This is compatibility of the prescribed
logarithm coefficients with the computed local residues. It does not
prove a global identification with Haar height, absence of other global
terms, or analytic endpoint bounds.

## Normalization conversions

The same certificate labels these three checks as arithmetic on the
manuscript inputs:

```text
-7680*82080 = -630374400
-7680*(82080/243+496/45) = -2678784
7680*69984 = 537477120
```

The last line computes the candidate cusp exponent from the supplied
height value 69984. Its isolation is supplied by the existing lattice
certificate, not by this local algebra checker.

## Native Ergodis and bounded Evolve control

The original calculation ran native Ergodis first, then Evolve, then the
exact Fraction identities. To repeat that full order optionally:

```sh
ERGODIS_RLIB=/path/to/libergodis.rlib EVOLVE_RUNNER=/path/to/runner bash replay.sh --native
```

`native.rs` independently constructs the source and chart polynomials
modulo 23 and 47, including both reflected type-II charts and infinity.
Ergodis reduces the six-by-six matrix of polar coefficients: rank zero
for each correct gauge and rank one after corrupting `g1[2]`. It also
checks the residue numerators modulo each prime. `native.txt` contains
twelve rows: prime, chart (0 positive, 1 reflected, 2 infinity), control,
rank, b1, F0 and residue. Portable `check.py --finite` independently
reduces the rational certificate and reproduces every row.

Evolve trains on the six native-labeled cases at 23 and passes all six
withheld cases at 47, including three corrupted gauges. It learns the
bounded predicate `corrupted_gauge == 0`. Neither this control experiment
nor the two residue fields supplies the exact rational residues, gauge
numerator identities or cup normalization. Those require the subsequent
Fraction calculation; no SageMath or symbolic dependency is used.

Optional mode requires Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, library SHA-256
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`,
and runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
There are no machine-specific default paths or workspace builds. Compilation
has a 120-second timeout and Evolve a 30-second timeout; replay has a
4 GiB virtual-memory limit. Temporary files stay here and are removed.

The trust boundary includes the extracted shared source expressions,
Python integer/Fraction arithmetic, the short exact polynomial adapter
and the asserted local coordinate/cup conventions. Independent checks
are native finite-field polynomial construction, Ergodis rank reduction
and rational reduction reproducing its twelve rows. The local identities
alone do not establish analytic or geometric conclusions.

`SHA256SUMS` and `sizes.txt` cover all new durable inputs, scripts and
outputs. To refresh after a deliberate change, first update external
source pins as needed, regenerate the exact outputs and run
`python3 manifest.py --write`. New Python sources were formatted with
Black 25.1.0, targeting Python 3.10.
