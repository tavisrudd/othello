import RelativeConicArcs.AMELU.DiagonalIsoduality

/-!
# Diagonal and field-automorphism orbits of systematic matrices

A full-entry-support matrix over a field represents the nonsystematic block
of a systematic generator array. Scaling the code coordinates scales the
rows and columns of this block independently. Fixing one row and one column
gives a cross-ratio matrix invariant under these scalings. The cross-ratio
matrix commutes with field automorphisms, so its field-automorphism orbit
characterizes the combined action on systematic blocks.
-/

namespace RelativeConicArcs.AMELU

variable {F I J : Type*} [Field F]

/-- Cross-ratio normalization with distinguished row `i₀` and column `j₀`.
For a matrix with no zero entries, these two margins normalize to ones. -/
def systematicCrossRatios (i₀ : I) (j₀ : J) (A : Matrix I J F) : Matrix I J F :=
  fun i j => A i j * A i₀ j₀ / (A i j₀ * A i₀ j)

/-- Applying a field automorphism entrywise commutes with cross-ratio normalization. -/
theorem systematicCrossRatios_map (i₀ : I) (j₀ : J)
    (σ : F ≃+* F) (A : Matrix I J F) :
    systematicCrossRatios i₀ j₀ (A.map σ) = (systematicCrossRatios i₀ j₀ A).map σ := by
  ext i j
  simp [systematicCrossRatios, map_mul, map_div₀]

/-- Two matrices with nonzero entries have equal cross-ratio matrices exactly
when one is obtained from the other by invertible row and column scalings. -/
theorem systematicCrossRatios_eq_iff (i₀ : I) (j₀ : J)
    {A B : Matrix I J F} (hA : ∀ i j, A i j ≠ 0) (hB : ∀ i j, B i j ≠ 0) :
    systematicCrossRatios i₀ j₀ A = systematicCrossRatios i₀ j₀ B ↔
      ∃ (r : I → F) (c : J → F), (∀ i, r i ≠ 0) ∧ (∀ j, c j ≠ 0) ∧
        ∀ i j, B i j = r i * A i j * c j := by
  constructor
  · intro h
    refine ⟨fun i => B i j₀ / A i j₀,
      fun j => B i₀ j * A i₀ j₀ / (A i₀ j * B i₀ j₀),
      fun i => div_ne_zero (hB i j₀) (hA i j₀),
      fun j => div_ne_zero (mul_ne_zero (hB i₀ j) (hA i₀ j₀))
        (mul_ne_zero (hA i₀ j) (hB i₀ j₀)), ?_⟩
    intro i j
    have hij := congrArg (fun M : Matrix I J F => M i j) h
    change A i j * A i₀ j₀ / (A i j₀ * A i₀ j) =
      B i j * B i₀ j₀ / (B i j₀ * B i₀ j) at hij
    field_simp [hA, hB] at hij ⊢
    linear_combination -hij
  · rintro ⟨r, c, hr, hc, h⟩
    ext i j
    simp only [systematicCrossRatios, h]
    field_simp [hA, hr, hc]

/-- A fixed field automorphism followed by invertible row and column scalings
takes `A` to `B` exactly when it takes the normalized block of `A` to that of `B`. -/
theorem systematicCrossRatios_map_eq_iff (i₀ : I) (j₀ : J) (σ : F ≃+* F)
    {A B : Matrix I J F} (hA : ∀ i j, A i j ≠ 0) (hB : ∀ i j, B i j ≠ 0) :
    (systematicCrossRatios i₀ j₀ A).map σ = systematicCrossRatios i₀ j₀ B ↔
      ∃ (r : I → F) (c : J → F), (∀ i, r i ≠ 0) ∧ (∀ j, c j ≠ 0) ∧
        ∀ i j, B i j = r i * σ (A i j) * c j := by
  rw [← systematicCrossRatios_map]
  exact systematicCrossRatios_eq_iff i₀ j₀
    (A := A.map σ) (fun i j => fun h => hA i j (σ.injective (h.trans (map_zero σ).symm))) hB

/-- On any principal index family, a common field automorphism and invertible
diagonal similarity transport the determinant by that same automorphism. The
index map can in particular be the inclusion of a subset of matrix indices. -/
theorem principalMinor_eq_map_of_entrywise_diagonal_similarity
    {N S : Type*} [Fintype S] [DecidableEq S]
    (ι : S → N) (σ : F ≃+* F) {A B : Matrix N N F}
    {d : N → F} (hd : ∀ i, d i ≠ 0)
    (h : ∀ i j, B i j = d i * σ (A i j) / d j) :
    (B.submatrix ι ι).det = σ ((A.submatrix ι ι).det) := by
  classical
  let E : Matrix S S F := (A.submatrix ι ι).map σ
  let e : S → F := fun i => d (ι i)
  have hmatrix : B.submatrix ι ι =
      Matrix.diagonal e * E * Matrix.diagonal (fun i => (e i)⁻¹) := by
    ext i j
    simpa [E, e, div_eq_mul_inv] using h (ι i) (ι j)
  have hprod : (∏ i, e i) * (∏ i : S, (e i)⁻¹) = 1 := by
    rw [← Finset.prod_mul_distrib]
    exact Finset.prod_eq_one (fun i _ => mul_inv_cancel₀ (hd (ι i)))
  rw [hmatrix, Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal, Matrix.det_diagonal,
    mul_right_comm, hprod, one_mul]
  exact (σ.map_det (A.submatrix ι ι)).symm

/-- Transposition preserves every principal minor, so the same field-automorphism
orbit is obtained if the diagonal similarity is to the transposed matrix. -/
theorem principalMinor_eq_map_of_entrywise_transpose_diagonal_similarity
    {N S : Type*} [Fintype S] [DecidableEq S]
    (ι : S → N) (σ : F ≃+* F) {A B : Matrix N N F}
    {d : N → F} (hd : ∀ i, d i ≠ 0)
    (h : ∀ i j, B i j = d i * σ (A j i) / d j) :
    (B.submatrix ι ι).det = σ ((A.submatrix ι ι).det) := by
  have hminor := principalMinor_eq_map_of_entrywise_diagonal_similarity
    (A := A.transpose) ι σ hd h
  change (B.submatrix ι ι).det = σ ((A.submatrix ι ι).transpose.det) at hminor
  simpa only [Matrix.det_transpose] using hminor

/-- Interchanging the off-diagonal blocks and taking their negative
transposes preserves every principal minor. In the systematic association
matrix the blocks are a generator block and its inverse, and this operation
implements replacement of the code by its dual in the same coordinate order. -/
theorem principalMinor_offDiagonal_neg_transpose
    {S : Type*} [Fintype S] [DecidableEq S]
    (ι : S → I ⊕ J) (A : Matrix I J F) (X : Matrix J I F) :
    ((Matrix.fromBlocks 0 (-X.transpose) (-A.transpose) 0).submatrix ι ι).det =
      ((Matrix.fromBlocks 0 A X 0).submatrix ι ι).det := by
  let d : I ⊕ J → F := Sum.elim (fun _ => 1) (fun _ => -1)
  have hd (i : I ⊕ J) : d i ≠ 0 := by cases i <;> simp [d]
  apply principalMinor_eq_map_of_entrywise_transpose_diagonal_similarity
    ι (RingEquiv.refl F) hd
  intro i j
  cases i <;> cases j <;> simp [d, div_eq_mul_inv]

end RelativeConicArcs.AMELU
