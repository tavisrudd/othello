import Mathlib.NumberTheory.LegendreSymbol.Complex
import RelativeConicArcs.AMELU.Definitions

/-!
# The normalized Fourier matrix over a finite field

For a finite field of order `q` and a nontrivial complex additive
character `χ`, the single-site Fourier matrix has entry
`q^(-1/2) χ(y * x)` in output row `y` and input column `x`.
The columns are orthonormal by additive-character orthogonality.
Primitive complex additive characters exist in every characteristic.
-/

namespace RelativeConicArcs.AMELU

open scoped BigOperators ComplexConjugate

variable {K : Type*} [Field K] [Fintype K]

/-- A primitive complex additive character on the finite field `K`. -/
noncomputable def finiteFieldAdditiveCharacter (K : Type*) [Field K] [Fintype K] :
    AddChar K ℂ :=
  AddChar.FiniteField.primitiveChar_to_Complex K

/-- The chosen primitive additive character is nontrivial. -/
theorem finiteFieldAdditiveCharacter_ne_one (K : Type*) [Field K] [Fintype K] :
    finiteFieldAdditiveCharacter K ≠ 1 := by
  have h := (AddChar.FiniteField.primitiveChar_to_Complex_isPrimitive K)
    (a := (1 : K)) one_ne_zero
  simpa only [finiteFieldAdditiveCharacter, AddChar.mulShift_one] using h

/-- The reciprocal of the positive real square root of the field order,
viewed as a complex scalar. -/
noncomputable def finiteFieldFourierNormalization (K : Type*) [Fintype K] : ℂ :=
  ((Real.sqrt (Fintype.card K : ℝ))⁻¹ : ℝ)

/-- The Fourier matrix of a complex additive character, with output row
`y`, input column `x`, and a positive real normalization. -/
noncomputable def finiteFieldFourierMatrix (χ : AddChar K ℂ) : LocalMatrix K :=
  fun y x => finiteFieldFourierNormalization K * χ (y * x)

/-- The square of the Fourier normalization is the reciprocal of the
number of elements in the index type. -/
theorem finiteFieldFourierNormalization_mul_self (K : Type*) [Fintype K] :
    finiteFieldFourierNormalization K * finiteFieldFourierNormalization K =
      ((Fintype.card K : ℂ)⁻¹) := by
  have hq : 0 ≤ (Fintype.card K : ℝ) := by positivity
  unfold finiteFieldFourierNormalization
  rw [← Complex.ofReal_mul, ← mul_inv_rev, Real.mul_self_sqrt hq,
    Complex.ofReal_inv, Complex.ofReal_natCast]

/-- The normalized finite-field Fourier matrix has orthonormal columns
whenever its additive character is nontrivial. -/
theorem finiteFieldFourierMatrix_isUnitary [DecidableEq K]
    (χ : AddChar K ℂ) (hχ : χ ≠ 1) : IsUnitaryMatrix (finiteFieldFourierMatrix χ) := by
  intro x y
  let c := finiteFieldFourierNormalization K
  have hterm (z : K) :
      conj (finiteFieldFourierMatrix χ z x) * finiteFieldFourierMatrix χ z y =
        (c * c) * χ (z * (y - x)) := by
    change conj (c * χ (z * x)) * (c * χ (z * y)) = _
    have hc : conj c = c := Complex.conj_ofReal _
    have harg : -(z * x) + z * y = z * (y - x) := by ring
    rw [map_mul, hc, ← AddChar.map_neg_eq_conj]
    calc
      _ = (c * c) * (χ (-(z * x)) * χ (z * y)) := by ring
      _ = _ := by rw [← AddChar.map_add_eq_mul, harg]
  rw [Finset.sum_congr rfl (fun z _ => hterm z), ← Finset.mul_sum,
    AddChar.sum_mulShift (y - x) (AddChar.IsPrimitive.of_ne_one hχ)]
  change finiteFieldFourierNormalization K * finiteFieldFourierNormalization K * _ = _
  rw [finiteFieldFourierNormalization_mul_self K]
  have hq : (Fintype.card K : ℂ) ≠ 0 :=
    Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  by_cases hxy : x = y
  · subst y
    simp [hq]
  · have hyx : y - x ≠ 0 := sub_ne_zero.mpr (Ne.symm hxy)
    simp [hxy, hyx]

end RelativeConicArcs.AMELU
