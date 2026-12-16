import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Two neighboring weight layers

Only the masses at zero and one flips enter the argument. Equality
of total mass on a nonempty layer gives equality at every word if
both distributions are constant on that layer.
-/

open Finset

namespace TavisRudd.Papers.ChannelInformationProfiles.Layers

/-- Rounding up the reciprocal gives the length and a feasible reduced
flip rate. Randomizing the noise switch with probability d/δ realizes d. -/
theorem length_rate (δ : ℝ) (pos : 0 < δ) (small : δ < 1/2) :
    ∃ l : ℕ, l + 2 = ⌈1/δ⌉₊ ∧ 2*l + 1 = 2*⌈1/δ⌉₊ - 3 ∧
      0 < 1/((l : ℝ)+2) ∧ 1/((l : ℝ)+2) ≤ δ := by
  have h : 2 < ⌈1/δ⌉₊ := by
    rw [Nat.lt_ceil, lt_div_iff₀ pos]
    norm_num
    linarith
  let l := ⌈1/δ⌉₊ - 2
  have e : l + 2 = ⌈1/δ⌉₊ := by unfold l; omega
  refine ⟨l,e,by omega, by positivity, ?_⟩
  have le := Nat.le_ceil (1/δ)
  rw [← e, Nat.cast_add, Nat.cast_ofNat, div_le_iff₀ pos] at le
  rw [div_le_iff₀ (by positivity : 0 < (l : ℝ) + 2), mul_comm]
  exact le

/-- Binomial probabilities of zero and one successes among l+1
independent trials agree at rate 1/(l+2). -/
theorem zero_one (l : ℕ) (d : ℝ) (rate : d = 1/((l : ℝ)+2)) :
    (1-d)^(l+1) = ((l : ℝ)+1)*d*(1-d)^l := by
  have h : 1-d = ((l : ℝ)+1)*d := by
    rw [rate]
    field_simp
    ring
  rw [pow_succ, mul_comm, ← h]

/-- Uniformity on a layer and equality of its total masses imply
wordwise agreement there. No division by an empty layer is needed. -/
theorem word {W : Type*} (S : Finset W) (f g : W → ℝ)
    (hf : ∀ x ∈ S, ∀ y ∈ S, f x = f y)
    (hg : ∀ x ∈ S, ∀ y ∈ S, g x = g y)
    (eq : ∑ x ∈ S, f x = ∑ x ∈ S, g x) (x : W) (hx : x ∈ S) :
    f x = g x := by
  have a := sum_congr (show S = S from rfl) (fun y hy => hf y hy x hx)
  have b := sum_congr (show S = S from rfl) (fun y hy => hg y hy x hx)
  rw [a,b] at eq
  simp only [sum_const, nsmul_eq_mul] at eq
  have pos : 0 < S.card := card_pos.mpr ⟨x,hx⟩
  exact mul_left_cancel₀ (by positivity : (S.card : ℝ) ≠ 0) eq

end TavisRudd.Papers.ChannelInformationProfiles.Layers
