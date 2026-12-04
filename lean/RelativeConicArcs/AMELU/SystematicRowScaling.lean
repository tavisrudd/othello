import RelativeConicArcs.AMELU.SystematicGeneratorMinors
import RelativeConicArcs.AMELU.DiagonalIsoduality

/-!
# Diagonal scaling of systematic row codes

For matrices `A` and `B` over a field, if `B i j = l i * A i j * r j`
with nonzero multipliers, then their systematic row codes differ by the
coordinate scaling `l⁻¹` on the identity block and `r` on the other block.
The coordinate labels are transported by an arbitrary fixed equivalence.
-/

namespace RelativeConicArcs.AMELU

noncomputable section

variable {m : ℕ} {K : Type*} [Field K]

/-- The coordinate multiplier induced by row multipliers `l` and column
multipliers `r`, using the fixed labelling of the systematic blocks. -/
def systematicRowScaling (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (l r : Fin m → K) : GenericBasisLabel m K :=
  fun p => Sum.elim (fun i => (l i)⁻¹) r (e.symm p)

/-- Nonzero row and column multipliers give a nonzero multiplier at every
coordinate. -/
theorem systematicRowScaling_ne_zero (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (l r : Fin m → K) (hl : ∀ i, l i ≠ 0) (hr : ∀ j, r j ≠ 0)
    (p : GenericParty m) : systematicRowScaling e l r p ≠ 0 := by
  cases h : e.symm p with
  | inl i => simpa [systematicRowScaling, h] using inv_ne_zero (hl i)
  | inr j => simpa [systematicRowScaling, h] using hr j

/-- A coordinatewise scaling by nonzero entries is bijective. -/
theorem diagonalScaleGenericLabel_bijective (s : GenericBasisLabel m K)
    (hs : ∀ p, s p ≠ 0) : Function.Bijective (diagonalScaleGenericLabel s) := by
  constructor
  · intro x y h
    funext p
    exact mul_left_cancel₀ (hs p) (congrFun h p)
  · intro y
    refine ⟨fun p => (s p)⁻¹ * y p, ?_⟩
    funext p
    simp [diagonalScaleGenericLabel, hs p]

/-- Independent row and column rescalings of a square matrix induce the
specified diagonal coordinate map between the systematic row codes, provided
the row multipliers are nonzero. -/
theorem systematicRowCode_map_diagonalScale
    (A B : Matrix (Fin m) (Fin m) K)
    (e : Fin m ⊕ Fin m ≃ GenericParty m) (l r : Fin m → K)
    (hl : ∀ i, l i ≠ 0)
    (hB : ∀ i j, B i j = l i * A i j * r j) :
    (systematicRowCode A e).map (diagonalScaleLinearMap (systematicRowScaling e l r)) =
      systematicRowCode B e := by
  classical
  have hvec (v : Fin m → K) :
      diagonalScaleGenericLabel (systematicRowScaling e l r)
        (Matrix.vecMul v ((systematicGeneratorMatrix A).submatrix id e.symm)) =
      Matrix.vecMul (fun i => v i * (l i)⁻¹)
        ((systematicGeneratorMatrix B).submatrix id e.symm) := by
    funext p
    obtain ⟨q, rfl⟩ := e.surjective p
    cases q with
    | inl i =>
      simp [diagonalScaleGenericLabel, systematicRowScaling, Matrix.vecMul_apply_eq_sum,
        Matrix.submatrix, systematicGeneratorMatrix, Matrix.one_apply, mul_comm]
    | inr j =>
      simp only [diagonalScaleGenericLabel, systematicRowScaling, Equiv.symm_apply_apply,
        Sum.elim_inr, Matrix.vecMul_apply_eq_sum, Matrix.submatrix_apply,
        systematicGeneratorMatrix, id_eq, Sum.elim_inr, hB]
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i hi
      field_simp [hl i]
  apply le_antisymm
  · rintro y ⟨x, ⟨v, rfl⟩, rfl⟩
    exact ⟨_, (hvec v).symm⟩
  · rintro y ⟨v, rfl⟩
    refine ⟨_, ⟨fun i => v i * l i, rfl⟩, ?_⟩
    change diagonalScaleGenericLabel _ (Matrix.vecMul (fun i => v i * l i)
      ((systematicGeneratorMatrix A).submatrix id e.symm)) =
      Matrix.vecMul v ((systematicGeneratorMatrix B).submatrix id e.symm)
    rw [hvec]
    congr 2
    funext i
    simp [hl i]

end
end RelativeConicArcs.AMELU
