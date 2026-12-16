import Mathlib.Algebra.Module.LinearMap.Basic

/-!
The ordinary class lies on each normalized line in the kernel of w.
The conclusion bounds the quotient even when w has nonunit content.
-/
namespace OrdinaryLine

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

def Pinned (w l : V →ₗ[R] R) (b : V) : Prop :=
  ∀ u : V, w u = 0 → l u = 1 → ∃ a : R, b = a • u

theorem line {w l : V →ₗ[R] R} {b : V} (H : Pinned w l b)
    (u : V) (wu : w u = 0) (lu : l u = 1) : b = l b • u := by
  obtain ⟨a, h⟩ := H u wu lu
  rw [h, map_smul, lu, smul_eq_mul, mul_one]

theorem kills {w l : V →ₗ[R] R} {b : V} (H : Pinned w l b)
    (u : V) (wu : w u = 0) (lu : l u = 1)
    (h : V) (wh : w h = 0) (lh : l h = 0) : l b • h = 0 := by
  have he := (line H u wu lu).symm.trans
    (line H (u + h) (by rw [map_add, wu, wh, zero_add])
      (by rw [map_add, lu, lh, add_zero]))
  rw [smul_add] at he
  exact (add_left_cancel ((add_zero _).trans he)).symm

theorem content {w l : V →ₗ[R] R} {b : V} (H : Pinned w l b)
    (u v : V) (wu : w u = 0) (lu : l u = 1) (lv : l v = 0)
    (m : V →ₗ[R] R) (mv : m v = 1)
    (dual : ∀ a r : R, (∀ t : R, t * a = 0 → t * r = 0) → a ∣ r) :
    ∃ c : R, b = (w v * c) • u := by
  have hh : w v ∣ l b := by
    apply dual
    intro t ht
    have e := congrArg m (kills H u wu lu (t • v)
      (by rw [map_smul, smul_eq_mul, ht])
      (by rw [map_smul, lv, smul_zero]))
    simpa [mv, smul_eq_mul, mul_comm] using e
  obtain ⟨c,hc⟩ := hh
  exact ⟨c, (line H u wu lu).trans (by rw [hc])⟩

theorem quotient {w l : V →ₗ[R] R} {b : V} (H : Pinned w l b)
    (total : ∀ a c : R, a ∣ c ∨ c ∣ a)
    (u v : V) (wu : w u = 0) (lu : l u = 1) (lv : l v = 0)
    (m : V →ₗ[R] R) (mv : m v = 1) (hb : b ≠ 0)
    (z : V) (lz : l z = 0) (mz : m z = 0) :
    w v ∣ w z ∧ l b • z = 0 := by
  have hr : l b ≠ 0 := by
    intro h
    apply hb
    exact (line H u wu lu).trans (by rw [h, zero_smul])
  rcases total (w v) (w z) with ⟨a, ha⟩ | ⟨a, ha⟩
  · have e := kills H u wu lu (z - a • v)
      (by rw [map_sub, map_smul, smul_eq_mul, ha, mul_comm, sub_self])
      (by rw [map_sub, map_smul, lz, lv, smul_zero, sub_self])
    have f := congrArg m e
    rw [map_smul, map_sub, map_smul, mv, mz, map_zero, smul_sub,
      smul_zero, smul_smul, smul_eq_mul, mul_one, zero_sub, neg_eq_zero] at f
    refine ⟨⟨a,ha⟩, ?_⟩
    simpa [smul_sub, smul_smul, f] using e
  · have e := kills H u wu lu (v - a • z)
      (by rw [map_sub, map_smul, smul_eq_mul, ha, mul_comm, sub_self])
      (by rw [map_sub, map_smul, lz, lv, smul_zero, sub_self])
    have f := congrArg m e
    simp [mv, mz, hr] at f

end OrdinaryLine

#print axioms OrdinaryLine.line
#print axioms OrdinaryLine.content
#print axioms OrdinaryLine.quotient
