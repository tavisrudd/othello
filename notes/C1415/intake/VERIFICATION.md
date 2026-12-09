# Verification and reproduction

## Reproduce

Run from the unpacked packet root:

```sh
python -m pip install -r requirements.txt
bash run.sh
```

Python 3, NumPy and NetworkX are the only external dependencies. The experiment files are small; the heaviest work is the all-pair exact rank census at order 26 and full clock grid at order 10. No GPU, external model, or network service is required. `sha256sum -c SHA256SUMS` checks the delivered archive snapshot; rerunning may regenerate NPZ metadata and text outputs, so check the manifest before regeneration. The scripts write into `results/`.

## Evidence boundaries

- `audit.py`: constructs finite fields for prime s (3,5,7), verifies C², eigenvector and tight-frame identities, exhaustively enumerates all binary ground states with apex fixed at orders 10 and 26 via meet-in-middle. This is exact enumeration, not random sampling. No full enumeration at order 50. General odd prime power formula has a mathematical proof, not general-purpose implementation. Counts at order 82 are formula-only.
- `audit.py` pair ranks: elimination over the prime 2^127−1, strict Hadamard bound on every integer minor (<p). Thus the modular rank is exact rational rank. Int64 is used for small matrices and bounded products; matrix rank code uses Python integers. Jacobian annihilator and traces computed exactly; maximum absolute row sum ≤2(n−2), hence intermediate products at these orders comfortably fit int64. The defect identity is additionally tested on 40 random symmetric sign matrices of orders 6,10, and all one/two-edge flips at conference cases.
- `equilibrium.py`: exact four-phase grid, not continuous simulation; all 1024 order-6 and 262144 order-10 configurations modulo common rotation. Checks integer energy-shell identity. Negative control is exact weighted binary ensemble. Continuous result follows from symmetry proof.
- `orbits.py`: uses explicit field translation and inversion generator lifts, verifies signed-matrix preservation; computes binary and unordered pair orbits. This is not a new classification; compare known ordered orbital data in GKZ20.
- `rigid_graph.py`: computes representatives' exact cut ranks, induced cubic connectivity/bipartiteness and automorphism counts by exhaustive graph isomorphisms; builds adjacency, exact connectedness and diameter; checks integer annihilating polynomial and trace moments to certify spectrum. Trace values distinguish eigenvalue multiplicities because roots distinct, adjacency symmetric. Row-sum bounds justify integer arithmetic. The graph is a combinatorial skeleton of proven generic locally 1D arcs, not a complete ground-state classification or a stochastic quotient.
- Notes contain proofs, not machine-formalized proofs. No Lean formalization added. Statistical MLE and sample bounds are theoretical consequences, not experimental inference results. No measured solver speedups or new Ergodis implementation. No noise simulations or derived order-26 Gibbs/capacity constants.
- Source audit covers current abstract collection, relevant manuscript sections, closest literature passages; no exhaustive bibliography or priority determination. Exact author/title/page metadata of some entries flagged for followup rather than inventing precision. Candidate paragraphs not applied, manuscript builds not run.

## Interpretation policy

'Proved' in the notes means a supplied mathematical argument, subject to independent review. 'Exact checked' means a finite integer certificate/computation using the described program, not formal verification. 'Known' means direct antecedents found. 'Open' means no claim established, not necessarily globally unsolved. All research priority recommendations are conditional on final novelty and technical checks.
