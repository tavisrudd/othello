import RelativeConicArcs.AMELU.AssociationPrincipalMinor

/-!
# Row and column scaling of the systematic association coordinates

Each coordinate of the association of `[I | A]` is a signed product
of complementary maximal minors. Scaling the rows and columns of the
square block `A` multiplies every coordinate by the product of the row
and column factors, even when `A` is singular.
-/

namespace RelativeConicArcs.AMELU

open scoped BigOperators

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [Field K]

/-- If `B i j = l i * A i j * r j` and every row factor `l i` is nonzero,
each signed complementary-minor coordinate for `[I | B]` is the
corresponding coordinate for `[I | A]` times the product of all factors
`l i` and `r j`. No invertibility of the square blocks is required. -/
theorem systematicAssociationCoordinate_row_column_scaling
    (A B : Matrix ι ι K) (l r : ι → K) (hl : ∀ i, l i ≠ 0)
    (hB : ∀ i j, B i j = l i * A i j * r j) (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate B σ =
      ((∏ i, l i) * (∏ i, r i)) * systematicAssociationCoordinate A σ := by
  let d : ι ⊕ ι → K := Sum.elim (fun i => (l i)⁻¹) r
  have hentry (i : ι) (j : ι ⊕ ι) :
      systematicGeneratorMatrix B i j = l i * systematicGeneratorMatrix A i j * d j := by
    cases j with
    | inl j =>
      by_cases hij : i = j
      · subst j
        simp [systematicGeneratorMatrix, d, hl i]
      · simp [systematicGeneratorMatrix, d, hij]
    | inr j =>
      exact hB i j
  have hminor (c : ι → ι ⊕ ι) :
      ((systematicGeneratorMatrix B).submatrix id c).det =
        (∏ i, l i) * ((systematicGeneratorMatrix A).submatrix id c).det *
          (∏ j, d (c j)) := by
    have hmatrix :
        (systematicGeneratorMatrix B).submatrix id c =
          Matrix.diagonal l * (systematicGeneratorMatrix A).submatrix id c *
            Matrix.diagonal (d ∘ c) := by
      ext i j
      simp only [Matrix.submatrix_apply, Matrix.mul_diagonal, Matrix.diagonal_mul,
        id_eq, Function.comp_apply]
      exact hentry i (c j)
    simp only [hmatrix, Matrix.det_mul, Matrix.det_diagonal, Function.comp_apply]
  have hproducts :
      (∏ j, d ((σ ∘ Sum.inl) j)) * (∏ j, d ((σ ∘ Sum.inr) j)) =
        (∏ i, (l i)⁻¹) * (∏ j, r j) := by
    change (∏ j, (d ∘ σ) (Sum.inl j)) * (∏ j, (d ∘ σ) (Sum.inr j)) = _
    rw [← Fintype.prod_sum_type]
    calc
      _ = ∏ j, d j := Equiv.prod_comp (e := (σ : ι ⊕ ι ≃ ι ⊕ ι)) d
      _ = _ := Fintype.prod_sum_type d
  have hcancel : (∏ i, l i) * (∏ i, (l i)⁻¹) = 1 := by
    rw [← Finset.prod_mul_distrib]
    exact Finset.prod_eq_one (fun i _ => mul_inv_cancel₀ (hl i))
  simp only [systematicAssociationCoordinate, hminor]
  calc
    _ = ((∏ i, l i) *
        (∏ j, d ((σ ∘ Sum.inl) j)) * (∏ j, d ((σ ∘ Sum.inr) j))) *
        ((∏ i, l i) * ((Equiv.Perm.sign σ : K) *
          ((systematicGeneratorMatrix A).submatrix id (σ ∘ Sum.inl)).det *
          ((systematicGeneratorMatrix A).submatrix id (σ ∘ Sum.inr)).det)) := by ring
    _ = _ := by
      rw [mul_assoc (∏ i, l i), hproducts,
        ← mul_assoc (∏ i, l i) (∏ i, (l i)⁻¹), hcancel, one_mul]
      ring

end RelativeConicArcs.AMELU
