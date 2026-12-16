import TavisRudd.Papers.Sym5FanoFamily.Cohomology.GlobalClasses
import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.Multiplier
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/-!
# Testing global classes on the full kernel

A rational coboundary vanishes on each group element fixing the
lattice. Thus the joint image lets us read off the two coefficients
separately, both for relations and for integral classes.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.KernelTest

open groupCohomology GlobalClasses

variable {p : ℕ} [Fact p.Prime] {G : Type} [Group G]
  {T : Rep ℤ_[p] G} {V : Rep ℚ_[p] G}
  {j : T →+ V}

/-- Equal rational classes have equal values on the full linear kernel. -/
theorem agree (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (heq : ∀ g x, j (T.ρ g x) = V.ρ g (j x)) {s t : cocycles₁ V}
    (h : H1π V s = H1π V t) {g : G} (hg : ∀ x : T, T.ρ g x = x) :
    s g = t g := by
  obtain ⟨w, hw⟩ := (H1π_eq_iff _ _).mp h
  have hv := congrFun hw g
  change V.ρ g w - w = s g - t g at hv
  rw [Denominators.fixed_fraction j heq hspan hg, sub_self] at hv
  exact sub_eq_zero.mp hv.symm

variable (C : Subgroup G) (b c : cocycles₁ T)

/-- The two rational classes are independent, detected at the two
coordinate vectors in the joint image. -/
theorem independent (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    (x : T) (hx : x ≠ 0) :
    LinearIndependent ℚ_[p] ![rationalClass j hj b, rationalClass j hj c] := by
  have hne : j x ≠ 0 := fun h => hx (hinj (h.trans (map_zero j).symm))
  apply linearIndependent_fin2.mpr
  constructor
  · intro h
    change H1π V (includeCocycle j hj c) = 0 at h
    obtain ⟨g, hg, -, hc⟩ := hall 0 x
    have he := agree hspan hj (t := 0) (h.trans (map_zero (H1π V).hom).symm) (hC g hg)
    change j (c g) = 0 at he
    exact hne (hc ▸ he)
  · intro a h
    change a • H1π V (includeCocycle j hj c) = H1π V (includeCocycle j hj b) at h
    rw [← map_smul] at h
    obtain ⟨g, hg, hb, hc⟩ := hall x 0
    have he := agree hspan hj h (hC g hg)
    change a • j (c g) = j (b g) at he
    rw [hb, hc, map_zero, smul_zero] at he
    exact hne he.symm

/-- If a rational combination has an integral cohomology class, both
coefficients preserve the lattice and therefore have norm at most one. -/
theorem necessary [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]
    {n : ℕ} (hr : Module.finrank ℤ_[p] T = n + 1)
    (j : T →+ V) (hj : ∀ g x, j (T.ρ g x) = V.ρ g (j x))
    (hinj : Function.Injective j)
    (hlin : ∀ (r : ℤ_[p]) (x : T), j (r • x) = (r : ℚ_[p]) • j x)
    (hspan : ∀ w : V, ∃ m : ℕ, ∃ x : T, (p : ℚ_[p]) ^ m • w = j x)
    (hC : ∀ g ∈ C, ∀ x : T, T.ρ g x = x)
    (hall : ∀ x y : T, ∃ g ∈ C, b g = x ∧ c g = y)
    {α β : ℚ_[p]}
    (h : α • rationalClass j hj b + β • rationalClass j hj c ∈ (onH1 j hj).range) :
    ‖α‖ ≤ 1 ∧ ‖β‖ ≤ 1 := by
  obtain ⟨u, hu⟩ := (mem_range j hj _).mp h
  unfold rationalClass at hu
  rw [← map_smul, ← map_smul, ← map_add] at hu
  have test (x y : T) : α • j x + β • j y ∈ j.range := by
    obtain ⟨g, hg, hb, hc⟩ := hall x y
    have he := agree hspan hj hu (hC g hg)
    change α • j (b g) + β • j (c g) = j (u g) at he
    rw [hb, hc] at he
    exact ⟨u g, he.symm⟩
  constructor
  · apply Multiplier.norm_le_one hr j hinj hlin
    intro x
    simpa only [map_zero, smul_zero, add_zero] using test x 0
  · apply Multiplier.norm_le_one hr j hinj hlin
    intro y
    simpa only [map_zero, smul_zero, zero_add] using test 0 y

end TavisRudd.Papers.Sym5FanoFamily.KernelTest
