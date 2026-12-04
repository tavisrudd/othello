import Mathlib.LinearAlgebra.Matrix.Rank
import RelativeConicArcs.AMELU.AssociationPrincipalMinor

/-!
# Rectangular ranks of a systematic MDS block

For a systematic generator `[1 | A]`, the nonvanishing of every maximal
minor implies that every square minor of `A` is nonzero. To obtain a given
minor, retain the identity columns outside the chosen rows and replace the
other identity columns with the chosen columns of `A`. The maximal minor
then equals the desired square minor with this ordering. Consequently every
rectangular restriction of `A` has the largest rank its dimensions permit.
-/

namespace RelativeConicArcs.AMELU

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [Field K]

/-- Every selection of as many distinct columns as rows has nonzero
determinant, in any chosen column order. -/
def HasNonzeroMaximalMinors (G : Matrix ι (ι ⊕ ι) K) : Prop :=
  ∀ c : ι ↪ ι ⊕ ι, (G.submatrix id c).det ≠ 0

/-- A square matrix is totally nonsingular when every square minor is
nonzero, for any ordered choices of distinct rows and distinct columns. -/
def TotallyNonsingular (A : Matrix ι ι K) : Prop :=
  ∀ (k : ℕ) (r c : Fin k ↪ ι), (A.submatrix r c).det ≠ 0

private theorem det_same_indexing {n : Type*} (d e : DecidableEq n) (f g : Fintype n)
    (M : Matrix n n K) : @Matrix.det n d f K _ M = @Matrix.det n e g K _ M := by
  cases Subsingleton.elim d e
  cases Subsingleton.elim f g
  rfl

/-- The block of a systematic generator with nonzero maximal minors is
totally nonsingular. -/
theorem totallyNonsingular_of_systematicMDS {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A)) : TotallyNonsingular A := by
  classical
  intro k r c
  let S : Set ι := Set.range r
  let e : Fin k ≃ S := Equiv.ofInjective r r.injective
  let f : ι ↪ ι ⊕ ι := (Equiv.Set.sumCompl S).symm.toEmbedding.trans
    (((e.symm.toEmbedding.trans c).sumMap (Function.Embedding.subtype (· ∉ S))).trans
      (Equiv.sumComm ι ι).toEmbedding)
  have onRows (j : Fin k) : f (r j) = Sum.inr (c j) := by
    have hj : r j ∈ S := ⟨j, rfl⟩
    change Sum.swap (Sum.map (c ∘ e.symm) Subtype.val ((Equiv.Set.sumCompl S).symm (r j))) = _
    rw [Equiv.Set.sumCompl_symm_apply_of_mem hj]
    change Sum.inr (c (e.symm ⟨r j, hj⟩)) = _
    rw [show (⟨r j, hj⟩ : S) = e j from rfl, e.symm_apply_apply]
  have offRows (j : ι) (hj : j ∉ S) : f j = Sum.inl j := by
    change Sum.swap (Sum.map (c ∘ e.symm) Subtype.val ((Equiv.Set.sumCompl S).symm j)) = _
    rw [Equiv.Set.sumCompl_symm_apply_of_notMem hj]
    rfl
  let N := (systematicGeneratorMatrix A).submatrix id f
  have select_eq : principalColumnSelection N S = N := by
    ext i j
    by_cases hj : j ∈ S
    · simp [principalColumnSelection, hj]
    · change (if j ∈ S then N i j else (1 : Matrix ι ι K) i j) = N i j
      rw [if_neg hj]
      change (1 : Matrix ι ι K) i j = systematicGeneratorMatrix A i (f j)
      rw [offRows j hj]
      simp [systematicGeneratorMatrix, Matrix.one_apply]
  have hsub :
      (N.submatrix (Subtype.val : S → ι) Subtype.val).submatrix e e = A.submatrix r c := by
    ext i j
    change systematicGeneratorMatrix A (r i) (f (r j)) = A (r i) (c j)
    rw [onRows]
    rfl
  have hdet := det_principalColumnSelection N S
  rw [select_eq] at hdet
  rw [← hsub, Matrix.det_submatrix_equiv_self e]
  intro hzero
  apply hA f
  change N.det = 0
  exact hdet.trans ((det_same_indexing _ _ _ _ _).trans hzero)

omit [Fintype ι] [DecidableEq ι] in
/-- A rectangular restriction of a totally nonsingular matrix has rank
equal to the smaller of its row and column counts. -/
theorem rank_submatrix_eq_min_of_totallyNonsingular {A : Matrix ι ι K}
    (hA : TotallyNonsingular A) {r c : Type*} [Fintype r] [Fintype c]
    (rows : r ↪ ι) (cols : c ↪ ι) :
    (A.submatrix rows cols).rank = min (Fintype.card r) (Fintype.card c) := by
  let k := min (Fintype.card r) (Fintype.card c)
  let M := A.submatrix rows cols
  apply le_antisymm (le_min M.rank_le_card_height M.rank_le_card_width)
  obtain ⟨r'⟩ : Nonempty (Fin k ↪ r) := by
    apply Function.Embedding.nonempty_of_card_le
    rw [Fintype.card_fin]
    exact min_le_left _ _
  obtain ⟨c'⟩ : Nonempty (Fin k ↪ c) := by
    apply Function.Embedding.nonempty_of_card_le
    rw [Fintype.card_fin]
    exact min_le_right _ _
  have hminor : (M.submatrix r' c').det ≠ 0 := hA k (r'.trans rows) (c'.trans cols)
  calc
    k = (M.submatrix r' c').rank := by
      simpa using (Matrix.rank_mul_eq_left_of_isUnit_det (M.submatrix r' c')
        (1 : Matrix (Fin k) (Fin k) K)
        (isUnit_iff_ne_zero.mpr hminor)).symm
    _ ≤ M.rank := M.rank_submatrix_le r' c'

end RelativeConicArcs.AMELU
