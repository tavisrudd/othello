import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.FullChain
import Mathlib.RepresentationTheory.Irreducible

/-!
# Irreducibility from a chain and a return to its generator

A nonzero stable subspace meets the fixed line. Applying a second
group element then recovers the generator of the whole chain.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.ChainAction

open Module

variable {K V G : Type*} [Field K] [AddCommGroup V] [Module K V]
  [FiniteDimensional K V] [Group G]

/-- A single full chain and a return up to a nonzero scalar give
both the fixed-line witness and irreducibility. -/
theorem simple (ρ : Representation K G V) (u w : G)
    (N : Module.End K V) (hN : N = ρ u - 1) {d : ℕ} (hd : finrank K V = d + 1)
    (v : V) (hne : (N ^ d) v ≠ 0) (hz : (N ^ (d + 1)) v = 0)
    (c : K) (hc : c ≠ 0) (hw : ρ w ((N ^ d) v) = c • v) :
    Representation.IsIrreducible ρ ∧
      ∃ y : V, y ≠ 0 ∧ ρ u y = y ∧ ∀ x, ρ u x = x → ∃ a : K, x = a • y := by
  obtain ⟨full, dim, kill⟩ := FullChain.ranks hd hne hz
  have last : (N ^ d) v ∈ LinearMap.ker N := by
    rw [pow_succ', Module.End.mul_apply] at hz
    exact hz
  have line (x y : V) (hx : x ≠ 0) (hxk : x ∈ LinearMap.ker N)
      (hyk : y ∈ LinearMap.ker N) : ∃ a : K, y = a • x := by
    obtain ⟨a, ha⟩ := exists_smul_eq_of_finrank_eq_one dim
      (x := ⟨x, hxk⟩) (fun h => hx (congrArg Subtype.val h)) ⟨y, hyk⟩
    exact ⟨a, congrArg Subtype.val ha.symm⟩
  have fixed (x : V) : x ∈ LinearMap.ker N ↔ ρ u x = x := by
    rw [LinearMap.mem_ker, hN, LinearMap.sub_apply, Module.End.one_apply, sub_eq_zero]
  refine ⟨?_, _, hne, (fixed _).mp last, fun x h => line _ x hne last ((fixed x).mpr h)⟩
  letI : Nontrivial (Subrepresentation ρ) :=
    ⟨⊥, ⊤, fun h => hne (show (N ^ d) v ∈ (⊥ : Subrepresentation ρ).toSubmodule by
      rw [h]; exact Submodule.mem_top)⟩
  apply IsSimpleOrder.of_forall_eq_top
  intro S hS
  have stable (x) (hx : x ∈ S.toSubmodule) : N x ∈ S.toSubmodule := by
    rw [hN, LinearMap.sub_apply, Module.End.one_apply]
    exact S.toSubmodule.sub_mem (S.apply_mem_toSubmodule u hx) hx
  have hbot : S.toSubmodule ≠ ⊥ := fun h => hS (Subrepresentation.toSubmodule_injective h)
  obtain ⟨x, hx, hx0⟩ := S.toSubmodule.ne_bot_iff.mp hbot
  obtain ⟨y, hy, hy0, hyk⟩ := FullChain.descend _ stable hx hx0 (kill x)
  obtain ⟨a, ha⟩ := line y _ hy0 hyk last
  have hv : v ∈ S.toSubmodule := by
    have h := S.apply_mem_toSubmodule w (S.toSubmodule.smul_mem a hy)
    rw [← ha, hw] at h
    simpa [hc] using S.toSubmodule.smul_mem c⁻¹ h
  apply Subrepresentation.toSubmodule_injective
  apply full
  intro j
  induction j with
  | zero => exact hv
  | succ j ih =>
    rw [pow_succ', Module.End.mul_apply]
    exact stable _ ih

end TavisRudd.Papers.Sym5FanoFamily.ChainAction
