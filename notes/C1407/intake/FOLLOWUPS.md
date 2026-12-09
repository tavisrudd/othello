# Optional research opportunities

Neither item is necessary for the immediate attribution revision. These are analytical derivations to check and pursue separately, not validated additions to the current theorem set. No simulation or new formal verification was performed.

## 1. Marginal four-spin regression example

Moessner–Chalker's planar tetrahedron (four XY spins on the antiferromagnetic complete graph) is the natural d=2 comparison. It is particularly valuable as an established physical example whose singular normalization and stochastic network can be calculated explicitly. Do not claim discovery of its order-by-disorder mechanism.

With unit coupling and the common-phase quotient carrying the induced Euclidean metric, set

    U = (1/2)|sum_j exp(i theta_j)|² = E + 2.

Ground states arise from opposite pairs, yielding three matching circles and three binary configurations modulo common phase. Each pair of binary configurations is joined by two arcs (check identifications and count in the actual quotient). At the vertex (1,1,-1,-1), use horizontal deviations (c+a,c-a,-c+b,-c-b). Then

    U = 2(cos²a+cos²b-2 cos(a) cos(b) cos(2c)).

Near the origin the fast minimum is c=0. Orthonormal coordinates are Y=2c, x=sqrt(2)a, y=sqrt(2)b. The fast Hessian is 4 and the leading soft form is

    q(x,y) = (x²-y²)²/8 = (s t)²/2,
    s=(x+y)/sqrt(2), t=(x-y)/sqrt(2).

The local product singularity has logarithmic marginal mass. On a fixed small square in the soft coordinates,

    integral exp(-s²t²/(2 epsilon)) ds dt
    = 4 sqrt(pi epsilon/2) integral_0^delta erf(delta s/sqrt(2 epsilon)) ds/s
    ~ sqrt(2 pi epsilon) log(1/epsilon).

The fast Gaussian contributes sqrt(pi epsilon/2), suggesting the unnormalised vertex coefficient pi epsilon log(1/epsilon) in this metric convention. One can justify the coefficient by the exact trigonometric factorization of Ueff=2(cos a−cos b)², which gives q times a factor tending uniformly to one near the junction. Sandwich on smaller cores and bound the fixed annular region by the ordinary Gaussian tube estimate O(epsilon), then let the core radius tend to zero. Check the fast Laplace approximation uniformly, including the two axes.

Along a regular matching circle, parametrized by the relative angle alpha in (0,pi), the quotient arclength is d alpha and the two nonzero Hessian eigenvalues are 2(1+cos alpha), 2(1−cos alpha). Thus the leading tube weight (after factoring out epsilon) is

    w(alpha)=pi/sin(alpha),
    g=(integral_0^pi 1/w(alpha) d alpha)^(-1)=pi/2.

This is a simple independent test of the constants and parallel-edge convention. In the ordinary unnormalised epsilon-gradient Dirichlet form, the candidate edge capacity coefficient is epsilon² g. The ratio of vertex mass to total outgoing capacity suggests an epsilon^(-1) log(1/epsilon) exit scale with coefficient 1/2 when summing four equal incident arc conductances, with the intended hitting neighborhoods and limiting order specified. This capacity/hitting relation still requires proof in the marginal regime; do not quote it as a completed metastability theorem.

**New analytical task:** establish local equilibration with a rate separated from epsilon/log(1/epsilon), prove the matching capacity estimates and the finite-dimensional limiting chain for d=2. The regular tube weight near a vertex behaves as r^(-1), so the proof must handle logarithmic core-to-horn mass ratios. The weighted Hardy product involving integrals of r^(-1) and r may remain controlled by O(delta²), but a gluing argument that uses a collar of fixed relative mass could lose a logarithm. Investigate an anchored Hardy estimate instead. This is a useful test of how sharply the general d>2 proof extends. It must not be bundled into the current release without a proof and a separate literature check (including any stochastic planar-tetrahedron studies).

## 2. Statistical identifiability through kinetic rather than equilibrium data

The perturbed mass and conductance results already imply an information-geometric separation at the level of the limiting chain. This makes a particularly direct connection to the broader Ergodis and statistical sufficiency programme.

Let V_theta=theta phi, with phi smooth, vanishing at all selected vertices and positive somewhere in the interior of an arc. At the noise-scaled perturbation of the manuscript, the limiting stationary masses are proportional to

    K_i exp(-theta phi(s_i)) = K_i.

Thus the limiting stationary law is independent of theta and has zero Fisher information for this parameter. But each affected arc has conductance

    g_e(theta) = 1 / integral_e exp(theta phi(s))/w_e(s) ds,
    (log g_e)' = - [integral_e phi exp(theta phi)/w_e ds] /
                  [integral_e exp(theta phi)/w_e ds].

For nonnegative, nonzero phi this derivative is strictly negative. The network's dynamics therefore retain kinetic information that the static equilibrium marginal has lost.

### A finite-dimensional witness (stronger fit to the existing convergence theorem)

In the symmetric six-state network, choose identical smooth nonzero nonnegative bump profiles on all arcs, supported away from vertices, and extend them smoothly off the arcs. Verify symmetry, arc multiplicity and that the common vertex coefficient K remains fixed. With two parallel arcs per vertex pair and conductance g(theta) per arc, the generator has off-diagonal rate r=2g/K and nonzero eigenvalue -lambda with lambda=6r=12g/K. The stationary law is uniform. For the two-time observation of whether the state agrees after time t>0, the success probability is

    p_theta(t) = (1+5 exp(-lambda t))/6.

The Bernoulli Fisher information is

    I_pair(theta,t) = 5 t² (lambda')² exp(-2 lambda t) /
        [(1+5 exp(-lambda t))(1-exp(-lambda t))] > 0.

This follows from the exact two-time semigroup and elementary Bernoulli likelihood. It only requires the limiting stationary finite-dimensional distributions, not a path-space theorem. For the original diffusion, convergence of those two-time probabilities at fixed theta does not by itself prove convergence of their derivatives or Fisher information. Establishing that stronger result requires parameter-uniform or derivative-level estimates.

For comparison, for a continuously observed regular finite-state CTMC over [0,T] started at its theta-dependent stationary law, the full path Fisher information includes the initial-law term:

    I_path = I_pi + T sum_i pi_i sum_{j!=i} q_ij (partial_theta log q_ij)^2.

In the constructed example I_pi=0. The two-time witness is simpler and better matched to the current theorem than an asserted diffusion path-information limit.

### Research implication

A reduction can be statistically sufficient for equilibrium observables yet insufficient for trajectory observables. A stochastic extension of Ergodis should retain and separately certify mass parameters and conductance parameters according to the consumer's statistical query. Watanabe's singular learning theory offers an equilibrium comparison: for an analytic quartic junction satisfying the theorem hypotheses, the local Laplace exponent is f/2+d/4 in the power-law regime; the marginal d=2 case carries an additional logarithm. The dynamic rate exponent also depends on regular-arc codimension and the capacity calculation. Do not infer dynamics from the RLCT alone.

This creates a follow-up research programme: identify singular models in which a small equilibrium statistic discards parameters that are identifiable through a few time-lagged observations, and derive inexpensive design criteria for selecting informative time lags. Audit existing kinetic information geometry and Markov-process experimental-design work before claiming novelty.
