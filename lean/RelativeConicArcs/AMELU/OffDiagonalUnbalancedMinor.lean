import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Sum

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

/-- A principal minor of an off-diagonal block matrix vanishes when the
selected left and right indices have unequal cardinalities. -/
theorem offDiagonal_fromBlocks_principalMinor_eq_zero_of_unbalanced
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B : Matrix ι ι R) (T : Finset (ι ⊕ ι))
    (hcard : T.toLeft.card ≠ T.toRight.card) :
    ((Matrix.fromBlocks (0 : Matrix ι ι R) A B 0).submatrix
      (Subtype.val : T → ι ⊕ ι) Subtype.val).det = 0 := by
  classical
  let leftMap : T.toLeft → {x : T // x.1.isLeft} :=
    fun x => ⟨⟨Sum.inl x.1, Finset.mem_toLeft.mp x.2⟩, by simp⟩
  have leftBij : Function.Bijective leftMap := by
    constructor
    · intro a b h
      apply Subtype.ext
      exact Sum.inl.inj (congrArg (fun x => x.1.1) h)
    · intro ⟨⟨x, hx⟩, h⟩
      cases x with
      | inl i => exact ⟨⟨i, by simpa using hx⟩, by ext; rfl⟩
      | inr i => simp at h
  let rightMap : T.toRight → {x : T // x.1.isRight} :=
    fun x => ⟨⟨Sum.inr x.1, Finset.mem_toRight.mp x.2⟩, by simp⟩
  have rightBij : Function.Bijective rightMap := by
    constructor
    · intro a b h
      apply Subtype.ext
      exact Sum.inr.inj (congrArg (fun x => x.1.1) h)
    · intro ⟨⟨x, hx⟩, h⟩
      cases x with
      | inl i => simp at h
      | inr i => exact ⟨⟨i, by simpa using hx⟩, by ext; rfl⟩
  have leftCard : T.toLeft.card = Fintype.card {x : T // x.1.isLeft} := by
    exact (Fintype.card_coe _).symm.trans (Fintype.card_congr (Equiv.ofBijective leftMap leftBij))
  have rightCard : T.toRight.card = Fintype.card {x : T // x.1.isRight} := by
    exact (Fintype.card_coe _).symm.trans (Fintype.card_congr (Equiv.ofBijective rightMap rightBij))
  apply offDiagonal_principalMinor_eq_zero_of_unbalanced
  · intro i j
    rfl
  · intro i j
    rfl
  · simpa [leftCard, rightCard] using hcard

end RelativeConicArcs.AMELU
