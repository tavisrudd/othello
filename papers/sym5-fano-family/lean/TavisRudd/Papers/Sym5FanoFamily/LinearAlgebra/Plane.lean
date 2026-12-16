import Mathlib.RingTheory.Localization.Module
import Mathlib.LinearAlgebra.Basis.Basic
import Mathlib.LinearAlgebra.FreeModule.Finite.Quotient
import Mathlib.Algebra.Category.ModuleCat.Basic
import Mathlib.NumberTheory.Padics.PadicIntegers

/-!
# A finite-index extension in a rational plane

All submodules sit in the same rational vector space. The basis
of the smaller lattice is transported through its inclusion into
the larger one. Uniqueness of rational coordinates turns a test
on coefficients into membership of the actual larger submodule.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Plane

open scoped ModuleCat.Algebra

variable {p : ℕ} [Fact p.Prime] {A : ModuleCat ℚ_[p]}
  {X : Fin 2 → A} {M : Submodule ℤ_[p] A}

/-- The given independent pair is a basis of its integral span
viewed as a submodule of M. -/
theorem initial (hi : LinearIndependent ℚ_[p] X)
    (h : Submodule.span ℤ_[p] (Set.range X) ≤ M) :
    ∃ E : Module.Basis (Fin 2) ℤ_[p] ((Submodule.span ℤ_[p] (Set.range X)).submoduleOf M),
      ∀ i, ((E i : M) : A) = X i := by
  have hi' := (LinearIndependent.iff_fractionRing ℤ_[p] ℚ_[p]).mpr hi
  refine ⟨(Module.Basis.span hi').map (Submodule.submoduleOfEquivOfLe h).symm, ?_⟩
  intro i
  rw [Module.Basis.map_apply]
  exact Module.Basis.coe_span_apply hi' i

/-- A finite quotient forces the extension into the original rational plane. -/
theorem contained (X : Fin 2 → A) (M : Submodule ℤ_[p] A)
    [Finite (M ⧸ (Submodule.span ℤ_[p] (Set.range X)).submoduleOf M)] :
    (M : Set A) ⊆ Submodule.span ℚ_[p] (Set.range X) := by
  let N := (Submodule.span ℤ_[p] (Set.range X)).submoduleOf M
  let s := Nat.card (M ⧸ N)
  have hs : (s : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr
    (Nat.card_ne_zero.mpr ⟨inferInstance, inferInstance⟩)
  let P := Submodule.span ℚ_[p] (Set.range X)
  have hle : Submodule.span ℤ_[p] (Set.range X) ≤ P.restrictScalars ℤ_[p] :=
    Submodule.span_le.mpr (fun _ hx => Submodule.subset_span hx)
  intro x hx
  have hm : s • x ∈ Submodule.span ℤ_[p] (Set.range X) :=
    AddSubgroup.nsmul_index_mem N.toAddSubgroup (⟨x, hx⟩ : M)
  have hp : (s : ℚ_[p]) • x ∈ P := by
    rw [Nat.cast_smul_eq_nsmul]
    exact hle hm
  change x ∈ P
  simpa only [inv_smul_smul₀ hs] using P.smul_mem (s : ℚ_[p])⁻¹ hp

/-- A basis y of the smaller lattice still spans the rational plane. -/
theorem expand (h : Submodule.span ℤ_[p] (Set.range X) ≤ M)
    (y : Module.Basis (Fin 2) ℤ_[p] ((Submodule.span ℤ_[p] (Set.range X)).submoduleOf M))
    {x : A} (hx : x ∈ Submodule.span ℚ_[p] (Set.range X)) :
    ∃ α β : ℚ_[p], α • ((y 0 : M) : A) + β • ((y 1 : M) : A) = x := by
  apply Submodule.mem_span_pair.mp
  suffices Submodule.span ℚ_[p] (Set.range X) ≤
      Submodule.span ℚ_[p] ({((y 0 : M) : A), ((y 1 : M) : A)} : Set A) from this hx
  apply Submodule.span_le.mpr
  rintro _ ⟨i, rfl⟩
  have hi : X i ∈ Submodule.span ℤ_[p] (Set.range X) := Submodule.subset_span ⟨i, rfl⟩
  let n : (Submodule.span ℤ_[p] (Set.range X)).submoduleOf M := ⟨⟨X i, h hi⟩, hi⟩
  have he := y.sum_repr n
  rw [Fin.sum_univ_two] at he
  exact Submodule.mem_span_pair.mpr ⟨(y.repr n 0 : ℚ_[p]), (y.repr n 1 : ℚ_[p]),
    congrArg (fun t => ((t : M) : A)) (congrArg Subtype.val he)⟩

/-- An element belongs to M exactly when its rational coefficients on
the integral basis w come from the coordinates of an element of M. -/
theorem mem_iff (w : Module.Basis (Fin 2) ℤ_[p] M) (r s : ℚ_[p]) :
    r • (w 0 : A) + s • (w 1 : A) ∈ M ↔
      ∃ m : M, (w.equivFun m 0 : ℚ_[p]) = r ∧ (w.equivFun m 1 : ℚ_[p]) = s := by
  have he (m : M) :
      (w.equivFun m 0 : ℚ_[p]) • (w 0 : A) + (w.equivFun m 1 : ℚ_[p]) • (w 1 : A) =
        (m : A) := by
    have hm := w.sum_repr m
    rw [Fin.sum_univ_two] at hm
    rw [Module.Basis.equivFun_apply]
    exact congrArg Subtype.val hm
  constructor
  · intro hm
    let m : M := ⟨_, hm⟩
    have hi := (LinearIndependent.iff_fractionRing ℤ_[p] ℚ_[p]).mp
      (w.linearIndependent.map' M.subtype (LinearMap.ker_eq_bot.mpr M.injective_subtype))
    have hu := (Fintype.linearIndependent_iffₛ.mp hi)
      (fun i => (w.equivFun m i : ℚ_[p])) ![r, s] (by
        rw [Fin.sum_univ_two, Fin.sum_univ_two]
        exact he m)
    exact ⟨m, hu 0, hu 1⟩
  · rintro ⟨m, rfl, rfl⟩
    rw [he]
    exact m.property

end TavisRudd.Papers.Sym5FanoFamily.Plane
