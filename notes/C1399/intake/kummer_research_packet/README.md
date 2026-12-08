# Research packet 02: all-depth Kummer independence

A sequel to the Selmer rank amplification packet. The target is the exact arithmetic of the quadratic transport fields in the existing 176c1 → 176c2 cubic isogeny tower. This packet proves new statements about explicit squareclasses, rather than attempting to prove the original Fano seed detector again.

## Main results

- **Every individual depth, without a cutoff:** all 3^n transport squareclasses are independent over the normal path field S_n and over every larger 3-power division field M_N (N ≥ n). The finite-state certificates at 17, 43 and 107 cover every positive integer n. This also removes the arithmetic separation restriction at depths n = 1 mod 3.
- **Any opposite-parity pair:** all 3^m + 3^n classes from these two layers are jointly independent.
- **Exact simultaneous independence through depth 12:** the 551,880 classes from depths 3, 6, 9 and 12 are independent. The four triangular witnesses are 7057, 479533, 17 and 43.
- **Exact groups and degrees:** the individual-layer field has Galois group (C2)^(3^n) ⋊ H_n and degree 2·3^(3n−2)·2^(3^n), with H_n the faithful path group. The cumulative field through depth 12 has degree 33,354,363,399,333,138 · 2^551880 and group (C2)^551880 ⋊ H_12. These exact fields are disjoint from M_n over S_n. No high-degree number field is explicitly constructed.
- **Uniform cumulative bound:** for selected n ≥ 6, the rank is at least 3^n + 3^(n−3), strictly more than 728/729 of the number of generators. Exact cumulative rank for n > 12 is not claimed.
- **Conditional Selmer consequence:** the existing constructed contribution through depth 12 has dimension 551,881 over the now degree-determined field, assuming the source cycle detector and the preceding Selmer packet. This is not a full Selmer rank calculation.

## Reproduce

Run in the directory containing this README. Python 3.10+ suffices for the two main certificates, the prime search and the bounds. The optional exact symbolic replay needs SymPy.

```sh
python certify_walks.py
python verify_norms.py
python rank_bounds.py
# Optional third check and discovery replay (requires sympy for the first command):
python verify_symbolic.py
python discover_primes.py --bound 500000
```

The first program enumerates the entire eventual cycles modulo p², compares brute-force and polynomial-root implementations for the three small primes, checks primality and point counts, and verifies the triangular witness. It does not merely sample finitely many large depths. The second program computes midpoint resultants independently by determinants in a rank-three algebra over Z/p²Z. All 60 prime–depth pairs agree with the first program. The optional exact symbolic calculation checks the modular identities and the valuations of integer resultants through depth 6. The discovery replay recovers the fresh depth-six prime 479533 by trial division of that exact resultant; candidate discovery itself is not a certificate of ordinary reduction.

## Contents

| File | Purpose |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | Proofs, computation specifications, group and Selmer consequences |
| `AUDIT.md` | Dependencies and unresolved questions |
| `certify_walks.py` | All-depth finite-state proof; triangular witness |
| `verify_norms.py` | Independent modular midpoint-resultant verifier |
| `verify_symbolic.py` | Optional exact symbolic identities and resultants |
| `discover_primes.py` | Replay the candidate prime search |
| `rank_bounds.py` | Integer arithmetic for exact degrees and rank bounds |
| `results/walk_certificate.json` | Entire finite states and periods, trace checks, witness matrix |
| `results/norm_certificate.json` | Midpoint gcds, simple-root derivatives and lifted evaluations |
| `results/exact_resultants.json` | Exact integer resultants, in hexadecimal (and decimal for shorter values) |
| `results/prime_search.json` | Bounded trial-division search results |
| `results/rank_bounds.csv` | Exact values and lower/upper bounds through depth 36 |
| `results/*.log` | Recorded successful execution outputs |
| `SHA256SUMS` | Integrity manifest (check before replaying programs that regenerate files) |

To rebuild the PDF, run `pdflatex manuscript.tex` three times, with a standard LaTeX distribution containing the listed packages.

## Source and status

The original explicit transport product and modular path interpretation are from [sym5-griffiths-tower](https://github.com/tavisrudd/sym5-griffiths-tower), especially `tower.tex`, consulted December 7, 2026. The previous Selmer research packet provides the conditional Selmer descent statement. The new arithmetic proof uses standard ordinary isogeny theory and exact computation. It does not need Alpöge's announcements. The source is unrefereed and its geometric construction is not independently audited here. Source commit pinning and a full literature-priority search are still needed before submission.
