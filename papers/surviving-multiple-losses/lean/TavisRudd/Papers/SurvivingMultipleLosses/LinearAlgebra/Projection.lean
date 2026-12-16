import Mathlib.LinearAlgebra.Pi
import Mathlib.LinearAlgebra.Quotient.Basic

/-!
# Cancelling a prescribed family of blocks

The block index is independent of the supplied subspace. Even identical
purchases have independent coefficient coordinates. E i denotes the
coefficient space for all basis columns of purchase i.
-/

namespace TavisRudd.Papers.SurvivingMultipleLosses.Projection

variable {K I V : Type*} [Field K] [AddCommGroup V] [Module K V]
    {E : I → Type*} [∀ i, AddCommGroup (E i)] [∀ i, Module K (E i)]

/-- The concatenated column map, written as a sum of block contributions. -/
noncomputable def blockSum [Fintype I] (W : ∀ i, E i →ₗ[K] V) : (∀ i, E i) →ₗ[K] V :=
  ∑ i, (W i).comp (LinearMap.proj i)

/-- A vector is attainable after loss F when it has a coefficient
representation supported on the surviving indices. -/
def survives (W : (∀ i, E i) →ₗ[K] V) (F : Set I) : Prop :=
  ∀ v : V, ∃ x, W x = v ∧ ∀ i ∈ F, x i = 0

/-- Restrict a relation to every coordinate of each lost block. -/
def project (W : (∀ i, E i) →ₗ[K] V) (F : Set I) :
    LinearMap.ker W → ∀ i : F, E i.val := fun x i => x.val i.val

/-- Survivors span precisely when the kernel realizes every simultaneous
assignment on the lost coordinates. The original map must be onto. -/
theorem criterion (W : (∀ i, E i) →ₗ[K] V) (onto : Function.Surjective W)
    (F : Set I) : survives W F ↔ Function.Surjective (project W F) := by
  classical
  constructor
  · intro h y
    let x : ∀ i, E i := fun i => if hi : i ∈ F then y ⟨i,hi⟩ else 0
    obtain ⟨z,hz,hF⟩ := h (W x)
    have ker : x - z ∈ LinearMap.ker W := by
      rw [LinearMap.mem_ker, map_sub, hz, sub_self]
    refine ⟨⟨x-z,ker⟩, ?_⟩
    funext i
    change x i.val - z i.val = y i
    rw [hF _ i.property, sub_zero]
    simp [x, i.property]
  · intro h v
    obtain ⟨x,hx⟩ := onto v
    obtain ⟨z,hz⟩ := h (fun i => x i.val)
    refine ⟨x - z.val, ?_, ?_⟩
    · rw [map_sub, hx, LinearMap.mem_ker.mp z.property, sub_zero]
    · intro i hi
      exact sub_eq_zero.mpr (congrFun hz ⟨i,hi⟩).symm

end TavisRudd.Papers.SurvivingMultipleLosses.Projection
