import RelativeConicArcs.Gates.AMELUDefinitions
import RelativeConicArcs.AMELU.GenericMDS
import RelativeConicArcs.AMELU.GenericDiagonalTensor
import RelativeConicArcs.AMELU.StabilizerAMESupport
import RelativeConicArcs.AMELU.StabilizerAMERigidity
import RelativeConicArcs.AMELU.StabilizerPauliCorrection
import RelativeConicArcs.AMELU.HolonomyCentralizer
import RelativeConicArcs.AMELU.GenericLURigidity
import RelativeConicArcs.AMELU.ProductUnitaryAutomorphismGroup
import RelativeConicArcs.AMELU.AutomorphismExactSequence
import RelativeConicArcs.AMELU.NonabelianExtensionInvariant
import RelativeConicArcs.AMELU.PartyExtensionSplitting
import RelativeConicArcs.AMELU.EncoderTransversal
import RelativeConicArcs.AMELU.EncodedPhaseResidual
import RelativeConicArcs.AMELU.DiagonalIsoduality
import RelativeConicArcs.Gates.AMELUDictionary
import RelativeConicArcs.Gates.AMELUStabilizerDictionary
import RelativeConicArcs.AMELU.SyndromeGeometry
import RelativeConicArcs.Gates.AMELUPencilClassification
import RelativeConicArcs.AMELU.LUPencilClassification
import RelativeConicArcs.AMELU.ExtensionFieldPencil
import RelativeConicArcs.Gates.AMELUMarginalMoment
import RelativeConicArcs.Gates.AMELULogicalPhaseFourCopy
import RelativeConicArcs.Gates.AMELUTransportDivisor

/-!
# Aggregate import gate for stabilizer-AME rigidity, operator-pushing atlases,
# and MDS--CSS applications

This terminal imports the length-generic code, state, exact-MDS
shortening, marginal covariance, arbitrary-arity diagonal-axis theorem,
the stabilizer-AME supported-label dimension squeeze, linear
minimum-support transitions and their atlas-equivalence relation, the
full-Weyl diagonal intertwining criterion, the LU-to-LC terminal over the
explicit `AdditiveStabilizerState.marginalWeylExpansion` realization, the
unconditional equal-phase MDS--CSS specialization,
normal- and arbitrary-subgroup holonomy reductions, projective Clifford
finiteness, explicit
product-unitary topological groups and scalar-phase quotient groups, and the
closed scalar-torus exact sequences, finite discrete quotients, intrinsic
adjoint-signature homomorphisms, closed Hausdorff discrete intrinsic
Clifford quotients, finite scalar-torus component covers, the realized
party-permutation extension, its section-free outer action, normalized
nonabelian factor set, change-of-section law, and splitting obstruction, and
scalar-phase identity-component theorem, the one-leg encoder parameter and
Choi bridges, Clifford transpose closure, transversal no-go, exact
fixed-party affine special-linear/split-torus carrier, and exact GRS
transversal-group interface, the zero-or-one-dimensional diagonal
code-to-dual multiplier space, its exact nullity test and projectively unique
witness ratios, the shared six-party conventions, the
arc--MDS--CSS--AME and stabilizer dictionaries, the coset-state and
three-party syndrome geometry, the admitted-pencil
local-Clifford and local-unitary classifications, the six-party
LU-to-LC rigidity theorem, the unconditional Frobenius-sector divisor,
explicit Gale-multiplier, sector-disjointness, and field-automorphism
equivariance results for the extension-field pencil, the marginal-moment separator, the
fixed-party logical phase, the exact four-copy separator, and the transport
divisor. It also imports the singular-value leakage inequalities and the
operator-norm bound for encoded phase displacement under a scalar compressed
generator-square hypothesis.

The dictionary statements are unconditional.  The classification,
marginal-moment, extension-field orbit, logical-phase, four-copy, transport,
and exact GRS terminals derive
their conclusions from structures whose fields state the geometric,
analytic, finite-certificate, or orbit-recognition inputs that are not
proved in their modules.  Importing this gate therefore does not turn those
named inputs into axioms or unconditional theorems.

The arbitrary-additive physical terminal also takes the
stabilizer-projector marginal expansion as an explicit structure field.
Lean kernel-checks the support, covariance, axis-recovery, and rigidity
deductions from that realization.

For a specified lift, Pauli ray correction assumes axis transport with
source eigenrelations and a target outer product in the target Weyl span.
The AME support ranks give uniqueness of the label on a chosen half.
For additive AME states, the marginal expansion supplies the span and
eigenrelations. An injective lift matching the axes therefore suffices.
No estimate on the size of the correction is assumed or deduced.
-/
