# Verification

This directory holds the exact computations behind the statements of the manuscript that rest on a
finite computation, the registries of imported sources and evidence, and the checkers of the release
gate. The section "Verification and trust boundary" of the manuscript lists each computation beside the statement it supports.

## Replay

From the paper root, with the pinned toolchain of `flake.nix` (Python 3 standard library, PARI/GP
2.17.3, GAP 4.15.1, Singular 4.4.1):

```sh
make check          # replay.sh (about 2.5 minutes) and check-claims.py
make full-check     # adds the unpruned subgroup search (about 15 minutes)
make release-check  # make check, then a clean build compared byte for byte with the PDF
```

`bash verification/replay.sh` verifies the checksum manifest of each part (every file must be
listed), regenerates every output in a temporary directory, and compares it byte for byte with the
tracked file; it writes nothing into the tree. With the environment variable `ERGODIS_RLIB` pointing
to a build of the Ergodis Rust library it also rebuilds the two optional Rust programs and compares
their output. No computation uses randomness.

## What is checked, and what is not

- **Computed.** Every output listed below is regenerated and compared. The finite group facts at levels
  3, 7 and 9, the identities of rational functions and the singular members of the pencil are exact.
- **Search completeness.** The subgroup search of Theorem `thm:avoiders` is complete by the argument
  in its proof; its trust base is GAP's maximal-subgroup, conjugacy and class routines.
- **Checks of hand proofs.** The tuple enumeration at 7, the local fixed-point data, the genus bounds
  to 997, the congruence to 10⁵ and the step-4 enumeration check statements that the manuscript proves
  by hand for all cases.
- **Not computed.** The set of primes dividing the integral class η, the rational points of the
  curves in the exceptional sets, and the finite sets themselves.
- **Imported.** The certificate machinery and the certificate at 23 of the companion paper, whose
  verification package covers that computation.

## Registries and checkers

- `imported-sources.json`: each external result used, with its pinpoint and the conventions matched.
- `evidence.json`: each evidence bundle named by an `\evidence` annotation, with its manifest and
  replay command.
- `claim-map.json`: statement digests of every theorem, proposition, lemma and corollary, regenerated
  by `python3 verification/check-claims.py --update-map` after a reviewed change.
- `check-claims.py`: the statement map, registries, artifact inventory, abstract and README ledes, AI
  disclosure, and a vocabulary check over the paper tree.
- `check-manuscript.py`: a clean build with a fixed `SOURCE_DATE_EPOCH`, rejecting warnings and
  comparing the result with the tracked PDF.

## Artifacts

| File                      | Bytes | Content                                                                                                                                     |
|---------------------------|-------|---------------------------------------------------------------------------------------------------------------------------------------------|
| `torsor/groups7.json`     | 1003  | output of groups7.py                                                                                                                        |
| `torsor/groups7.py`       | 5765  | involutions and element orders of F_7^6 ⋊ SL_2(F_7); triangle signatures; gonality thresholds; the 336 monodromy tuples in the true classes |
| `torsor/identities.gp`    | 1968  | identities in ℚ(s)[v]: Φ_s, α, constant term −α, the map D_s → R_t, discriminant, μ, j(R_t) = J_3(t)                                        |
| `torsor/identities.txt`   | 403   | output of identities.gp                                                                                                                     |
| `torsor/local.py`         | 7285  | local monodromy of the mod-7 torsor at t = 0, ∞, −27, 5 on all 7⁶ points; Burnside counts; the constant 22362/117649                        |
| `torsor/local.txt`        | 1406  | output of local.py                                                                                                                          |
| `torsor/model.json`       | 536   | output of model.py                                                                                                                          |
| `torsor/model.py`         | 4913  | discriminant of R_t; vanishing orders and Kodaira types; minimality; ramification of J_3                                                    |
| `torsor/pencil.py`        | 2893  | generates the Singular program for the singular members of the pencil                                                                       |
| `torsor/pencil.txt`       | 671   | output of the Singular program                                                                                                              |
| `torsor/tuples.py`        | 2138  | generation of SL_2(F_7) by all candidate monodromy tuples                                                                                   |
| `torsor/tuples.rs`        | 2569  | second implementation of tuples.py (optional; Rust with the Ergodis library)                                                                |
| `torsor/tuples.txt`       | 109   | output of tuples.py and tuples.rs                                                                                                           |
| `level3/groups.json`      | 1344  | output of groups.py                                                                                                                         |
| `level3/groups.py`        | 13036 | C7 at level 7; B_0(9) action and signs; the S_4 criterion and its 4-cycle-free subgroups; genera on the w-line                              |
| `level3/jline-full.g`     | 6056  | unpruned subgroup search in Γ (second route; `--full`)                                                                                      |
| `level3/jline-full.txt`   | 1929  | output of jline-full.g                                                                                                                      |
| `level3/jline-pruned.g`   | 6672  | pruned subgroup search in Γ: the eight maximal avoiders and their genera                                                                    |
| `level3/jline-pruned.txt` | 1375  | output of jline-pruned.g                                                                                                                    |
| `level3/level7.g`         | 2656  | maximal non-surjective subgroups of GL_2(F_7) with surjective determinant; their genera; N_s(3)                                             |
| `level3/level7.txt`       | 372   | output of level7.g                                                                                                                          |
| `level3/localclasses.g`   | 5385  | M_sib, lifts of S, ST, T and complex conjugation, their classes, freeness                                                                   |
| `level3/localclasses.txt` | 1011  | output of localclasses.g                                                                                                                    |
| `level3/sheets.gp`        | 5709  | P_8, norms, Q_4, F4, coprimality, branch data, sibling signs at 23 and 47                                                                   |
| `level3/sheets.txt`       | 1983  | output of sheets.gp                                                                                                                         |
| `prime/checks.json`       | 1290  | output of checks.py                                                                                                                         |
| `prime/checks.py`         | 4572  | gonality thresholds; genus bounds to 997; the congruence; step 4 of the criterion and the case ℓ = 17                                       |
| `prime/genera.py`         | 4511  | genera of X_0(ℓ), X_sp⁺(ℓ), X_ns⁺(ℓ) for 5 ≤ ℓ ≤ 61 from coset actions, against the closed formulas                                         |
| `prime/genera.rs`         | 4753  | second implementation of genera.py (optional; Rust with the Ergodis library)                                                                |
| `prime/genera.txt`        | 4385  | output of genera.py and genera.rs                                                                                                           |
