import Mathlib.FieldTheory.Finite.Basic

/-!
# Bounded Frobenius powers over the prime field

For a finite field of degree `e` over the field of `p` elements, the
exponents from zero through `e - 1` index the prime-field automorphisms.
The same exponent acts by `x ↦ x^(p^j)` at every input.
-/

namespace RelativeConicArcs.AMELU

variable (p : ℕ) [Fact p.Prime] (K : Type*) [Field K] [Finite K] [Algebra (ZMod p) K]

/-- The prime-field Frobenius to the power indexed by a residue in the
range from zero to one less than the degree of the finite field. -/
noncomputable def primeFieldFrobeniusPower (j : Fin (Module.finrank (ZMod p) K)) :
    K ≃ₐ[ZMod p] K :=
  FiniteField.frobeniusAlgEquivOfAlgebraic (ZMod p) K ^ (j : ℕ)

/-- The bounded Frobenius power acts on a field element by raising it
to the indicated power of the characteristic. -/
theorem primeFieldFrobeniusPower_apply (j : Fin (Module.finrank (ZMod p) K)) (x : K) :
    primeFieldFrobeniusPower p K j x = x ^ (p ^ (j : ℕ)) := by
  change ((FiniteField.frobeniusAlgEquivOfAlgebraic (ZMod p) K ^ (j : ℕ)) :
    K ≃ₐ[ZMod p] K) x = _
  rw [AlgEquiv.coe_pow, FiniteField.coe_frobeniusAlgEquivOfAlgebraic_iterate, ZMod.card]

/-- Each automorphism over the prime field is represented by exactly one
bounded exponent. This uniqueness is for automorphisms themselves. -/
theorem primeFieldFrobeniusPower_bijective :
    Function.Bijective (primeFieldFrobeniusPower p K) :=
  FiniteField.bijective_frobeniusAlgEquivOfAlgebraic_pow (ZMod p) K

end RelativeConicArcs.AMELU
