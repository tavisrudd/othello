# Normal-subgroup filtrations of transversal leakage

Research manuscript developed in this conversation, December 2026. Authorship is unassigned. The manuscript has undergone internal AI red-team review, not external peer review or formal proof certification.

## Main deliverable

`classification.pdf` is the seven-page manuscript; `classification.tex` is its source.

For a code detecting single-site errors, fix its physical-site partition and its finite projective exact transversal logical group G. Optimize the smallest code-survival probability along continuous transversal paths implementing a specified logical gate. There are two profiles, using the best or the worst encoded input at each time.

The manuscript proves:

- Every optimum is attained.
- Either profile defines a filtration by normal subgroups of G.
- The worst-input leakage profile defines a bi-invariant ultrametric. The best-input version can be a pseudoultrametric; a four-qubit example proves the distinction.
- Tensor products combine profiles by taking their minimum. An explicit two-logical-qubit family has exact distance d and O(d²) physical qubits, with one logical Pauli having best-input bottleneck at most exp(-(d-1)/64), and the other having worst-input bottleneck at least (1-4/d)².
- Under the imported odd-prime MDS–CSS group classification, the full symplectic branch has at most three nonidentity levels; the split-torus branch has axis levels and a cyclic quotient hierarchy.
- Algebraic encoding data permit an exact finite computation of the group, profiles and optimal paths through standard real-algebraic connectivity algorithms.
- A weighted-projector identity identifies the additional quantitative data used by diagonal-path average leakage.

Paths have unrestricted length, duration and control action. No intermediate recovery is allowed. Exact-group statements from the linked MDS–CSS source are assumed as imported theorems. No claim is made that every abstract filtration is physically realizable.

## Reproduce the checks

With Python 3 and NumPy installed:

```
python verify.py
```

This checks 397 finite-group normal closures, single-site error detection and exact distance of the four-qubit example, 1,001 samples of its analytical path, and 64 weighted-projector identities. The group arithmetic is exact; matrix checks use floating-point arithmetic. `verification-results.txt` contains the recorded output.

With a standard TeX Live installation:

```
make pdf
```

The general semialgebraic algorithm is proved to exist but is not implemented. The script is a collection of targeted checks, not a general threshold solver or proof certificate.

## Companion

`companion/` contains the previously developed leakage-cost manuscript, its review, source, checks and recorded results. Its construction supplies the flexible factor used in the tensor-product example. Its action-constrained optimization is distinct from the unrestricted optimization in this manuscript. The requirements file includes SciPy for those companion checks.

## Scope and remaining target

This classifies the algebraic organization of barriers and gives finite-instance decidability. It does not derive the numerical barrier levels from code distance, conductor dimension, check expansion or low-order marginals. A structural necessary-and-sufficient criterion with uniform asymptotic bounds remains the main missing result.

See `REVIEW.md` for resolved objections and limitations. The source scan was targeted to relevant portfolio and recent quantum-code work, not an exhaustive survey of mathematics or priority search.
