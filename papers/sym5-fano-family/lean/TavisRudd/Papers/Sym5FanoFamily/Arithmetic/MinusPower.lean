import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

/-!
# Lifting matrix congruences by powering

The linear term gains one factor of p at the p-th power. The
quadratic remainder already has two factors of the starting modulus.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.MinusPower

variable {p : ℕ} [Fact p.Prime]

/-- Matrices in a basis of the full Tate module. -/
abbrev Tate (p : ℕ) [Fact p.Prime] := Matrix (Fin 2) (Fin 2) ℤ_[p]

/-- Entrywise reduction modulo p. -/
noncomputable def reduce (X : Tate p) : Matrix (Fin 2) (Fin 2) (ZMod p) :=
  PadicInt.toZMod.mapMatrix X

/-- Convert the residual hypothesis to an integral first-order expansion. -/
theorem initial {X : Tate p} (h : reduce X = -1) :
    ∃ A : Tate p, -X = 1 + (p : ℤ_[p]) • A := by
  have hz : reduce (-X - 1) = 0 := by
    unfold reduce at *
    rw [map_sub, map_neg, map_one, h, neg_neg, sub_self]
  have hd (i j : Fin 2) : (p : ℤ_[p]) ∣ (-X - 1) i j := by
    rw [← Ideal.mem_span_singleton, ← PadicInt.maximalIdeal_eq_span_p,
      ← PadicInt.ker_toZMod, RingHom.mem_ker]
    exact congrArg (fun Y => Y i j) hz
  choose a ha using hd
  refine ⟨Matrix.of a, ?_⟩
  rw [add_comm, ← sub_eq_iff_eq_add]
  exact Matrix.ext fun i j => ha i j

/-- Gain a digit without commuting matrix factors. -/
theorem step (k : ℕ) (F A : Tate p) (h : F = 1 + (p : ℤ_[p]) ^ (k + 1) • A) :
    ∃ B : Tate p, F ^ p = 1 + (p : ℤ_[p]) ^ (k + 1 + 1) • B := by
  let P := (p : ℤ_[p]) ^ (k + 1)
  have expand (j : ℕ) : ∃ B : Tate p,
      F ^ j = 1 + ((j : ℤ_[p]) * P) • A + ((p : ℤ_[p]) * P) • B := by
    induction j with
    | zero => exact ⟨0, by simp⟩
    | succ j ih =>
      obtain ⟨B, hb⟩ := ih
      refine ⟨B * F + ((j : ℤ_[p]) * (p : ℤ_[p]) ^ k) • (A * A), ?_⟩
      have coeff : ((j : ℤ_[p]) * P) * P =
          ((p : ℤ_[p]) * P) * ((j : ℤ_[p]) * (p : ℤ_[p]) ^ k) := by
        unfold P
        ring
      rw [pow_succ, hb, add_mul, add_mul, one_mul, smul_mul_assoc, smul_mul_assoc,
        show A * F = A + P • (A * A) by rw [h, mul_add, mul_one, mul_smul_comm],
        smul_add, smul_smul, coeff, Nat.cast_succ, add_mul, one_mul, add_smul,
        smul_add, smul_smul, h]
      unfold P
      abel
  obtain ⟨B, hb⟩ := expand p
  exact ⟨A + B, by rw [hb, pow_succ' _ (k + 1), smul_add, add_assoc]⟩

/-- Oddness preserves the sign at every depth, including depth one. -/
theorem powers (hp : 2 < p) {X : Tate p} (h : reduce X = -1) (n : ℕ) :
    ∃ A : Tate p, -(X ^ (p ^ n)) = 1 + (p : ℤ_[p]) ^ (n + 1) • A := by
  have ho := (Fact.out : p.Prime).odd_of_ne_two (ne_of_gt hp)
  induction n with
  | zero => simpa using initial h
  | succ n ih =>
    obtain ⟨A, ha⟩ := ih
    rw [pow_succ p, pow_mul, ← ho.neg_pow]
    exact step n _ A ha

end TavisRudd.Papers.Sym5FanoFamily.MinusPower
