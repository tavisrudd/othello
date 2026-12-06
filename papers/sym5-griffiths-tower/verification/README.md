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

## Certificates and Scope

`arithmetic/tower23.py` regenerates `tower23.json`. It enumerates the 23-element
field and its quadratic extension represented by i² = −1, exhausts all 529
possible roots of each modular equation, and counts all points of the stated
elliptic curves. It checks the period-three chain 9 → 1 → 13 → 9, the two
descending curves with 493 points over the quadratic field, and the absence of
eigenvalue one in their six-dimensional symmetric-fifth-power representation
modulo seven. The crater representation has eigenvalue one with multiplicity two.
The generator also enumerates reduced forms of discriminant −83, checks the
stated rational j-invariants at the recorded samples, and performs deterministic
group-law consistency checks of the descending point counts. Sample identities
are consistency tests, not proofs of symbolic identities.

`arithmetic/independent_replay.py` uses its own field arithmetic and a different
irreducible quadratic to reproduce the chain and descending counts. Its complete
standard output must equal `independent_replay.out`. It also compares point
counts of the seed models at primes 29, 31, 37, 41, 43 and 47. Agreement at these
primes is a finite consistency test, not a proof of rational isomorphism.

`arithmetic/serre-level.py --check` regenerates the exact finite inputs in
`serre-level.json`: point counts at seven and thirteen, roots of the
three-division polynomial at thirteen, the rational model scaling, and the
trace and determinant of the first Frobenius layer. The finite checks support
the mathematical arguments in the manuscript; they do not alone prove a full
adic-image theorem or infinite-dimensionality of a Griffiths group.

The trust boundary comprises Python integer and rational arithmetic, these
public programs, and the manuscript's mathematical deductions from their finite
outputs. No Lean proof or numerical approximation is claimed. `SHA256SUMS`
identifies all six load-bearing source and output files. To regenerate an
individual output, use `python3 -I -B arithmetic/tower23.py` from this directory,
`python3 -I -B arithmetic/independent_replay.py > arithmetic/independent_replay.out`,
or `python3 -I -B arithmetic/serre-level.py > arithmetic/serre-level.json`.

## Manuscript and Claim Checks

`make check` runs the arithmetic replay and `verification/check-claims.py` in the
pinned Nix environment. `make manuscript` rebuilds the PDF with a fixed source
epoch; `make release-check` also requires byte equality with a clean PDF build.
These manuscript commands need the TeX tools supplied by `flake.nix` and its
committed lock file.

Artifact byte counts (the checksum manifest supplies SHA-256 identities):

| Artifact | Bytes |
|---|---:|
| `independent_replay.out` | 160 |
| `independent_replay.py` | 2637 |
| `serre-level.json` | 761 |
| `serre-level.py` | 1902 |
| `tower23.json` | 1504 |
| `tower23.py` | 11575 |
