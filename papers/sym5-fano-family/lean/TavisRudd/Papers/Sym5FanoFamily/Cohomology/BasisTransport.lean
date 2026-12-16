import TavisRudd.Papers.Sym5FanoFamily.PaperFacing.Lift
import Mathlib.LinearAlgebra.Basis.Defs

/-!
# Joint attainment under a change of integral basis

A pair of cocycles in a basis extends linearly over the lattice.
On the kernel every linear map from the lattice to the coefficient
module is evaluation of that family at one group element.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.BasisTransport

open groupCohomology

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G] {T : Rep ℤ_[p] G}
  {N : Type*} [AddCommGroup N] [Module ℤ_[p] N]

/-- The linear family whose values on the original basis are b and c. -/
noncomputable def family (e : Module.Basis (Fin 2) ℤ_[p] N) (b c : cocycles₁ T) :
    N →ₗ[ℤ_[p]] cocycles₁ T :=
  e.constr ℤ_[p] ![b, c]

/-- At a single element of C the family can realize any linear map. -/
theorem realizes (e : Module.Basis (Fin 2) ℤ_[p] N) (b c : cocycles₁ T)
    (C : Subgroup G) (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (L : N →ₗ[ℤ_[p]] T) : ∃ g ∈ C, ∀ n, family e b c n g = L n := by
  obtain ⟨g, hg, hx, hy⟩ := hall (L (e 0)) (L (e 1))
  let F : N →ₗ[ℤ_[p]] T :=
    { toFun := fun n => family e b c n g
      map_add' := fun x y => by rw [map_add]; rfl
      map_smul' := fun r x => by rw [map_smul]; rfl }
  have he : F = L := by
    apply e.ext
    intro i
    change (family e b c (e i)) g = L (e i)
    rw [family, Module.Basis.constr_basis]
    fin_cases i
    · exact hx
    · exact hy
  exact ⟨g, hg, fun n => DFunLike.congr_fun he n⟩

/-- Joint attainment on C persists for every ordered basis of N. -/
theorem joint (e y : Module.Basis (Fin 2) ℤ_[p] N) (b c : cocycles₁ T)
    (C : Subgroup G) (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y) :
    ∀ u v : T, ∃ g ∈ C, family e b c (y 0) g = u ∧ family e b c (y 1) g = v := by
  intro u v
  obtain ⟨g, hg, he⟩ := realizes e b c C hall (y.constr ℤ_[p] ![u, v])
  exact ⟨g, hg, (he (y 0)).trans (y.constr_basis ℤ_[p] ![u, v] 0),
    (he (y 1)).trans (y.constr_basis ℤ_[p] ![u, v] 1)⟩

/-- The coefficients in the original basis give a continuous cocycle. -/
theorem continuous [TopologicalSpace G] [TopologicalSpace T]
    [ContinuousSMul ℤ_[p] T] [ContinuousAdd T]
    (e : Module.Basis (Fin 2) ℤ_[p] N) (b c : cocycles₁ T)
    (hb : Continuous b) (hc : Continuous c) (n : N) :
    Continuous (family e b c n) := by
  have h := congrArg (family e b c) (e.sum_repr n)
  rw [Fin.sum_univ_two, map_add, map_smul, map_smul, family,
    Module.Basis.constr_basis, Module.Basis.constr_basis] at h
  rw [family, ← h]
  exact ((continuous_const (y := e.repr n 0)).smul hb).add
    ((continuous_const (y := e.repr n 1)).smul hc)

end TavisRudd.Papers.Sym5FanoFamily.BasisTransport
