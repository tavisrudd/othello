# Verification artifacts

The computer-assisted claim in Appendix A is the proposition on two families of elliptic eightfolds. The `octet/` directory contains its complete PARI/GP generator, shared determinant routines, expected output and SHA-256 manifest. The other computations below are checks on results proved in the text.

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

From `verification/checks/`, run the following comparisons. They test the hand proofs of four-slot transfer, six-slot generation, normalization by the full image covolume, and the elementary divisors for repeated quartet factors. The ten-factor control is included in the Appendix A output.

```sh
set -euo pipefail
sha256sum -c SHA256SUMS
for name in free-row-generation balancing-independent four-type-powers; do
  gp -fq -s 512M "$name.gp" </dev/null | cmp - "$name.json"
done
(cd ../octet && gp -fq -s 64M quartet-transfer.gp </dev/null | cmp - quartet-transfer.json)
```

The free-row and four-type generators also emit six and three binary rank jobs, respectively. Use `FREE_ROW_RANKS=1` or `FOUR_TYPE_RANKS=1` and the rank comparison above.
