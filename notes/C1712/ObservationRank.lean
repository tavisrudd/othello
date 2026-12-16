import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
A one-sided certificate requiring only lower bounds on the dimensions
of the two spaces of globally admissible rows.
-/

namespace ObservationRank

open Module

variable {K E F : Type*} [Field K] [AddCommGroup E] [AddCommGroup F]
  [Module K E] [Module K F] [FiniteDimensional K E] [FiniteDimensional K F]

theorem detect (H : E →ₗ[K] Module.Dual K F) (U : Submodule K E) (V : Submodule K F)
    (m n : ℕ) (hm : m ≤ finrank K U) (hn : n ≤ finrank K V)
    (hr : finrank K E - m + (finrank K F - n) < finrank K (LinearMap.range H)) :
    ∃ a ∈ U, ∃ b ∈ V, H a b ≠ 0 := by
  by_contra bad
  let G := H.comp U.subtype
  have bound : LinearMap.range G ≤ V.dualAnnihilator := by
    rintro _ ⟨a,rfl⟩
    apply (Submodule.mem_dualAnnihilator _).mpr
    intro b hb
    by_contra h
    exact bad ⟨a,a.property,b,hb,h⟩
  let i : LinearMap.ker G →ₗ[K] LinearMap.ker H :=
    (U.subtype.comp (LinearMap.ker G).subtype).codRestrict (LinearMap.ker H)
      (fun x => x.property)
  have inj : Function.Injective i := by
    intro x y h
    have e := congrArg (fun v : LinearMap.ker H => v.val) h
    exact Subtype.ext (Subtype.ext e)
  have hker := LinearMap.finrank_le_finrank_of_injective inj
  have him := Submodule.finrank_mono bound
  have hu := G.finrank_range_add_finrank_ker
  have hv := Subspace.finrank_add_finrank_dualAnnihilator_eq V
  have he := H.finrank_range_add_finrank_ker
  omega

end ObservationRank

#print axioms ObservationRank.detect
