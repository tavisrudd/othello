# Red-team and verification record

Three existing AI review streams audited the cubature/asymptotic constructions, landscape/topological statements, and invariant/moment/composition statements. Each read the assembled relevant sections. A final additional review checked the explicit golden-projector Hamiltonian and its constants against the primary conference source.

This is internal review, not external peer review or formal verification.

## Resolved boundaries

| Issue | Resolution |
|---|---|
| An invariant quartic need not have an invariant denominator | The mode-space optimization assumes both Q and the fourth-moment form are A5-invariant; positive Q is then a multiple of p2. |
| A five-dimensional mode certificate is not a full-control certificate | Complementary modes and mixed moments require separate bounds. |
| Degree-six invariants might be merely formal | The golden-projector Hermitian family explicitly realizes a nonzero c² term. All three moment identities were checked symbolically; the source's cross-frame determinant also gives an analytic proof. |
| Three moment numbers cannot recover a cubic | Reconstruction uses the full moment forms as functions of the five control coordinates. |
| A physical moment family need not implement a logical gate | The one-site family alone cannot do so under single-site detection. A separate CSS existence theorem now couples repeated copies to nontrivial transversal logical parity on 120 six-level sites. |
| One-site uniformity is insufficient for the repeated moment formulas | The CSS construction has maximally mixed reductions through six sites. The union bounds were checked for both q=2 and q=3; pairing preserves distance in the paired-site metric. |
| Moment symmetry versus code symmetry | The restricted moment forms are A5-invariant. No A5 subgroup of exact logical automorphisms is asserted. |
| Centering logarithms changes their exponential | The proof explicitly allows irrelevant scalar phases. Continuous logarithm selection is not needed for the unrestricted theorem. |
| Mode generators versus mode logarithms | The stronger restricted result requires a continuous mode-space logarithm, not merely instantaneous generators in that space. |
| Sixth-moment corollary scope | Six-site detection, positive mode covariance, finite sixth-moment ratio, and a nonscalar exact endpoint are stated explicitly. |
| Cubature might preserve only low moments, altering survival | Compression occurs separately within each charge slice, so the entire charge law and compressed evolution are preserved exactly. |
| Auxiliary code existence | The explicit length 8(a+d) makes the random-stabilizer union bound less than one, including its factor two. This is an existence proof, not an efficient quantum encoder. |
| Homometric example outside the theorem's range | Choose N=max(d+34,2d), padding unused charges. |
| Phasor and time-average ensembles differ | Independent phases enforce count-vector collisions; a common time parameter enforces additive-sum collisions. Only the stated comparison is transferred. |
| Homometry might imply code inequivalence or retain flexibility | Neither is claimed. It proves different charge laws with identical survival. |
| Scalar moments under composition | Full matrix coefficients are retained. The Bell example shows scalar lists are insufficient. Static disjoint-block structure is required at every recursive node. |
| Quartic noise selection at exact-code minima | The leakage Hessian has kernel precisely tangent to the exact subgroup, so the unrestricted landscape is Morse–Bott there. |
| Uniform logical Gibbs weights versus Markov dynamics | Weight symmetry is exact. A Markov limit and rates are not proved, and disconnected fibers may create hidden states. |
| Five-coordinate versus six-coordinate quartics | They live in dimensions four and five, respectively. The proposed epsilon^(-7/4) scale is conditional on constructing a global model satisfying the oscillator theorem. |

## Verification

The included script completed successfully. It checks:

- All 60 projective linear permutations and their cycle-type census; Molien dimensions through degree six.
- The quartic SOS identity as an exact multivariate polynomial, its two extremal patterns, and nonsymmetry of the conference-cubic square.
- Exact second-, fourth- and sixth-moment identities for the Paley golden-projector Hamiltonian.
- Exact rational CSS existence bounds at n=120, r=40, for q=2 and q=3, and the repeated-mode sixth-moment ratio.
- A positive rational cubature reducing 70 atoms to 32 while retaining all 37 degree-at-most-two feature rows exactly.
- Homometric difference counts and exact autocorrelation equality after convolution with a distance-five parity pair; preservation through degree four and a nonzero degree-five witness.
- Operator-valued moment composition through degree six and the Bell-state orientation counterexample.
- Fifty numerical commutator/translation identities and one hundred scalar sixth-moment Taylor inequalities.

Symbolic identities and finite examples supplement the general proofs. Numerical checks are not proof certificates for arbitrary codes.

## Next mathematical task

The nontrivial endpoint realization is now proved by the CSS existence construction. The remaining task is to show that the conference-sensitive sixth moment changes an optimal barrier, perhaps for a constrained target, after relevant physical modes are included. The one-site family has sharp fourth- and sixth-moment ratios 3 and 9; the repeated family has ratios 3 and 15-6/n². Their maxima and the chosen endpoint occur on the six carrier axes where c=0. The present result therefore does not establish an operational separation caused by the conference term.
