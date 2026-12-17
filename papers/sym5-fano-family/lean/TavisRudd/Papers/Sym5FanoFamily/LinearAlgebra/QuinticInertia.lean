import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.Quintic
import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.FullChain
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Algebra.Field.ZMod
import Mathlib.FieldTheory.Finiteness

/-!
# The fixed line of a quintic transvection

In a basis in which the transvection adds the second coordinate to
the first, its fifth difference takes the pure second product to
5! times the pure first product. The latter product must be nonzero.
The comparison with a geometric inertia action is an input.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.QuinticInertia

variable {p : ℕ} [Fact p.Prime] {V : Type*} [AddCommGroup V]
  [Module (ZMod p) V] [FiniteDimensional (ZMod p) V]

/-- Let an endomorphism of a six-dimensional space over the prime
field of order p ≥ 7 act on fivefold products by the upper unit
transvection in each argument. If the pure first product is nonzero,
the endomorphism differs from the identity by a nonzero operator
whose sixth power vanishes. Exactly p vectors are fixed. -/
theorem linear (hp : 7 ≤ p) (hd : Module.finrank (ZMod p) V = 6)
    (L : Module.End (ZMod p) V)
    (a : MultilinearMap (ZMod p) (fun _ : Fin 5 => Fin 2 → ZMod p) V)
    (hv : a (fun _ => ![1, 0]) ≠ 0)
    (hu : FifthAction.Compatible a (Quintic.upper (ZMod p)) L) :
    (L - 1) ^ (6 : ℕ) = 0 ∧ L ≠ 1 ∧ Nat.card (LinearMap.ker (L - 1)) = p := by
  have hc : (Nat.factorial 5 : ZMod p) ≠ 0 := by
    rw [Ne, ZMod.natCast_eq_zero_iff, (Fact.out : p.Prime).dvd_factorial]
    omega
  have hn : ((L - 1) ^ (5 : ℕ)) (a (fun _ => ![0, 1])) ≠ 0 := by
    rw [Quintic.difference a L hu]
    exact smul_ne_zero hc hv
  obtain ⟨_, hdim, hz⟩ := FullChain.ranks (d := 5) hd hn (Quintic.sixth a L hu)
  refine ⟨LinearMap.ext hz, ?_, ?_⟩
  · intro h
    simp [h] at hn
  · rw [Module.natCard_eq_pow_finrank (K := ZMod p), hdim, pow_one,
      Nat.card_eq_fintype_card, ZMod.card]

end TavisRudd.Papers.Sym5FanoFamily.QuinticInertia
