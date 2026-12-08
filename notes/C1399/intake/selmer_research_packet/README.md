# Selmer rank amplification — research packet

**Prepared 7 December 2026.** Research draft for review and potential integration into the symmetric-fifth manuscript series. The mathematical source material is attributed in the manuscript and audit. No claim of priority or publication readiness is made.

## Contents

- `manuscript.pdf` — 13-page research manuscript with proofs, quantitative applications, exact local computations, and references.
- `manuscript.tex` — editable LaTeX source.
- `AUDIT.md` — distinction between proved deductions, standard inputs, imported manuscript claims, and unchecked work.
- `verify.py` — exact finite-field, path-group, symmetric-power determinant and abstract binary-module checks; no external dependencies.
- `kummer_witness.py` — modular polynomial search for a prime splitting all depth-three paths and detecting the actual transport squareclass components.
- `verify_depth3.py` — independent direct enumeration of quartic roots and nonzero squares at the discovered prime 1627; checks all parity certificates against the search implementation.
- `checks.log`, `witness.log`, `depth3_bruteforce.log` — outputs of executed checks.
- `results/` — detailed JSON witness data and CSV degree/rank bounds. `tower_bounds.csv` is the basic bound; `tower_bounds_refined.csv` includes the nine additional dimensions proved by the depth-three witness.
- `SHA256SUMS` — file integrity hashes (excluding the manifest itself).

## Principal result

Assuming the tower manuscript's geometric nonvanishing and Abel–Jacobi representation theorem, for positive multiples of three `n` there are

```
D_n = sum(3**m for m in range(3, n+1, 3))
[S_n : Q] = 2 * 3**(3*n-2)
```

distinct nontrivial quadratic twists over the same field `S_n`, each with nonzero symmetric-fifth Selmer group. The compositum `P_n` satisfies

```
2*D_n/3 + 9 <= dim_F2 X_n <= D_n
[P_n : Q] = [S_n : Q] * 2**dim_F2 X_n
Selmer rank over P_n >= 1 + D_n.
```

The lower bound for the binary squareclass dimension is refined by an exact, independently reproduced witness: at depth three all 27 transport squareclasses are independent in the normal closure of the path field. Thus `[P_3:Q] = 587068342272`, and the signed-permutation Galois group is `(C2)^27 ⋊ H_3`, with `H_3` the faithful path permutation group of order 4374. These structural conclusions depend on the path-field identification, 3-adic image and transport product formula, but not on the geometric seed nonvanishing. The Selmer rank lower bounds do depend on the seed.

## Reproduce

Python 3.10+; no Sage, PARI, packages or network required. From the extracted directory:

```sh
python verify.py > checks.log
python kummer_witness.py --bound 200000 > witness.log
python verify_depth3.py > depth3_bruteforce.log
```

The witness search stops as soon as all components are detected; it stopped at 1627 in the executed run. `verify_depth3.py` intentionally uses brute force, not the search module's polynomial routines, and reads the first witness from the preceding JSON. Run the commands in the order shown. Use normal Python, not `python -O` (the witness checks use assertions).

To rebuild the manuscript, use a standard TeX Live installation with AMS math packages and Latin Modern:

```sh
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

The default verification exhausts path groups up to depth 4. For a quicker replay use `--max-path-depth 3`. Formula tables at greater depths are exact integer evaluations, not explicit enumerations of number fields.

## Limitations

These are exact finite arithmetic checks, not a replay of the Fano-surface cycle detector. No general Selmer solver was used; the displayed Selmer ranks are mathematical lower bounds obtained by descent of independent cycle classes, not numerically computed full Selmer groups. The cofinite result is conditional on the source manuscript theorems and does not determine the exceptional set or the eligible coefficient prime. Source references use the public main-branch TeX files consulted on the preparation date, not pinned commits. See `AUDIT.md` for details.
