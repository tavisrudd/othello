import RelativeConicArcs.AMELU.SystematicGeneratorMinors

/-!
# Orthogonal dual of a systematic row code

Over any field, a word in the row code of `[I | A]` has second block
obtained by multiplying its first block by `A` on the right. When `A`
is invertible, `[I | -(A⁻¹)ᵀ]` generates the dual for the coordinate
dot product. Both generators use the same relabelling of their columns.
-/

namespace RelativeConicArcs.AMELU

open scoped Matrix

variable {K : Type*} [Field K] {m : ℕ}

/-- A word lies in the row code of `[I | A]` exactly when its second block
is its first block multiplied on the right by `A`. The bijection `e`
specifies the coordinates of both blocks. -/
theorem mem_systematicRowCode_iff (A : Matrix (Fin m) (Fin m) K)
    (e : Fin m ⊕ Fin m ≃ GenericParty m) (x : GenericBasisLabel m K) :
    x ∈ systematicRowCode A e ↔
      (fun j => x (e (Sum.inr j))) = (fun i => x (e (Sum.inl i))) ᵥ* A := by
  let G := (systematicGeneratorMatrix A).submatrix id e.symm
  have hleft (v : Fin m → K) (i : Fin m) : (v ᵥ* G) (e (Sum.inl i)) = v i := by
    simp only [Matrix.vecMul_apply_eq_sum, G, Matrix.submatrix_apply, id_eq,
      e.symm_apply_apply, systematicGeneratorMatrix, Sum.elim_inl]
    exact congrFun (Matrix.vecMul_one v) i
  have hright (v : Fin m → K) (j : Fin m) :
      (v ᵥ* G) (e (Sum.inr j)) = (v ᵥ* A) j := by
    simp [G, Matrix.vecMul_apply_eq_sum, systematicGeneratorMatrix]
  change (∃ v, v ᵥ* G = x) ↔ _
  constructor
  · rintro ⟨v, rfl⟩
    simp only [hleft, hright]
  · intro hx
    refine ⟨fun i => x (e (Sum.inl i)), ?_⟩
    funext j
    obtain ⟨j, rfl⟩ := e.surjective j
    cases j with
    | inl i => exact hleft _ i
    | inr i => exact (hright _ i).trans (congrFun hx i).symm

/-- For invertible `A` over a field, the row code of `[I | -(A⁻¹)ᵀ]`
is the coordinate-dot-product dual of the row code of `[I | A]`, with
the same column labelling `e` for both codes. -/
theorem systematicRowCode_neg_inv_transpose_eq_dualCode
    (A : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hA : A.det ≠ 0) :
    systematicRowCode (-(A⁻¹).transpose) e = FiniteGeom.dualCode (systematicRowCode A e) := by
  let G := (systematicGeneratorMatrix A).submatrix id e.symm
  have hrow : systematicRowCode A e = FiniteGeom.rowCode G :=
    range_vecMulLinear G
  have hunit : IsUnit A.det := isUnit_iff_ne_zero.mpr hA
  ext x
  rw [mem_systematicRowCode_iff, hrow, FiniteGeom.mem_dualCode_rowCode_iff_mulVec,
    Matrix.vecMul_neg, Matrix.vecMul_transpose]
  let xL : Fin m → K := fun i => x (e (Sum.inl i))
  let xR : Fin m → K := fun j => x (e (Sum.inr j))
  have hsplit : G *ᵥ x = xL + A *ᵥ xR := by
    funext i
    change (∑ j, G i j * x j) = xL i + (A *ᵥ xR) i
    rw [← e.sum_comp (fun j => G i j * x j), Fintype.sum_sum_type]
    have hidentity := congrFun (Matrix.one_mulVec xL) i
    simp only [G, Matrix.submatrix_apply, id_eq, e.symm_apply_apply,
      systematicGeneratorMatrix, Sum.elim_inl, Sum.elim_inr]
    exact congrArg (· + (A *ᵥ xR) i) hidentity
  rw [hsplit]
  change xR = -(A⁻¹ *ᵥ xL) ↔ xL + A *ᵥ xR = 0
  constructor
  · intro hx
    rw [hx, Matrix.mulVec_neg, Matrix.mulVec_mulVec, A.mul_nonsing_inv hunit,
      Matrix.one_mulVec, add_neg_cancel]
  · intro hx
    have hAx : A *ᵥ xR = -xL := eq_neg_of_add_eq_zero_right hx
    simpa only [Matrix.mulVec_mulVec, A.nonsing_inv_mul hunit, Matrix.one_mulVec,
      Matrix.mulVec_neg] using congrArg (fun v => A⁻¹ *ᵥ v) hAx

end RelativeConicArcs.AMELU
