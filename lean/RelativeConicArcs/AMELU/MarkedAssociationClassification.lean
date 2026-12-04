import RelativeConicArcs.AMELU.SystematicAssociationScaling
import RelativeConicArcs.AMELU.SystematicDualAssociation
import RelativeConicArcs.AMELU.SystematicRowScalingConverse

/-!
# Ground-field association coordinates of marked systematic codes

Coordinatewise equivalence, including equivalence to the Euclidean dual,
preserves the signed complementary determinant products up to one scalar.
For this implication the field and square systematic blocks are arbitrary.
For an MDS source of length `2m` with `m ≥ 2`, the reverse implication
uses the no-cut principal-minor reconstruction principle. All code
coordinates keep their given labels and all scalars lie in the ground field.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- Coordinatewise equivalence between two systematic row codes makes
all their signed association coordinates proportional by one nonzero
factor, even if either systematic block is singular. -/
theorem systematicAssociation_proportional_of_markedEquivalent
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e)) :
    ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate B σ := by
  obtain ⟨l, r, hl, hr, he⟩ := exists_row_column_scaling_of_markedDiagonallyEquivalent A B e h
  have hp : (∏ i, l i) * (∏ i, r i) ≠ 0 :=
    mul_ne_zero (Finset.prod_ne_zero_iff.mpr fun i _ => hl i)
      (Finset.prod_ne_zero_iff.mpr fun j _ => hr j)
  refine ⟨_, inv_ne_zero hp, fun σ => ?_⟩
  rw [systematicAssociationCoordinate_row_column_scaling A B l r hl he σ,
    ← mul_assoc, inv_mul_cancel₀ hp, one_mul]

/-- A fixed-coordinate scaling from the Euclidean dual of a systematic
row code to another systematic row code gives one common nonzero
factor on all signed association coordinates. The scaling itself
forces the original block to be invertible. -/
theorem systematicAssociation_proportional_of_markedDualEquivalent
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : MarkedDiagonallyEquivalent (FiniteGeom.dualCode (systematicRowCode A e))
      (systematicRowCode B e)) :
    ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate B σ := by
  have hA := det_ne_zero_of_markedDualCode_equivalent A B e h
  rw [← systematicRowCode_neg_inv_transpose_eq_dualCode A e hA] at h
  obtain ⟨c, hc, he⟩ := systematicAssociation_proportional_of_markedEquivalent _ B e h
  let d := (-1 : K) ^ Fintype.card (Fin m) / A.det ^ 2
  have hd : d ≠ 0 := div_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)) (pow_ne_zero _ hA)
  refine ⟨d⁻¹ * c, mul_ne_zero (inv_ne_zero hd) hc, fun σ => ?_⟩
  have hg : systematicAssociationCoordinate (-(A⁻¹).transpose) σ =
      d * systematicAssociationCoordinate A σ := systematicAssociationCoordinate_galeDual_scaling A hA σ
  calc
    systematicAssociationCoordinate A σ = d⁻¹ * (d * systematicAssociationCoordinate A σ) := by
      rw [← mul_assoc, inv_mul_cancel₀ hd, one_mul]
    _ = (d⁻¹ * c) * systematicAssociationCoordinate B σ := by rw [← hg, he, mul_assoc]

/-- For a systematic MDS row code of length `2m` with `m ≥ 2`, its
signed association coordinates are proportional to those of a comparison
block exactly when the marked comparison code is diagonally equivalent
to the original code or its Euclidean dual. The implication from tensors
to codes assumes no-cut principal-minor reconstruction over the ground field. -/
theorem systematicAssociation_proportional_iff_markedEquivalent_or_dual [DecidableEq K]
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) :
    (∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate B σ) ↔
    MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e) ∨
      MarkedDiagonallyEquivalent (FiniteGeom.dualCode (systematicRowCode A e))
        (systematicRowCode B e) :=
  ⟨systematicRowCode_equivalent_or_dual_of_proportional hrec hm A B e hC,
    fun h => h.elim (systematicAssociation_proportional_of_markedEquivalent A B e)
      (systematicAssociation_proportional_of_markedDualEquivalent A B e)⟩

end RelativeConicArcs.AMELU
