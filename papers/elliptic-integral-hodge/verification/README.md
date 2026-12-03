# Verification artifacts

**Status: v1 draft.** The generators and certificates below live in the task
folders of the source repository. Nothing has been copied here, and nothing
was rerun for the v1 draft. Before a public release each bundle is copied into
this directory with its manifest, following
`notes/research-reproducibility-conventions.md` and
`notes/export-and-mirror-conventions.md`.

Hashes are SHA-256 values recorded in the adjacent `.sha256` manifests on
2026-12-02. Replay commands are copied from the source reports and run from
the repository root. Tools: PARI/GP 2.17.3 (`nix shell nixpkgs#pari`), jq, and
the native `ergodis` CLI for the binary rank legs.

Roles: **v1 dependency** means a statement of the first draft is
computer-assisted and cites the certificate; **cross-check** means the
statement is proved in the text and the computation tests it. The manuscript
describes the search domain, acceptance criteria and trust boundary in its
section "Evidence and computational checks"; file names, hashes and commands
are only here.

## v1 dependencies

The only computer-assisted statement of v1 is `prop:eightfold-families`
(Appendix A).

### Two octet families (`prop:eightfold-families`)

| File                              | SHA-256                                                            |
|-----------------------------------|--------------------------------------------------------------------|
| `notes/C1311/octet-depth.gp`      | `d31724aef739dc7e55145437a1b6aa621628175fd227b98e8a4b7c779069357f` |
| `notes/C1311/octet-depth.json`    | `1d48e5f12b3f054e104a2221a51abe50e19aa19a3869b014dda7db3786469f6d` |
| `notes/C1311/quartet-transfer.gp` | `65970c1fc5f7be92e29e7b530ed4aaa7230a6bdba3ec445638a8a5ce3c26c8a7` |

```sh
set -euo pipefail
base=notes/C1311/octet-depth
gp -fq -s 256M "$base.gp" </dev/null | cmp - "$base.json"
sha256sum -c "$base.sha256"
C1311_OCTET_RANKS=1 gp -fq -s 256M "$base.gp" </dev/null | (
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

The internal referee recorded a mismatch between the working-tree generator
and one manifest during the review and matching hashes after a later commit.
Run `sha256sum -c` first.

## Cross-checks

### Free-row generation on three sextets (`thm:six-slots`)

| File                                   | SHA-256                                                            |
|----------------------------------------|--------------------------------------------------------------------|
| `notes/C1311/free-row-generation.gp`   | `80a344b2e13cc7714f5049bef95683ff18af4a47ffcce2284107752c2d2526b8` |
| `notes/C1311/free-row-generation.json` | `b44482a52173bff8767c418215a012bbebc66df23824d1f4607d21b1be2d8395` |
| `notes/C1311/clustered-sextets.gp`     | `211025419f4a85305fa115b5737a0adbb16fa187c765b85653138e627e409f17` |
| `notes/C1311/quartet-transfer.gp`      | `65970c1fc5f7be92e29e7b530ed4aaa7230a6bdba3ec445638a8a5ce3c26c8a7` |

```sh
set -euo pipefail
base=notes/C1311/free-row-generation
gp -fq -s 256M "$base.gp" </dev/null | cmp - "$base.json"
sha256sum -c "$base.sha256"
C1311_FREE_ROW_RANKS=1 gp -fq -s 256M "$base.gp" </dev/null | (
  count=0
  while IFS= read -r job; do
    expected=$(jq -er .expected <<< "$job")
    actual=$(jq -c .input <<< "$job" | ergodis binary-linear-distance --input /dev/stdin | jq -er .rank)
    test "$actual" = "$expected"
    count=$((count+1))
  done
  test "$count" = 6
)
```

### Four-slot transfer (`cor:four-slots`, `ex:trivalent`)

| File                                | SHA-256                                                            |
|-------------------------------------|--------------------------------------------------------------------|
| `notes/C1311/quartet-transfer.gp`   | `65970c1fc5f7be92e29e7b530ed4aaa7230a6bdba3ec445638a8a5ce3c26c8a7` |
| `notes/C1311/quartet-transfer.json` | `9680712d89980e258c6d32d24a69a9759581136fffbb44693c4f89eb87ea90c7` |

```sh
set -o pipefail
gp -fq -s 64M notes/C1311/quartet-transfer.gp </dev/null | cmp - notes/C1311/quartet-transfer.json
sha256sum -c notes/C1311/quartet-transfer.sha256
```

### Independent Plücker replay of the normalization (`lem:class-formula`, `lem:balancing`)

| File                                     | SHA-256                                                            |
|------------------------------------------|--------------------------------------------------------------------|
| `notes/C1311/balancing-independent.gp`   | `2d2f7592decf084b2ab21e3ad88ac7c2ab7a4b46af8bb7672dbc26b72bde4ada` |
| `notes/C1311/balancing-independent.json` | `203698439c6731d4dead6aae3ac97cddca2ce5d2aea621ee4913486a1d82f2a2` |

```sh
set -euo pipefail
base=notes/C1311/balancing-independent
gp -fq -s 256M "$base.gp" </dev/null | cmp - "$base.json"
sha256sum -c "$base.sha256"
```

### Powers of two four-curve products (`prop:four-type-smith`, `thm:four-curve-powers`)

| File                                | SHA-256                                                            |
|-------------------------------------|--------------------------------------------------------------------|
| `notes/C1311/four-type-powers.gp`   | `df6bf6d5f2400306a08c3e6b4c8d5ee5337a2451e04e77939b94d4500b229e4b` |
| `notes/C1311/four-type-powers.json` | `2efd5356f0b342d9a046517ba2a3bc67306f4bdb17a80caffab9a74482aad56b` |
| `notes/C1311/quartet-transfer.gp`   | `65970c1fc5f7be92e29e7b530ed4aaa7230a6bdba3ec445638a8a5ce3c26c8a7` |

```sh
set -euo pipefail
base=notes/C1311/four-type-powers
gp -fq -s 512M "$base.gp" </dev/null | cmp - "$base.json"
sha256sum -c "$base.sha256"
C1311_FOUR_TYPE_RANKS=1 gp -fq -s 512M "$base.gp" </dev/null | (
  count=0
  while IFS= read -r job; do
    expected=$(jq -er .expected <<< "$job")
    rank=$(jq -c .input <<< "$job" | ergodis binary-linear-distance --input /dev/stdin | jq -er .rank)
    test "$rank" = "$expected"
    count=$((count+1))
  done
  test "$count" = 3
)
```

Committed with its report in 0b7f2cf8e; no independent replay on record.

### Ten-factor control (`thm:depth-gap`)

Part of the octet-depth certificate above (`notes/C1311/octet-depth.json`).

### Degree-four lattice of the six-axis Jacobian (`rem:cubic-bridge`; context only, the remark cites no computation)

| File                             | SHA-256                                                            |
|----------------------------------|--------------------------------------------------------------------|
| `notes/C1311/hodge-lattice.gp`   | `3c8f6ff14509233b1f618269262c3de78f15adb4089c31249130b58395ced620` |
| `notes/C1311/hodge-lattice.json` | `1bafafb4bb19220ecd4ddc5a44daa70f9aa0c73bce1b16d18cd129522ebcce53` |

```sh
set -o pipefail
gp -fq -s 128M notes/C1311/hodge-lattice.gp </dev/null | cmp - notes/C1311/hodge-lattice.json
sha256sum -c notes/C1311/hodge-lattice.sha256
```

## Independent replays on record

The internal referee (`notes/C1311/report--fable-review.org`, "Computational
replay") reproduced the free-row, octet-depth, quartet-transfer and
hodge-lattice certificates byte for byte. `ergodis` was not available in that
session; the binary rank jobs (6 of 6 and 262 of 262) were checked by an
independent elimination over the field with two elements. The cyclotomic
surface, balancing-independent and C1313 certificates have no independent
replay on record.

## Moved to a separate note (not cited by this paper)

The following bundles belong to the material on abelian varieties with
complex multiplication, which is no longer part of this paper. They are listed
only until the separate note has its own verification file.

### (moved) Graded Smith forms for quartic CM surfaces (`thm:quartic-cm`)

| File                                  | SHA-256                                                            |
|---------------------------------------|--------------------------------------------------------------------|
| `notes/C1311/cyclotomic-surface.gp`   | `141a540d786bad25563383d1983c9f9e0b5cfc8fb7249d8099d846aeabf7ada2` |
| `notes/C1311/cyclotomic-surface.json` | `a8a3285482b4712c4646b5c3df2d842a055da7f0f877c905befdbc2b108134f2` |

```sh
set -euo pipefail
base=notes/C1311/cyclotomic-surface
gp -fq -s 900M "$base.gp" </dev/null | cmp - "$base.json"
sha256sum -c "$base.sha256"
C1311_CM_BINARY=1 gp -fq -s 128M "$base.gp" </dev/null | (
  count=0
  while IFS= read -r job; do
    rank=$(jq -c .input <<<"$job" | ergodis binary-linear-distance --input /dev/stdin | jq -er .rank)
    test "$rank" = "$(jq -er .expected <<<"$job")"
    count=$((count+1))
  done
  test "$count" = 11
)
```

### (moved) Sextic CM fields (`prop:sextic-powers`, `cor:zeta7`; cross-check for `thm:sextic-cm`, `prop:local-content`)

| File                                       | SHA-256                                                            |
|--------------------------------------------|--------------------------------------------------------------------|
| `notes/C1313/trace-ideal.gp`               | `0feb9d7926e3a6399ea9c82e4682044036109f13013553080411c06f4aadaf17` |
| `notes/C1313/trace-ideal.json`             | `b171cc53965b88de08d6175365be8bfafa37556f9d072c3eabd79820553dcca7` |
| `notes/C1313/trace-ideal-four-factor.json` | `606aeba7c0f2d0d8ca825f05461db649c1cce665557bc7edeae812d9da649619` |
| `notes/C1313/closeout.gp`                  | `6ec3bdc8330ae2d4db87fa2ff42f14fdf4576e62513966f4af1cbc2387b0bb59` |
| `notes/C1313/closeout.json`                | `bc45a571c6f9530a7b232f72a573b5c592e878ed79298efcfa8ad332d193997c` |
| `notes/C1313/rm-fourfold.gp`               | `098fea4c569be0d934008d9262949b0978e3b8fea8b1554ff1cde70bcfacbff7` |
| `notes/C1313/rm-fourfold.json`             | `aa0b5387f410ae4cc103a14f8199f772cc549e6fda27552d11709b325600c38c` |
| `notes/C1313/modular-ranks.gp`             | `8652fd175007d39eeeabcc3ee388c2b0969c0f0a10c310e9dff19d4e1cf3c846` |
| `notes/C1313/modular-ranks.json`           | `3c6a3c9ac1181ea434942333c7ff39ea6abf30d803cdb5a67ab2c851072662b1` |

```sh
set -euo pipefail
base=notes/C1313/trace-ideal
C1313_LIBRARY=1 gp -fq -s 4G notes/C1313/closeout.gp </dev/null | cmp - notes/C1313/closeout.json
C1313_LIBRARY=1 gp -fq -s 1G notes/C1313/rm-fourfold.gp </dev/null | cmp - notes/C1313/rm-fourfold.json
C1313_LIBRARY=1 gp -fq -s 3G notes/C1313/modular-ranks.gp </dev/null | cmp - notes/C1313/modular-ranks.json
gp -fq -s 4G "$base.gp" </dev/null | cmp - "$base.json"
C1313_FOUR_FACTOR=1 gp -fq -s 8G "$base.gp" </dev/null | cmp - "$base-four-factor.json"
sha256sum -c "$base.sha256"
```

Stated run times: main run about two minutes, four-factor run about a
quarter of an hour, closeout about two minutes. The C1313 folder was being
edited when this list was written, and `modular-ranks.gp` and
`modular-ranks.json` were not yet tracked in git; confirm the manifest
against a commit before citing these.

