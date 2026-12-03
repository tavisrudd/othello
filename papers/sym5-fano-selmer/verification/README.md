# Verification artifacts

**Status: v1 draft, December 2026.** The generators and certificates live in
the source repository under `notes/C1305/`, `notes/C1307/`, `notes/C1308/` and
`notes/C1322/K1` to `K4` and `notes/C1322/analytic`. Nothing is copied into this directory. Before a
public release each bundle is copied here with its manifest, following
`notes/research-reproducibility-conventions.md` and
`notes/export-and-mirror-conventions.md`.

Both theorems of the paper are computer-assisted. Section 7 of the manuscript
(`sections/07-computational-checks.tex`, Table 3) says what each computation
establishes and which statements depend on it. This file gives paths, SHA-256
hashes and replay commands. Hashes were taken on 2026-12-03 from the files at
commit `09c8f98ad`. Each manifest lists file names relative to its own folder,
and each replay runs from that folder unless stated.

Tools named in the reports: SageMath 10.9 (`nix shell nixpkgs#sage`), PARI/GP
2.17.3, Arb as bundled with Sage, NumPy as bundled with Sage, a C11 compiler
with `libpari` and 128-bit integers, a C++17 compiler with GMP, msolve 0.9.5
(K4 only).

## Manifests

| Bundle                         | Manifest                                         | SHA-256 of the manifest                                            |
|--------------------------------|--------------------------------------------------|--------------------------------------------------------------------|
| Model identities               | `notes/C1308/reciprocal.sha256`                  | `8456d4b5a0d4a3466104d459b1b53c4418a4269f8db3ec8b7c53f92db97ffcfc` |
| Calibration and method control | `notes/C1307/frobenius-intersection.sha256`      | `88f7a6d3f0b0caa12d35a81498e02c1c954ea4637a9e91ef093ae26e19e3607e` |
| Detector rows                  | `notes/C1308/structural.sha256`                  | `2ed4a8b865f7fc3c39c400b10b1425a8782cc1446fa40196cbd284ee283e6871` |
| Graph rows at 23 and 97        | `notes/C1308/rational_pair_97.sha256`            | `8ed793126c9ec2aff4e7cb72841491760bc8980af726a1fc0339d91dbeb1733d` |
| Fields of the descent          | `notes/C1308/selmer_descent.sha256`              | `5cd85ba32c430f6803e55c484e81f57c9be1eefa6d57a713e1187daa26e7b29a` |
| Normalization of the two rows  | `notes/C1308/selmer_descent_rows.sha256`         | `7cbde9fd65f7c985384f35c61aa3610fcfe7fc197eab6509a5a8ea647343adb6` |
| Units and the two rows         | `notes/C1308/selmer_basis.sha256`                | `cc1126adb1a5f2bdbb36842573767efb1a1845b8e9a5f6f9c33e2d40a733e496` |
| Regulator constant             | `notes/C1308/selmer_relative_regulator.sha256`   | `ccf20c499d653bb4b138374cff4e464db2fe12219f35d44eaa21ce1e7c657692` |
| Larger unit subgroup           | `notes/C1308/hecke_value_estimate.sha256`        | `be86f7a2e6bd063042e5c447e2fdb46bd43d439e1372a519f76530336c7a067f` |
| Index bound                    | `notes/C1308/hecke_unit_separation.sha256`       | `36bfc2d9097e8958f382e2072aac6814d023cfc38ed4aa79fd20c27be0491fb7` |
| Octic Hecke value              | `notes/C1308/hecke_value_integral.sha256`        | `2319304d11595bed8842437a09da707e5869fb51a790e3cd1a8e7314344573e5` |
| Central second derivative      | `notes/C1308/central_derivative.sha256`          | `ce5ca98124e0dd9860e1c5790406779e7649665f83f4a9a79c4967b9bb5107de` |
| Local factors of Sym^5 E       | `notes/C1322/analytic/SHA256SUMS`                | `eb6820fb688b2f60cec1313e611a25f771525aa1d2f21acf70edc446c4db0fab` |
| Twist values (remark only)     | `notes/C1308/cm_transfer.sha256`                 | `a86d0835cd504dd3ca43cd74b5614020d66fcf6bdafb52e1915eeab18ab42a54` |
| Control K1                     | `notes/C1322/K1/SHA256SUMS`                      | `f86f2c58dfa4e8255e0f11d64f7fc8b34ca093e10f40b010fa1eae63628b5237` |
| Control K2                     | `notes/C1322/K2/SHA256SUMS`                      | `ddc2d0b5742bdc3bb2c2dd0793ff5ac63b97d9dccf41dc0404ef3538390dee68` |
| Control K3                     | `notes/C1322/K3/SHA256SUMS`                      | `9e7e9236db13f964afc8801290cac388dd1585ef977b2ed67c00ecd2c511a0c3` |
| Control K4 (partial; pending)  | `notes/C1322/K4/SHA256SUMS`                      | not pinned here; see "Control K4"                                  |

## Cycle construction: model identities (`lem:models`)

Folder `notes/C1308`.

| File                   | SHA-256                                                            |
|------------------------|--------------------------------------------------------------------|
| `reciprocal_pair.py`   | `163a412a53e94fbff89b6a93cf9f7a8269815333243ed9e9b9687bf63a72dbe9` |
| `reciprocal_pair.json` | `5e0f53def1e15bdb329bc78e6e292e1dbc1e6bf3327e77de69092936dcf37b97` |

```sh
set -o pipefail
sage -python reciprocal_pair.py | cmp - reciprocal_pair.json
sha256sum -c reciprocal.sha256
```

The manifest also pins a SYMPOW comparison (`reciprocal_values.txt`), which the
paper does not use. The elliptic models and the edge maps come from
`notes/C1307/elliptic-factor.py` (manifest `elliptic-factor.sha256`,
`775cca4f37e0c7d112cedc57940973a4731b29e28e8c61a807b57ff4f967eacc`) and
`notes/C1307/fano-shadow.py` (manifest `arithmetic-checks.sha256`,
`9819430e12f19a47402e55f6b62cc691610dc43b79356a9f82bb6e25aa0fff27`).

## Lower bound: calibration and the method (`lem:calibration`, `thm:graph-functional`)

Folder `notes/C1307`.

| File                          | SHA-256                                                            |
|-------------------------------|--------------------------------------------------------------------|
| `frobenius-intersection.py`   | `bfab1515c3de8bd0a6705aa7fd11bafe8901082401e9124b3e456ae12fd26471` |
| `fixed_lines.py`              | `b85f05096c5e40bf90a3883d99e14e2006d59179d74a0cbb22395edfece77913` |
| `frobenius-intersection.json` | `cb2dfbc70b65756ee8f3b5f15f82b1d095ae229431c4b1a37240f17e837ed29f` |

```sh
set -o pipefail
sage -python frobenius-intersection.py | cmp - frobenius-intersection.json
sha256sum -c frobenius-intersection.sha256
```

This bundle contains the evaluation used in the degree-16 calibration
(`calibration()`), and the original run of the fixed-line method at 29 with
coefficients modulo 11 on the member with marked parameter 3.

## Lower bound: detector rows (`lem:detector`)

Folder `notes/C1308`.

| File                 | SHA-256                                                            |
|----------------------|--------------------------------------------------------------------|
| `detector_rows.py`   | `ada76220cc40bf504fc8a7bb3d532cf735437b6a5c12bc060bf67525a57e2383` |
| `detector_rows.json` | `c504f86462617de408abd9d2deedb2ece3b06e9c0d0b99d02670db3baceb8aba` |

```sh
set -o pipefail
sage -python source_orbits.py | cmp - source_orbits.json
sage -python detector_rows.py | cmp - detector_rows.json
sha256sum -c structural.sha256
```

## Lower bound: graph rows at 23 and 97 (`lem:smoothness`, `prop:independence`)

Folder `notes/C1308`.

| File                      | SHA-256                                                            |
|---------------------------|--------------------------------------------------------------------|
| `rational_pair_97.py`     | `417db5fad58d963424a1d65e01899daab690b22fa9039fbb51061cc85bba417d` |
| `rational_pair_chords.py` | `9f7c57cb81319993393b6a271bb7f20f9273d748eef58032283392db02c66810` |
| `twist_fixed_lines.py`    | `13232a78110935e790ef6d0a7e7fc3b2de159e6c4d391353cfb382d445f8f330` |
| `rational_pair_97.json`   | `db5077876b404d861fa2da6e80c063dbd20d159957a4a2db8ede389f1bf15930` |

```sh
set -o pipefail
sage -python rational_pair_97.py | cmp - rational_pair_97.json
sage -python rational_pair_chords.py
sha256sum -c rational_pair_97.sha256
```

This certificate has the entries of A and B at 23 and of A at 97. The entry of
B at 97 and the row at 653 are in control K1.

## Control K1: the full matrix of rows (`prop:independence`)

Folder `notes/C1322/K1`. Report `report--k1-independence-row.org`. The
statement of `prop:independence` depends on this bundle for two of its three
rows.

| File                       | SHA-256                                                            |
|----------------------------|--------------------------------------------------------------------|
| `k1_marked_sums.py`        | `98461c8bbd31c7c1bf784bdf7855e0923a7521c8c7c18b9cb14f44b6e669cdf3` |
| `k1_lines.py`              | `0e9a8ea086504bd981f5f94471e1d18028acf129fde06bbc63bfb97df88efac9` |
| `k1_fixed_class.py`        | `c13d2bb9aba577a6c508428b6cc530b3fa32d96ca37eaa7e1f092095b1ed62a9` |
| `k1_independence_row.py`   | `2c8b57f2f5d0ff9ec872c74ec845778e67561e02d8fa112f4991d22da640121b` |
| `k1_independence_row.json` | `fe98bbf6f511d2d10fcae2a288e1195154eacb0b934ccbbbbaa1d3d08e332cb7` |

```sh
set -o pipefail
S="nix shell nixpkgs#sage -c sage -python"
for a in "23 z 9" "23 z -9" "23 w 3" "23 w -3"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator k1 --chords --cross-check \
    | cmp - data/$1-$2-$3.json; done
for a in "97 z 38" "97 z -38" "97 w 39" "97 w -39"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator batched --chords --cross-check \
    | cmp - data/$1-$2-$3.json; done
for a in "653 z 51 --chords" "653 z -51" "653 w 231 --chords" "653 w -231"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator k1 $4 | cmp - data/$1-$2-$3.json; done
$S k1_independence_row.py | cmp - k1_independence_row.json
sha256sum -c SHA256SUMS
```

Run times recorded in the report: about 15 seconds per marking at 23, about 4
minutes at 97, and 47 to 54 minutes of wall time per marking at 653 with four
class workers.

## Upper bound: fields, units and the two rows (`prop:unit-kernel`)

Folder `notes/C1308`.

| File                           | SHA-256                                                            |
|--------------------------------|--------------------------------------------------------------------|
| `selmer_descent_fields.py`     | `559828f33c06ba03311c72684ac9fbdc8861f51a91828460a3d6f6fba932ffe4` |
| `selmer_descent_fields.json`   | `896c75dd21567e07c198df2e65632ddc6a6fa47b1752e50e94aaf52b52397ce7` |
| `selmer_unit_coordinates.json` | `73a8e80a75f0e5383788dd417801d0c896466d6d04065bd2983320280c3eda92` |
| `selmer_unit_basis.py`         | `ce121cb5886ec69eb888eed2c537eb2ae2fadd4679980f186fabee1eaa45cec2` |
| `selmer_unit_basis.json`       | `b6f8047fe009eb460d9aff8b73a6313050007c558f8aecffba7ece183a7e11c6` |

```sh
set -o pipefail
sage -python selmer_descent_fields.py | cmp - selmer_descent_fields.json
sha256sum -c selmer_descent.sha256
sage -python selmer_descent_rows.py | cmp - selmer_descent_rows.json
sha256sum -c selmer_descent_rows.sha256
sage -python selmer_unit_basis.py | cmp - selmer_unit_basis.json
sha256sum -c selmer_basis.sha256
```

The manifest `selmer_basis.sha256` also covers `selmer_class_bound.py`, the
conditional class-group computation of the source task, which the paper does
not use.

## Upper bound: regulator constant (`prop:class-number`)

Folder `notes/C1308`.

| File                             | SHA-256                                                            |
|----------------------------------|--------------------------------------------------------------------|
| `selmer_relative_regulator.py`   | `3056ed7e2f274be3c355c51f356e715caa7a312028bcec0f733d1e2d0d273657` |
| `selmer_relative_regulator.json` | `df37d4595b3eb34ba07f3fe74c765234f787ee177f72d441056e834038a80297` |

```sh
set -o pipefail
sage -python selmer_relative_regulator.py | cmp - selmer_relative_regulator.json
sha256sum -c selmer_relative_regulator.sha256
```

## Upper bound: larger unit subgroup and index bound (`lem:overgroup`, `lem:packing`)

Folder `notes/C1308`.

| File                         | SHA-256                                                            |
|------------------------------|--------------------------------------------------------------------|
| `hecke_unit_overgroup.json`  | `96ac7c7b64ae27b1b60196a9fd96d29b17df2e9af03ca3d9e9b16ad8f4bde909` |
| `hecke_value_estimate.py`    | `ffc9f69858de1ec82dc6bce07299d513310a2e897f5693da9c77c75dd079efbc` |
| `hecke_value_estimate.json`  | `db5ccb43cbc41af9a44009d514ba266f426dec46281943dca64e4ff98cb07a58` |
| `hecke_unit_separation.py`   | `682df6d07572842763e30abfb778b6264ec5c9a5ca334b9b0887e679324c43c4` |
| `hecke_unit_shell.c`         | `a7381a7402565a78c030dba17cd0b57184245b3e928186cf91c3e7b582e03f2c` |
| `hecke_unit_separation.json` | `fb7fcfbca50928fa982e43f29f9d6c1fac91973b1bb924524192131d823a56e7` |

```sh
set -o pipefail
sage -python hecke_value_estimate.py | cmp - hecke_value_estimate.json
sha256sum -c hecke_value_estimate.sha256
sage -python hecke_unit_separation.py | cmp - hecke_unit_separation.json
sha256sum -c hecke_unit_separation.sha256
```

`hecke_value_estimate.py` also computes smoothed prime sums that are
conditional on Riemann hypotheses. The paper does not use them; it uses the
unit identities and the comparison of Euler factors with prime decomposition.

## Upper bound: octic Hecke value (`prop:hecke-value`)

Folder `notes/C1308`.

| File                         | SHA-256                                                            |
|------------------------------|--------------------------------------------------------------------|
| `hecke_ray_character.py`     | `046a572a56d067660cd68e680818133edea3c49cdad4953d4bd845db44861bf1` |
| `hecke_ray_character.json`   | `b393b058725e8a5b2fb60c9d7dbb2d700fd021cb9cc9297d4a2650195be4c00f` |
| `hecke_prime_stream.c`       | `46e5a753de55dbc3aeedc9b624e01ee73877139d785f1cd94fdb5e7e4e865f66` |
| `hecke_prime_moments.cpp`    | `982dbeb3b0cbc12f1a73c75be405b4325a7dd16b5a0c0d49c23f875393625209` |
| `hecke_value_integral.py`    | `ce60281259eeaab0b5b4ff163d5d8c8ff2ff908fac8067c6b3ee0f6800f58113` |
| `hecke_value_integral.json`  | `c831175429a96f43ee0c534712a4739379edb23bcb2f5e365aa75a3a2a9d6d76` |

```sh
cc -O3 -std=c11 hecke_prime_stream.c -lpari -o /tmp/hecke-prime-stream
c++ -O3 -std=c++17 hecke_prime_moments.cpp -lgmpxx -lgmp -o /tmp/hecke-prime-moments
sage -python hecke_ray_character.py > /tmp/hecke-ray.json
cmp /tmp/hecke-ray.json hecke_ray_character.json
sage -python hecke_value_integral.py --stream /tmp/hecke-prime-stream \
  --collector /tmp/hecke-prime-moments --jobs 8 > /tmp/hecke-value.json
cmp /tmp/hecke-value.json hecke_value_integral.json
sha256sum -c hecke_value_integral.sha256
```

This is the long computation: two native programs and a stream of 21,336,326
rational primes. The prime stream and the moment table are regenerated
intermediates recorded as hashes inside the result. Only the author's sessions
have replayed it; the expected run time is not recorded in the source report.
The control K3 below evaluates the same number by another program.

## Analytic order: central second derivative (`thm:analytic-order`)

Folder `notes/C1308`.

| File                      | SHA-256                                                            |
|---------------------------|--------------------------------------------------------------------|
| `central_derivative.py`   | `3a9e1bf2e47090a3b664e620d09d5b3c114c68e76d48d6617e1ed913e9f6bee7` |
| `central_derivative.json` | `e3249c60b76c8a819e22d175b542286eb1e5e739471f097e68a4987d8a222242` |

```sh
set -o pipefail
sage -python central_derivative.py | cmp - central_derivative.json
sha256sum -c central_derivative.sha256
```

## Analytic order: local factors at 2, 11 and infinity (`lem:sym5-local`)

Folder `notes/C1322/analytic`; see its `README.md`. These scripts check the hand derivation of the
conductor 2^12 11^5 and sign +1; they are not certificates. PARI/GP 2.17.3, deterministic, each
under two minutes (the scan needs about 2 GB of PARI stack).

```sh
nix shell nixpkgs#pari --command gp -q sym5_local_data.gp < /dev/null 2>/dev/null | diff - sym5_local_data.out
nix shell nixpkgs#pari --command gp -q sym5_feq_scan.gp  < /dev/null 2>/dev/null | diff - sym5_feq_scan.out
sha256sum -c SHA256SUMS
```

## Conditional remark only: twist values (`rem:conditional-order`)

Folder `notes/C1308`.

| File               | SHA-256                                                            |
|--------------------|--------------------------------------------------------------------|
| `cm_transfer.py`   | `bcdba1202abfc480e2fb3be57673a0ba89240e5b507a002297d2ba28c62bc54a` |
| `cm_transfer.json` | `2b8607b9f2c53e7d6e856069b183a1ecb44bace8186c3ee29a95ceae2c7a1bcf` |

```sh
set -o pipefail
sage -python cm_transfer.py | cmp - cm_transfer.json
sha256sum -c cm_transfer.sha256
```

The manifest also pins `selmer_37.py`, which the paper does not use.

## Control K2: cycles against descent (`cor:cycles-units`)

Run from the repository root. Report
`notes/C1322/K2/report--k2-cycles-against-descent.org`.

| File                   | SHA-256                                                            |
|------------------------|--------------------------------------------------------------------|
| `k2_descent_rows.py`   | `883cd3e566c1006450c4d3ba6e4938c66385e52cd8cba5d559f0bc05f314ca92` |
| `k2_descent_rows.json` | `fed1b778e5fd5c9aaa6bd751dd558863991932edde4da59e07f2550c5a0ece7b` |
| `k2_marked_sums.py`    | `b72893cea3848c58c21b2967495f16e20ca1f5ecd7d6112118d22f8382650303` |
| `k2_graph_rows.py`     | `6401f0be2a3bbea8ac1224fbd5fd0bcc142bba7f3b00f96232a33d5270af9a06` |
| `k2_graph_rows.json`   | `94af9bb7e97c1fc38777e9fff9cd43d1267a804184d0f3752a7ef771b0652840` |
| `k2_compare.py`        | `c59c26c3727766f0e4d4e69160a87b03367f26c718d52f18768cf4d5253194d2` |
| `k2_compare.json`      | `fb359fdb1d6cfc63801275eff02b6a6f81b4acc4909425dfb9fb5bb8c13afbdd` |

```sh
set -o pipefail
sage -python notes/C1322/K2/k2_descent_rows.py | cmp - notes/C1322/K2/k2_descent_rows.json
for s in "97 w 39" "97 w -39" "97 z 38" "97 z -38" "23 z 9" "23 z -9" "23 w 3" "23 w -3"; do
  set -- $s; sage -python notes/C1322/K2/k2_marked_sums.py $1 $2 $3 \
    | cmp - notes/C1322/K2/data/$1-$2-$3.json; done
sage -python notes/C1322/K2/k2_graph_rows.py | cmp - notes/C1322/K2/k2_graph_rows.json
sage -python notes/C1322/K2/k2_compare.py | cmp - notes/C1322/K2/k2_compare.json
(cd notes/C1322/K2 && sha256sum -c SHA256SUMS)
```

The prediction of the row at 653 was committed in `b467bd904` before the K1
data at 653 existed (`3fbc9a43b`). No statement of the paper depends on this
bundle.

## Control K3: octic Hecke value by another program (`prop:hecke-value`)

Run from the repository root. Report
`notes/C1322/K3/report--k3-octic-hecke-value.org`.

| File                        | SHA-256                                                            |
|-----------------------------|--------------------------------------------------------------------|
| `k3_octic_hecke_value.gp`   | `7e2c0a5a94d3353c8e6c63e25f942548c999764f7257c8d87dd03606158bd9ec` |
| `k3_octic_hecke_value.json` | `c11942efc133625f95990a37c81c2668b75a36663cb500cb5f4b5aecd5952245` |

```sh
nix shell nixpkgs#pari --command gp -q --default parisizemax=8G --default nbthreads=20 \
  notes/C1322/K3/k3_octic_hecke_value.gp </dev/null > /tmp/k3.json
cmp /tmp/k3.json notes/C1322/K3/k3_octic_hecke_value.json
(cd notes/C1322/K3 && sha256sum -c SHA256SUMS)
```

About 40 minutes on 20 threads. The error estimate is empirical, so this is a
control and not a certificate. No statement of the paper depends on it.
Labelling: in the convention of the manuscript (`conv:psi`), the character
selected by this script takes the value `zeta_6^2` on the prime above 11 of
ramification index one; it is the partner of the character used in
`hecke_ray_character.py`, with the same L-function.

## Control K4: direct intersection (partial; pending)

Folder `notes/C1322/K4`. Report `report--k4-direct-intersection.org`. **This
control is being completed by another task; replace this section when it is
done.** At commit `ef75a607b` the bundle consists of `k4_direct.py`,
`k4_direct.json` and `SHA256SUMS`, and establishes the scale four of the cup
form by point counts in seven of nine test pairs. The direct value of the graph
functional has not been obtained. Hashes are not pinned here because the
files are expected to change.

```sh
set -o pipefail
nix shell nixpkgs#sage nixpkgs#msolve -c \
  sage -python k4_direct.py --work "$(mktemp -d)" | cmp - k4_direct.json
sha256sum -c SHA256SUMS
```

## Independent replays on record

The internal cold referee
(`notes/C1308/2026-12-01-fable-cold-referee-report.md`, "Reproducibility of
the certificate bundles") reproduced byte for byte the outputs of
`selmer_descent_fields.py`, `selmer_unit_basis.py`, `hecke_ray_character.py`,
`selmer_relative_regulator.py`, `central_derivative.py`, and of two scripts
the paper does not use. The referee response reports that all checksum
manifests in `notes/C1308` matched. The control reports record byte-identical
second runs of parts of K1, K2 and K4.

## Not yet done

1. The octic certificate has no replay outside the author's sessions.
2. K4 has no direct value of the graph functional.
3. A fourth row of the matrix (next eligible prime 1087) would give a minor
   without a zero entry.
4. The bundles are not yet copied into this directory.
