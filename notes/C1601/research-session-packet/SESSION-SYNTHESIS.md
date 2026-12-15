# Session synthesis

## Starting question: significance without social proof

The session began by asking how significant the limited-independence preprint is, assuming correctness, and what would elevate it to foundational work. The subsequent requests pushed toward red-team review, broader classification, creative constructions and connections across the research portfolio, including Frobenius avoidance and stabilizer-LDPC survival.

The resulting program goes beyond a single survival inequality. It asks which exact codes and logical gates force leakage under product controls, which admit asymptotically flexible implementations, what resources flexibility consumes, and what finite invariants certify each behavior.

A foundational conclusion has not been established. The strongest prospective step remains a broadly applicable necessary-and-sufficient classification with constructive consequences. The present work supplies structural results, quantitative sufficient conditions, explicit constructions and obstructions to overly simple classifications. It does not settle every converse or establish priority over the literature.

## 1. Leakage cost and exact spectral realization

The first manuscript develops distance-dependent control-action bounds and matching asymptotic constructions. In the stated static mean-leakage regime it obtains the sharp law A_d(L)=(pi+o(1))d/L as d grows and L/d grows. Its definitions of action and admissible paths are essential; that constant is not asserted for arbitrary time-dependent control or peak leakage.

An exact realization turns two parity-supported charge laws, matching moments through degree d−1, into a distance-at-least-d quantum code. If their degree-d moments differ, the distance is exactly d. The compressed evolution is diagonal with entries equal to the laws' characteristic functions. This makes finite moment problems into physical-code constructions.

The original label construction used 17N physical qubits. The later cross-field manuscript improves its overhead while preserving the same entire evolution. The earlier statement remains valid, but is no longer the best length estimate in this packet.

## 2. Structural classification

For codes detecting single-site errors, the projective image of the exact transversal group is finite. Optimized survival levels organize this group into a normal-subgroup filtration. Gates with the same normal closure have the same associated barrier level. Suitable worst-input leakage barriers give bi-invariant ultrametrics; the best-input counterpart can be degenerate.

The tensor rule reduces product-gate survival optimization to the minimum of the factor values. Explicit examples separate rigid and flexible logical operations even when simple gate invariants such as order and spectrum coincide. Thus those invariants alone cannot classify leakage.

The manuscript also gives finite algebraic decision principles and special logical-group classifications. These are not presented as an implemented general solver. Best-input, worst-input and average survival are kept distinct.

## 3. Quantitative certificates

For centered local Hamiltonians H=sum H_j, use Q=sum Tr(rho_j H_j²), a covariance lower bound lambda, and a normalized fourth-moment upper bound beta. Under detection through four sites, full-rank local marginals and lambda>0, every product path to a nonscalar exact logical gate has a common time at which every input leaks by at least 9 lambda²/(4 pi⁴ beta).

This gives a necessary condition for asymptotic flexibility: beta/lambda² must diverge or the nondegeneracy assumptions must fail. The converse is not proved. Large moment ratios do not automatically construct flexible paths.

Applications include uniform bounds for repeated concatenation and for bounded four-site correlation incidence. General concatenation gives distance at least the appropriate power, not automatic equality. Exact distance is asserted only with a witness.

Other results extend the limited-independence comparison to arbitrary product reference marginals, construct locally filtered nonstabilizer examples, and give a diagonal winding certificate involving a weighted projector graph and effective resistance. The winding certificate concerns average and worst-input leakage; it does not force leakage for every input simultaneously.

## 4. Cross-field constructions

### Conference geometry and quantum moment reconstruction

On the five-dimensional sum-zero representation of the six-point A5 action, every invariant quartic is alpha p2²+gamma p4. Exact SOS identities show that p4/p2² ranges from 1/6 to 7/10. The extremizers are the ten balanced-split axes representing the Segre nodes and the six one-versus-five carrier axes.

Degree six is the first even degree at which A5 has more invariants than S6: seven versus four. The conference-cubic square c² is among the nonsymmetric possibilities.

This was realized explicitly, rather than left as a symmetry possibility. For the order-six conference matrix S, set H(x)=sqrt(10)(D_x−SD_xS/5)/2 on the sum-zero space. For m_r=Tr(H^r)/6:

- m2=p2;
- m4=(2/3)p2²+(10/3)p4;
- m6=−(3/2)p2³+15p2p4+2c².

Consequently c²=m6/2−9m2m4/4+9m2³/4. The complete moment forms recover c up to sign, permitting the existing conference reconstruction theorem to recover its geometry. Three scalar readings at one control setting do not suffice.

A CSS existence argument couples repeated copies to a nontrivial logical parity endpoint on 120 six-level sites, encoding dimension 6^40 with distance at least seven and maximally mixed reductions through six sites. No specific parity-check matrices are supplied. The mode-space ratios are lambda=1, beta=3 and eta=15−6/n². Moment symmetry does not assert an A5 subgroup of exact logical automorphisms.

The important remaining gap is operational: the sharp moment maxima and chosen endpoint lie at c=0. The construction has not shown that the conference term changes an optimal leakage barrier.

### Sixth-moment leakage

Detection through six sites gives a Taylor-based extension with eta=sup Tr(rho H^6)/Q³. Under the corresponding positivity and full-rank hypotheses, the common-time, all-input lower bound is 8 sqrt(3) lambda^(3/2)/(3 pi³ sqrt(eta)).

For paths admitting a continuous centered logarithm in a specified mode space, the bound improves to 8 lambda^(3/2)/(9 sqrt(eta)), using constants on that space. Instantaneous generators in a space do not alone guarantee the required logarithm property.

### Positive cubature and code size

The positive moment-compression mechanism used in the attention work reduces label overhead to O(d log(eN/d)). Total length becomes N+O(d log(eN/d)) in the stated range. Compressing within each charge slice preserves the entire charge law, so survival and the exact endpoint are unchanged. Efficient encoding is not established.

### Collision laws and non-identifiability

Time-averaged powers of survival count additive-sum collisions. Independent random phasors count category-count collisions; those ensembles are not interchangeable.

Explicit homometric sets, convolved with parity moment-matching laws, produce different charge laws with identical survival for every input and time. This does not prove inequivalence of their code groups, and convolution need not preserve asymptotic flexibility.

### Composition

For V=(tensor V_i)W and static disjoint-block H=sum H_i, compressed exponential series compose exactly through tensor products and compression by W. Truncation preserves this identity. Matrix-valued coefficients retain the orientation lost by scalar moment lists. A Bell-state example gives second moments 4 versus 2 despite identical scalar local moment data.

### Stochastic landscapes

Average leakage equals a squared projector commutator. Its zero set is the exact physical gate subgroup, and the Hessian kernel is precisely tangent to that subgroup. Thus the potential is Morse–Bott there and has quadratic normal confinement.

Under symmetric Haar-based Gibbs weighting, equal-radius logical-fiber neighborhoods have equal mass. This does not prove a Markov limit on logical gates; physical components can carry hidden states. A symmetry-respecting Markov limit, if established, must have a central convolution generator.

The oscillator paper's quartic-junction mechanism therefore does not transfer directly to this unrestricted leakage potential. A separate five-dimensional junction model based on 7p2²−10p4 would predict an epsilon^(−7/4) scale only after the required global model and uniform estimates are supplied.

## 5. Final shift toward local–global principles

The final discussion identified five further directions: arithmetic code design; quantitative gluing of local coordinate systems; actual membership versus congruence closure; recovery versus recognition complexity; and zero-budget private simulation as minimax reconstruction. These are developed in `05-local-global/RESEARCH-LEADS.md` and were not part of the four internally reviewed manuscripts.

## What to do next

1. Check the arithmetic Hamming-code corollary against the full marking hypotheses of the projective-nine-signs paper.
2. Formulate a quantitative gluing theorem on an explicit overlap complex, retaining field automorphisms and holonomy.
3. Find a constrained logical target for which the conference-sensitive moment terms affect the optimized barrier.
4. Seek a constructive converse to the moment-ratio obstruction under identifiable additional hypotheses.
5. Separate reconstruction, certification and promise testing in any proposed local-data algorithm.

The individual REVIEW files record the corrected quantifiers and assumptions. They should accompany any reuse of the claims.
