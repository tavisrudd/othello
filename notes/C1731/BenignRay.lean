import Mathlib.Algebra.Module.LinearMap.Basic

/-!
Two independent kernel vectors in the benign-ray argument.
Compatible indices need not form a complete graph. We only require
variation with one given index held fixed.  No arithmetic axiom here
asserts that such variation holds for any particular family of rays.
-/
namespace BenignRay

variable {I V R : Type*} [CommRing R] [AddCommGroup V] [Module R V]

theorem vanish (ok : I → I → Prop)
    (f g : I → V →ₗ[R] R) (u : I → V)
    (vary : ∀ i x, x ≠ (0 : V) → ∃ j, ok i j ∧ f j x ≠ 0)
    (independent : ∀ i x, x ≠ (0 : V) →
      ∃ j, ok i j ∧ f j = 0 ∧ g j x ≠ 0)
    (pair : ∀ i j, ok i j → f j (u i) + f i (u j) = 0)
    (pair' : ∀ i j, ok i j → g j (u i) + g i (u j) = 0) :
    ∀ i, u i = 0 := by
  classical
  have kill (i : I) (h : f i = 0) : u i = 0 := by
    by_contra hn
    obtain ⟨j, hij, hj⟩ := vary i (u i) hn
    exact hj (by simpa only [h, LinearMap.zero_apply, add_zero] using pair i j hij)
  intro i
  by_contra hn
  obtain ⟨j, hij, hz, hj⟩ := independent i (u i) hn
  exact hj (by simpa only [kill j hz, map_zero, add_zero] using pair' i j hij)

theorem fixed (ok : I → Prop) (f : I → V →ₗ[R] R) (w : V)
    (vary : ∀ x, x ≠ (0 : V) → ∃ j, ok j ∧ f j x ≠ 0)
    (pair : ∀ j, ok j → f j w = 0) : w = 0 := by
  classical
  by_contra hn
  obtain ⟨j, h, hj⟩ := vary w hn
  exact hj (pair j h)

end BenignRay
