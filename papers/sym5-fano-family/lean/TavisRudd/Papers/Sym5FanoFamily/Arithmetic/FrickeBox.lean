import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FrickeRatio
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity

/-!
# The rectangular region used by the progression sieve
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FrickeBox

open FrickeRatio

/-- Real scale, with the two integer coordinates in different intervals. -/
def box (r : ℕ) (X : ℝ) (t y : ℕ) : Prop :=
  X ≤ t ∧ (t : ℝ) ≤ 2*X ∧ r*X ≤ y ∧ (y : ℝ) ≤ 2*r*X

/-- Either multiplier puts x/y in [1/2,4]. The same real height bound
holds after either orientation of the rational parameter is reduced. -/
theorem bounds {r p m t y : ℕ} {X : ℝ} (hr : 0 < r) (lo : r < p) (hi : p < 2*r)
    (choice : m = r ∨ m = p) (pos : 0 < X) (sample : box r X t y) :
    0 < m*t ∧ 0 < y ∧ (1:ℚ)/2 ≤ (↑(m*t) : ℚ)/y ∧ (↑(m*t) : ℚ)/y ≤ 4 ∧
    (height (point (m*t) y) : ℝ) ≤ 108*r*X ∧ (height (point y (m*t)) : ℝ) ≤ 108*r*X := by
  obtain ⟨a,b,c,d⟩ := sample
  have hr' : (0:ℝ) < r := by exact_mod_cast hr
  have ml : (r : ℝ) ≤ m := by exact_mod_cast (by omega : r ≤ m)
  have mh : (m : ℝ) ≤ 2*r := by exact_mod_cast (by omega : m ≤ 2*r)
  have low : (r:ℝ)*X ≤ ↑(m*t) := by
    rw [Nat.cast_mul]
    exact mul_le_mul ml a pos.le (by positivity)
  have high : (↑(m*t) : ℝ) ≤ 4*r*X := by
    rw [Nat.cast_mul]
    have h := mul_le_mul mh b (by positivity) (by positivity)
    linarith
  have rp := mul_pos hr' pos
  have hx : 0 < m*t := by exact_mod_cast rp.trans_le low
  have hy : 0 < y := by exact_mod_cast rp.trans_le c
  have ly : y ≤ 2*(m*t) := by exact_mod_cast (by linarith : (y:ℝ) ≤ 2*↑(m*t))
  have ux : m*t ≤ 4*y := by exact_mod_cast (by linarith : (↑(m*t):ℝ) ≤ 4*y)
  have hq : (0:ℚ) < y := by exact_mod_cast hy
  refine ⟨hx, hy, (div_le_div_iff₀ (by norm_num : (0:ℚ) < 2) hq).mpr ?_,
    (div_le_iff₀ hq).mpr ?_, ?_, ?_⟩
  · rw [one_mul, mul_comm]
    exact_mod_cast ly
  · exact_mod_cast ux
  · apply le_trans (Nat.cast_le.mpr (bound hx hy))
    rw [Nat.cast_max, Nat.cast_mul, Nat.cast_ofNat]
    exact max_le (by linarith) (by linarith)
  · apply le_trans (Nat.cast_le.mpr (bound hy hx))
    rw [Nat.cast_max, Nat.cast_mul, Nat.cast_ofNat]
    exact max_le (by linarith) (by linarith)

end TavisRudd.Papers.Sym5FanoFamily.FrickeBox
