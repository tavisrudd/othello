import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.RingTheory.Nakayama
import Mathlib.RingTheory.LocalRing.MaximalIdeal.Basic
import Mathlib.Topology.Algebra.Module.Basic

/-!
# Lifting a compact additive image over the p-adic integers

First use density of the ordinary integers to get closure under
p-adic scalars. Nakayama then applies to the ambient finitely generated module.
No module structure or commutativity is needed on the source group.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.IntegralImage

open IsLocalRing

variable {p : ℕ} [Fact p.Prime] {M : Type*} [AddCommGroup M]
  [Module ℤ_[p] M] [TopologicalSpace M] [ContinuousSMul ℤ_[p] M]

/-- A closed additive subgroup is stable under all p-adic scalars. -/
theorem smul_mem_of_closed (S : AddSubgroup M) (hc : IsClosed (S : Set M))
    (a : ℤ_[p]) {x : M} (hx : x ∈ S) : a • x ∈ S := by
  refine DenseRange.induction_on PadicInt.denseRange_intCast a ?_ ?_
  · exact hc.preimage (continuous_id.smul continuous_const)
  · intro n
    rw [Int.cast_smul_eq_zsmul]
    exact S.zsmul_mem hx n

/-- A closed additive subgroup meeting every coset modulo p in a
finitely generated p-adic module equals the entire module. -/
theorem full_of_mod [Module.Finite ℤ_[p] M] (S : AddSubgroup M)
    (hc : IsClosed (S : Set M))
    (hmod : ∀ x : M, ∃ y ∈ S, ∃ z : M, x - y = (p : ℤ_[p]) • z) :
    S = ⊤ := by
  let N : Submodule ℤ_[p] M :=
    { S.toAddSubmonoid with smul_mem' := fun a _ hx => smul_mem_of_closed S hc a hx }
  have hp : (p : ℤ_[p]) ∈ maximalIdeal ℤ_[p] := by
    rw [PadicInt.maximalIdeal_eq_span_p]
    exact Ideal.subset_span (Set.mem_singleton _)
  have cover : (⊤ : Submodule ℤ_[p] M) ≤ N ⊔ maximalIdeal ℤ_[p] • (⊤ : Submodule ℤ_[p] M) := by
    intro x _
    obtain ⟨y, hy, z, hz⟩ := hmod x
    exact Submodule.mem_sup.mpr ⟨y, hy, x - y, by
      rw [hz]
      exact Submodule.smul_mem_smul hp Submodule.mem_top, by rw [add_comm, sub_add_cancel]⟩
  have full : (⊤ : Submodule ℤ_[p] M) ≤ N :=
    Submodule.le_of_le_smul_of_le_jacobson_bot (Module.finite_def.mp inferInstance)
      (maximalIdeal_le_jacobson ⊥) cover
  exact top_unique fun _ _ => full Submodule.mem_top

/-- A continuous homomorphism from a compact group is onto as soon as
its image covers all residue classes in a finitely generated Hausdorff module. -/
theorem full_of_compact [Module.Finite ℤ_[p] M] [T2Space M]
    {D : Type*} [AddGroup D] [TopologicalSpace D] [CompactSpace D]
    (f : D →+ M) (hf : Continuous f)
    (hmod : ∀ x : M, ∃ n : D, ∃ z : M, x - f n = (p : ℤ_[p]) • z) :
    Function.Surjective f := by
  have hc : IsClosed (f.range : Set M) := (isCompact_range hf).isClosed
  have h : f.range = ⊤ := full_of_mod f.range hc fun x => by
    obtain ⟨n, z, hz⟩ := hmod x
    exact ⟨f n, ⟨n, rfl⟩, z, hz⟩
  intro x
  change x ∈ f.range
  rw [h]
  exact AddSubgroup.mem_top x

end TavisRudd.Papers.Sym5FanoFamily.IntegralImage
