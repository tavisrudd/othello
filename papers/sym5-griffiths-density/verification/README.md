# Exact Arithmetic Verification

From the paper root, run:

```sh
bash verification/replay.sh
```

The script works from any directory. It needs Bash and Python 3.9 or later,
uses only the Python standard library, and needs no network access or external
checkout. It checks the SHA-256 identities in `arithmetic/SHA256SUMS`, then
regenerates both outputs and compares them byte for byte. All arithmetic is
exact; the replay takes well under a second.

## Certificates and Scope

`arithmetic/density23.py --check` regenerates `density23.json` in memory and
compares it with the tracked file. It establishes:

- the census of all 529 short Weierstrass pairs over the field of 23 elements
  (Euler's criterion): 506 nonsingular, 33 of trace +3 and 33 of trace −3,
  with j-invariants exactly 12, 15, 21 (11 pairs per value and sign), and
  trace ±3 for every nonsingular pair with j in {12, 15, 21};
- point counts 21 for 176c2 and 176c1 modulo 23, j(176c2) ≡ 12, w ≡ 9;
- the root-model traces 3, 3, −3 at t = 9, 1, 13 and −3, −3, 3 at 16, 3, 12;
- for t = 9, 1, 13, all roots of the quartic Q_{J_3(t)} in the field of 529
  elements (all 529 elements tested): Fricke point, the unique rational forward
  root (chain 9 → 1 → 13 → 9), and the sibling pairs 1 ± 7i, 9 ± 6i, 3 ± 7i
  with root-model counts 567, 493, 493;
- the Hensel data: roots {9, 16}, {1, 3}, {13, 12} of (X+27)(X+3)³ − jX for
  j = 12, 21, 15 and derivatives 18, 7, 2 at 9, 1, 13;
- the marking scalars at s = ±3; that −11 is a square modulo 23 and
  23 ≡ 11 (mod 12); that none of the thirteen rational CM j-invariants is
  congruent to 12, 15 or 21 modulo 23;
- the identities disc Q_J = −3³⁹J²(J−1728)², disc((X+27)(X+3)³ − JX) =
  −27J²(J−1728)², 4A³+27B² = −2⁸3¹²(t−5)⁶t(t+27)² for the root model, the
  Fricke identity J₁(729/t) = J₃(t), and the model identities of κ_w and
  κ₀, each checked at more points than its degree;
- the density 66·23⁸/(23¹⁰ − 1), printed as an unreduced fraction and to ten
  decimal places.

`arithmetic/independent.py` shares no code with the first program: it counts
points by tabulating square roots and builds the field of 529 elements as
F₂₃[r]/(r² − 5). Its output must equal `independent.out`; it reproduces the
census counts, the chain and the sibling counts, and #176c2(F₂₃) = 21.

A third replay of the census and of the root-model traces, with the
quadratic-character census of the native Ergodis library, is archived with the
project notes (`notes/C1375/ergodis-census/` in the source repository); it is
not part of this package because it needs a compiled library.

The trust boundary is Python integer and rational arithmetic, these public
programs, and the manuscript's deductions from their finite outputs. No Lean
proof or numerical approximation is claimed.

## Not Replayed Here

The certificate at 23 — smoothness of the marked cubics at s = ±3, the
incidence opens, the enumerated fixed lines, the detector identity, and the
calibration — consists of computations of the cited Selmer paper, replayed by
its own verification package (SageMath).

**Reserved: independent implementation of Λ₂₃(cl B).** An implementation of
the detector value at 23 from the manuscript formulas of the cited paper, with
negative controls, is being prepared separately (`notes/C1375/detector-23/` in
the source repository). When it is committed as a reproducibility bundle, this
section will record its entry point, checksums, and what it certifies.

## Manuscript and Claim Checks

`make check` runs the arithmetic replay and `verification/check-claims.py` in
the pinned Nix environment. `make manuscript` rebuilds the PDF with a fixed
source epoch; `make release-check` also requires byte equality with a clean
build.

Artifact byte counts (the checksum manifest supplies SHA-256 identities):

| Artifact | Bytes |
|---|---:|
| `density23.json` | 3672 |
| `density23.py` | 11593 |
| `independent.out` | 249 |
| `independent.py` | 3310 |
