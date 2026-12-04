import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import RelativeConicArcs.AMELU.BalancedColumnShuffle
import RelativeConicArcs.AMELU.OffDiagonalUnbalancedMinor
import RelativeConicArcs.AMELU.PrincipalMinorColumnSelection
import RelativeConicArcs.AMELU.SignedComplementaryMinors
import RelativeConicArcs.AMELU.SystematicFrobeniusOrbit

/-!
# Complementary determinants of a systematic matrix

Let the columns of `[1 | A]` be indexed by two copies of a finite type.
A permutation lists two complementary ordered families of columns. Its
sign times their two determinants is the corresponding association
coordinate. The identity permutation gives the base coordinate `det A`.

When `A * B = 1`, the association coordinate equals `det A` times the
principal minor of the matrix with off-diagonal blocks `A` and `B` on
the columns that change halves. The proof routes each column to one of
two row blocks and takes a determinant. Over a field this gives the
normalized coordinate whenever `det A ≠ 0`.
Balanced index sets exhaust the possible exchanges, and the remaining
principal minors vanish. Thus the normalized coordinates determine and
are determined by the entire family of principal minors.
-/

namespace RelativeConicArcs.AMELU

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [CommRing R]

/-- The matrix with the identity on its first columns and `A` on its second. -/
def systematicGeneratorMatrix (A : Matrix ι ι R) : Matrix ι (ι ⊕ ι) R :=
  fun i => Sum.elim ((1 : Matrix ι ι R) i) (A i)

/-- The signed product of the two maximal minors of `[1 | A]` taken on
the first and second column lists of `σ`, in the orders specified by `σ`. -/
def systematicAssociationCoordinate (A : Matrix ι ι R) (σ : Equiv.Perm (ι ⊕ ι)) : R :=
  let G := systematicGeneratorMatrix A
  (Equiv.Perm.sign σ : R) * (G.submatrix id (σ ∘ Sum.inl)).det *
    (G.submatrix id (σ ∘ Sum.inr)).det

/-- The coordinate on the original identity and matrix blocks is `det A`. -/
@[simp] theorem systematicAssociationCoordinate_one (A : Matrix ι ι R) :
    systematicAssociationCoordinate A 1 = A.det := by
  have hl : (systematicGeneratorMatrix A).submatrix id Sum.inl = 1 := rfl
  have hr : (systematicGeneratorMatrix A).submatrix id Sum.inr = A := rfl
  simp [systematicAssociationCoordinate, hl, hr]

private theorem det_same_finite_indexing {n : Type*} (d e : DecidableEq n)
    (f g : Fintype n) (N : Matrix n n R) :
    @Matrix.det n d f R _ N = @Matrix.det n e g R _ N := by
  cases Subsingleton.elim d e
  cases Subsingleton.elim f g
  rfl

/-- With a right inverse `B` of `A`, the signed complementary coordinate
equals the base determinant times the principal minor indexed by the columns
sent to the opposite half. This product identity holds over a commutative ring. -/
theorem systematicAssociationCoordinate_eq_det_mul_principalMinor
    (A B : Matrix ι ι R) (hAB : A * B = 1) (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate A σ =
      A.det * ((Matrix.fromBlocks 0 A B 0).submatrix
        (fun j : associationExchangeIndices σ => j.val)
        (fun j : associationExchangeIndices σ => j.val)).det := by
  classical
  let L : Matrix (ι ⊕ ι) (ι ⊕ ι) R := Matrix.fromBlocks 1 0 0 A
  let M : Matrix (ι ⊕ ι) (ι ⊕ ι) R := Matrix.fromBlocks 0 A B 0
  let T := associationExchangeIndices σ
  have hLM : L * M = Matrix.fromBlocks 0 A 1 0 := by
    simp [L, M, Matrix.fromBlocks_multiply, hAB]
  have column (i j : ι ⊕ ι) :
      (L * principalColumnSelection M (T : Set (ι ⊕ ι))) i j =
        if j ∈ T then (L * M) i j else L i j := by
    by_cases hj : j ∈ T
    · simp [Matrix.mul_apply, principalColumnSelection, hj]
    · simpa only [Matrix.mul_apply, principalColumnSelection, Finset.mem_coe,
        if_neg hj] using congrArg (fun N : Matrix (ι ⊕ ι) (ι ⊕ ι) R => N i j)
          (Matrix.mul_one L)
  have route : L * principalColumnSelection M (T : Set (ι ⊕ ι)) =
      splitColumnMatrix (systematicGeneratorMatrix A) σ := by
    ext i j
    rw [column, hLM]
    rcases j with j | j
    · cases he : σ.symm (Sum.inl j) <;> cases i <;>
        simp [T, associationExchangeIndices, he, L, splitColumnMatrix, systematicGeneratorMatrix,
          Matrix.fromBlocks]
    · cases he : σ.symm (Sum.inr j) <;> cases i <;>
        simp [T, associationExchangeIndices, he, L, splitColumnMatrix, systematicGeneratorMatrix,
          Matrix.fromBlocks]
  have hd := congrArg Matrix.det route
  rw [Matrix.det_mul, det_principalColumnSelection, det_splitColumnMatrix] at hd
  simp only [L, Matrix.det_fromBlocks_zero₂₁, Matrix.det_one, one_mul,
    systematicAssociationCoordinate, M, T] at hd ⊢
  refine hd.symm.trans (congrArg (A.det * ·) ?_)
  exact det_same_finite_indexing _ _ _ _ _

/-- For an invertible systematic block over a field, dividing any signed
complementary coordinate by the identity coordinate gives the corresponding
principal minor of the block matrix with off-diagonal blocks `A` and `A⁻¹`. -/
theorem normalizedSystematicAssociationCoordinate_eq_principalMinor
    {K : Type*} [Field K] (A : Matrix ι ι K) (hA : A.det ≠ 0)
    (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate A σ / systematicAssociationCoordinate A 1 =
      ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
        (fun j : associationExchangeIndices σ => j.val)
        (fun j : associationExchangeIndices σ => j.val)).det := by
  rw [systematicAssociationCoordinate_one, div_eq_iff hA,
    systematicAssociationCoordinate_eq_det_mul_principalMinor A A⁻¹
      (A.mul_nonsing_inv (isUnit_iff_ne_zero.mpr hA)) σ, mul_comm]

/-- Two invertible systematic blocks have equal normalized signed
complementary coordinates for every column ordering exactly when their
associated off-diagonal matrices have equal principal minors on every
index set. -/
theorem normalizedSystematicAssociation_eq_iff_principalMinors_eq
    {K : Type*} [Field K] (A D : Matrix ι ι K) (hA : A.det ≠ 0) (hD : D.det ≠ 0) :
    (∀ σ : Equiv.Perm (ι ⊕ ι),
      systematicAssociationCoordinate A σ / systematicAssociationCoordinate A 1 =
        systematicAssociationCoordinate D σ / systematicAssociationCoordinate D 1) ↔
    ∀ T : Finset (ι ⊕ ι),
      ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix (Subtype.val : T → ι ⊕ ι) Subtype.val).det =
      ((Matrix.fromBlocks 0 D D⁻¹ 0).submatrix (Subtype.val : T → ι ⊕ ι) Subtype.val).det := by
  simp only [normalizedSystematicAssociationCoordinate_eq_principalMinor A hA,
    normalizedSystematicAssociationCoordinate_eq_principalMinor D hD]
  constructor
  · intro h T
    by_cases hb : T.toLeft.card = T.toRight.card
    · obtain ⟨σ, rfl⟩ := exists_associationExchangeIndices_eq_of_balanced T hb
      exact h σ
    · rw [offDiagonal_fromBlocks_principalMinor_eq_zero_of_unbalanced A A⁻¹ T hb,
        offDiagonal_fromBlocks_principalMinor_eq_zero_of_unbalanced D D⁻¹ T hb]
  · intro h σ
    exact h (associationExchangeIndices σ)

/-- Replacing an invertible systematic block by the negative inverse
transpose, the systematic block of its Gale dual, preserves each normalized
signed coordinate with the original column labels. -/
theorem normalizedSystematicAssociationCoordinate_galeDual
    {K : Type*} [Field K] (A : Matrix ι ι K) (hA : A.det ≠ 0)
    (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate (-(A⁻¹).transpose) σ /
        systematicAssociationCoordinate (-(A⁻¹).transpose) 1 =
      systematicAssociationCoordinate A σ / systematicAssociationCoordinate A 1 := by
  have hdual : (-(A⁻¹).transpose) * (-A.transpose) = 1 := by
    rw [neg_mul_neg, ← Matrix.transpose_mul, A.mul_nonsing_inv (isUnit_iff_ne_zero.mpr hA),
      Matrix.transpose_one]
  rw [normalizedSystematicAssociationCoordinate_eq_principalMinor _
      (Matrix.det_ne_zero_of_right_inverse hdual) σ,
    normalizedSystematicAssociationCoordinate_eq_principalMinor A hA σ,
    Matrix.inv_eq_right_inv hdual]
  exact principalMinor_offDiagonal_neg_transpose
    (Subtype.val : associationExchangeIndices σ → ι ⊕ ι) A A⁻¹

end RelativeConicArcs.AMELU
