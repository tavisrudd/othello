# Mixed dyadic target discs

The finite computation supplies the arithmetic inputs to the smooth models on
the two strict target discs. For the actual six-axis representation, the
nonzero orbit spans and the two commutants determine the possible finite
gluing kernels. The five-row cube-root matrix realizes both choices on the
closed fibre. The subspace calculation, the group-scheme argument over the
disc, and the specialization of the actual based surfaces each enter the proof.

The full substitution into the elliptic Weierstrass equation matters. With
(Q=(z+11)/16) the square (H=(18+3C+D)/4) reduces to (19+Q^4) modulo
two. The shift (sqrt{19}+Q^2) makes the residual coefficient integral
throughout the open disc. Its constant coefficient after division by (2v)
is (-161/11). Testing only the linear coefficient at the centre misses
the fourth-power term.

From the manuscript directory, the standalone replay is

```sh
bash verification/dyadic-mixed/replay.sh
```

The original run used native Ergodis with the matrix driver in
`verification/geometry/rank.rs`, then Ergodis-Evolve, then SymPy 1.14.0 for
the integral and rational-function identities. Ranks over the finite fields
do not compute these identities. The Evolve rule used the conjugate choice
and membership in the two eigenspaces to classify kernel membership. It
was tested on both conjugates of 86 omitted vectors; the complete finite
enumeration supplies the proof. The default replay uses independent
finite-field elimination and the same polynomial verification.

To reproduce all three stages set `ERGODIS_RLIB` to the Ergodis rlib and
`EVOLVE_RUNNER` to the executable implementing `evolve blind-holdout`, then
run in the Ergodis native Nix shell with Rust 1.95.0.

```sh
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/dyadic-mixed/replay.sh --native
```

The native scripts check the compiler commit, library and runner digests.
`SHA256SUMS` and `BYTES` pin this bundle and the shared matrix driver.
