import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FrickeCount
import Mathlib.Data.Rat.Lemmas
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# Heights and recovery on the rational parameter line

The height is computed after cancellation. Recovery first divides
by 27 and uses the reduced positive fraction x/y.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FrickeRatio

open FrickeCount

/-- Parameter of the oriented pair (x,y). -/
def point (x y : ℕ) : ℚ := 27 * ((x : ℚ) / y)

/-- Maximum of the absolute reduced numerator and positive denominator. -/
def height (z : ℚ) : ℕ := max z.num.natAbs z.den

/-- Reversal exchanges the two positive integers before scaling by 27. -/
theorem exchange {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    reverse (point x y) = point y x := by
  have hx' : (x : ℚ) ≠ 0 := by exact_mod_cast hx.ne'
  have hy' : (y : ℚ) ≠ 0 := by exact_mod_cast hy.ne'
  unfold reverse point
  field_simp
  norm_num

/-- Cancellation can only decrease the height of the displayed fraction. -/
theorem bound {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    height (point x y) ≤ max (27*x) y := by
  have e : point x y = Rat.divInt ((27*x : ℕ) : ℤ) (y : ℤ) := by
    simp [Rat.divInt_eq_div, point, mul_div_assoc]
  have a : ((27*x : ℕ) : ℤ) ≠ 0 := by exact_mod_cast (Nat.mul_pos (by decide : 0 < 27) hx).ne'
  have b : (y : ℤ) ≠ 0 := by exact_mod_cast hy.ne'
  rw [e]
  unfold height
  apply max_le_max
  · simpa only [Int.natAbs_natCast] using Int.natAbs_le_of_dvd_ne_zero (Rat.num_dvd _ b) a
  · simpa using Int.natAbs_le_of_dvd_ne_zero (Rat.den_dvd ((27*x : ℕ) : ℤ) (y : ℤ)) b

/-- Equality of oriented parameters recovers the coprime numerator
and denominator before scaling, including possible cancellation at 3. -/
theorem reduced {x y u v : ℕ} (hy : 0 < y) (hv : 0 < v)
    (hxy : Nat.Coprime x y) (huv : Nat.Coprime u v) (eq : point x y = point u v) :
    x = u ∧ y = v := by
  unfold point at eq
  have h := mul_left_cancel₀ (by norm_num : (27 : ℚ) ≠ 0) eq
  have k := Rat.div_int_inj (a := (x : ℤ)) (b := (y : ℤ)) (c := (u : ℤ)) (d := (v : ℤ))
    (by exact_mod_cast hy) (by exact_mod_cast hv) (by simpa using hxy) (by simpa using huv) (by simpa using h)
  exact_mod_cast k

/-- The larger prime divides the numerator exactly in its own orientation. -/
theorem detects {r p t m : ℕ} (hr : 0 < r) (hp : p.Prime) (lt : r < p)
    (ht : ¬ p ∣ t) (choice : m = r ∨ m = p) : p ∣ m*t ↔ m = p := by
  rcases choice with e | e <;> subst m
  · have h : ¬ p ∣ r := fun d => (Nat.not_le.mpr lt) (Nat.le_of_dvd hr d)
    exact ⟨fun d => ((hp.dvd_mul.mp d).elim h ht).elim, fun e => (lt.ne e).elim⟩
  · simp

/-- Either choice of multiplier is recoverable from the parameter.
The choice may vary with the input. -/
theorem recover {r p t y u v m n : ℕ} (hr : 0 < r) (hp : p.Prime) (lt : r < p)
    (ht : ¬ p ∣ t) (hu : ¬ p ∣ u) (hm : m = r ∨ m = p) (hn : n = r ∨ n = p)
    (hy : 0 < y) (hv : 0 < v) (hxy : Nat.Coprime (m*t) y) (hxv : Nat.Coprime (n*u) v)
    (eq : point (m*t) y = point (n*u) v) : t = u ∧ y = v := by
  obtain ⟨e, ey⟩ := reduced hy hv hxy hxv eq
  have h : m = p ↔ n = p := by
    rw [← detects hr hp lt ht hm, ← detects hr hp lt hu hn, e]
  have em : m = n := by omega
  have pos : 0 < m := by omega
  rw [← em] at e
  exact ⟨Nat.eq_of_mul_eq_mul_left pos e, ey⟩

end TavisRudd.Papers.Sym5FanoFamily.FrickeRatio
