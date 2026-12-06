# Exact Arithmetic Verification

From the paper root, run:

```sh
bash verification/replay.sh
```

The script also works from any directory. It requires Bash and Python 3.9 or
later, uses only the Python standard library, and needs no network access or
external checkout. It verifies SHA-256 identities before recomputation. All
calculations are deterministic and exact; the tower generator runs in a temporary
directory, leaving the published files unchanged. A normal replay takes seconds.

The optional slow replay of the independent evaluation at 23 is

```sh
bash verification/replay.sh --detector
```

in an environment with Python 3, NumPy and SymPy, for instance through
`make detector-check`, which uses the `detector` shell of the paper's flake. It
takes about four minutes on one core; `detector-23/README.md` describes it.

## Certificates and Scope

`arithmetic/tower23.py` regenerates `tower23.json`. It enumerates the 23-element
field and its quadratic extension represented by i² = −1, exhausts all 529
possible roots of each modular equation, and counts all points of the stated
elliptic curves. The manuscript uses its period-three chain 9 → 1 → 13 → 9,
the root tables, the counts 21, 21, 27 of the root models at 9, 1, 13, the
count 21 of E, and the counts 493 of the two descending curves at 3 ± 7i
(Lemmas crater and sibling). Its other outputs are auxiliary consistency
checks that the manuscript does not use: the Frobenius eigenvalues modulo seven
on the six-dimensional symmetric-fifth-power representation for the crater and
descending curves, the reduced forms of discriminant −83 (the manuscript
states the class number 3 after Lemma crater for orientation, not in a
proof) and the norm data, the
rational j-invariants at the recorded samples, and group-law replays of the
descending counts. Sample identities are consistency tests, not proofs of
symbolic identities.

`arithmetic/independent_replay.py` uses its own field arithmetic and a different
irreducible quadratic to reproduce the chain 9 → 1 → 13 → 9 and the point counts
of the root model at all six sibling parameters (567 at 1 ± 7i, 493 at 9 ± 6i
and 3 ± 7i), translating each sibling into the model i² = −1 through a square
root of −1. It shares no code with the other programs. Its complete standard
output must equal `independent_replay.out`. It also compares point counts of
the seed models at primes 29, 31, 37, 41, 43 and 47. Agreement at these primes
is a finite consistency test, not a proof of rational isomorphism.

`arithmetic/serre-level.py --check` regenerates the exact finite inputs in
`serre-level.json`: point counts at seven and thirteen, roots of the
three-division polynomial at thirteen, the rational model scaling, and the
trace and determinant of the first Frobenius layer. The finite checks support
the mathematical arguments in the manuscript; they do not alone prove a full
adic-image theorem or infinite-dimensionality of a Griffiths group.

`arithmetic/transport.py --check` regenerates `transport.json`. It recomputes
the roots of the three forward cubics over the field of 529 elements and counts
the root model at all six sibling parameters (567 points at 1 ± 7i, 493 at
9 ± 6i and 3 ± 7i); computes the Frobenius eigenvalues modulo seven at residue
13; checks at depths one to three that the square class of the transport
product of Proposition twist-product equals the sign relating the Frobenius
traces, on the returning branch and at the siblings; checks the formula for the
leading coefficient of the incidence cubic at seven rational values (it is a
degree-four polynomial divided by m³, so five values determine it; the symbolic
proof is in `incidence.py`) and its reductions at s = ±3; and verifies g_w, the root t₁ in Q(2^{1/3}), its residue
1 at the prime where the cube root of 2 is 16, and Δ₁ = (1291 − 796α + 197α²)s²
for an explicit s, with the norm 17·29·43·112657 of the first factor.

`arithmetic/incidence.py --check` regenerates `incidence.json`. It proves the
identities of Lemma incidence as identities of rational functions: every
quantity is written over Q(θ), θ = 6/(s − 1), with denominators θ^i m^j,
m = θ² + 3θ + 9; the marking enters through s = (θ + 6)/θ, whose inverses
of s − 1 and s² + 3 are checked; both sides of each identity are expanded over a
common denominator. It certifies m = 9(s² + 3)/(s − 1)², the leading and
constant coefficients and the discriminant of Φ_s, the residual conic
2λ((z + uy)² − Φ_s(u²)λ²) over the points of Q₀ with L_z = 1, that ρ_s lands on
R_t, and, in exact rational arithmetic, the model identities κ_w and κ₀. The
symbolic identities hold over Q(s) with coefficients in Z[1/6], hence over every
field of characteristic different from 2 and 3.

`detector-23/` is an independent implementation of the computation at 23 of the
cited Selmer paper (fixed lines, smoothness of the reduced cubics, raw rows,
detector linear algebra, transport), giving Λ₂₃(cl B) = (0,6). The default
replay verifies its checksums; `--detector` reruns it. Its README states what it
certifies and what it does not.

The trust boundary comprises Python integer and rational arithmetic, these
public programs, and the manuscript's mathematical deductions from their finite
outputs. No Lean proof or numerical approximation is claimed. `SHA256SUMS`
identifies every source and output file. To regenerate an
individual output, use `python3 -I -B arithmetic/tower23.py` from this directory,
`python3 -I -B arithmetic/independent_replay.py > arithmetic/independent_replay.out`,
`python3 -I -B arithmetic/serre-level.py > arithmetic/serre-level.json`,
`python3 -I -B arithmetic/incidence.py > arithmetic/incidence.json`, or
`python3 -I -B arithmetic/transport.py > arithmetic/transport.json`.

## Manuscript and Claim Checks

`make check` runs the arithmetic replay and `verification/check-claims.py` in the
pinned Nix environment. `make manuscript` rebuilds the PDF with a fixed source
epoch; `make release-check` also requires byte equality with a clean PDF build.
These manuscript commands need the TeX tools supplied by `flake.nix` and its
committed lock file.

Artifact byte counts (the checksum manifest supplies SHA-256 identities):

| Artifact | Bytes |
|---|---:|
| `incidence.json` | 252 |
| `incidence.py` | 9851 |
| `independent_replay.out` | 333 |
| `independent_replay.py` | 3297 |
| `serre-level.json` | 761 |
| `serre-level.py` | 1902 |
| `tower23.json` | 1504 |
| `tower23.py` | 11575 |
| `transport.json` | 2261 |
| `transport.py` | 9753 |
