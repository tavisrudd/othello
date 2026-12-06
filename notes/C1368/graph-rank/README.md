# Graph specializations at 349 and 359

The two columns use the direct and reciprocal projected star cycles on the minimal target at u = 3. Each raw file records the four twisted fixed-line sums for one signed marking. The auxiliary graph methods use finite fields throughout.

Run the following from the Othello root. The short replay checks all pinned inputs, graph cardinalities and orbit counts, detectors, isogenies and the determinant. It recomputes the transports using both PARI/GP and the published Python implementation. In native mode it also compares exhaustive enumeration of the 49 coefficient pairs with Ergodis elimination over the prime field.

```sh
nix shell nixpkgs#pari -c bash notes/C1368/graph-rank/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c nix shell nixpkgs#pari -c bash notes/C1368/graph-rank/replay.sh --native
```

GP can select the PARI 2.17.3 executable. The native replay checks the toolchain and artifact hashes before loading the Ergodis library. The selection bundle at ../screen contains the native point counts and the Evolve order-filter holdout. The fixed-line evaluation uses the published SageMath 10.9 implementation and C line enumerator for those sums. Its coefficients, charts and sign conventions are pinned in the input manifest. All inputs and outputs are deterministic.

For the full replay, set WORK to a fresh output directory; its parent must exist. Each marking gets four class workers in a single cgroup with a shared 4 GiB limit, zero swap, nice +10, and OOM score adjustment +1000. Read the cgroup memory.peak in resource.log as the aggregate peak up to the end of the indicated marking.

```sh
nix shell nixpkgs#sage -c bash notes/C1368/graph-rank/measure.sh "$WORK"
for f in notes/C1368/graph-rank/run/*.json; do cmp "$f" "$WORK/${f##*/}"; done
```

The marking reductions and distinct conjugacy representatives are checked against the eight entries in ../screen/geometry.json. The elliptic projection and 8-fold detector act on raw logs before transport. The GP control uses independently constructed isogeny maps on all six nonzero multiples of each source generator; the Python verifier computes the Vélu functions directly and takes the actual sum on the elliptic target.
