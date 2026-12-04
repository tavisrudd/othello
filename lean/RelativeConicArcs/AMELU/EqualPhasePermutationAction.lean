import RelativeConicArcs.AMELU.SystematicCodeFieldTwist
import RelativeConicArcs.AMELU.DiagonalIsoduality

/-!
# Local permutation matrices and equal-phase code states

A permutation of each local basis defines a product of unitary matrices.
Its amplitude action pulls back labels by the inverse permutations. When
that label map carries one code support onto another, the corresponding
normalized equal-phase states agree exactly, with phase one.
-/

namespace RelativeConicArcs.AMELU

open scoped BigOperators ComplexConjugate

variable {m : ℕ} {K : Type*} [Field K] [Fintype K] [DecidableEq K]

/-- The matrix of a basis permutation, with rows indexed by outputs. -/
def localPermutationMatrix (σ : Equiv.Perm K) : LocalMatrix K :=
  fun y x => if y = σ x then 1 else 0

omit [Field K] in
/-- A basis permutation matrix has orthonormal columns. -/
theorem localPermutationMatrix_isUnitary (σ : Equiv.Perm K) :
    IsUnitaryMatrix (localPermutationMatrix σ) := by
  classical
  intro x y
  by_cases h : x = y
  · subst y
    simp [localPermutationMatrix]
  · simp [localPermutationMatrix, h, Ne.symm h]

omit [Field K] in
/-- Product permutation matrices pull amplitudes back by the inverse local
permutations, independently at each coordinate. -/
theorem genericLocalAction_localPermutationMatrix
    (σ : GenericParty m → Equiv.Perm K) (ψ : GenericState m K) :
    genericLocalAction (fun i => localPermutationMatrix (σ i)) ψ =
      fun y => ψ (fun i => (σ i).symm (y i)) := by
  classical
  funext y
  let x₀ : GenericBasisLabel m K := fun i => (σ i).symm (y i)
  unfold genericLocalAction
  rw [Finset.sum_eq_single x₀]
  · simp [x₀, localPermutationMatrix]
  · intro x hx hne
    have hi : ∃ i, x i ≠ x₀ i := by
      by_contra h
      apply hne
      funext i
      simpa using not_exists.mp h i
    obtain ⟨i, hi⟩ := hi
    have hz : localPermutationMatrix (σ i) (y i) (x i) = 0 := by
      simp only [localPermutationMatrix, ite_eq_right_iff, one_ne_zero, imp_false]
      intro he
      apply hi
      apply (σ i).injective
      simpa [x₀] using he.symm
    rw [Finset.prod_eq_zero (Finset.mem_univ i) hz, zero_mul]
  · simp

/-- If inverse coordinate permutations identify code membership, their local
permutation matrices carry one equal-phase state to the other exactly. -/
theorem genericLocalAction_equalPhaseState_of_support
    (σ : GenericParty m → Equiv.Perm K)
    (C D : Submodule K (GenericBasisLabel m K))
    (h : ∀ y, (fun i => (σ i).symm (y i)) ∈ C ↔ y ∈ D) :
    genericLocalAction (fun i => localPermutationMatrix (σ i)) (genericEqualPhaseState C) =
      genericEqualPhaseState D := by
  rw [genericLocalAction_localPermutationMatrix]
  funext y
  simp only [genericEqualPhaseState]
  rw [propext (h y)]

/-- Applying the field automorphism to every local basis realizes its image
on an equal-phase code state. -/
theorem genericLocalAction_equalPhaseState_fieldTwist
    (τ : K ≃+* K) (C : Submodule K (GenericBasisLabel m K)) :
    genericLocalAction (fun _ => localPermutationMatrix τ.toEquiv) (genericEqualPhaseState C) =
      genericEqualPhaseState (fieldTwistCode τ C) := by
  apply genericLocalAction_equalPhaseState_of_support
  intro y
  exact (mem_fieldTwistCode_iff τ C y).symm

/-- Multiplication by a nonzero field element is a permutation of the field. -/
def nonzeroMulPermutation (a : K) (ha : a ≠ 0) : Equiv.Perm K where
  toFun := fun x => a * x
  invFun := fun x => a⁻¹ * x
  left_inv := by intro x; simp [ha]
  right_inv := by intro x; simp [ha]

/-- Local multiplication gates realize the actual diagonal image of a code
on its equal-phase state. -/
theorem genericLocalAction_equalPhaseState_diagonalScale
    (s : GenericBasisLabel m K) (hs : ∀ i, s i ≠ 0)
    (C : Submodule K (GenericBasisLabel m K)) :
    genericLocalAction (fun i => localPermutationMatrix (nonzeroMulPermutation (s i) (hs i)))
      (genericEqualPhaseState C) =
      genericEqualPhaseState (C.map (diagonalScaleLinearMap s)) := by
  apply genericLocalAction_equalPhaseState_of_support
  intro y
  constructor
  · intro hy
    refine ⟨_, hy, ?_⟩
    funext i
    simp [diagonalScaleLinearMap, diagonalScaleGenericLabel, nonzeroMulPermutation,
      hs i]
  · rintro ⟨x, hx, hxy⟩
    have heq : (fun i => (nonzeroMulPermutation (s i) (hs i)).symm (y i)) = x := by
      funext i
      have hi := congrFun hxy i
      change s i * x i = y i at hi
      simp [nonzeroMulPermutation, ← hi, hs i]
    simpa [heq] using hx

end RelativeConicArcs.AMELU
