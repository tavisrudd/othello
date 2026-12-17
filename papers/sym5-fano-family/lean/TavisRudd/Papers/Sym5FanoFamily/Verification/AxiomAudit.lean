import TavisRudd.Papers.Sym5FanoFamily.PaperInterface

/-!
# Dependencies and elaborated declarations

The declaration names, types and individual axiom lists are compared
with the records in the companion's verification directory.
-/

#print axioms TavisRudd.Papers.Sym5FanoFamily.Restriction.coboundary_of_vanishing
#print axioms TavisRudd.Papers.Sym5FanoFamily.Restriction.exists_nonzero_on_kernel
#print axioms TavisRudd.Papers.Sym5FanoFamily.Restriction.class_eq_iff_agree
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.kernelHom
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.kernelImage
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.mem_kernelImage
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.stable
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.full_image
#print axioms TavisRudd.Papers.Sym5FanoFamily.Translations.full_image_of_neg_one
#print axioms TavisRudd.Papers.Sym5FanoFamily.Separation.scalar_of_kernel_le
#print axioms TavisRudd.Papers.Sym5FanoFamily.Separation.joint_surjective
#print axioms TavisRudd.Papers.Sym5FanoFamily.Separation.diagonal_obstruction
#print axioms TavisRudd.Papers.Sym5FanoFamily.Separation.scalar_of_fixed_line
#print axioms TavisRudd.Papers.Sym5FanoFamily.Joint.paired_conjugation
#print axioms TavisRudd.Papers.Sym5FanoFamily.Joint.full_image_of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.Joint.full_image_of_fixed_line
#print axioms TavisRudd.Papers.Sym5FanoFamily.IntegralImage.smul_mem_of_closed
#print axioms TavisRudd.Papers.Sym5FanoFamily.IntegralImage.full_of_mod
#print axioms TavisRudd.Papers.Sym5FanoFamily.IntegralImage.full_of_compact
#print axioms TavisRudd.Papers.Sym5FanoFamily.Lift.same_reduction_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.Lift.integral_image
#print axioms TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.relIndex_join
#print axioms TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.relIndex_dvd
#print axioms TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.card_dvd_index
#print axioms TavisRudd.Papers.Sym5FanoFamily.PowerQuotient.card_power
#print axioms TavisRudd.Papers.Sym5FanoFamily.PowerQuotient.card_pair
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.restrict
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.includeValues
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.IntegralOver
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.mod_lattice
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.fixed_fraction
#print axioms TavisRudd.Papers.Sym5FanoFamily.Denominators.zero_on_intersection
#print axioms TavisRudd.Papers.Sym5FanoFamily.Division.translationPair
#print axioms TavisRudd.Papers.Sym5FanoFamily.Division.pair_surjective
#print axioms TavisRudd.Papers.Sym5FanoFamily.Division.index_dvd
#print axioms TavisRudd.Papers.Sym5FanoFamily.Division.degree_dvd
#print axioms TavisRudd.Papers.Sym5FanoFamily.Degree.degree_of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.IndexExample.nonnormal_stabilizer
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.zero_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.fiber_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.single
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.pair
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.cosets
#print axioms TavisRudd.Papers.Sym5FanoFamily.Stabilizer.index
#print axioms TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.integral
#print axioms TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.power_embedding
#print axioms TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.closed
#print axioms TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.exists_divided
#print axioms TavisRudd.Papers.Sym5FanoFamily.Realization.Divided
#print axioms TavisRudd.Papers.Sym5FanoFamily.Realization.exists_field
#print axioms TavisRudd.Papers.Sym5FanoFamily.Sharp.sharp_degree
#print axioms TavisRudd.Papers.Sym5FanoFamily.Multiplier.norm_le_one
#print axioms TavisRudd.Papers.Sym5FanoFamily.Combination.rational
#print axioms TavisRudd.Papers.Sym5FanoFamily.Combination.Integral
#print axioms TavisRudd.Papers.Sym5FanoFamily.Combination.value_mem
#print axioms TavisRudd.Papers.Sym5FanoFamily.Combination.InLattice
#print axioms TavisRudd.Papers.Sym5FanoFamily.Combination.necessary
#print axioms TavisRudd.Papers.Sym5FanoFamily.Witness.Pointwise
#print axioms TavisRudd.Papers.Sym5FanoFamily.Witness.integral
#print axioms TavisRudd.Papers.Sym5FanoFamily.Witness.sufficient
#print axioms TavisRudd.Papers.Sym5FanoFamily.ExactLattice.criterion
#print axioms TavisRudd.Papers.Sym5FanoFamily.ExactLattice.exact_of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.finite_rank
#print axioms TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.scalar_card
#print axioms TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.adapted
#print axioms TavisRudd.Papers.Sym5FanoFamily.AdaptedBasis.order
#print axioms TavisRudd.Papers.Sym5FanoFamily.BasisTransport.family
#print axioms TavisRudd.Papers.Sym5FanoFamily.BasisTransport.realizes
#print axioms TavisRudd.Papers.Sym5FanoFamily.BasisTransport.joint
#print axioms TavisRudd.Papers.Sym5FanoFamily.BasisTransport.continuous
#print axioms TavisRudd.Papers.Sym5FanoFamily.Transport.Coordinates
#print axioms TavisRudd.Papers.Sym5FanoFamily.Transport.coordinates_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.Transport.Realizes
#print axioms TavisRudd.Papers.Sym5FanoFamily.Transport.of_joint
#print axioms TavisRudd.Papers.Sym5FanoFamily.Transport.of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.includeCocycle
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.rationalClass
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.exists_map
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.onH1
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.onH1_apply
#print axioms TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.mem_range
#print axioms TavisRudd.Papers.Sym5FanoFamily.KernelTest.agree
#print axioms TavisRudd.Papers.Sym5FanoFamily.KernelTest.independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.KernelTest.necessary
#print axioms TavisRudd.Papers.Sym5FanoFamily.Saturation.Saturated
#print axioms TavisRudd.Papers.Sym5FanoFamily.Saturation.sufficient
#print axioms TavisRudd.Papers.Sym5FanoFamily.Saturation.of_joint
#print axioms TavisRudd.Papers.Sym5FanoFamily.Saturation.of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.Plane.initial
#print axioms TavisRudd.Papers.Sym5FanoFamily.Plane.contained
#print axioms TavisRudd.Papers.Sym5FanoFamily.Plane.expand
#print axioms TavisRudd.Papers.Sym5FanoFamily.Plane.mem_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.pair
#print axioms TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.lattice
#print axioms TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.plane
#print axioms TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.represents
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.IntegralAt
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res_class
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.divided_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res_pair
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.pair_iff
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.ContinuousAt
#print axioms TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.of_pointwise
#print axioms TavisRudd.Papers.Sym5FanoFamily.Overlattice.Conclusion
#print axioms TavisRudd.Papers.Sym5FanoFamily.Overlattice.from_adapted
#print axioms TavisRudd.Papers.Sym5FanoFamily.Overlattice.of_joint
#print axioms TavisRudd.Papers.Sym5FanoFamily.Overlattice.of_independent
#print axioms TavisRudd.Papers.Sym5FanoFamily.MinusPower.Tate
#print axioms TavisRudd.Papers.Sym5FanoFamily.MinusPower.reduce
#print axioms TavisRudd.Papers.Sym5FanoFamily.MinusPower.initial
#print axioms TavisRudd.Papers.Sym5FanoFamily.MinusPower.step
#print axioms TavisRudd.Papers.Sym5FanoFamily.MinusPower.powers
#print axioms TavisRudd.Papers.Sym5FanoFamily.TateImage.separate
#print axioms TavisRudd.Papers.Sym5FanoFamily.TateImage.lift
#print axioms TavisRudd.Papers.Sym5FanoFamily.TateImage.central
#print axioms TavisRudd.Papers.Sym5FanoFamily.FifthAction.Compatible
#print axioms TavisRudd.Papers.Sym5FanoFamily.FifthAction.trivial
#print axioms TavisRudd.Papers.Sym5FanoFamily.FifthAction.minus
#print axioms TavisRudd.Papers.Sym5FanoFamily.TateLift.of_residual
#print axioms TavisRudd.Papers.Sym5FanoFamily.ProductDifference.scalar
#print axioms TavisRudd.Papers.Sym5FanoFamily.ProductDifference.top
#print axioms TavisRudd.Papers.Sym5FanoFamily.ProductDifference.orbit
#print axioms TavisRudd.Papers.Sym5FanoFamily.FullChain.descend
#print axioms TavisRudd.Papers.Sym5FanoFamily.FullChain.grow
#print axioms TavisRudd.Papers.Sym5FanoFamily.FullChain.ranks
#print axioms TavisRudd.Papers.Sym5FanoFamily.ChainAction.simple
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.upper
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.weyl
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.square
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.translate
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.difference
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.sixth
#print axioms TavisRudd.Papers.Sym5FanoFamily.Quintic.exchange
#print axioms TavisRudd.Papers.Sym5FanoFamily.QuinticAction.criteria
#print axioms TavisRudd.Papers.Sym5FanoFamily.QuinticDegree.dimension
#print axioms TavisRudd.Papers.Sym5FanoFamily.QuinticDegree.of_quintic
#print axioms TavisRudd.Papers.Sym5FanoFamily.QuinticInertia.linear
#print axioms TavisRudd.Papers.Sym5FanoFamily.AffineInertia.order
#print axioms TavisRudd.Papers.Sym5FanoFamily.AffineInertia.fixed
#print axioms TavisRudd.Papers.Sym5FanoFamily.FourInertia.bounds

#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.reverse
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.twice
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.pair
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.pair_bound
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.fiber
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.count
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeCount.separated
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.point
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.height
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.exchange
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.bound
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.reduced
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.detects
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.recover
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.primes
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.sifted
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.product
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.coprime
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.valid
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.multiplier
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSign.positive
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeBox.box
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeBox.bounds
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.paired
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.parameter
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.sample
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.choice
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.injective
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.endpoints
#print axioms TavisRudd.Papers.Sym5FanoFamily.FrickeSample.apart
#print axioms TavisRudd.Papers.Sym5FanoFamily.CentralProportion.sieve
#print axioms TavisRudd.Papers.Sym5FanoFamily.CentralProportion.success
#print axioms TavisRudd.Papers.Sym5FanoFamily.CentralProportion.finite_bound
#print axioms TavisRudd.Papers.Sym5FanoFamily.CentralProportion.lower

set_option pp.deepTerms true

#check @TavisRudd.Papers.Sym5FanoFamily.Restriction.coboundary_of_vanishing
#check @TavisRudd.Papers.Sym5FanoFamily.Restriction.exists_nonzero_on_kernel
#check @TavisRudd.Papers.Sym5FanoFamily.Restriction.class_eq_iff_agree
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.kernelHom
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.kernelImage
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.mem_kernelImage
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.stable
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.full_image
#check @TavisRudd.Papers.Sym5FanoFamily.Translations.full_image_of_neg_one
#check @TavisRudd.Papers.Sym5FanoFamily.Separation.scalar_of_kernel_le
#check @TavisRudd.Papers.Sym5FanoFamily.Separation.joint_surjective
#check @TavisRudd.Papers.Sym5FanoFamily.Separation.diagonal_obstruction
#check @TavisRudd.Papers.Sym5FanoFamily.Separation.scalar_of_fixed_line
#check @TavisRudd.Papers.Sym5FanoFamily.Joint.paired_conjugation
#check @TavisRudd.Papers.Sym5FanoFamily.Joint.full_image_of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.Joint.full_image_of_fixed_line
#check @TavisRudd.Papers.Sym5FanoFamily.IntegralImage.smul_mem_of_closed
#check @TavisRudd.Papers.Sym5FanoFamily.IntegralImage.full_of_mod
#check @TavisRudd.Papers.Sym5FanoFamily.IntegralImage.full_of_compact
#check @TavisRudd.Papers.Sym5FanoFamily.Lift.same_reduction_iff
#check @TavisRudd.Papers.Sym5FanoFamily.Lift.integral_image
#check @TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.relIndex_join
#check @TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.relIndex_dvd
#check @TavisRudd.Papers.Sym5FanoFamily.RelativeIndex.card_dvd_index
#check @TavisRudd.Papers.Sym5FanoFamily.PowerQuotient.card_power
#check @TavisRudd.Papers.Sym5FanoFamily.PowerQuotient.card_pair
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.restrict
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.includeValues
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.IntegralOver
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.mod_lattice
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.fixed_fraction
#check @TavisRudd.Papers.Sym5FanoFamily.Denominators.zero_on_intersection
#check @TavisRudd.Papers.Sym5FanoFamily.Division.translationPair
#check @TavisRudd.Papers.Sym5FanoFamily.Division.pair_surjective
#check @TavisRudd.Papers.Sym5FanoFamily.Division.index_dvd
#check @TavisRudd.Papers.Sym5FanoFamily.Division.degree_dvd
#check @TavisRudd.Papers.Sym5FanoFamily.Degree.degree_of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.IndexExample.nonnormal_stabilizer
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.zero_iff
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.fiber_iff
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.single
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.pair
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.cosets
#check @TavisRudd.Papers.Sym5FanoFamily.Stabilizer.index
#check @TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.integral
#check @TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.power_embedding
#check @TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.closed
#check @TavisRudd.Papers.Sym5FanoFamily.ContinuousDivision.exists_divided
#check @TavisRudd.Papers.Sym5FanoFamily.Realization.Divided
#check @TavisRudd.Papers.Sym5FanoFamily.Realization.exists_field
#check @TavisRudd.Papers.Sym5FanoFamily.Sharp.sharp_degree
#check @TavisRudd.Papers.Sym5FanoFamily.Multiplier.norm_le_one
#check @TavisRudd.Papers.Sym5FanoFamily.Combination.rational
#check @TavisRudd.Papers.Sym5FanoFamily.Combination.Integral
#check @TavisRudd.Papers.Sym5FanoFamily.Combination.value_mem
#check @TavisRudd.Papers.Sym5FanoFamily.Combination.InLattice
#check @TavisRudd.Papers.Sym5FanoFamily.Combination.necessary
#check @TavisRudd.Papers.Sym5FanoFamily.Witness.Pointwise
#check @TavisRudd.Papers.Sym5FanoFamily.Witness.integral
#check @TavisRudd.Papers.Sym5FanoFamily.Witness.sufficient
#check @TavisRudd.Papers.Sym5FanoFamily.ExactLattice.criterion
#check @TavisRudd.Papers.Sym5FanoFamily.ExactLattice.exact_of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.finite_rank
#check @TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.scalar_card
#check @TavisRudd.Papers.Sym5FanoFamily.ElementaryDivisors.adapted
#check @TavisRudd.Papers.Sym5FanoFamily.AdaptedBasis.order
#check @TavisRudd.Papers.Sym5FanoFamily.BasisTransport.family
#check @TavisRudd.Papers.Sym5FanoFamily.BasisTransport.realizes
#check @TavisRudd.Papers.Sym5FanoFamily.BasisTransport.joint
#check @TavisRudd.Papers.Sym5FanoFamily.BasisTransport.continuous
#check @TavisRudd.Papers.Sym5FanoFamily.Transport.Coordinates
#check @TavisRudd.Papers.Sym5FanoFamily.Transport.coordinates_iff
#check @TavisRudd.Papers.Sym5FanoFamily.Transport.Realizes
#check @TavisRudd.Papers.Sym5FanoFamily.Transport.of_joint
#check @TavisRudd.Papers.Sym5FanoFamily.Transport.of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.includeCocycle
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.rationalClass
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.exists_map
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.onH1
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.onH1_apply
#check @TavisRudd.Papers.Sym5FanoFamily.GlobalClasses.mem_range
#check @TavisRudd.Papers.Sym5FanoFamily.KernelTest.agree
#check @TavisRudd.Papers.Sym5FanoFamily.KernelTest.independent
#check @TavisRudd.Papers.Sym5FanoFamily.KernelTest.necessary
#check @TavisRudd.Papers.Sym5FanoFamily.Saturation.Saturated
#check @TavisRudd.Papers.Sym5FanoFamily.Saturation.sufficient
#check @TavisRudd.Papers.Sym5FanoFamily.Saturation.of_joint
#check @TavisRudd.Papers.Sym5FanoFamily.Saturation.of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.Plane.initial
#check @TavisRudd.Papers.Sym5FanoFamily.Plane.contained
#check @TavisRudd.Papers.Sym5FanoFamily.Plane.expand
#check @TavisRudd.Papers.Sym5FanoFamily.Plane.mem_iff
#check @TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.pair
#check @TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.lattice
#check @TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.plane
#check @TavisRudd.Papers.Sym5FanoFamily.PlaneClasses.represents
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.IntegralAt
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res_class
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.divided_iff
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.res_pair
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.pair_iff
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.ContinuousAt
#check @TavisRudd.Papers.Sym5FanoFamily.FieldRestriction.of_pointwise
#check @TavisRudd.Papers.Sym5FanoFamily.Overlattice.Conclusion
#check @TavisRudd.Papers.Sym5FanoFamily.Overlattice.from_adapted
#check @TavisRudd.Papers.Sym5FanoFamily.Overlattice.of_joint
#check @TavisRudd.Papers.Sym5FanoFamily.Overlattice.of_independent
#check @TavisRudd.Papers.Sym5FanoFamily.MinusPower.Tate
#check @TavisRudd.Papers.Sym5FanoFamily.MinusPower.reduce
#check @TavisRudd.Papers.Sym5FanoFamily.MinusPower.initial
#check @TavisRudd.Papers.Sym5FanoFamily.MinusPower.step
#check @TavisRudd.Papers.Sym5FanoFamily.MinusPower.powers
#check @TavisRudd.Papers.Sym5FanoFamily.TateImage.separate
#check @TavisRudd.Papers.Sym5FanoFamily.TateImage.lift
#check @TavisRudd.Papers.Sym5FanoFamily.TateImage.central
#check @TavisRudd.Papers.Sym5FanoFamily.FifthAction.Compatible
#check @TavisRudd.Papers.Sym5FanoFamily.FifthAction.trivial
#check @TavisRudd.Papers.Sym5FanoFamily.FifthAction.minus
#check @TavisRudd.Papers.Sym5FanoFamily.TateLift.of_residual
#check @TavisRudd.Papers.Sym5FanoFamily.ProductDifference.scalar
#check @TavisRudd.Papers.Sym5FanoFamily.ProductDifference.top
#check @TavisRudd.Papers.Sym5FanoFamily.ProductDifference.orbit
#check @TavisRudd.Papers.Sym5FanoFamily.FullChain.descend
#check @TavisRudd.Papers.Sym5FanoFamily.FullChain.grow
#check @TavisRudd.Papers.Sym5FanoFamily.FullChain.ranks
#check @TavisRudd.Papers.Sym5FanoFamily.ChainAction.simple
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.upper
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.weyl
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.square
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.translate
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.difference
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.sixth
#check @TavisRudd.Papers.Sym5FanoFamily.Quintic.exchange
#check @TavisRudd.Papers.Sym5FanoFamily.QuinticAction.criteria
#check @TavisRudd.Papers.Sym5FanoFamily.QuinticDegree.dimension
#check @TavisRudd.Papers.Sym5FanoFamily.QuinticDegree.of_quintic
#check @TavisRudd.Papers.Sym5FanoFamily.QuinticInertia.linear
#check @TavisRudd.Papers.Sym5FanoFamily.AffineInertia.order
#check @TavisRudd.Papers.Sym5FanoFamily.AffineInertia.fixed
#check @TavisRudd.Papers.Sym5FanoFamily.FourInertia.bounds
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.reverse
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.twice
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.pair
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.pair_bound
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.fiber
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.count
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeCount.separated
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.point
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.height
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.exchange
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.bound
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.reduced
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.detects
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeRatio.recover
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.primes
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.sifted
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.product
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.coprime
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.valid
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.multiplier
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSign.positive
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeBox.box
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeBox.bounds
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.paired
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.parameter
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.sample
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.choice
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.injective
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.endpoints
#check @TavisRudd.Papers.Sym5FanoFamily.FrickeSample.apart
#check @TavisRudd.Papers.Sym5FanoFamily.CentralProportion.sieve
#check @TavisRudd.Papers.Sym5FanoFamily.CentralProportion.success
#check @TavisRudd.Papers.Sym5FanoFamily.CentralProportion.finite_bound
#check @TavisRudd.Papers.Sym5FanoFamily.CentralProportion.lower
