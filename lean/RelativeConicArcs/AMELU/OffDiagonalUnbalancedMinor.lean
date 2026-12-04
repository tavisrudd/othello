import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Fintype.Card

/-!
# Unbalanced minors of off-diagonal matrices

An off-diagonal matrix has zero entries within each of two complementary
index classes. Every principal minor containing unequal numbers of indices
from these classes vanishes. The proof works over every commutative ring.
-/

namespace RelativeConicArcs.AMELU

variable {α R : Type*} [Fintype α] [DecidableEq α] [CommRing R]

/-- If a square matrix vanishes within each of two complementary index
classes of different sizes, its determinant is zero. -/
theorem det_eq_zero_of_unbalanced_offDiagonal (M : Matrix α α R)
    (p : α → Prop) [DecidablePred p]
    (hzero : ∀ i j, (p i ↔ p j) → M i j = 0)
    (hcard : Fintype.card {i // p i} ≠ Fintype.card {i // ¬p i}) :
    M.det = 0 := by
  classical
  rw [Matrix.det_apply']
  apply Finset.sum_eq_zero
  intro σ _
  have hvanish : ∃ i, M (σ i) i = 0 := by
    by_contra h
    push Not at h
    have hflip (i : α) : p i ↔ ¬p (σ i) := by
      by_cases hi : p i <;> by_cases hs : p (σ i)
      all_goals simp_all
      all_goals exact (h i) (hzero _ _ (by simp_all))
    let e : {i // p i} ≃ {i // ¬p i} :=
      { toFun := fun i => ⟨σ i.1, (hflip i.1).mp i.2⟩
        invFun := fun j => ⟨σ.symm j.1, (hflip (σ.symm j.1)).mpr (by simpa using j.2)⟩
        left_inv := by intro i; ext; simp
        right_inv := by intro i; ext; simp }
    exact hcard (Fintype.card_congr e)
  obtain ⟨i, hi⟩ := hvanish
  have hp : (∏ j, M (σ j) j) = 0 :=
    Finset.prod_eq_zero (Finset.mem_univ i) hi
  rw [hp, mul_zero]

/-- For a principal submatrix of a matrix indexed by `ι ⊕ ι`, suppose both
diagonal blocks vanish. If the selected left and right index sets have
different cardinalities, the principal determinant is zero. -/
theorem offDiagonal_principalMinor_eq_zero_of_unbalanced
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix (ι ⊕ ι) (ι ⊕ ι) R) (T : Finset (ι ⊕ ι))
    (hleft : ∀ i j, M (Sum.inl i) (Sum.inl j) = 0)
    (hright : ∀ i j, M (Sum.inr i) (Sum.inr j) = 0)
    (hcard : Fintype.card {x : T // x.1.isLeft} ≠
      Fintype.card {x : T // x.1.isRight}) :
    (M.submatrix (Subtype.val : T → ι ⊕ ι) Subtype.val).det = 0 := by
  classical
  apply det_eq_zero_of_unbalanced_offDiagonal _ (fun x : T => x.1.isLeft)
  · intro ⟨i, hi⟩ ⟨j, hj⟩ h
    cases i <;> cases j <;> simp_all [Matrix.submatrix]
  · simpa using hcard

end RelativeConicArcs.AMELU
