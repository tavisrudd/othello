# Verification artifacts

The computer-assisted claim in Appendix A is the quotient computed in the proposition on two families of elliptic eightfolds. The `octet/` directory contains its complete PARI/GP generator, shared determinant routines, expected output and SHA-256 manifest; the certificate is `octet/octet-depth.json`. The other computations below, including those for the eight-slot theorem in `eight-slots/`, are checks on results proved in the text. All of this is archived with the paper under the DOI [10.5281/zenodo.24770027](https://doi.org/10.5281/zenodo.24770027), which resolves to all versions.

## Replay Appendix A

From `verification/octet/`, with PARI/GP 2.17.3, run:

```sh
set -euo pipefail
sha256sum -c SHA256SUMS
gp -fq -s 256M octet-depth.gp </dev/null | cmp - octet-depth.json
```

The following independent binary elimination uses the Ergodis native CLI and jq. It checks the rank of each of the 262 matrices generated from the same input. The generator and rank replay both passed on the packaged copies.

```sh
set -euo pipefail
OCTET_RANKS=1 gp -fq -s 256M octet-depth.gp </dev/null | (
  count=0
  while IFS= read -r job; do
    expected=$(jq -er .expected <<< "$job")
    actual=$(jq -c .input <<< "$job" | ergodis binary-linear-distance --input /dev/stdin | jq -er .rank)
    test "$actual" = "$expected"
    count=$((count+1))
  done
  test "$count" = 262
)
```

## Further checks

From `verification/checks/`, run the following comparisons. They test the hand proofs of four-slot transfer, six-slot generation, normalization by the full image covolume, the elementary divisors for repeated quartet factors, the four-lattice index, the exact order of the fixed-prime cyclic quotients, and the matching expansion of the determinant form. The ten-factor control is included in the Appendix A output.

```sh
set -euo pipefail
sha256sum -c SHA256SUMS
for name in free-row-generation clustered-sextets balancing-independent four-type-powers \
    four-lattice-index exact-order alpha-expansion; do
  gp -fq -s 2G "$name.gp" </dev/null | cmp - "$name.json"
done
(cd ../octet && gp -fq -s 64M quartet-transfer.gp </dev/null | cmp - quartet-transfer.json)
```

`clustered-sextets.gp` treats a family of six mutually isogenous curves at the prime two with fixed rays and growing depth `N`. Its quotient by products on proper supports is cyclic of order `2^(N-1)`, an instance of the corollary on cyclic quotients of large order; no proof in the text depends on it. `free-row-generation.gp` also loads its routines.

The last three scripts are self-contained and share no code with the others; each stops with an error if a case disagrees with the statement it tests.

- `four-lattice-index.gp` computes, for four lattices in the tree at a prime `p`, the Smith factors of the invariant forms integral on the lattices modulo the span of products of primitive brackets, and compares them with `p^ρ`, where `ρ` is the least distance from a vertex to the hull of the other three (`prop:four-index`). It runs the trivalent example at two, the four quotients of order three at three, the ternary star of `four-type-powers.gp`, and 1,000 random quartets at each of the primes two, three and five (random walks from a fixed vertex, seed 1). It also checks the bound of `lem:pruning`(3) on the random sextets at five whose six vertices are leaves of their hull, and prints the Smith factors for the six-branch star at five.
- `exact-order.gp` computes, for the products of the corollary on cyclic quotients of large order, the Smith factors of the multilinear Hodge lattice modulo the span of products on complementary proper supports, and compares them with `p^(d_1-a)` (`prop:exact-order`), for `2m = 4` at `p = 2, 3, 5, 7` and `e = 0, 1, 2`, for `2m = 6` at the same primes and `e = 0, 1`, and for `2m = 8` at `p = 3, 5, 7` and `e = 0`.
- `alpha-expansion.gp` compares the determinant defining `alpha(v)` with its expansion over perfect matchings with permanent coefficients (`rem:alpha-expansion`) on twenty random integral matrices and test vectors for each of `k = 2, 3, 4` (seed 1).

## Checks of the eight-slot theorem

No step of the proof of the eight-slot theorem (`thm:eight-slots`, the codimension-four case) depends on a computation. The directory `eight-slots/` contains one self-contained Python program, `eight-slot-checks.py`, that tests the steps of that proof in exact integer arithmetic on bounded regions of the Bruhat–Tits tree. It was written for an independent review of the proof and shares no code with the PARI/GP scripts. It needs `uv`, which installs the pinned `numpy==2.3.5`; the full run takes about ten minutes on twenty cores.

```sh
set -euo pipefail
cd eight-slots
sha256sum -c SHA256SUMS
bash run.sh
sha256sum -c SHA256SUMS
```

`run.sh` regenerates `certificates.jsonl`, one JSON record per subcommand, and the second checksum pass confirms that the regenerated file is byte-identical to the packaged one. All random choices are seeded; the seeds are arguments in `run.sh` and are repeated in the records.

A tree vertex is `(d, kind, a)`: the lattice `O u + p^d O^2` with `u = (1, a)` for kind 0 and `u = (p a, 1)` for kind 1. The program computes the saturated lattice `H` of invariant forms in the 256 word coordinates; elements of `H` span it locally at `p` exactly when their reductions modulo `p` have rank fourteen.

- `fivepin` checks `lem:five-pin` on ten sets of five rational pins: evaluation has rank eight, the linear family of determinants has rank six and vanishes at the pins.
- `hubs P` checks that products on proper subsets have rank fourteen modulo `P` on the crowded configurations: at 3 a vertex with four to six slots (`lem:four-equal`), at 2 and 5 the six configurations with at least three slots at one vertex that occur in the proof (`lem:triple-hub`), and at 2 double forks with bridge length one to four (`lem:double-fork`), where it also records that divisor products alone have rank twelve.
- `split P RADIUS N SEED` checks the case distinction in the proof of `prop:octet-local` (label `A`: some optimal triple has demand at most `P + 1`; `B`: at most three leaves; `C`: three or more slots at one vertex in one of the listed configurations; `D`: double fork; `E`: four equal slots at 3), exhaustively on multisets of eight vertices within distance two of the root at 2 and on seeded random multisets; it also tests the inequality of `lem:tree-inequality`. `unclassified_examples` must be empty.
- `replay P RADIUS N SEED` replays `prop:pinned-generation` on seeded random octets: it builds exact continuations of the pins, the coefficient forms and a basis of the five-pin kernel, and checks integrality and rank fourteen. Octets without an optimal triple of demand at most `P + 1` are counted separately and belong to the other cases.
- `exhaust P RADIUS N SEED JOBS` checks end to end that products on proper subsets generate (`P`) or the replayed determinants do (`assoc`), on every multiset of eight vertices within distance two of the root at 2 and at 3 (`N = 0`) and on seeded random multisets at larger distances. `failures` must be empty.
- `scan-distinct` and `replay-misses` sample random determinants on octets with eight distinct vertices, record the rank of products on proper subsets, and replay the proof on the octets the sampling did not finish.

These runs cover the stated bounded regions only. They do not prove the theorem outside them; the proof in the text does.

The free-row, clustered-sextet and four-type generators also emit six, sixty-seven and three binary rank jobs, respectively. Use `FREE_ROW_RANKS=1`, `CLUSTER_RANKS=1` or `FOUR_TYPE_RANKS=1` and the rank comparison above, with the final count set to the number of jobs.
