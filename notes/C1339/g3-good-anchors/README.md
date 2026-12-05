# Good inertia covers for the diagonal marked cycles

The chordal calculation supplies one integral binary and elliptic model
at three and every prime at least seven. On the type-II product, an
Eisenstein unit minor identifies the two factor projection used for
each of the ten cusp pairs. The geometric deductions, arithmetic traits
and height conventions are in Statements 1–7 of
[the report](../report--g3-diagonal-specializations.org).

From the Othello repository root run

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1339/g3-good-anchors/replay.sh --check
```

The command compares the regenerated outputs byte for byte and verifies
the combined SHA-256 manifest. It uses Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, the native Ergodis
library and the Ergodis-Evolve runner pinned in the script, and SymPy
1.14.0 through `uv`. The two Ergodis executable inputs can be located
using `ERGODIS_RLIB` and `EVOLVE_RUNNER`. A different toolchain or an
artifact with a different digest stops the replay before compilation.
Peak requirements fit the card's ordinary run budget.

## Primitive chordal chart

The input is the pencil `kP+Q′` in Lemma 5.20's ternary
coordinates (the mixed-at-three lemma) and the quartic parameterization
of Proposition 5.1, with `k=2/(s−1)`. The parameter is kept free
during division by `z−5` and then specialized by `k²=k+1`.
The source contains the full input polynomials.

- `chordal.rs` uses native Ergodis on both geometric marking choices
  in the quadratic fields with 9 and 49 elements. The primitive
  quartic frame and the two Sylvester matrices have ranks 5, 23 and
  5. Multiplying either tested polynomial by the square of its
  variable gives a rank-deficient control.
- `chordal-evolve.py` uses the existing blind-holdout driver. Training
  uses the eight rows at three. All eight withheld rows at seven
  are correctly classified, including four controls. This tests the
  finite sample only.
- `chordal-identities.py` needs the exact discriminant over the
  quadratic number ring and cancellation with a free polynomial
  parameter. The preceding finite-field rank and holdout interfaces
  do not return those results. The symbolic calculation verifies the
  binary frame, smoothing, moving incidence polynomial, good target
  coordinate change and the normalized differential at three.

## Type-II pair weights

The [pair sub-bundle](pairs/README.md) takes the labelled cubic-root
matrix in Lemma 5.22. Native ranks precede the conjugate Evolve
holdout. Exact integer arithmetic then gives minor norms 1 and 9 on
all twenty witnesses, with zero-norm controls. The normalized and
undivided matrices correspond, respectively, to the root star and
the star after the coordinatewise Vélu map in Statement 6.

The combined `SHA256SUMS` pins the report, replay sources, canonical
outputs, shared Evolve helper and the pair manifest. `BYTES` records
the size of each input and output. The rank and identity checks do
not select a specialization on a two-dimensional base. The proof of
that selection uses Hensel lifts at the chordal anchor and the Chow
form of the actual marked cycle at the type-II anchor.
