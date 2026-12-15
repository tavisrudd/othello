# Further cross-field and local–global directions

These leads were discussed after the cross-field manuscript. They are proposals and short deductions, not an additional red-teamed manuscript.

## 1. Binary code distance as arithmetic design

Source: https://github.com/tavisrudd/projective-nine-signs

The paper associates independent products of quadratic factors with binary supports after cancellation modulo squares. If the least nonzero support weight is delta>=2, the least genus of a quotient detecting a degree drop is delta−1. Its maximal-degree criterion excludes weight-one combinations and restricts the marks of weight-two combinations.

Proposed transfer: choose the products using a binary linear code of distance at least three. This automatically avoids both small-support cases, subject to the paper's admissibility hypotheses on the marks. A [7,4,3] Hamming generator suggests four products from seven admissible factors, expected relative degree 2^(8*4)=2^32 outside finitely many rational specializations, and minimum detecting genus two.

This is a candidate corollary requiring a full hypothesis check. The coding-design problem would optimize the number of factors, rank of independent products, minimum detecting genus and the cost of describing exceptional specializations. Distance three is sufficient, not necessary: the arithmetic theorem permits some special weight-two combinations.

## 2. Quantitative gluing across geometry and quantum control

Sources:

- https://github.com/tavisrudd/continuation-graph-rigidity
- https://github.com/tavisrudd/m0n-forgetful-rigidity
- https://github.com/tavisrudd/symplectic-graph-reconstruction
- https://github.com/tavisrudd/conference-cut-spectra
- https://github.com/tavisrudd/ame-lu

Local reconstructed coordinate systems carry transition maps g_uv. On a connected graph with inverse-consistent transitions, global frames h_u satisfying g_uv=h_u^(-1)h_v exist exactly when every cycle has trivial transport. This standard criterion follows by fixing a root and transporting along paths. Triangle checks imply it on a simply connected triangular complex; homological cycle generation alone is insufficient for arbitrary nonabelian transitions.

The research target is quantitative: under explicit connectivity, group and small-defect hypotheses, bound distance to a global semilinear or unitary structure by the amount of local incompatibility. The hard work is extracting the correct overlap complex from the sparse measurements and retaining field-automorphism ambiguities. A uniform stability inequality is not established here.

## 3. Actual objects versus local completions

Sources:

- https://github.com/tavisrudd/skewness-distribution
- https://github.com/tavisrudd/sunset-monodromy
- https://github.com/tavisrudd/math-papers-summary/blob/main/THREADS.md

The portfolio already contrasts actual integral monodromy membership with membership in a congruence closure. In the seven-observation example, passing all congruence tests does not force membership in the thin monodromy group. Other sunset cases admit finite tests for actual membership.

The unexplored framework would classify finite certificates by their target: the actual object, its completion, or its closure under the selected observations. A local–global claim must specify which one is identified. Further tests of the same congruence type cannot remove an obstruction invisible in that completion.

This is a boundary for a proposed general theorem, not a new proof of the existing monodromy results.

## 4. Reconstruction, recognition and promise testing

Source: https://github.com/tavisrudd/projective-block-recovery

Under its fault promise, two-batch randomized recovery uses O(U) probes. Testing whether the fault promise holds requires order U² probes. The point is a separation between recovering an object known to satisfy global constraints and verifying those constraints from scratch.

Proposed transfer to quantum certification: distinguish computing a barrier from trusted reduced-state data, reconstructing a code under a structural promise, and checking that an unknown device satisfies the detection assumptions. The projective theorem does not itself prove a quantum query lower bound; a reduction or a separate adversarial argument would be required.

## 5. Zero-budget private simulation equals minimax reconstruction

Sources:

- https://github.com/tavisrudd/ordered-reconstruction
- https://github.com/tavisrudd/private-multisampling

Under the paper's privacy requirement comparing every pair of inputs, epsilon=0 forces the simulator's output distribution to be independent of its input. Hence its minimax error is exactly

    inf_Q sup_theta TV(Q, P_theta^(tensor N)).

For Bernoulli targets, average Q over coordinate permutations. Convexity of total variation does not worsen the objective. Both the target and the symmetrized Q are uniform conditional on their count, so total variation on strings equals total variation between count laws. The problem reduces exactly to approximation of the binomial family by one count distribution.

The ordered-reconstruction theorem therefore supplies the zero-budget endpoint. Over the full bias interval, its best worst-case overlap is asymptotic to 2 sqrt(log N)/(pi sqrt N); independent per-coordinate reconstruction has overlap only 2^(−N).

The proposed next result is a uniform tradeoff joining this endpoint to the private-simulation paper's fixed-error positive-budget asymptotics. No interpolation formula or uniform asymptotic theorem has been derived here.

## Priority

Arithmetic code design is the most concrete short target. Quantitative gluing has the widest potential reach. Both should preserve the distinction between existence, uniqueness, reconstruction, robustness and efficient recognition.
