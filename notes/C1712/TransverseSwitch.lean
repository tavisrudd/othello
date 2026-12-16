import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Ring

/-!
The local step that removes the visibility hypothesis at a raising place.
The two finite images may be defined by different conditions at old marks.
Only the inclusion, the two injections, orthogonality and sizes enter.
-/
namespace TransverseSwitch

variable {R : Type*} [CommRing R]

theorem local_switch [Fintype R] [Nontrivial R]
    {P Q : Type*} [Fintype P] [Fintype Q]
    (finite tame : P → R) (dualTame : Q → R)
    (hi : Function.Injective tame) (hj : Function.Injective dualTame)
    (sizes : Fintype.card P * Fintype.card Q = Fintype.card R * Fintype.card R)
    (isotropic : ∀ v, finite v * tame v + tame v * finite v = 0)
    (odd : ∀ x : R, x + x = 0 → x = 0) :
    ∃ v, tame v = 1 ∧ finite v = 0 := by
  have he : Fintype.card P = Fintype.card R := by
    apply Nat.le_antisymm (Fintype.card_le_of_injective tame hi)
    apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := R))
    rw [← sizes]
    exact Nat.mul_le_mul_left _ (Fintype.card_le_of_injective dualTame hj)
  obtain ⟨v,hv⟩ := ((Fintype.bijective_iff_injective_and_card tame).mpr ⟨hi,he⟩).2 1
  exact ⟨v,hv,odd _ (by simpa [hv] using isotropic v)⟩

/-- A nonzero singular scalar detects a unit without cancellation. -/
theorem unit_test (nil : ∀ x : R, ¬ IsUnit x → ∃ k : ℕ, x^k = 0)
    (s a u v : R) (hs : s ≠ 0) (hu : u*v = 1) (h : s*a = s*u) :
    IsUnit a := by
  have hstep : s*(a*v) = s := by rw [← mul_assoc,h,mul_assoc,hu,mul_one]
  by_contra ha
  obtain ⟨k,hk⟩ := nil a ha
  have it (n : ℕ) : s*(a*v)^n = s := by
    induction n with
    | zero => rw [pow_zero,mul_one]
    | succ i ih => rw [pow_succ,← mul_assoc,ih,hstep]
  have e := it k
  rw [mul_pow,hk,zero_mul,mul_zero] at e
  exact hs e.symm

variable {V : Type*} [AddCommGroup V] [Module R V]

/-- The corrected class is finite at the old places and zero at w.
Testing only the corrected class suffices to kill the original one. -/
theorem recover (atW tame : V →ₗ[R] R) (e y : V) (r v : R)
    (he : tame e = 1) (hy : tame y = 0) (hw : v * atW e = 1)
    (kill : ∀ z : V, atW z = 0 → r • z = 0) :
    r • y = 0 := by
  let a := atW y * v
  have h0 : atW (y - a • e) = 0 := by
    rw [map_sub,map_smul,smul_eq_mul]
    dsimp [a]
    rw [mul_assoc,hw,mul_one,sub_self]
  have h := kill _ h0
  have hz := congrArg tame h
  simp [he,hy] at hz
  simpa [smul_sub,smul_smul,hz] using h

end TransverseSwitch

#print axioms TransverseSwitch.local_switch
#print axioms TransverseSwitch.unit_test
#print axioms TransverseSwitch.recover
