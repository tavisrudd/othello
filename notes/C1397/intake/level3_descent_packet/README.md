# Research packet 07 — Rank-one elliptic descent and global twist exclusion

**8 December 2026.** Research draft for Tavis Rudd, building on packet 06 and the level-three exceptional-set paper. This packet contains independent mathematical proofs and exact computational certificates; it is not a claim of a complete rational-point enumeration or of external review.

Read `manuscript.pdf` (10 pages). The editable source is `manuscript.tex`. `AUDIT.md` identifies every remaining dependency and blocker.

## Core results

- The elliptic quotient E0 has rational Mordell–Weil group of rank exactly one and trivial torsion, by a small explicit 2-descent in Q(cuberoot(2)).
- A 17-prime Mordell–Weil sieve globally excludes d=31 and 93 from the simultaneous recovery equations, without a saturation assumption.
- The other two twist cases are reciprocal; the d=1 case maps into six multiplier residue classes modulo 90,552,000.
- The genus-two sextic and the genus-two quotient have Jacobian ranks at least 2 and 3 respectively. Classical Chabauty is unavailable for these models.
- For the H1 complement, the local squareclass condition excludes 3, 5 and split primes with (5/p)=-1 from the denominator of j. Separate branch-parity supports, residue conditions and two independent bounded enumerations eliminate all non-CM j of naive height <= 5,000,000.

## Reproduce the certificates

Requirements: Python 3.10 or newer, SymPy (tested with the locally installed version), and a C++17 compiler for the independent bounded enumeration. No external data or network connection is required. No Sage, Magma, PARI, BSD, GRH or saturation oracle is assumed. The bounded Python search and direct large-prime point counts take longer than the small symbolic tests.

Run from this directory:

```sh
python verify_twists.py
python rank_obstructions.py
python verify_mw.py
python branch_sieve.py
python - <<'PY'
import json
from pathlib import Path
p = Path('results')
a = json.loads((p/'branch_conditions.json').read_text())['allowed']
(p/'branch_filters.txt').write_text(str(len(a))+'\n'+'\n'.join(f'{k} {len(v)} '+' '.join(map(str,v)) for k,v in a.items())+'\n')
PY
g++ -O3 -std=c++17 verify_branch.cpp -o verify_branch
./verify_branch < results/branch_filters.txt > results/branch_cpp.txt 2>results/branch_cpp.log
python compare_branch.py
```

`verify_mw.py` recomputes all group orders by direct point counting, proves the order of P0 equals the full group order, and independently enumerates every projective h residue. Its output `results/mw_certificate.json` contains the full prime-by-prime certificate. `branch_sieve.py` constructs the finite-field residue tables from the polynomials and enumerates x,d; `verify_branch.cpp` uses a different enumeration over b,d, and an independent Eratosthenes sieve. `compare_branch.py` checks equality of all 153 residue survivors and rechecks the cubic parity test. The C++ replay shares the finite-field residue tables; it independently checks enumeration, not the symbolic derivation of those tables.

Optional discovery replay:

```sh
python rank_descent.py
python sieve.py
python refine.py
```

The latter two regenerate the larger exploratory `mw_sieve.json` and the refinement results. The discovery output is not needed by the core verifier. `rank_descent.py` computes full local squareclass images at 5 and 31 and a dyadic check; the manuscript's shorter rank proof uses only the two simple-component residue tests, independently checked in `rank_obstructions.py`.

For source integrity, run `sha256sum -c SHA256SUMS` before re-running the scripts (which may overwrite result files). The manuscript was built with pdfLaTeX and visually inspected in a PDF renderer.
