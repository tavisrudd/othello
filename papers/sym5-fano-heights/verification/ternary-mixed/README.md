# Characteristic-three smoothness for the mixed frame

The first four rows in `ranks.txt` are ranks over F_3 of the degree-six
Macaulay matrices for the two A and two transformed B cubics. Variables
are `(a,b,x,y,w)` for A and `(Z,c,x,y,w)` for B. The first 35 rows are
the cubic multiplied by degree-three monomials; the other 350 rows are
the five formal partials multiplied by degree-four monomials. The 210
columns are all degree-six monomials. Combinations with replacement in
variable order define the row and column order. The cubic is included:
Euler's formula does not recover it from its derivatives in
characteristic three. Rank 210 makes the homogeneous singular ideal
contain every degree-six monomial, proving that its projective zero
locus is empty over every extension field.

`identities.py` verifies over the rationals the full integral B coordinate
change and the discriminant of the good elliptic model. It is independent
of the finite-field rank calculation. The standalone Python elimination
is independent of the native matrix elimination, but both use the same
explicit input term lists and matrix construction. This calculation
checks smoothness and polynomial identities, not the geometric extension
or content argument in the lemma.

The other four rows are diagnostic negative controls: the cubics are
`a^3`, `b^3`, `x^3`, and `y^3`, whose five derivatives vanish in
characteristic three. Their 35 independent degree-six multiples give
rank 35. The controls verify that including the cubic does not by itself
force full rank.

The input equations are those in the manuscript and the working note
the section on the mixed target scalar at three in the manuscript; the scripts reproduce them
explicitly. Native Ergodis was tried first, followed by Ergodis-Evolve's
blind-holdout runner, then the standard-library replay and identities.
Evolve receives labels by parsing the freshly generated native rank
transcript: the label is true exactly when the computed rank is 210.
The single feature `source_model` is 1 for the four specified A and B
cubics and 0 for the pure-cube controls. The A cubics and first two
controls form the training set; the B cubics and remaining controls
form the blind holdout. Evolve selected `source_model == 1` and passed
all four holdout rows. This small, deliberately labeled diagnostic
shows that the runner handled both outcomes; it proves no general
smoothness rule and is not part of the mathematical certificate.

From this directory, the portable check requires only Python 3 and
`sha256sum`:

```sh
bash replay.sh
```

To replay the native and Evolve attempts in the original order, use the
matching Ergodis development shell and point to compatible compiled
artifacts:

```sh
export ERGODIS_RLIB=/path/to/libergodis.rlib
export EVOLVE_RUNNER=/path/to/hadamard
nix develop "path:$ERGODIS_SOURCE/nix" -c bash replay.sh --native
```

The native replay checks Rust 1.95.0 with commit
`59807616e1fa2540724bfbac14d7976d7e4a3860` before compiling. It
requires the rlib SHA-256
`cd9e65e82ab14d1a6773664e99f6697fd2d783680879dde06082c4b4bc45f091`
and Evolve runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
At the time, the core and private checkouts had revisions
`88e01f1c458c422a0bef0f476500327c2d565ab7` and
`4cc0b1cad6361b5f6f1326a907973d9303d6fca8`, respectively. These
checkout revisions identify the environment; they do not establish how
the cached executables were built. `transcript.txt` records the exact
outputs; `SHA256SUMS` pins each input and recorded output.
