# Exact line sets and elliptic sums for the K1 control

The K1 control sums elliptic points attached to the lines on four twists of a cubic threefold. Its archived output includes the line counts, Frobenius orbit lengths, chord checks and signed logarithms. The native cross-check separates completeness of the line sets from evaluation of those sums.

**Completeness.** Ergodis computes the quadratic character sum of the actual short Weierstrass cubic over the prime field. Its negative is the Frobenius trace. The Lefschetz formula in Paper B gives an expected cardinality for each twist from that trace and the fixed letters of the corresponding permutation and its square. The C enumerator supplies spanning pairs. The adapter normalizes them to reduced row-echelon form and rejects duplicates. In `certify` mode an independent monomial expansion tests all four coefficients of the restriction to each candidate line. Containment, distinctness and equality of cardinalities then prove completeness. The output includes a SHA-256 digest of the sorted row-echelon bases, represented by ten big-endian unsigned 16-bit coordinates per line.

**Evaluation.** The `produce` command passes those lines to the K1 producer. With `--reuse-lines` each worker saves a checked enumeration as 20-byte records for the second chord sum. With `--pair-trace` it computes an incidence sum in the quadratic algebra of the original line parameter. The implementation checks the elliptic equation in that algebra before taking the sum of the conjugates. The square-root evaluator handles ramification, poles, degree drops and exceptional slopes. In verification mode it also checks every result on the fast branch. The independent chord program uses its own affine coordinate and still runs over all individual lines when requested.

## Reproduce

Run from the Othello root with SageMath 10.9, a C compiler and the public Ergodis RPC executable supporting `character_sum.census`. Run each command separately when memory is scarce.

```sh
set -euo pipefail
native=notes/C1331/k1-native
paper=papers/sym5-fano-selmer/verification
rpc="$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc"
trial=$(mktemp -d)
sha256sum --strict --quiet -c "$native/SHA256SUMS"
cc -O3 notes/C1322/computational-audit/fixed-lines/enumlines.c -o "$trial/enumlines"
python3 "$native/trace.py" --rpc "$rpc" check-archive | cmp - "$native/trace-counts.json"
sage -python "$native/run.py" --binary "$trial/enumlines" compare 23 z 9
sage -python "$native/run.py" --binary "$trial/enumlines" compare 97 z 38
sage -python "$native/run.py" --binary "$trial/enumlines" produce 23 z 9 \
  --workers 2 --chords --reuse-lines --pair-trace verify | cmp - "$paper/marked-sums-k1/23-z-9.json"
sage -python "$native/run.py" --binary "$trial/enumlines" certify 653 z 51 \
  --rpc "$rpc" --class-index 0 | cmp - "$native/lines-653-z-51-class-0.json"
```

The reference for the paper's archived sums remains the versioned producer in the supplement. The optional native computation has its own provenance. The p = 97 archive specifies the batched enumerator. When comparing a native result there, verify that its enumerator field reads `k1` and that the archived value reads `batched`, then compare every other field. At 23 and 653 the explicit K1 label already matches. [Supplement and replay instructions](../../../papers/sym5-fano-selmer/verification/README.md)

## Results on 3 December 2026

The Ergodis census and Lefschetz calculation matched all 48 counts at the 12 markings in 0.2 seconds. The RPC executable used for this replay had SHA-256 `3cabd84f545bce0eb4f48be3345f5cff1376704927c8ed22d88e539fe59875df`. The native and original K1 enumerators returned identical sets for all four classes at each of the markings (23, z, 9) and (97, z, 38).

At (653, z, 51) the involution class has exactly 427,695 distinct lines. The native enumeration, membership checks and cardinality comparison certified the entire line set in 56.7 seconds, with 400,416 KiB sampled peak process-tree RSS. This run certifies the domain on which the elliptic sum must be taken. Its certificate contains the line-set digest. The orbit and logarithm computations are separate.

For the full marked sum at 23 the trace calculation matched the original square-root result on all 9,945 uses of its fast branch. The 420 exceptional inputs used the original evaluator and the resulting JSON matched byte for byte. At 97 the two-worker native run with line reuse used the fast branch on 177,453 edges and the original evaluator on 1,812. The complete certificate agreed with the archive after accounting for the enumerator label. Single-run wall times include startup, all four twisted cubics and the independent chord computation.

| Producer at (97, z, 38), two workers and chord checks | Seconds | Peak process-tree RSS, KiB |
| --- | ---: | ---: |
| Archived batched enumerator | 65.8 | 782,652 |
| Archived K1 enumerator, as used at 653 | 55.1 | 627,040 |
| Native C enumerator with original elliptic evaluator | 47.1 | 598,400 |
| Native C enumerator, line reuse and quadratic-algebra evaluator | 40.2 | 600,260 |

Against the K1 baseline, the fastest run used 27% less wall time. The numerical comparison is for this marking at 97. On 4 December the full (653, z, 51) replay, including the second chord sum, reproduced the archived JSON byte for byte in 1,874 seconds. The other markings and the memory measurements are tracked in the [serial replay record](../report--paper-b-replays.org).
