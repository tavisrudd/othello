import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Squarefree

/-!
# Choosing the multiplier without evaluating the sign at 27

All signs take values in the integers. The local sign formula for
both orientations is a separate input to the counting argument.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FrickeSign

open ArithmeticFunction
open scoped ArithmeticFunction.Moebius

/-- The two allowable multipliers are r, a product of two distinct
primes, and a prime p strictly between r and 2r. -/
def primes (h r p : ℕ) : Prop :=
  0 < h ∧ p.Prime ∧ p ≡ 1 [MOD h] ∧ r < p ∧ p < 2*r ∧
    ∃ a b : ℕ, a.Prime ∧ b.Prime ∧ a ≠ b ∧ a ≡ 1 [MOD h] ∧ b ≡ 1 [MOD h] ∧ r = a*b

/-- The squarefree and congruence conditions on a sampled pair. -/
def sifted (h r p t y : ℕ) : Prop :=
  Squarefree t ∧ Squarefree y ∧ Nat.Coprime t y ∧
    t ≡ 1 [MOD h*r*p] ∧ y ≡ 1 [MOD h*r*p]

/-- The product multiplier has Möbius value one. -/
theorem product {h r p : ℕ} (pr : primes h r p) :
    0 < r ∧ r ≡ 1 [MOD h] ∧ Squarefree r ∧ μ r = 1 := by
  obtain ⟨_, _, _, _, _, a, b, ha, hb, ne, ra, rb, rfl⟩ := pr
  have cop := (Nat.coprime_primes ha hb).mpr ne
  refine ⟨Nat.mul_pos ha.pos hb.pos, by simpa using ra.mul rb,
    (Nat.squarefree_mul cop).mpr ⟨ha.squarefree,hb.squarefree⟩, ?_⟩
  rw [isMultiplicative_moebius.map_mul_of_coprime cop, moebius_apply_prime ha,
    moebius_apply_prime hb]
  decide

/-- Multipliers are prime to both entries by the progression condition. -/
theorem coprime {h r p t : ℕ} (ht : t ≡ 1 [MOD h*r*p]) :
    Nat.Coprime r t ∧ Nat.Coprime p t := by
  have k : Nat.Coprime t (h*r*p) := by simpa [Nat.Coprime] using ht.gcd_eq
  rw [Nat.coprime_mul_iff_right, Nat.coprime_mul_iff_right] at k
  exact ⟨k.1.2.symm, k.2.symm⟩

/-- Either multiplier gives the required coprimality, squarefreeness
and congruences modulo h. The prime p cannot divide t. -/
theorem valid {h r p t y m : ℕ} (pr : primes h r p) (sample : sifted h r p t y)
    (choice : m = r ∨ m = p) :
    ¬ p ∣ t ∧ Nat.Coprime (m*t) y ∧ Squarefree (m*t) ∧ Squarefree y ∧
    m*t ≡ 1 [MOD h] ∧ y ≡ 1 [MOD h] := by
  obtain ⟨st, sy, ty, ht, hy⟩ := sample
  obtain ⟨_, rh, sr, _⟩ := product pr
  have hp := pr.2.1
  have k : h ∣ h*r*p := dvd_mul_of_dvd_left (dvd_mul_right _ _) _
  have hm : Nat.Coprime m t ∧ Nat.Coprime m y ∧ Squarefree m ∧ m ≡ 1 [MOD h] := by
    rcases choice with e | e <;> subst m
    · exact ⟨(coprime ht).1, (coprime hy).1, sr, rh⟩
    · exact ⟨(coprime ht).2, (coprime hy).2, hp.squarefree, pr.2.2.1⟩
  exact ⟨fun d => (Nat.not_le.mpr hp.one_lt) (Nat.le_of_dvd Nat.one_pos ((ht.dvd_iff (dvd_mul_left _ _)).mp d)),
    Nat.coprime_mul_iff_left.mpr ⟨hm.2.1,ty⟩, (Nat.squarefree_mul hm.1).mpr ⟨hm.2.2.1,st⟩,
    sy, by simpa using hm.2.2.2.mul (ht.of_dvd k), hy.of_dvd k⟩

/-- The multiplier selected from the unknown sign w and the two input signs. -/
def multiplier (w : ℤ) (r p t y : ℕ) : ℕ := if w * μ t * μ y = 1 then r else p

/-- The two predicted signs are opposite. Exactly one multiplier gives
positive sign and the selection rule picks it. -/
theorem positive {h r p t y : ℕ} {w : ℤ} (pr : primes h r p)
    (sample : sifted h r p t y) (hw : w = 1 ∨ w = -1) :
    (w * μ (r*t) * μ y = 1 ↔ w * μ (p*t) * μ y ≠ 1) ∧
    w * μ (multiplier w r p t y * t) * μ y = 1 := by
  obtain ⟨st,sy,_,ht,_⟩ := sample
  have hr : μ (r*t) = μ t := by
    rw [isMultiplicative_moebius.map_mul_of_coprime (coprime ht).1, (product pr).2.2.2, one_mul]
  have hp : μ (p*t) = -μ t := by
    rw [isMultiplicative_moebius.map_mul_of_coprime (coprime ht).2, moebius_apply_prime pr.2.1,
      neg_one_mul]
  have a := moebius_ne_zero_iff_eq_or.mp (moebius_ne_zero_iff_squarefree.mpr st)
  have b := moebius_ne_zero_iff_eq_or.mp (moebius_ne_zero_iff_squarefree.mpr sy)
  have opp : w * μ (r*t) * μ y = 1 ↔ w * μ (p*t) * μ y ≠ 1 := by
    rw [hr,hp]
    rcases hw with h | h <;> rcases a with i | i <;> rcases b with j | j <;>
      rw [h,i,j] <;> decide
  refine ⟨opp, ?_⟩
  unfold multiplier
  split
  · rw [hr]; assumption
  · by_contra bad
    have k := opp.mpr bad
    rw [hr] at k
    contradiction

end TavisRudd.Papers.Sym5FanoFamily.FrickeSign
