import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.RingTheory.QuotSMulTop
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.SetTheory.Cardinal.Finite

/-!
# Counting the division targets

A basis identifies the quotient modulo a prime power with a product
of copies of the coefficient quotient. Counting functions also covers
the zeroth power, where the coefficient quotient is the zero ring.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.PowerQuotient

variable {p : ℕ} [Fact p.Prime] {T : Type*} [AddCommGroup T]
  [Module ℤ_[p] T] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T]

/-- Count the residue classes of a free p-adic lattice of rank d
modulo p to the power a, including a = 0. -/
theorem card_power {d : ℕ} (hr : Module.finrank ℤ_[p] T = d) (a : ℕ) :
    Nat.card (QuotSMulTop ((p : ℤ_[p]) ^ a) T) = (p ^ a) ^ d := by
  let r := (p : ℤ_[p]) ^ a
  let S := ℤ_[p] ⧸ Ideal.span {r}
  let b := Module.finBasisOfFinrankEq ℤ_[p] T hr
  let e : S ≃+* ZMod (p ^ a) :=
    (Ideal.quotEquivOfEq (PadicInt.ker_toZModPow (p := p) a).symm).trans
      (RingHom.quotientKerEquivOfSurjective
        (ZMod.ringHom_surjective (PadicInt.toZModPow (p := p) a)))
  rw [Nat.card_congr (QuotSMulTop.equivQuotTensor r T).toEquiv,
    Nat.card_congr (b.baseChange S).equivFun.toEquiv, Nat.card_fun, Nat.card_fin,
    Nat.card_congr e.toEquiv, Nat.card_zmod]

/-- The two possibly unequal elementary divisors contribute the
d-th power of their product. -/
theorem card_pair {d : ℕ} (hr : Module.finrank ℤ_[p] T = d) (a b : ℕ) :
    Nat.card (QuotSMulTop ((p : ℤ_[p]) ^ a) T × QuotSMulTop ((p : ℤ_[p]) ^ b) T) =
      (p ^ (a + b)) ^ d := by
  rw [Nat.card_prod, card_power hr a, card_power hr b, pow_add, mul_pow]

end TavisRudd.Papers.Sym5FanoFamily.PowerQuotient
