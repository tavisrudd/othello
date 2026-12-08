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
  in its proof; its trust base is GAP's maximal-subgroup, conjugacy and class routines. The pruned and
  unpruned searches call the same GAP routines, so they share that trust base: the second confirms the
  pruning, not the routines, and no search by a different algorithm or system is included. Both searches
  print generators of the groups they find; `level3/avoiders.py` rebuilds Γ without GAP and checks each
  of the nine groups from its generators (avoidance of the certificate set in the form of its
  definition, maximality, the conditions on the geometric group and complex conjugation, index, images
  and genus), and that the GAP membership test defines the same set. It does not check completeness.
- **Checks of hand proofs.** The tuple enumeration at 7, the local orders of the torsor for
  7 ≤ ℓ ≤ 61, the signature bound, the gonality thresholds and genus bounds to 997, the congruence to
  10⁵ and the step-4 enumeration check statements that the manuscript proves by hand for all cases.
- **Second routes for identities.** The identities in ℚ(s)[v] and those of the level-nine lemma are
  checked in PARI/GP and again in Singular (`torsor/identities.sing`).
- **Optional second programs.** `torsor/tuples.rs` and `prime/genera.rs` need the external Ergodis
  library and run only when `ERGODIS_RLIB` is set; they are not replayable from this package alone.
  Without them the monodromy tuples at 7 rest on `tuples.py` and the proof by hand, and the genera at
  prime level on `genera.py` and the closed formulas.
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

| File                         | Bytes | Content                                                                                                                                                                       |
|------------------------------|-------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `torsor/groups7.json`        | 1003  | output of groups7.py                                                                                                                                                          |
| `torsor/groups7.py`          | 5765  | involutions and element orders of F_7^6 ⋊ SL_2(F_7); triangle signatures; Hurwitz-form gonality thresholds; the 336 monodromy tuples in the true classes                      |
| `torsor/identities-sing.txt` | 624   | output of identities.sing                                                                                                                                                     |
| `torsor/identities.gp`       | 1968  | identities in ℚ(s)[v]: Φ_s, α, constant term −α, the map D_s → R_t, discriminant, μ, j(R_t) = J_3(t)                                                                          |
| `torsor/identities.sing`     | 2677  | second route in Singular: the identities of identities.gp and those of the level-nine lemma (1)-(2)                                                                           |
| `torsor/identities.txt`      | 403   | output of identities.gp                                                                                                                                                       |
| `torsor/model.json`          | 536   | output of model.py                                                                                                                                                            |
| `torsor/model.py`            | 4913  | discriminant of R_t; vanishing orders and Kodaira types; minimality; ramification of J_3                                                                                      |
| `torsor/pencil.py`           | 2893  | generates the Singular program for the singular members of the pencil                                                                                                         |
| `torsor/pencil.txt`          | 671   | output of the Singular program                                                                                                                                                |
| `torsor/tuples.py`           | 2138  | generation of SL_2(F_7) by all candidate monodromy tuples                                                                                                                     |
| `torsor/tuples.rs`           | 2569  | second implementation of tuples.py (optional; Rust with the Ergodis library)                                                                                                  |
| `torsor/tuples.txt`          | 109   | output of tuples.py and tuples.rs                                                                                                                                             |
| `level3/avoiders.json`       | 5477  | output of avoiders.py on jline-pruned.txt and jline-full.txt                                                                                                                  |
| `level3/avoiders.py`         | 9387  | independent check (Python) of the nine groups from their generators: avoidance, maximality, Geo and complex conjugation, index, images, genus                                 |
| `level3/groups.json`         | 1344  | output of groups.py                                                                                                                                                           |
| `level3/groups.py`           | 13036 | C7 at level 7; B_0(9) action and signs; the S_4 criterion and its 4-cycle-free subgroups; genera on the w-line                                                                |
| `level3/jline-full.g`        | 6290  | unpruned subgroup search in Γ (second route; `--full`); prints generators                                                                                                     |
| `level3/jline-full.txt`      | 4406  | output of jline-full.g                                                                                                                                                        |
| `level3/jline-pruned.g`      | 6839  | pruned subgroup search in Γ: the eight maximal avoiders, their genera and generators                                                                                          |
| `level3/jline-pruned.txt`    | 4049  | output of jline-pruned.g                                                                                                                                                      |
| `level3/level7.g`            | 2656  | maximal non-surjective subgroups of GL_2(F_7) with surjective determinant; their genera; N_s(3)                                                                               |
| `level3/level7.txt`          | 372   | output of level7.g                                                                                                                                                            |
| `level3/localclasses.g`      | 5385  | M_sib, lifts of S, ST, T and complex conjugation, their classes, freeness                                                                                                     |
| `level3/localclasses.txt`    | 1011  | output of localclasses.g                                                                                                                                                      |
| `level3/sheets.gp`           | 6490  | P_8, norms, Q_4, F4, coprimality, branch data, sibling signs at 23 and 47; level-nine identities                                                                              |
| `level3/sheets.txt`          | 2272  | output of sheets.gp                                                                                                                                                           |
| `prime/checks.json`          | 1516  | output of checks.py                                                                                                                                                           |
| `prime/checks.py`            | 10597 | torsor gonality thresholds from the branch datum and signatures; local orders; genus bounds to 997 and at 23, 31; the congruence; step 4 of the criterion, the case ℓ = 17, and split determinant fibres for 7 ≤ ℓ < 300 |
| `prime/genera.py`            | 4511  | genera of X_0(ℓ), X_s⁺(ℓ), X_ns⁺(ℓ) for 5 ≤ ℓ ≤ 61 from coset actions, against the closed formulas                                                                            |
| `prime/genera.rs`            | 4753  | second implementation of genera.py (optional; Rust with the Ergodis library)                                                                                                  |
| `prime/genera.txt`           | 4385  | output of genera.py and genera.rs                                                                                                                                             |
