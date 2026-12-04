import RelativeConicArcs.AMELU.AssociationPrincipalMinor

/-!
# Ordering and scale of complementary determinant coordinates

The sign of a column permutation and the signs of the two ordered maximal
minors cancel any reordering within either complementary family. Consequently
the signed product depends only on which columns belong to the first family.
For invertible systematic blocks the identity coordinate is nonzero, so
proportionality by a single nonzero scalar is equivalent to equality of the
normalized coordinates and hence to equality of all principal minors.
-/

namespace RelativeConicArcs.AMELU

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- For a rectangular matrix with twice as many columns as rows, permutations
listing the same first set of columns give the same signed product of
complementary maximal minors, for any order within either set. -/
theorem signedComplementaryMinorProduct_eq_of_sameColumns
    {R : Type*} [CommRing R] (G : Matrix ι (ι ⊕ ι) R)
    (σ τ : Equiv.Perm (ι ⊕ ι)) (h : ∀ j, (σ.symm j).isLeft = (τ.symm j).isLeft) :
    (Equiv.Perm.sign σ : R) * (G.submatrix id (σ ∘ Sum.inl)).det *
        (G.submatrix id (σ ∘ Sum.inr)).det =
      (Equiv.Perm.sign τ : R) * (G.submatrix id (τ ∘ Sum.inl)).det *
        (G.submatrix id (τ ∘ Sum.inr)).det := by
  rw [← det_splitColumnMatrix, ← det_splitColumnMatrix]
  apply congrArg Matrix.det
  ext i j
  have hj := h j
  cases hσ : σ.symm j <;> cases hτ : τ.symm j <;> cases i <;>
    simp_all [splitColumnMatrix]

/-- For two invertible systematic blocks over a field, the signed
complementary coordinate vectors differ by a common nonzero scalar exactly
when all principal minors of their associated off-diagonal matrices agree. -/
theorem systematicAssociation_proportional_iff_principalMinors_eq
    {K : Type*} [Field K] (A D : Matrix ι ι K) (hA : A.det ≠ 0) (hD : D.det ≠ 0) :
    (∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (ι ⊕ ι),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate D σ) ↔
    ∀ T : Finset (ι ⊕ ι),
      ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix (Subtype.val : T → ι ⊕ ι) Subtype.val).det =
      ((Matrix.fromBlocks 0 D D⁻¹ 0).submatrix (Subtype.val : T → ι ⊕ ι) Subtype.val).det := by
  rw [← normalizedSystematicAssociation_eq_iff_principalMinors_eq A D hA hD]
  constructor
  · rintro ⟨c, hc, h⟩ σ
    rw [h σ, h 1, mul_div_mul_left _ _ hc]
  · intro h
    refine ⟨A.det / D.det, div_ne_zero hA hD, ?_⟩
    intro σ
    have hσ := h σ
    simp only [systematicAssociationCoordinate_one] at hσ
    calc
      _ = systematicAssociationCoordinate A σ / A.det * A.det :=
        (div_mul_cancel₀ _ hA).symm
      _ = systematicAssociationCoordinate D σ / D.det * A.det := by rw [hσ]
      _ = _ := by simp only [div_eq_mul_inv]; ring

end RelativeConicArcs.AMELU
