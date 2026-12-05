# Finite checks for multiplicative diagonal boxes

Run from this directory:

```sh
bash replay.sh --check
```

This portable mode needs Python 3.10 or later, `bash` and `awk`. It
independently recomputes the finite-field rank output and the complete
exact integer certificate, compares them byte for byte, and verifies
SHA-256 and byte-count manifests. Python 3.14.8 was used originally.
All paths resolve from this bundle. The copied incidence input and AWK
reconstruction are self-contained. Their original locations relative
to this directory, hashes and byte counts are in `source-manifest.json`.
When the surrounding paper is present, `check-inputs.py` verifies both
snapshots and the printed primitive direction families.

## Exact coverage

The primitive families are `e0,...,e4,-(1,1,1,1,1)` and the ten triple
indicators on five slots. All 15 and 45 distinct pair lattices have
gcd of maximal minors one. The ten principal two-by-two minors of the
projected Gram matrices are respectively 3 and 27.

For the fixed incidences, Python independently reconstructs the cyclic
vertices and compares them with the supplied `squares.awk` output.
All 45 partial signed ten-node boxes have distinct four-vertex sets,
even offsets modulo 6, unique signs reaching the opposite corner and
the two recorded adjacent corners. Exactly four sign choices per box
are considered, without a search outside the stated input.

| Place | Mark | Family | q | Period n | Local two-box degree | Coverage |
|---|---|---|---:|---:|---:|---|
| zero | A | six | 6 | 6 | 36 | full primitive subtorus box |
| infinity | A | ten | 2 | 2 | 4 | full primitive subtorus box |
| infinity | B | six | 2 | 2 | 4 | full primitive subtorus box |
| zero | B | ten | 2 | 6 | 4 | marked partial box only |

The derivative columns are `q*u,q*v`. Their local lattice degree is
`q^2`, by saturation of the primitive pair. For partial boxes, no
assertion that they fill a whole wall is made. The certificate also
checks the formal projected degree calibration `Gram minor*q^4/n^2`,
which gives `108,108,12,12` in the table's order, assuming these box
parametrizations. It does not derive the parametrizations geometrically.

For full-period four-boxes the bounded sample combines each of the first
six lexicographic pairs of each family with each other one, applying
identity or coordinate signs `(-,+,-,+,-)` to the second pair. Among
144 candidate integer four-column matrices, 101 have rank below four
and 43 have rank four with primitive columns. Their indices are 1
(twelve matrices), 2 (twenty-eight) and 4 (three). An additional control
has nonprimitive columns `2e0,e1,e2,e3`. Testing periods 2 and 6 gives
88 full-rank certificate records.

For each rank-four `D`, compute `I` as the gcd of its five maximal minors.
The gcd for `nD` gives local degree `n^4*I`. Independently enumerate
`a` in `{0,...,I-1}^4` with `D*a=0 mod I`; the count is the wrap degree
`I`. The denominator captures the whole finite kernel because its
order is `I` and its exponent divides `I`. The total is `n^4*I^2`.
For the nonprimitive control at period 2 these factors are 32 and 2,
giving total 64. The four-box check concerns full periods only.
Repeated-column and doubled-pair controls have saturation indices zero
and two respectively. No coverage beyond the stated sample is claimed.

## Optional native and Evolve replay

```sh
ERGODIS_RLIB=/path/to/libergodis.rlib EVOLVE_RUNNER=/path/to/runner bash replay.sh --native
```

Native Ergodis runs first, Evolve second, and the portable exact replay
last. Native rank reduction checks all sixty pairs over F2, F3 and F7,
the Gram minors and a rank-one zero-column control. Evolve trains on
thirty six-node pair/control rows and passes all ninety ten-node
holdout rows. This is a bounded rank sanity check, not integer saturation
or geometric extrapolation. Portable `rank.py` independently reproduces
the native text, and `check.py` supplies the integer saturation proof.

Optional mode requires Rust 1.95.0 at compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`, library SHA-256
`7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066`,
and runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
The environment variables must name those existing artifacts; there are
no machine-specific default paths and no workspace build. Compilation
has a 120-second timeout and Evolve a 30-second timeout. Replay has a
4 GiB virtual-memory limit and removes its temporary files on exit.

The trust boundary includes permutation-expanded determinants, Python
integer arithmetic and the stated lattice-index identities. Independent
cross-checks are residue-field ranks, Python-versus-AWK reconstruction
and finite wrap enumeration versus the maximal-minor index. There is
no second implementation of the entire integer certificate. These
checks establish neither geometric specialization nor source-chart
exhaustion and do not settle the manuscript's diagonal hypothesis.

`SHA256SUMS` and `sizes.txt` cover all durable inputs, scripts and outputs.
After a deliberate change, `python3 manifest.py --write` refreshes them;
normal replay uses `--check` only.
