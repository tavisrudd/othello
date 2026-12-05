# Cubic-root cusp-pair coordinate witnesses

All ten row pairs have witnesses for both conjugate matrices. The partner
columns are `[4, 3, 1, 0, 2]`, using zero-based indexing after deleting the
all-ones row and swapping the final two columns of the printed matrix in
`sections/mixed-dyadic-unit.tex`, lines 260–290. All six columns are retained.
Every normalized determinant is an Eisenstein unit. Each witness records
norms `(normalized minor, undivided minor) = (1, 9)`.
The geometric identification of these coordinate minors with the two
star restrictions is proved in Statement 6 of the card report.

From `/home/tavis/src/othello`, replay with:

```sh
nix develop /home/tavis/src/ergodis/nix -c bash notes/C1339/g3-good-anchors/pairs/replay.sh --check
```

The command compiles a small driver against an existing Ergodis library;
it does not rebuild either workspace. Expected time is under one minute,
with a 120-second compiler timeout, a 30-second Evolve timeout and a 4 GiB
virtual-memory limit. The replay removes its temporary files on exit. Missing or changed pinned artifacts cause failure without
building replacements. `ERGODIS_RLIB` and `EVOLVE_RUNNER` may relocate the
same checksum-pinned artifacts. The required compiler is Rust 1.95.0,
commit `59807616e1fa2540724bfbac14d7976d7e4a3860`; Python 3.14.8 was used,
with the standard library only. Artifact checksums are enforced in `replay.sh`.
Use `--generate` to regenerate canonical outputs and manifests.

The actual calculation and every replay use this order:

1. `native.rs` calls Ergodis matrix reduction over F7, with zeta mapped
   to 2. It checks rank five, full-row Hermitian Gram `6I`, and the
   first-five-column Gram `6I-J`. It checks all twenty normalized pair
   minors have rank two. A singular-block control has rank one.
2. `evolve.py` uses the existing Ergodis-Evolve `blind-holdout` command.
   Training contains the ten original-matrix minors and ten controls
   with their first row zeroed. Holdout contains the corresponding twenty
   conjugated-matrix cases. Native Ergodis supplies every rank label.
   The learned `zero_row_count == 0` predicate correctly labels all
   twenty holdout cases. This is a bounded sanity/control experiment;
   neither finite-field rank nor this holdout supplies an integer norm.
3. `check.py` represents an Eisenstein integer as `(a,b) = a+b*zeta`,
   with `zeta^2+zeta+1=0`, and checks the integer norms exactly.
   The base is the conjugate printed matrix; both it and its conjugate
   are checked. For row pair `(i,j)` choose columns `(partner[i],partner[j])`.
   Subtract column 5 from each chosen column, then divide every entry
   by the same `1-zeta`, including in the conjugated branch. It verifies
   exact divisibility, the unit norm and the undivided norm 9.

The exact checker rejects zero-first-row and repeated-column controls,
both with determinant norm zero. It also verifies multiplication by
`1-zeta` reconstructs every undivided entry and checks the norm by
conjugate multiplication and the determinant of integer multiplication.
The Rust calculation is an independent finite-field arithmetic check,
not an independent exact-norm implementation. A second exact-norm checker
has not been supplied; the trust boundary is the small integer-pair
implementation and its stated algebraic identities. Enumeration is
canonical and exhaustive only over these ten pairs and two conjugations,
with no random seed and no search for a geometric theorem.

`native.txt`, `evolve.json` and `certificate.json` are deterministic outputs.
`exponents.txt` is the complete numerical input; replay also compares it
with the printed block when the manuscript is present. `SHA256SUMS` and
`sizes.txt` cover the scripts, input and outputs. A fresh replay compares
all three generated outputs byte for byte.
