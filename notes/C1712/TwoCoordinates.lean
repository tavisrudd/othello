import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.Ring

/-!
Two local coordinates bound a module with a known split plane.
Divisibility in the coefficient ring is total. No minor of the
local evaluations on the known plane is assumed to be a unit.
-/
namespace TwoCoordinates

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

def Depends (f g : V →ₗ[R] R) (x y z : V) : Prop :=
  ∃ a b : R, f (x - a • y - b • z) = 0 ∧ g (x - a • y - b • z) = 0

theorem flip (f g : V →ₗ[R] R) (x y z : V)
    (h : Depends f g x y z) : Depends f g x z y := by
  obtain ⟨a,b,h⟩ := h
  exact ⟨b,a, by rw [sub_right_comm]; exact h⟩

theorem eliminate (f g : V →ₗ[R] R) (x y z : V) (a b c : R)
    (hy : f y = f x * a) (hz : f z = f x * b)
    (hc : g z - b*g x = (g y - a*g x)*c) :
    Depends f g z x y := by
  refine ⟨b-a*c,c,?_,?_⟩
  · simp only [map_sub, map_smul, smul_eq_mul, hy, hz]
    ring
  · simp only [map_sub, map_smul, smul_eq_mul]
    calc
      _ = g z - b*g x - (g y - a*g x)*c := by ring
      _ = 0 := sub_eq_zero.mpr hc

theorem pivot (total : ∀ a b : R, a ∣ b ∨ b ∣ a)
    (f g : V →ₗ[R] R) (x y z : V)
    (hy : f x ∣ f y) (hz : f x ∣ f z) :
    Depends f g y x z ∨ Depends f g z x y := by
  obtain ⟨a,ha⟩ := hy
  obtain ⟨b,hb⟩ := hz
  rcases total (g z - b*g x) (g y - a*g x) with ⟨c,hc⟩ | ⟨c,hc⟩
  · exact Or.inl (eliminate f g x z y b a c hb ha hc)
  · exact Or.inr (eliminate f g x y z a b c ha hb hc)

theorem three (total : ∀ a b : R, a ∣ b ∨ b ∣ a)
    (f g : V →ₗ[R] R) (x y z : V) :
    Depends f g x y z ∨ Depends f g y x z ∨ Depends f g z x y := by
  have last (h : f z ∣ f x) (k : f z ∣ f y) :
      Depends f g x y z ∨ Depends f g y x z ∨ Depends f g z x y := by
    rcases pivot total f g z x y h k with hx | hy
    · exact Or.inl (flip f g x z y hx)
    · exact Or.inr (Or.inl (flip f g y z x hy))
  rcases total (f x) (f y) with h | h
  · rcases total (f x) (f z) with k | k
    · exact Or.inr (pivot total f g x y z h k)
    · exact last k (dvd_trans k h)
  · rcases total (f y) (f z) with k | k
    · rcases pivot total f g y x z h k with hx | hz
      · exact Or.inl hx
      · exact Or.inr (Or.inr (flip f g z y x hz))
    · exact last (dvd_trans k h) k

theorem plane (total : ∀ a b : R, a ∣ b ∨ b ∣ a)
    (f g l m : V →ₗ[R] R) (r : R) (hr : r ≠ 0)
    (kill : ∀ t : V, f t = 0 → g t = 0 → r • t = 0)
    (x y z : V) (lx : l x = 1) (ly : l y = 0) (lz : l z = 0)
    (mx : m x = 0) (my : m y = 1) (mz : m z = 0) :
    r • z = 0 := by
  rcases three total f g x y z with ⟨a,b,h,k⟩ | ⟨a,b,h,k⟩ | ⟨a,b,h,k⟩
  · have e := congrArg l (kill _ h k)
    simp [lx,ly,lz,hr] at e
  · have e := congrArg m (kill _ h k)
    simp [mx,my,mz,hr] at e
  · have e := kill _ h k
    have u := congrArg l e
    have v := congrArg m e
    simp [lx,ly,lz] at u
    simp [mx,my,mz] at v
    simpa [smul_sub, smul_smul, u, v] using e

end TwoCoordinates

#print axioms TwoCoordinates.three
#print axioms TwoCoordinates.plane
