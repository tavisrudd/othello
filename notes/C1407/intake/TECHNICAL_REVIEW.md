# Technical review: proof exposition and scope

These are targeted proof-reading checks from the full source, not a new independent verification of every analytical claim. The agent team should inspect the actual checkout before accepting each change. Labels are more reliable anchors than source line numbers.

## T1. Subsequence argument in the resolvent proof (required polish)

In the discussion around the subsequential constants and `lam-Q` (around body.tex line 379 in the reviewed version), distinguish a sequence from a convergent subsequence of its valley means. Boundedness gives a convergent further subsequence; it does not give convergence along an arbitrary chosen subsequence. Establish that every such limit point satisfies the same finite-dimensional resolvent equation. Since the positive resolvent parameter makes the equation invertible, uniqueness then gives convergence of all valley means. This is an exposition repair, not a claim that the result is false.

## T2. Fixed versus shrinking valley radii (required scope check)

The stationary Markov theorem and the resolvent error use an iterated limit in noise and valley radius. Verify existence of the relevant inner limits or formulate the statements with limsup error tending to zero.

A useful strengthening may follow without new capacity calculations. Suppose for fixed sufficiently small radii delta > delta' the stationary probability of the symmetric differences of the corresponding nested valley indicators tends to zero (the vertex mass asymptotics imply this). For any bounded fixed collection of observation times, stationarity and a union bound bound the error of replacing the delta indicators with delta' indicators by the sum of these stationary masses. Similarly, for bounded inputs/outputs the resolvent is a contraction (up to its standard parameter factor), so replacing valley indicator lifts at fixed delta by those at fixed delta' has vanishing error in the appropriate normalized L² spaces. Check the exact comparison maps, especially their normalization, before using this fact. It then suffices to control the iterated limsup as delta' tends to zero to get convergence for each small *fixed* delta. One cannot use the same argument to claim convergence for arbitrary coupled delta(epsilon) shrinking with noise.

Preserve the existing stationary finite-dimensional conclusion unless the new proof is checked. In particular, no path-space tightness or convergence of individual holding-time laws follows merely from these comparisons.

## T3. Local Poincaré estimates (required clarification)

- Where a lower bound on the local spectral gap is established, say "at least" rather than "scales as" unless a matching upper bound is provided.
- For the local core/horn construction, make the uniform range of parameters explicit: if the core radius is R0 epsilon^(1/4), choose the smallness constant in epsilon <= c0 delta^4 so that the core fits inside the ball with the stated collar. For example, c0 <= (2 R0)^(-4) ensures a core of radius at most delta/2. Verify all other uniformity requirements in the manuscript.
- The derivative estimate `horn-deriv` concerns an effective marginal. When used in the resolvent argument, explicitly identify the iterated conditional average in the fast variables and angular directions; show how the earlier derivative and energy bounds imply the required radial derivative inequality with the same comparable weight. Keep the matching of traces at horn/core interfaces visible.
- The local Hardy gluing argument should spell out the anchoring of the outer segment to the collar and which variance/mass factors are controlled uniformly. Avoid a reference to ordinary one-dimensional Poincaré as though it automatically supplied an estimate for the original Gibbs measure.
- Cite Muckenhoupt's weighted Hardy theorem if used, and the convexity/bounded-perturbation tools with the correct hypotheses. If the proof gives an elementary comparison instead, retain it.

These items ask for proof completeness and clear quantified estimates. They are not a claim of a counterexample to the Poincaré theorem.

## T4. General theorem and perturbations (required scope check)

The general theorem is for a finite ground-state network with the manuscript's specified geodesic line germs and uniform quadratic fast / quartic soft structure, and the regular-stratum transverse nondegeneracy conditions. It does not follow from the statement "quartic singularity" alone. Maintain the common d>2 hypotheses in statements involving a single time scaling. If the final paragraphs of Sec. 8 claim a general Markov limit, turn this into a precisely scoped corollary only after checking every local/global estimate from the conference proof transfers. Otherwise state the mass/capacity theorem and the verified conference Markov theorem separately. Confirm the precise perturbation U+epsilon V normalization, the use of the fast minimizer and all Jacobian factors.

The d=2 logarithmic case is an equilibrium marginal case in this paper, not a consequence of the d>2 Markov proof. The threshold for power-law selection is d>2; it is not the threshold for selection as such.

## T5. Terminology and normalization (required editorial checks)

- Distinguish unnormalised capacity/Dirichlet form from normalized reversible conductance and rate. State the units of g, K and time explicitly and retain edge multiplicities.
- The zero set in the analysis is that of shifted energy U, not of the unshifted conference energy. Do not change E_min or signs when adapting wording.
- "Exact" refers to algebraic classification or exact leading coefficients, not finite-noise equality to the chain. Six-state selection is a weak limit, not support on six binary states for any finite noise.
- Preserve the open status of the full global spectral gap: local equilibration and stationary convergence of projected observables do not rule out other slow modes with negligible equilibrium mass.
- Check all formal-import and verification registries for citations introduced as proof dependencies. Do not increase formal coverage claims without actual formal artifacts.

## T6. General theorem reuse audit (required literature task)

Construct a hypothesis-by-hypothesis comparison to Post–Simmer's weighted graph-like approximation and the varying-space convergence results of Kuwae–Shioya. Use the actual Gibbs measure, rescaled energy, vertex averages and arc interpolation maps. Identify whether each mass estimate, local spectral inequality and edge comparison implies their hypotheses, and in which topology. If the framework applies directly, credit it and present the new work as verification of the geometric hypotheses; a direct proof can still be valuable. If it does not, state the actual obstruction. Do not claim to have shown non-applicability merely because the papers use different examples. Perform the analogous comparison with Hsu's first-timescale and other-regime results.

## T7. Order-six census (required literature and verification task)

Compare existing exact algebraic counts for special Kuramoto couplings with the actual signed conference matrix under switching, permutation and common phase. Verify how the projective scheme length, torus count, real equilibrium count and positive-dimensional components are separated. Re-run all relevant exact enumeration checks. Numerical homotopy counts or generic graph bounds cannot by themselves validate or invalidate a nongeneric exact census. Preserve the distinction between the order-six dodecahedral discussion and the order-ten six-state theorem.
