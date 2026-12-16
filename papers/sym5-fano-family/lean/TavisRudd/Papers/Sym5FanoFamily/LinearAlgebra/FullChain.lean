import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# A full chain of a nilpotent operator

Intersect the successive kernels with a subspace containing the
chain. Each step adds at least one dimension.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FullChain

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
  {N : Module.End K V} {v : V} {d : ℕ}

/-- A stable subspace on which some power kills a nonzero vector
contains a nonzero vector killed by the operator. -/
theorem descend (S : Submodule K V) (hS : ∀ x ∈ S, N x ∈ S)
    (hv : v ∈ S) (hne : v ≠ 0) (hz : (N ^ d) v = 0) :
    ∃ y ∈ S, y ≠ 0 ∧ N y = 0 := by
  induction d generalizing v with
  | zero => exact (hne hz).elim
  | succ d ih =>
    by_cases h : N v = 0
    · exact ⟨v, hv, hne, h⟩
    rw [pow_succ, Module.End.mul_apply] at hz
    exact ih (hS _ hv) h hz

variable [FiniteDimensional K V]

/-- Every step up to the length of the chain gives strict growth. -/
theorem grow (hne : (N ^ d) v ≠ 0) (hz : (N ^ (d + 1)) v = 0)
    (S : Submodule K V) (hs : ∀ j : ℕ, (N ^ j) v ∈ S)
    (i : ℕ) (hi : i ≤ d) :
    finrank K (S ⊓ LinearMap.ker (N ^ i) : Submodule K V) <
      finrank K (S ⊓ LinearMap.ker (N ^ (i + 1)) : Submodule K V) := by
  apply Submodule.finrank_lt_finrank_of_lt
  apply lt_of_le_not_ge
  · exact fun x hx => ⟨hx.1, Module.End.pow_map_zero_of_le (Nat.le_succ i) hx.2⟩
  intro h
  have hy : (N ^ (d - i)) v ∈ S ⊓ LinearMap.ker (N ^ (i + 1)) := by
    refine ⟨hs _, ?_⟩
    change (N ^ (i + 1)) ((N ^ (d - i)) v) = 0
    rw [← Module.End.mul_apply, ← pow_add,
      show i + 1 + (d - i) = d + 1 by omega]
    exact hz
  have bad : (N ^ i) ((N ^ (d - i)) v) = 0 := (h hy).2
  rw [← Module.End.mul_apply, ← pow_add, Nat.add_sub_of_le hi] at bad
  exact hne bad

/-- A chain of length dim V spans V. Moreover the kernel has
dimension one and the operator vanishes to the indicated power. -/
theorem ranks (hd : finrank K V = d + 1) (hne : (N ^ d) v ≠ 0)
    (hz : (N ^ (d + 1)) v = 0) :
    (∀ S : Submodule K V, (∀ j : ℕ, (N ^ j) v ∈ S) → S = ⊤) ∧
    finrank K (LinearMap.ker N) = 1 ∧ ∀ x, (N ^ (d + 1)) x = 0 := by
  have full (S : Submodule K V) (hs : ∀ j : ℕ, (N ^ j) v ∈ S) :
      S ⊓ LinearMap.ker (N ^ (d + 1)) = ⊤ := by
    have bound (i : ℕ) (hi : i ≤ d + 1) :
        i ≤ finrank K (S ⊓ LinearMap.ker (N ^ i) : Submodule K V) := by
      induction i with
      | zero => exact Nat.zero_le _
      | succ i ih => exact (ih (by omega)).trans_lt (grow hne hz S hs i (by omega))
    apply Submodule.eq_top_of_finrank_eq
    exact le_antisymm (Submodule.finrank_le _) (hd.le.trans (bound (d + 1) le_rfl))
  have htop := full ⊤ (fun _ => Submodule.mem_top)
  rw [top_inf_eq] at htop
  refine ⟨fun S hs => top_unique ((full S hs).ge.trans inf_le_left), ?_,
    fun x => LinearMap.mem_ker.mp (htop.ge (Submodule.mem_top : x ∈ (⊤ : Submodule K V)))⟩
  have hg (i : ℕ) (hi : i ≤ d) :
      finrank K (LinearMap.ker (N ^ i)) < finrank K (LinearMap.ker (N ^ (i + 1))) := by
    have h := grow hne hz ⊤ (fun _ => Submodule.mem_top) i hi
    rw [top_inf_eq, top_inf_eq] at h
    exact h
  have upper (i : ℕ) (hi : i ≤ d) :
      finrank K (LinearMap.ker (N ^ (i + 1))) ≥ finrank K (LinearMap.ker N) + i := by
    induction i with
    | zero => rw [Nat.zero_add, pow_one, Nat.add_zero]
    | succ i ih => exact (ih (by omega)).trans_lt (hg (i + 1) hi)
  have h₁ := hg 0 (Nat.zero_le _)
  rw [pow_one] at h₁
  have h₂ := (upper d le_rfl).trans (Submodule.finrank_le _)
  omega

end TavisRudd.Papers.Sym5FanoFamily.FullChain
