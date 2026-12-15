# Red-team review record

The original nine-page draft was reviewed separately for its local-control proof, its asymptotic proof, and its relationship to prior work. The resulting eight-page manuscript includes the corrections below. All reviewers were AI agents. This record documents internal adversarial review and does not imply external peer review, formal verification or exhaustive priority.

## Mathematical findings

| Claim | Checks | Outcome |
|---|---|---|
| Integrated transport bound | Detection orthogonality, final complement layer, block tridiagonality, commutator norm, endpoint projection | Retained |
| Operator estimate for logical endpoints | Compressed derivative and norm of difference of rank-one projections | Retained |
| Stabilizer drift | Preservation of every reachable-error subspace | Retained |
| Two-lattice characterization | Residue classes, moment necessity, full-path converse, collision formula | Retained with prior-work attribution |
| Linear qubit overhead | Isotropic-subspace counting and existence of a label code | Retained as an existence result |
| Explicit growing-distance construction | Interpolation signs, factorial ratios, even-distance deletion, uniform tail bound | Retained |
| Sharp joint asymptotic | LP feasibility and duality, normalization, arbitrary dominant-atom positions, endpoint damping | Retained |
| Exact-distance enforcement | Nonzero degree-d difference after mixing, at most 4h² change in collision deficit | Retained |
| Approximate-endpoint resource corollary | Orthogonal target projection and bounded local action | Added and checked |

The reviews found no substantive mathematical flaw. The delicate estimates in the joint limit are explicit in the revised proof. In particular the proof does not need the stronger hypothesis that d²/L tends to zero.

## Corrections to the novelty framing

- Ehara and Haruna already use spectral residue classes, necessary moment conditions, a support-size bound, and interpolation weights. Their logical-Z angle bound gives the same feasibility threshold. The candidate additional contribution here is realization of every feasible pair with linear overhead and its whole compressed path, together with leakage optimization.
- Liu and Zhou already give exact distance-three codes with asymptotically vanishing covariance violation. The candidate advance is arbitrary and growing distance with matching control-action dependence.
- The derivative majorant K_r is classical. Its identification with the fixed-distance leakage constant is the claim here.
- Rakhmanov studies interior bounds under discrete polynomial norm constraints. The self-contained proof here handles alternating one-sided constraints.
- Gharibian and Sikora provide the traversal antecedent. The present bound uses continuous control action and a linear distance factor.

The revised manuscript gives precise primary references for all five comparisons.

## Scope retained throughout

The universal transport theorem constrains an input undergoing a logical transition. It does not give the common-time, every-input leakage conclusion of the pure-code and LDPC papers.

Leakage always means failure of a projection onto the original code, without intermediate recovery. No result lower-bounds decoded logical error under an adaptive recovery protocol.

The sharp constant π optimizes mean leakage for a static single-site generator implementing logical Z on one encoded qubit, over all codes with the stated distance and action budget. It does not establish an optimal peak constant or optimal time-dependent constant.

The auxiliary code is guaranteed to exist. An efficient encoder and decoder are not provided. The data phases and their probability laws are explicit.

The fixed-distance constant differs from the joint-limit constant. For example κ₁=κ₂=1. Exploratory cubic calculations put κ₃ near 2.13271 with the minimum away from zero. This numerical observation is omitted from the theorem and is not used in any proof.

No arithmetic result from the Frobenius-avoidance paper is used. A structural classification unifying the pure-code and LDPC barriers remains unresolved.

## Computational evidence

- 310 exact rational tests of moment identities, residue classes and tail bounds, for distances 3 through 64.
- 12 floating-point primal–dual LP comparisons with moment residuals and objective gaps below 10⁻⁷.
- 13 physical-path tests on the five-qubit code, including an exact logical endpoint and random controls with stabilizer-drift strengths 0, 10 and 100.
- Independent spectral integration and adaptive quadrature agree in those physical tests.
- 144 block-tridiagonal matrix tests of the commutator constant, including unequal layer dimensions.

Numerical results supplement the analytic proofs. The phase samples do not certify a continuous maximum, and the LP minimizes repair mass rather than the exact finite-budget collision deficit. The continuous bounds follow from the proofs.
