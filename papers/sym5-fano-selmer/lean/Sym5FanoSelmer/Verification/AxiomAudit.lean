import Sym5FanoSelmer.PaperInterface

/-!
# Axiom dependencies of the arithmetic and linear algebra declarations

Each query lists the transitive axioms of the named declaration. Numerical
input values are definitions. The audit of a proof about these values does
not certify the geometric or arithmetic computations that supplied them.
-/

#print axioms Sym5FanoSelmer.ResidualPair.independent_of_minor
#print axioms Sym5FanoSelmer.ResidualPair.rescale_minor_iff
#print axioms Sym5FanoSelmer.ResidualPair.change_columns_iff
#print axioms Sym5FanoSelmer.ResidualPair.proportional_minor
#print axioms Sym5FanoSelmer.ResidualPair.three_minors
#print axioms Sym5FanoSelmer.ResidualPair.simultaneous_vanishing
#print axioms Sym5FanoSelmer.ResidualPair.family_minors
#print axioms Sym5FanoSelmer.ResidualPair.independent_of_two_rows

#print axioms Sym5FanoSelmer.DetectorRows.Five
#print axioms Sym5FanoSelmer.DetectorRows.Markings
#print axioms Sym5FanoSelmer.DetectorRows.h2
#print axioms Sym5FanoSelmer.DetectorRows.h6
#print axioms Sym5FanoSelmer.DetectorRows.relation
#print axioms Sym5FanoSelmer.DetectorRows.dot
#print axioms Sym5FanoSelmer.DetectorRows.detector_invariant
#print axioms Sym5FanoSelmer.DetectorRows.z23
#print axioms Sym5FanoSelmer.DetectorRows.w23
#print axioms Sym5FanoSelmer.DetectorRows.z97
#print axioms Sym5FanoSelmer.DetectorRows.w97
#print axioms Sym5FanoSelmer.DetectorRows.z653
#print axioms Sym5FanoSelmer.DetectorRows.w653
#print axioms Sym5FanoSelmer.DetectorRows.satisfiesRelation
#print axioms Sym5FanoSelmer.DetectorRows.relation_checks
#print axioms Sym5FanoSelmer.DetectorRows.marked
#print axioms Sym5FanoSelmer.DetectorRows.marked_values
#print axioms Sym5FanoSelmer.DetectorRows.rootLog
#print axioms Sym5FanoSelmer.DetectorRows.half_sums
#print axioms Sym5FanoSelmer.DetectorRows.transport
#print axioms Sym5FanoSelmer.DetectorRows.row23
#print axioms Sym5FanoSelmer.DetectorRows.row97
#print axioms Sym5FanoSelmer.DetectorRows.row653
#print axioms Sym5FanoSelmer.DetectorRows.row23_eq
#print axioms Sym5FanoSelmer.DetectorRows.row97_eq
#print axioms Sym5FanoSelmer.DetectorRows.row653_eq
#print axioms Sym5FanoSelmer.DetectorRows.changed_transport

#print axioms Sym5FanoSelmer.IntegralPair.spans_of_independent_image
#print axioms Sym5FanoSelmer.IntegralPair.basis_of_residual_pair

#print axioms Sym5FanoSelmer.UnitKernel.Coordinates
#print axioms Sym5FanoSelmer.UnitKernel.rows
#print axioms Sym5FanoSelmer.UnitKernel.rows_surjective
#print axioms Sym5FanoSelmer.UnitKernel.mem_ker_rows_iff
#print axioms Sym5FanoSelmer.UnitKernel.finrank_ker_rows
#print axioms Sym5FanoSelmer.UnitKernel.finrank_ker_eq_two_add
#print axioms Sym5FanoSelmer.UnitKernel.finrank_le_two_add

#print axioms Sym5FanoSelmer.RationalSeparation.eq_of_gap
#print axioms Sym5FanoSelmer.RationalSeparation.boundary_example
#print axioms Sym5FanoSelmer.RationalSeparation.endpoint_bounds
#print axioms Sym5FanoSelmer.RationalSeparation.index_eq_of_enclosure
#print axioms Sym5FanoSelmer.RationalSeparation.index_eq_of_real_bounds

#print axioms Sym5FanoSelmer.SevenAdic.Reduction
#print axioms Sym5FanoSelmer.SevenAdic.residueScalars
#print axioms Sym5FanoSelmer.SevenAdic.finrank_reduction
#print axioms Sym5FanoSelmer.SevenAdic.basis_of_reduction

#print axioms Sym5FanoSelmer.SelmerBasis.independent_of_transport
#print axioms Sym5FanoSelmer.SelmerBasis.defect_eq_zero
#print axioms Sym5FanoSelmer.SelmerBasis.residual_bound
#print axioms Sym5FanoSelmer.SelmerBasis.unit_plane
#print axioms Sym5FanoSelmer.SelmerBasis.reduced
#print axioms Sym5FanoSelmer.SelmerBasis.image_spans_unit_plane
#print axioms Sym5FanoSelmer.SelmerBasis.rational_dimension
#print axioms Sym5FanoSelmer.SelmerBasis.basis_of_detector_and_index_data
#print axioms Sym5FanoSelmer.ReciprocalModels.root
#print axioms Sym5FanoSelmer.ReciprocalModels.quotient
#print axioms Sym5FanoSelmer.ReciprocalModels.multiplier
#print axioms Sym5FanoSelmer.ReciprocalModels.reciprocal_coefficients
#print axioms Sym5FanoSelmer.ReciprocalModels.target
#print axioms Sym5FanoSelmer.ReciprocalModels.scale
#print axioms Sym5FanoSelmer.ReciprocalModels.reciprocal_specialization
#print axioms Sym5FanoSelmer.ReciprocalModels.targetChange
#print axioms Sym5FanoSelmer.ReciprocalModels.reciprocalChange
#print axioms Sym5FanoSelmer.ReciprocalModels.quotient_to_target
#print axioms Sym5FanoSelmer.ReciprocalModels.reciprocal_to_quotient
#print axioms Sym5FanoSelmer.ReciprocalModels.elliptic_models
#print axioms Sym5FanoSelmer.UnitIndex.directLogs
#print axioms Sym5FanoSelmer.UnitIndex.inverseLogs
#print axioms Sym5FanoSelmer.UnitIndex.direct_det
#print axioms Sym5FanoSelmer.UnitIndex.inverse_det
#print axioms Sym5FanoSelmer.UnitIndex.span_of_logs
#print axioms Sym5FanoSelmer.UnitIndex.projections
#print axioms Sym5FanoSelmer.UnitIndex.full_image
#print axioms Sym5FanoSelmer.UnitIndex.finite_coprime
#print axioms Sym5FanoSelmer.UnitIndex.index_of_logs
#print axioms Sym5FanoSelmer.SelmerBasis.basis_of_detector_and_unit_logs
#print axioms Sym5FanoSelmer.EllipsoidBox.radius
#print axioms Sym5FanoSelmer.EllipsoidBox.coordinate_sq
#print axioms Sym5FanoSelmer.EllipsoidBox.mem_box
#print axioms Sym5FanoSelmer.DirectedRounding.shifted
#print axioms Sym5FanoSelmer.DirectedRounding.excess
#print axioms Sym5FanoSelmer.DirectedRounding.charge
#print axioms Sym5FanoSelmer.DirectedRounding.excess_le
#print axioms Sym5FanoSelmer.DirectedRounding.charge_le
#print axioms Sym5FanoSelmer.DirectedRounding.suffix_bound
#print axioms Sym5FanoSelmer.DescendingSearch.extend
#print axioms Sym5FanoSelmer.DescendingSearch.candidates
#print axioms Sym5FanoSelmer.DescendingSearch.suffix_reached
#print axioms Sym5FanoSelmer.DescendingSearch.reached
#print axioms Sym5FanoSelmer.DirectedEnumeration.passes
#print axioms Sym5FanoSelmer.DirectedEnumeration.enumeration
#print axioms Sym5FanoSelmer.DirectedEnumeration.passes_suffix
#print axioms Sym5FanoSelmer.DirectedEnumeration.reaches_ellipsoid
#print axioms Sym5FanoSelmer.DirectedEnumeration.charge_suffix
#print axioms Sym5FanoSelmer.RealLevel.width
#print axioms Sym5FanoSelmer.RealLevel.spent
#print axioms Sym5FanoSelmer.RealLevel.search
#print axioms Sym5FanoSelmer.RealLevel.spent_iff
#print axioms Sym5FanoSelmer.RealLevel.spent_suffix
#print axioms Sym5FanoSelmer.RealLevel.reaches_ellipsoid
