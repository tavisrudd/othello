# Verification artifacts

**Status: draft scaffold.** The generators and certificates below live in
`notes/C1308/` of the source repository. Nothing has been copied here, and
nothing was rerun when this list was written. Before a public release each
bundle is copied into this directory with its manifest, following
`notes/research-reproducibility-conventions.md` and
`notes/export-and-mirror-conventions.md`.

Every theorem of this paper is computer-assisted, so each bundle below is a
**v1 dependency**. Hashes are SHA-256 values recorded in the manifests on
2026-12-02. Manifests in `notes/C1308/` list file names relative to that
folder, and the replay commands, copied from the source reports, run from
there. Tools named in the reports: Sage 10.9, PARI 2.17.3, Arb, a C compiler
with `libpari`, a C++ compiler with GMP.

## Lower bound: graph rows at 23 and 97 (`prop:independence`)

| File                      | SHA-256                                                            |
|---------------------------|--------------------------------------------------------------------|
| `rational_pair_97.py`     | `417db5fad58d963424a1d65e01899daab690b22fa9039fbb51061cc85bba417d` |
| `rational_pair_chords.py` | `9f7c57cb81319993393b6a271bb7f20f9273d748eef58032283392db02c66810` |
| `rational_pair_97.json`   | `db5077876b404d861fa2da6e80c063dbd20d159957a4a2db8ede389f1bf15930` |

```sh
set -o pipefail
sage -python rational_pair_97.py | cmp - rational_pair_97.json
sage -python rational_pair_chords.py
sha256sum -c rational_pair_97.sha256
```

The manifest also pins earlier input manifests (`twist_fixed_lines.sha256`
and others). The calibration constants come from C1307 code; list those
cross-folder inputs when the bundle is exported.

## Upper bound: units and the two equations (`prop:unit-kernel`)

Manifest: `selmer_basis.sha256`.

| File                           | SHA-256                                                            |
|--------------------------------|--------------------------------------------------------------------|
| `selmer_descent_rows.sha256`   | `7cbde9fd65f7c985384f35c61aa3610fcfe7fc197eab6509a5a8ea647343adb6` |
| `selmer_unit_coordinates.json` | `73a8e80a75f0e5383788dd417801d0c896466d6d04065bd2983320280c3eda92` |
| `selmer_unit_basis.py`         | `ce121cb5886ec69eb888eed2c537eb2ae2fadd4679980f186fabee1eaa45cec2` |
| `selmer_unit_basis.json`       | `b6f8047fe009eb460d9aff8b73a6313050007c558f8aecffba7ece183a7e11c6` |

Replay command: not copied; take it from
`notes/C1308/report--conditional-selmer-basis.org` and
`notes/C1308/report--seven-adic-selmer-descent.org` when the bundle is
exported. The cold referee replayed `selmer_descent_fields.py` and
`selmer_unit_basis.py` byte for byte.

## Upper bound: unit index (`prop:class-number`)

Manifest: `hecke_unit_separation.sha256`.

| File                          | SHA-256                                                            |
|-------------------------------|--------------------------------------------------------------------|
| `hecke_value_estimate.sha256` | `be86f7a2e6bd063042e5c447e2fdb46bd43d439e1372a519f76530336c7a067f` |
| `hecke_unit_separation.py`    | `682df6d07572842763e30abfb778b6264ec5c9a5ca334b9b0887e679324c43c4` |
| `hecke_unit_shell.c`          | `a7381a7402565a78c030dba17cd0b57184245b3e928186cf91c3e7b582e03f2c` |
| `hecke_unit_separation.json`  | `fb7fcfbca50928fa982e43f29f9d6c1fac91973b1bb924524192131d823a56e7` |

Replay command: not copied; take it from
`notes/C1308/report--hecke-value-estimate.org`.

## Upper bound: octic Hecke value (`prop:hecke-value`)

Manifest: `hecke_value_integral.sha256` (it also pins the two manifests
above and the generators).

| File                        | SHA-256                                                            |
|-----------------------------|--------------------------------------------------------------------|
| `hecke_value_integral.py`   | `ce60281259eeaab0b5b4ff163d5d8c8ff2ff908fac8067c6b3ee0f6800f58113` |
| `hecke_value_integral.json` | `c831175429a96f43ee0c534712a4739379edb23bcb2f5e365aa75a3a2a9d6d76` |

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

This is the long computation: two native programs and a stream of about
twenty-one million primes. The prime stream and the moment table are
regenerated intermediates recorded as hashes inside the result. No one
independent of the author's sessions has replayed it; the expected run time
is not recorded.

## Analytic order: central second derivative (`thm:analytic-order`)

| File                      | SHA-256                                                            |
|---------------------------|--------------------------------------------------------------------|
| `central_derivative.py`   | `3a9e1bf2e47090a3b664e620d09d5b3c114c68e76d48d6617e1ed913e9f6bee7` |
| `central_derivative.json` | `e3249c60b76c8a819e22d175b542286eb1e5e739471f097e68a4987d8a222242` |

```sh
set -o pipefail
sage -python central_derivative.py | cmp - central_derivative.json
sha256sum -c central_derivative.sha256
```

## Independent replays on record

The cold referee (`notes/C1308/2026-12-01-fable-cold-referee-report.md`,
"Reproducibility of the certificate bundles") reproduced byte for byte the
outputs of `admissibility_29.py`, `selmer_descent_fields.py`,
`selmer_unit_basis.py`, `hecke_ray_character.py`,
`selmer_relative_regulator.py` and `central_derivative.py`. The referee
response reports that all checksum manifests in the folder matched.

## Controls not yet available

None of the following exists; see `sections/07-computational-checks.tex`.

1. The entry of B at 97, or a full row at a third prime.
2. A direct intersection at a small prime.
3. Graph functionals against Kummer residues of the two kernel units.
4. An independent evaluation of the octic Hecke value.
