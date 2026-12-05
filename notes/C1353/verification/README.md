# Checking the global dual index at five

With the named finite realization and the elliptic descent of C1342,
the result is `[S:S′] = 5^(r−1)` in rational finite rank `r`. Rank
two gives `j₅ = 1`. Assuming finiteness of the two Bloch–Kato
quotients, the same discrete-kernel computation gives a perfect
alternating pairing, independently of the rational rank.

At 181 each of the two marked Fano surfaces has two fixed lines.
Their elliptic logs are 1 and −1, and their tangent Euler coefficients
are −1 and −4. Each marking has weighted sum 3 modulo five. The two
markings have the same orientation, so the trace has weighted sum 1.
The proof relating this sum to the integral class of the named cycle
is in [the research note](../report.pdf).

From the Othello root, enter the pinned Rust toolchain for the native replay:

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1353/verification/replay.sh --native
```

Inside that shell the same command is `bash notes/C1353/verification/replay.sh --native`.

This runs both native Ergodis drivers, both Evolve holdouts, and the
independent exact checks. The portable replay checks the same finite
data with Python 3.11 or later, without loading the native library.

```sh
bash notes/C1353/verification/replay.sh --check
```

The native and Evolve stages were run before using an outside arithmetic
tool on each calculation. Ergodis supplies canonical row reduction over
the two finite fields. The native adapters also evaluate the marked
cubics, conic intersections, point counts, elliptic group laws and
Frobenius matrices. Evolve tests bounded predicates on the resulting
finite rows. Neither interface supplies rational cup lattices or a map
on global Galois cohomology. The Python standard library handles exact
fractional lattice arithmetic and provides an independent finite replay.
The localization and duality arguments are given in the note.

## Reproducible inputs

The native build uses Rust 1.95.0, compiler commit
`59807616e1fa2540724bfbac14d7976d7e4a3860`. Use the sibling Ergodis
pinned shell if the current compiler differs. The default library and
runner are in the private debug target under the user's Ergodis cache.
One may set `ERGODIS_RLIB` and `EVOLVE_RUNNER` to alternative locations.
Replay checks the compiler and both artifact digests before compiling.

| Artifact | SHA-256 |
| --- | --- |
| Ergodis rlib | `7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066` |
| Evolve runner | `0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6` |

The bundle uses the five-slot marking and root curve from Paper B with
the stated ordering of labels. The source hashes of the marking, class
normalization and imported elliptic descent are in
[input-SHA256SUMS](input-SHA256SUMS). If a cited file changes, replay reads
the six original files from Othello revision `27f88ae37` into a temporary
directory, verifies their hashes there, and runs the same drivers on
that snapshot. All new evidence is covered by
[SHA256SUMS](SHA256SUMS) and [BYTES](BYTES). All enumerations are
deterministic. Each compilation is capped at two minutes and the
replay uses a 4 GiB virtual-memory limit.

## Certificates

- [fixed.txt](fixed.txt) records every candidate eigenplane at both markings,
  both smoothness ranks, the actual normalized edge values at the fixed
  lines, their tangent characters, and their weighted sums. At these
  lines the standard two-coordinate projection is singular. The native
  driver uses the transverse two-root incidence chart of the note.
- [fixed-check.json](fixed-check.json) is the independent computation
  using the quadratic algebra of the conic, direct interpolation of the
  defining cubic, Legendre-symbol point counts and binary elliptic
  multiplication. It checks every row and all five slots. On the
  separate minimal model of 4400s2 the elliptic Selmer generator has
  nonzero local Kummer image, as predicted by its role in the descent.
  Its coordinates are compared with [twist-control.txt](twist-control.txt).
- [fixed-evolve.json](fixed-evolve.json) tests the opposite-character
  condition from one marking on the other. Each part contains all ten
  eigenpairs. The native substitution decides membership.
- [representation-certificate.json](representation-certificate.json)
  checks the ordinary monomial quotient, its determinant twists, the
  antidiagonal cup and integral dual, the radical of five times cup, its
  discrete kernel, and the Frobenius-at-23 vanishing. It distinguishes
  the two-dimensional coefficient kernel from the global Selmer line.
  [representation-evolve.json](representation-evolve.json) verifies the
  quotient-map criterion on the held-out scalars and conjugated
  generators; the proof uses the explicit maps.
- To reproduce the research PDF from the Othello root, run
  `nix develop "path:$PWD/papers/sym5-fano-heights#manuscript" -c bash notes/C1353/build-report.sh --check`.
  The build uses the read-only heights toolchain and writes temporary
  TeX files under this card.

## Imported results

The elliptic descent is the proof in C1342, `five.org`, and the
normalization and rank-two setting are from C1346, `report.org`. Paper B
§§2–3 give the characteristic-zero incidence maps, slot equivariance and
specialization framework. C1342 gives the rational translation
comparison for the named cycle. The report proves the integral lift
by normalization of the tensor cocycle at a split Frobenius. The rational finite local orthogonality
is Bloch–Kato Proposition 3.8. The definitions of the two Bloch–Kato
quotients and the statements of Flach's two pairing theorems were
checked against Nekovář §§6.3 and 6.5. The proof of Flach's theorems
is imported. The proof of the cyclic localization formula is given in
this card. [Nekovář, pp. 31–32](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)

The original [referee report](../review.md) identifies its
[reviewed draft](../review-draft.pdf) by hash. The revised note states
the named-cycle and elliptic descent inputs separately and defines the
rank and finiteness premises in its theorem. The [final PDF-only
review](../review-final.md) identifies the revised PDF by hash.
