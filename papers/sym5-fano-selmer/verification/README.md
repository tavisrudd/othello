# Computational supplement

Supplement to *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group
for the Symmetric Fifth Power of an Elliptic Curve* (Tavis Rudd). It is
archived with the article; the archive identifier is printed in the
published article.

This folder contains every program, input and compact output on which a
computer-assisted statement of the article rests, together with the controls
of its Section 7. `SHA256SUMS` lists the SHA-256 hash of every file in the
folder except itself; check it with `sha256sum -c SHA256SUMS`. Section 7 of
the article says what each computation proves; this file says how to replay
it.

## Conventions

- Every command runs from this folder. Python programs are run with SageMath's
  interpreter and print their output on standard output; a replay compares it
  byte for byte with the archived file:

  ```sh
  set -o pipefail
  sage -python NAME.py | cmp - NAME.json
  ```

- Kinds. A *producer* computes a result; replaying it shows that the archived
  output is what the program computes, not that the program is correct. A
  *verifier* reads a compact witness (units, points, matrices) and checks it
  by exact arithmetic. *Exact* means arithmetic in finite fields, number
  fields, the integers or the rationals; *rigorous bound* means ball
  arithmetic with the error terms derived in the article.
- Run times are wall-clock times of replays from this folder on 3 December
  2026 on one workstation, unless stated otherwise.
- Outputs are deterministic: no timestamps or host paths; where randomness is
  used, the seed is fixed in the program.

## Toolchain

| Tool               | Version                     | Used by                                   |
|--------------------|-----------------------------|-------------------------------------------|
| SageMath           | 10.9 (`nix shell nixpkgs#sage`) | all Python programs                   |
| PARI/GP            | 2.17.3                      | through SageMath; the `.gp` scripts       |
| Arb                | as distributed with SageMath | ball arithmetic                          |
| C11 compiler       | with `libpari`, 128-bit integers | `hecke_prime_stream.c`, `hecke_unit_shell.c` |
| C++17 compiler     | with GMP                    | `hecke_prime_moments.cpp`                 |
| msolve             | 0.9.5                       | control K4                                |
| Singular           | through libSingular in SageMath | control K4                            |

## The computations

Statement labels are those of the LaTeX source of the article.

| Program                                  | Statement                                    | Kind                                  | Replay time  |
|------------------------------------------|----------------------------------------------|---------------------------------------|--------------|
| `reciprocal_pair.py`                     | `lem:models`                                 | verifier of identities; exact         | 5 s          |
| `frobenius-intersection.py`              | evaluation in `lem:calibration`              | producer; exact                       | 6 s          |
| `source_orbits.py`, `detector_rows.py`   | `lem:detector`                               | producer; exact over F_7              | 3 s          |
| `twist_target.py`, `twist_fixed_lines.py` | fixed lines at 23                           | producer; exact, Lefschetz count      | 47 s         |
| `rational_pair_97.py`                    | `lem:smoothness`; entries at 23 and 97       | producer; exact, Lefschetz count      | 169 s        |
| `rational_pair_chords.py`                | second incidence evaluator on the above      | check (asserts, prints a summary)     | 39 s         |
| `k1_marked_sums.py`, `k1_independence_row.py` | entry of B at 97; row at 653 (`prop:independence`) | producer; exact            | see K1       |
| `transport_table.py`                     | `tab:transport`                              | verifier; exact                       | under 1 min  |
| `selmer_descent_fields.py`               | fields K, M (`subsec:kummer`)                | producer; exact                       | 23 s         |
| `selmer_descent_rows.py`                 | class number of K (`bnfcertify`); conventions | producer; exact                      | 27 s         |
| `descent_models.py`                      | explicit models of the descent fields        | producer; exact; adds no claim        | under 1 min  |
| `selmer_unit_basis.py`                   | `prop:unit-kernel`; determinant in `lem:index-prime` | verifier of four units; exact | 25 s         |
| `selmer_relative_regulator.py`           | `eq:regulator-constant`; the value of abs(det Omega)^2 | exact determinant; 4096-bit balls | 22 s     |
| `hecke_value_estimate.py`                | `lem:overgroup`; Euler factors               | verifier of eight units; exact        | 35 s         |
| `hecke_unit_separation.py`               | `lem:packing`; `eq:P0`                       | producer; exact enumeration, directed rounding | 143 s |
| `hecke_ray_character.py`                 | character and root number (`prop:hecke-value`) | producer; exact                    | 24 s         |
| `hecke_value_integral.py`                | `prop:hecke-value`                           | producer; rigorous bound              | 2 min        |
| `central_derivative.py`                  | `thm:analytic-order`                         | producer; rigorous bound              | 11 s         |
| `sym5_local_data.gp`, `sym5_feq_scan.gp` | checks of `lem:sym5-local`                   | numerical checks, not certificates    | see below    |
| `cm_transfer.py`                         | `rem:conditional-order` only                 | producer; rigorous bound              | 35 s         |
| `k2_*.py`                                | control K2                                   | control                               | see K2       |
| `k3_octic_hecke_value.gp`                | control K3                                   | control; not rigorous                 | about 40 min |
| `k4_direct.py`, `k4_close.py`            | control K4                                   | control; exact                        | about 33 min |

Inputs that are witnesses rather than outputs: `selmer_unit_coordinates.json`
(four units of M in the PARI integral basis of the absolute model recorded by
`descent_models.json`) and `hecke_unit_overgroup.json` (eight units generating
the larger subgroup of `lem:overgroup`). Modules without their own output:
`elliptic-factor.py`, `fano-shadow.py`, `fixed_lines.py`, `conjugate_pair.py`,
`k1_lines.py`, `k1_fixed_class.py`, `localmult.py`, `fastnf.py`,
`degree_check.py`.

Parts of some outputs serve no statement of the article:
`hecke_value_estimate.json` also contains smoothed prime sums that assume
Riemann hypotheses, and `selmer_descent_rows.json` contains class groups of
the intermediate fields computed under GRH. The article uses neither.

## Replay commands

The single-output programs replay with the command under Conventions:
`reciprocal_pair`, `frobenius-intersection`, `source_orbits`, `detector_rows`,
`twist_target`, `twist_fixed_lines`, `rational_pair_97`, `transport_table`,
`selmer_descent_fields`, `selmer_descent_rows`, `descent_models`,
`selmer_unit_basis`, `selmer_relative_regulator`, `hecke_value_estimate`,
`hecke_unit_separation`, `hecke_ray_character`, `central_derivative`,
`cm_transfer`. The second incidence evaluator runs without an output file:

```sh
sage -python rational_pair_chords.py
```

### Octic Hecke value

```sh
set -o pipefail
cc -O3 -std=c11 hecke_prime_stream.c -lpari -o "$TMPDIR/hecke-prime-stream"
c++ -O3 -std=c++17 hecke_prime_moments.cpp -lgmpxx -lgmp -o "$TMPDIR/hecke-prime-moments"
sage -python hecke_ray_character.py | cmp - hecke_ray_character.json
sage -python hecke_value_integral.py --stream "$TMPDIR/hecke-prime-stream" \
  --collector "$TMPDIR/hecke-prime-moments" --jobs 20 | cmp - hecke_value_integral.json
```

The prime stream (21,336,326 rational primes up to 4·10^8) and the moment
table are regenerated intermediates; they are not archived, and their SHA-256
hashes are recorded in `hecke_value_integral.json` (`prime_stream_sha256`,
`moment_table_sha256`). With twenty jobs the replay takes about two minutes
of wall time and 0.4 GB of memory, most of it in the prime stream. For each
quadrature the output gives a ball for the finite-product value and enclosures
of the real part, the imaginary part and the squared modulus of
L_K(1, psi). The real and imaginary enclosures widen the ball of each part by
the bound on the modulus of the error (Euler product tail, discretization,
omitted nodes), which bounds each part; the squared modulus is enclosed from
the disk, which is sharper than the square of the two intervals. Control K3
evaluates the same number by another program.

### Control K1: the matrix of rows

```sh
set -o pipefail
S="sage -python"
for a in "23 z 9" "23 z -9" "23 w 3" "23 w -3"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator k1 --chords --cross-check \
    | cmp - marked-sums-k1/$1-$2-$3.json; done
for a in "97 z 38" "97 z -38" "97 w 39" "97 w -39"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator batched --chords --cross-check \
    | cmp - marked-sums-k1/$1-$2-$3.json; done
for a in "653 z 51 --chords" "653 z -51" "653 w 231 --chords" "653 w -231"; do set -- $a
  $S k1_marked_sums.py $1 $2 $3 --enumerator k1 $4 | cmp - marked-sums-k1/$1-$2-$3.json; done
$S k1_independence_row.py | cmp - k1_independence_row.json
```

About 3 seconds per marking at 23 and about one minute at 97. At 653 the
recorded run took 47 to 54 minutes of wall time per marking with four class
workers.

### Control K2: cycles against descent

```sh
set -o pipefail
sage -python k2_descent_rows.py | cmp - k2_descent_rows.json
for s in "97 w 39" "97 w -39" "97 z 38" "97 z -38" "23 z 9" "23 z -9" "23 w 3" "23 w -3"; do
  set -- $s; sage -python k2_marked_sums.py $1 $2 $3 | cmp - marked-sums-k2/$1-$2-$3.json; done
sage -python k2_graph_rows.py | cmp - k2_graph_rows.json
sage -python k2_compare.py | cmp - k2_compare.json
```

`k2_graph_rows.py` reads the row at 653 from `marked-sums-k1`. Replay times:
`k2_descent_rows.py` about 5 minutes, each marking at 23 under 10 seconds and
at 97 about 1.5 minutes, the last two programs a few seconds.

### Control K3: the octic value by another program

```sh
gp -q --default parisizemax=8G --default nbthreads=20 k3_octic_hecke_value.gp \
  < /dev/null | cmp - k3_octic_hecke_value.json
```

About 40 minutes on twenty threads. The error estimate is empirical, so this
is a control and not a certificate. In the convention of the article
(`conv:psi`) the character selected here takes the value zeta_6^2 on the
prime above 11 of ramification index one; it is the partner of the character
used in `hecke_ray_character.py`, with the same L-function.

### Control K4: direct intersection

```sh
set -o pipefail
sage -python k4_close.py --work "$(mktemp -d)" | cmp - k4_close.json
sage -python k4_direct.py --work "$(mktemp -d)" | cmp - k4_direct.json
```

Run inside an environment providing SageMath and msolve, for instance
`nix shell nixpkgs#sage nixpkgs#msolve`. A fresh run takes about 33 minutes
of wall time, with a peak of 2.5 GB in the Python process and about 2 GB per
msolve run. By default `k4_close.py` runs msolve inside a
`systemd-run --user` scope with `MemoryMax=5G`; set `K4_MEM=none` where no
user systemd is available; the output does not depend on it. The trusted
components are msolve's Gröbner bases, Singular's normal forms and local
standard bases, and SageMath's finite-field and power-series arithmetic.

### Checks of the local factors

```sh
gp -q sym5_local_data.gp < /dev/null 2>/dev/null | diff - sym5_local_data.out
gp -q sym5_feq_scan.gp  < /dev/null 2>/dev/null | diff - sym5_feq_scan.out
```

Deterministic, each under two minutes; the scan needs about 2 GB of PARI
stack. These scripts check the hand derivation of the conductor
2^12 · 11^5 and the sign +1; they are not certificates.

## Replays on record

On 3 December 2026 every program listed under the single-output replay
command (`transport_table` and `descent_models` twice), K1 at 23 and 97 and
`k1_independence_row.py`, all of K2, and the two checks of the local factors
were replayed from this folder, and every output matched byte for byte;
`rational_pair_chords.py` ran without a failed assertion. Earlier
byte-identical replays: the fields, the unit rows, the ray class character,
the relative regulator and the central derivative were reproduced by an
internal reviewer outside the sessions that produced them; a second run of K4
from an empty working directory, and a replay of the K2 descent rows, were
byte-identical. The octic value was replayed from this folder on 3 December
2026 with the extended program described under Provenance; every field of the
earlier output was reproduced exactly. Not replayed from this folder, because
each takes more than half an hour: the markings at 653 of K1, K3 and K4. After
the change of import paths, the modules of K4 were loaded from this folder
without error.

## Provenance

The programs and outputs were copied from the bundles in which they were
produced, after checking every file against the manifests of those bundles.
The copies are byte-identical except for these changes, which do not affect
any output: import and data paths were changed to this flat layout (the
marked sums of K1 and K2 are in `marked-sums-k1/` and `marked-sums-k2/`),
and comments that named the original folders were reworded. One output
changed: in `k3_octic_hecke_value.gp` and `k3_octic_hecke_value.json` the
schema label was renamed to `k3-octic-v1`; the rest of the K3 output is the
recorded run. `hecke_value_integral.py` was later extended to record, for each
quadrature, the real and imaginary parts of the finite-product value and their
enclosures (four new fields at the end of each entry of `quadratures`); the
fields of the earlier output are unchanged, and the only other byte change is
the comma that now follows `log_error_upper_in_units_1e_minus_27`. `transport_table.py` and `descent_models.py` were written for
this supplement; their outputs restate data of the other programs in a form
that matches the article.
