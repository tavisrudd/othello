# C1391 fix round 1 — response to `referee-fable.md` (2026-12-07)

Target: `notes/C1391/prelim/explicit_coefficient_prime.tex` (and `.pdf`), `notes/C1391/bundle/`.

## Major items

- **M1 (independent second line enumeration in bundle & Section 3):**
  Added `notes/C1391/bundle/second_enum.py`, a minimal, self-contained adaptation of
  `papers/sym5-griffiths-density/verification/fixed-lines-23/enumerate.py` to general
  `(p, ell, w)` (hyperplane line enumeration + Zech-logarithm finite-field arithmetic,
  Python 3 standard library only, sharing no code with `cert.py`). Executed on
  `(37, 31, 3)`, `(37, 43, 30)`, and regression `(23, 7, 9)`, producing
  `second-enum-37-31-3.json`, `second-enum-37-43-30.json`, and `second-enum-23-7-9.json`;
  all three exit 0 with `matches_cert: true` (exact match on every fixed-line count,
  incidence-open count, `chi(sigma_{h,i})` vector, and zero route mismatches). Updated
  `replay.sh`, `SHA256SUMS`, `upstream-detector-23.sha256`, and Section 3 of the note.
- **M2 (`N`-linearity and `r5` dependence paragraph):**
  Added the analogue of the density paper's `N_s = 1 + 3 r_5` paragraph after Table 1:
  at `p = 37`, `rank m = 3 = dim L`, so solvability of the 300 equations is automatic on
  conjugation-compatible vector shapes; `N = 29 r_2 + 22 r_3 + 9 r_4 + 25 r_5 (mod 31)`
  (collapsing to `N = 25 r_5` at both markings of `w = 3`, so nonvanishing rests on the
  `h_3` entry `r_5 = 27`, vanishing iff `r_5 = 0`) and
  `N = 12 r_2 + 40 r_3 + 3 r_4 + 21 r_5 (mod 43)` (collapsing to `N = 11 + 21 r_5` at
  both markings of `w = 30`, vanishing iff `r_5 = 22`, vs. computed `r_5 = 20`).

## Minor items

1. **`[Exc, Section 2.1]` / `Lemma 2.1` -> `3.1`:** Fixed at both occurrences.
2. **`i = 2` coordinate type:** Fixed `\bar x^3 \bar y^2` -> `\bar x^2 \bar y^3` (noting
   the cup-product pairing with the test class of type `x^3 y^2`).
3. **`"nothing beyond three conditions"`:** Reworded to include the linear-algebra
   hypotheses of Proposition 2 (`prop:general`) over `\F_\ell`.
4. **`(37, 3)` / `(37, 30)` not `\ell`-certificates:** Added an explicit sentence noting
   neither is an `\ell`-certificate (`37 \equiv 1 \pmod 3`, `[Exc, Definition 3.2]`) and
   none is needed because a single nonzero localization gives `c_\ell \ne 0`.
5. **Notation clash `\ell` (prime vs. linear form):** Renamed the linear form in
   `\mathcal L` to `\lambda_S` / `\lambda` in the proof of Proposition 2 and in
   Proposition 3(4).
6. **`[Exc, Remark 10.2]` and `\Sigma_{31} \cap \Sigma_{43}`:** Dropped the inaccurate
   Remark 10.2 attribution; stated directly that applying `[Exc, Theorem 10.1]` to
   `\ell = 31` and `\ell = 43` gives the Griffiths-group conclusion outside
   `\Sigma_{31} \cap \Sigma_{43}` (with the certificate prime depending on `j`).
7. **Proposition 3(4) conjugation extension:** Explicitly stated that the vectors of (3)
   extend consistently by conjugation to all of `A_5`, defining `b_{g,i}`.
8. **Remark 5 (`rem:without-constant`) shorter argument:** Replaced the 25-pair
   enumeration note with the one-line argument: `N_{\bar s} = N_{-\bar s} \ne 0` and
   `\ell \equiv 3 \pmod 4` make `-1` a nonsquare mod `\ell`, so `(c + c') N_{\bar s} \ne 0`
   for every pair of nonzero squares `c, c'`.
9. **`cert.py` exit status omits `theta.all_nonzero`:** Added
   `and out["theta"]["all_nonzero"]` to the exit check in `cert.py` (JSON outputs
   unchanged; `cert.py` hash updated in `SHA256SUMS` and Section 3).
10. **`upstream-detector-23.sha256` base dirs & `replay.sh` check:** Unified all paths in
    `upstream-detector-23.sha256` relative to `papers/sym5-griffiths-density/verification/`,
    added `fixed-lines-23/enumerate.py`, and wired `replay.sh` to verify it when the
    monorepo verification directory is present.
11. **Smoothness at 37 SymPy-only trust boundary:** Stated explicitly in Section 3 that
    smoothness of the cubic threefolds over `\overline\F_{37}` is checked by SymPy
    Gr\"obner bases alone, without a second computer-algebra system.
12. **`\ell = 23` conjugate-marking claim:** Removed the unverified conjugate-marking
    claim from Section 4; retained only the rational-marking bound (`p = 59`) certified by
    `search.json`.
13. **Explicit curve equations and `T` in Table 1:** Added `R_3: y^2 = x^3 + 22x + 10`
    (`e = 1, T = (0, 11)`) and `R_{30}: y^2 = x^3 + 18x + 21` (`e = 1, T = (0, 13)`) to
    Table 1's caption.
14. **Replay command and bundle path:** Printed the exact `nix develop ... replay.sh`
    command in Section 3 and labeled `notes/C1391/bundle` as the working repository's
    evidence bundle.

## Checks

- `sha256sum --quiet -c SHA256SUMS` and `upstream-detector-23.sha256`: pass (20 bundle
  files, 9 upstream files).
- `second_enum.py` on `(37, 31, 3)`, `(37, 43, 30)`, and `(23, 7, 9)`: all pass with
  `matches_cert: true`, exit 0.
- `pdflatex` (2 passes, `texliveFull`): 5 pages, 0 errors, 0 warnings, 0 undefined
  references, 0 overfull hboxes.
- AI assistance disclosure verbatim diff vs. `papers/sym5-griffiths-density/sym5_griffiths_density.tex`:
  zero diff.
