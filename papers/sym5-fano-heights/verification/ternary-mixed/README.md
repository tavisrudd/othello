# Characteristic-three smoothness for the mixed frame

The four rows in `ranks.txt` are ranks over F_3 of the degree-six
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

The input equations are those in the manuscript and the working note
`notes/C1341/stage-b-content-three.org`; the scripts reproduce them
explicitly. Native Ergodis was tried first, followed by Ergodis-Evolve's
blind-holdout runner, then the standard-library replay and identities.
Evolve rejected this four-observation all-positive request with the
message in `evolve.txt`; it supplies no certificate or inference. This
failure does not affect the independently replayed rank proof.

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

The recorded run used the rlib SHA-256
`cd9e65e82ab14d1a6773664e99f6697fd2d783680879dde06082c4b4bc45f091`
and Evolve runner SHA-256
`0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6`.
At the time, the core and private checkouts had revisions
`88e01f1c458c422a0bef0f476500327c2d565ab7` and
`4cc0b1cad6361b5f6f1326a907973d9303d6fca8`, respectively. These
checkout revisions identify the environment; they do not establish how
the cached executables were built. `transcript.txt` records the exact
outputs; `SHA256SUMS` pins each input and recorded output.
