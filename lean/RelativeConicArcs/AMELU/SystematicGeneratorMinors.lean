import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import RelativeConicArcs.AMELU.AssociationPrincipalMinor
import RelativeConicArcs.AMELU.GenericMDS

/-!
# Maximal minors of a systematic code

For a generator matrix `[I | A]`, the identity columns recover the
coefficients of every row combination. If its row code has dimension
`m` and distance `m+1` at length `2m`, projection to any `m` columns
is injective, hence their determinant is nonzero.

For invertible `A`, exchanging the two column blocks and multiplying on
the left by `A⁻¹` gives `[I | A⁻¹]`. This identifies each maximal minor
of the latter matrix with a maximal minor of the former times `det A⁻¹`.
-/

namespace RelativeConicArcs.AMELU

variable {K ι : Type*} [Field K] [Fintype ι] [DecidableEq ι]

/-- A maximal minor of the generator with inverse systematic block is a
block-exchanged minor of the original generator divided by its basis
determinant. The determinant factor is written as the determinant of the
actual inverse matrix. -/
theorem systematicGenerator_inv_minor (A : Matrix ι ι K) (hA : A.det ≠ 0)
    (c : ι ↪ ι ⊕ ι) :
    ((systematicGeneratorMatrix A⁻¹).submatrix id c).det =
      A⁻¹.det * ((systematicGeneratorMatrix A).submatrix id
        (fun j => (Equiv.sumComm ι ι) (c j))).det := by
  rw [← Matrix.det_mul]
  apply congrArg Matrix.det
  ext i j
  cases hj : c j with
  | inl k =>
    simp only [Matrix.submatrix_apply, Matrix.mul_apply, hj]
    change (1 : Matrix ι ι K) i k = (A⁻¹ * A) i k
    rw [A.nonsing_inv_mul (isUnit_iff_ne_zero.mpr hA)]
  | inr k =>
    simp [Matrix.mul_apply, Matrix.submatrix, hj, systematicGeneratorMatrix, Matrix.one_apply]

/-- The row span of the systematic generator, with its two halves labelled
by an arbitrary bijection with the `2m` coordinates of the code. -/
def systematicRowCode {m : ℕ} (A : Matrix (Fin m) (Fin m) K)
    (e : Fin m ⊕ Fin m ≃ GenericParty m) : Submodule K (GenericBasisLabel m K) :=
  LinearMap.range (((systematicGeneratorMatrix A).submatrix id e.symm).vecMulLinear)

/-- Dimension `m` and minimum distance `m+1` for the systematic row code
imply that every maximal minor of its generator is nonzero. The coordinate
labelling can be chosen freely. -/
theorem systematicGenerator_minor_ne_zero_of_isMDSCode2m {m : ℕ} [DecidableEq K]
    (A : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) (c : Fin m ↪ Fin m ⊕ Fin m) :
    ((systematicGeneratorMatrix A).submatrix id c).det ≠ 0 := by
  classical
  intro hdet
  obtain ⟨v, hv, hz⟩ := Matrix.exists_vecMul_eq_zero_iff.mpr hdet
  let G := systematicGeneratorMatrix A
  let H := G.submatrix id e.symm
  let x : systematicRowCode A e := ⟨Matrix.vecMul v H, ⟨v, rfl⟩⟩
  let b := c.trans e.toEmbedding
  let S := Finset.univ.map b
  have hcard : S.card = m := by simp [S]
  have hx : x = 0 := by
    apply genericCodeProjection_injective hC hcard
    funext j
    obtain ⟨k, _, hk⟩ := Finset.mem_map.mp j.property
    change Matrix.vecMul v H (j : GenericParty m) = 0
    rw [← hk]
    simpa [H, G, b, Matrix.vecMul_apply_eq_sum, Matrix.submatrix]
      using congrFun hz k
  apply hv
  funext i
  have hi := congrArg (fun z : systematicRowCode A e => z.val (e (Sum.inl i))) hx
  change Matrix.vecMul v H (e (Sum.inl i)) = 0 at hi
  simpa [H, G, systematicGeneratorMatrix, Matrix.vecMul_apply_eq_sum, Matrix.submatrix,
    Matrix.one_apply] using hi

end RelativeConicArcs.AMELU
