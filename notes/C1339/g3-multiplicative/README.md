# Finite checks for the multiplicative diagonal boxes

The checks cover both primitive direction families: the six vectors
`e0,...,e4,-(1,1,1,1,1)` and the ten triple indicators on five slots.
All 15 and 45 distinct pair lattices are saturated. The ten principal
2-by-2 minors of their projected Gram matrices are respectively 3 and 27.
The fixed marked-incidence input yields 45 distinct signed partial boxes
at period 6, with unique signs reaching opposite corners, correct adjacent
corners and even offsets. These are finite lattice and input-consistency
checks. They do not establish the geometric maps, their source-chart
exhaustion or G3.

Run from the Othello repository root:

```sh
nix develop ../ergodis/nix -c bash notes/C1339/g3-multiplicative/replay.sh --check
```

For the portable integer and incidence checker, without Rust or Ergodis:

```sh
bash notes/C1339/g3-multiplicative/replay.sh --exact-only
```

Or run `python3 notes/C1339/g3-multiplicative/check.py`; it resolves its inputs
relative to its own file, independently of the current working directory.
Its only dependencies are Python's standard library and `awk` for replaying
the supplied `squares.awk`. Python 3.14.8 was used. The certificate is one
canonical JSON record, with explicit finite witnesses and sample matrices.
`--exact-only` byte-compares regenerated exact output and verifies every
bundle checksum; it does not rerun the native/Evolve stages.

The actual first calculations and every full replay use this order:

1. `native.rs` calls native Ergodis matrix reduction to check all 60
   pair ranks over F2, F3 and F7. It also verifies the Gram minors and
   a zero-column rank-one failure control. These fields alone do not
   prove integer saturation.
2. `evolve.py` runs the existing Ergodis-Evolve `blind-holdout` command.
   Its 30 training rows are the six-node pairs and zero-column controls;
   its 90 holdout rows are the ten-node pairs and matching controls.
   Native Ergodis supplies every rank label. The learned zero-column
   predicate passes the whole bounded holdout. This is a sanity/control
   check, not an integer theorem or geometric extrapolation.
3. `check.py` uses exact permutation-expanded integer determinants.
   Gcds of all maximal minors establish the saturation indices; their
   values cannot be obtained from the three sampled residue fields alone.
   Python independently parses the copied incidences and byte-compares
   the resulting cyclic vertices with the existing AWK reconstruction.
   It enumerates exactly the four sign choices per node pair and checks
   uniqueness, both adjacent vertices and distinct four-vertex sets.

The two copied source inputs and their original repository locations,
byte counts and hashes are recorded in `source-manifest.json`. The originals
were read only. Scripts operate exclusively on the snapshots, so later
manuscript changes do not alter replay inputs.

| Place | Mark | Family | q | Period n | Local two-box degree | Coverage |
|---|---|---|---:|---:|---:|---|
| zero | A | six | 6 | 6 | 36 | full primitive subtorus box |
| infinity | A | ten | 2 | 2 | 4 | full primitive subtorus box |
| infinity | B | six | 2 | 2 | 4 | full primitive subtorus box |
| zero | B | ten | 2 | 6 | 4 | marked partial box only |

Here a two-box has integer derivative columns `q*u,q*v`. Its local
lattice degree is the gcd of its 2-by-2 minors, hence `q^2` because
the primitive pair lattice is saturated. For the three full-period
variants `q=n`. The partial boxes have side 2 in a period-6 torus;
no assertion that they fill a whole wall is made. The certificate also
checks the formal projected cycle-degree calibration
`Gram minor * q^4/n^2 = 108,108,12,12` in the table's order. This is a
numerical consistency check assuming the stated box parametrizations,
not a geometric derivation of those degrees.

For full-period four-boxes the sample takes the first six lexicographic
pairs in each family. It combines each of those pairs with each other
one, applying either the identity or coordinate signs `(-,+,-,+,-)` to
the second pair. Thus exactly 144 integer four-column matrices are
tested. Of these, 101 have rank below four and 43 have rank four with
primitive columns. One additional nonprimitive control has columns
`2e0,e1,e2,e3`. Each full-rank matrix is checked at periods 2 and 6,
giving 88 certificate records. The indices occurring are 1, 2 and 4.
No exhaustiveness beyond this explicitly bounded sample is claimed.

For each rank-four `D`, `I` is the gcd of all five rank-four minors.
The local degree is independently computed from the minors of `nD` as
`n^4*I`. The wrap degree is independently enumerated as the number of
`a` in `{0,...,I-1}^4` satisfying `D*a=0 mod I`, and equals `I`.
The product is `n^4*I^2`. The denominator `I` captures the entire finite
kernel: the cokernel torsion of a full-column integer matrix has order
`I` and exponent dividing `I`. For example, the nonprimitive control
at period 2 has local degree 32, wrap degree 2 and total 64. Local
degree and period wrap are distinct factors; their product is retained.
The four-box formula is tested only in the full-period situation.

Failure controls also check that the doubled pair `2e0,e1` has index 2
and a repeated-column pair has rank below two. Independent checks are
finite-field ranks, Python-versus-AWK corner reconstruction, and the
explicit finite wrap enumeration versus the maximal-minor index. There
is no second independent implementation of the full integer certificate.
The trusted boundary includes the determinant routine, Python integer
arithmetic and the standard lattice-index identities stated above.

The full replay uses checksum-pinned existing Ergodis artifacts and Rust
1.95.0; it never rebuilds a workspace. `ERGODIS_RLIB` and `EVOLVE_RUNNER`
may relocate the same pinned artifacts. Compilation has a 120-second
timeout, Evolve a 30-second timeout and replay a 4 GiB virtual-memory
limit. Temporary work remains inside a removed `.replay.*` directory.
The expected replay time is under one minute. `--generate` regenerates
outputs, `sizes.txt` and `SHA256SUMS`; `--check` compares every output
byte for byte.
