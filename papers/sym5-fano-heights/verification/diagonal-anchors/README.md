# Finite checks at the good diagonal anchors

From this directory, run:

```sh
bash replay.sh --check
```

The command independently recomputes the quadratic-field ranks, the exact
chordal polynomial identities and all twenty Eisenstein pair witnesses.
It compares every recomputed output byte for byte and checks recursive
SHA-256 and byte-count manifests. It needs Python 3.10 or later, `bash`
and SymPy 1.14.0. If `uv` is installed, replay selects that SymPy version
using `uv run --no-project --with sympy==1.14.0`; otherwise install the
pinned version in the Python environment. Python 3.14.8 was used originally.
Temporary files are removed on exit. All paths resolve from this bundle.
The bundle and its `pairs/` subdirectory contain all durable finite inputs.
When the surrounding manuscript is present, `check-inputs.py` additionally
compares its primitive cubic parts and labelled exponent matrix.

## Chordal chart

`chordal-identities.py` contains the full polynomial inputs: the primitive
pencil `kP+Q′`, the quartic parametrization, `z=(1+2/k)^2`, and the central
relation `k^2=k+1`. It keeps `k` free during division by `z-5`. Exact
symbolic arithmetic verifies:

- quartic-frame determinant `-32(5k-8)` and central scale `16(k-2)`;
- branch square `B/512`, discriminant `2^132*5^3` and the stated norms;
- the moving incidence equation before specializing `k`, its central
  cubic, discriminant and endpoint ordinate;
- the good target coordinate change, discriminant and normalized
  Vélu differential, with central multiplier `1/(8k)`.

`chordal-rank.py` independently reproduces `chordal-native.txt` by ordinary
row reduction over the quadratic fields of orders 9 and 49. For both
markings it obtains frame rank 5, branch Sylvester rank 23 and incidence
Sylvester rank 5. Multiplying either polynomial by its variable squared
is a rank-deficient control. The derivative is padded to its formal
degree even when the characteristic divides the original degree.

## Type-II pair minors

`pairs/` retains the complete printed six-by-six exponent matrix. Deleting
the all-ones row and swapping the final two columns gives a five-by-six
matrix, with all six columns retained. All ten row pairs and both
conjugations have normalized Eisenstein determinant norm 1; their
undivided minors have norm 9. See `pairs/README.md` for conventions.

## Optional native and Evolve replay

```sh
ERGODIS_RLIB=/path/to/libergodis.rlib EVOLVE_RUNNER=/path/to/runner bash replay.sh --native
```

This mode first runs both native Ergodis calculations, then both bounded
Evolve holdouts, then the same exact replay as `--check`. It uses existing
artifacts and never builds an Ergodis workspace. `native-env.sh` requires
Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, library SHA-256
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`
and runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
A mismatch stops before compilation. Compilation has a 120-second
timeout per driver, Evolve a 30-second timeout per holdout, and replay a
4 GiB virtual-memory limit. There are no machine-specific default paths.

The chordal Evolve holdout trains on eight native-labeled cases at three
and correctly classifies all eight cases at seven, including four
controls. The nested pair holdout trains on the original matrix and
correctly classifies twenty conjugate cases with singular controls.
These are bounded sanity checks. They do not compute exact discriminants
or Eisenstein norms, prove geometric specialization or select a cycle
on a two-dimensional arithmetic base. Those arguments belong to the
manuscript. The trust boundary includes the exact scripts, Python/SymPy
arithmetic and the algebraic identities they assert.

`SHA256SUMS` and `sizes.txt` cover the complete recursive bundle, including
the nested manifests. To update manifests after a deliberate source or
output change, run `python3 pairs/manifest.py --write` followed by
`python3 manifest.py --write`; validation uses `--check` only.
