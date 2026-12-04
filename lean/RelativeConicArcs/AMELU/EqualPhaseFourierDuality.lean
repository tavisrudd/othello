import RelativeConicArcs.AMELU.CodeFourierCharacterSum
import RelativeConicArcs.AMELU.FiniteFieldFourierMatrix
import RelativeConicArcs.AMELU.GenericDefinitions

/-!
# Fourier duality for equal-phase code states

On each site use the positive normalization of the complex Fourier
matrix of a nontrivial additive character of the finite field. For a
dimension-`m` code on `2m` sites, their product carries the equal-phase
state exactly to that of the Euclidean dual. The amplitude sum is over the
whole code, so field linearity suffices over extension fields as well.
-/

namespace RelativeConicArcs.AMELU

open scoped BigOperators Matrix

variable {m : ℕ} {K : Type*} [Field K] [Fintype K] [DecidableEq K]

omit [DecidableEq K] in
/-- The tensor product of the single-site Fourier kernels on two equal
halves has entry `q⁻ᵐ χ(x · y)` at output word `y` and input word `x`. -/
theorem prod_finiteFieldFourierMatrix_eq_character (χ : AddChar K ℂ)
    (x y : GenericBasisLabel m K) :
    (∏ i, finiteFieldFourierMatrix χ (y i) (x i)) =
      ((Fintype.card K : ℂ) ^ m)⁻¹ * χ (x ⬝ᵥ y) := by
  classical
  have hn : finiteFieldFourierNormalization K ^ (2 * m) = ((Fintype.card K : ℂ) ^ m)⁻¹ := by
    rw [pow_mul, pow_two, finiteFieldFourierNormalization_mul_self, inv_pow]
  have hc : (∏ i, χ (y i * x i)) = χ (x ⬝ᵥ y) := by
    calc
      _ = ∏ i, χ (x i * y i) := Finset.prod_congr rfl fun i _ => congrArg χ (mul_comm _ _)
      _ = χ.toMonoidHom (∏ i, Multiplicative.ofAdd (x i * y i)) :=
        (map_prod χ.toMonoidHom (fun i => Multiplicative.ofAdd (x i * y i)) Finset.univ).symm
      _ = χ (x ⬝ᵥ y) := rfl
  simp only [finiteFieldFourierMatrix, Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ]
  change finiteFieldFourierNormalization K ^ Fintype.card (Fin (2 * m)) * _ = _
  rw [Fintype.card_fin, hn, hc]

/-- Applying the same finite-field Fourier matrix to every site gives
the dual equal-phase state with global phase one. The code needs only
half dimension, and the additive character may be any nontrivial one. -/
theorem genericLocalAction_fourier_equalPhaseState_dual
    (χ : AddChar K ℂ) (hχ : χ ≠ 1) (C : Submodule K (GenericBasisLabel m K))
    (hC : Module.finrank K C = m) :
    genericLocalAction (fun _ => finiteFieldFourierMatrix χ) (genericEqualPhaseState C) =
      genericEqualPhaseState (FiniteGeom.dualCode C) := by
  classical
  let q : ℂ := Fintype.card K
  let a := genericCodeStateNormalization m K
  have hq : q ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have hcard : (Fintype.card C : ℂ) = q ^ m := by
    dsimp [q]
    exact_mod_cast (Module.card_eq_pow_finrank (K := K) (V := C)).trans (congrArg (_ ^ ·) hC)
  funext y
  change (∑ x, (∏ i, finiteFieldFourierMatrix χ (y i) (x i)) * genericEqualPhaseState C x) = _
  calc
    _ = ∑ x, if x ∈ C then ((q ^ m)⁻¹ * a) * χ (x ⬝ᵥ y) else 0 := by
      apply Finset.sum_congr rfl
      intro x _
      rw [prod_finiteFieldFourierMatrix_eq_character]
      by_cases hx : x ∈ C
      · simp only [genericEqualPhaseState, hx, if_true, q, a]
        ring
      · simp [genericEqualPhaseState, hx]
    _ = ∑ x : C, ((q ^ m)⁻¹ * a) * χ (x.val ⬝ᵥ y) := by
      rw [← Finset.sum_filter, ← Finset.sum_subtype_eq_sum_filter]
      simp
    _ = ((q ^ m)⁻¹ * a) * ∑ x : C, χ (x.val ⬝ᵥ y) := (Finset.mul_sum ..).symm
    _ = genericEqualPhaseState (FiniteGeom.dualCode C) y := by
      by_cases hy : y ∈ FiniteGeom.dualCode C
      · rw [codeFourierCharacterSum_of_mem_dualCode C χ hy, hcard]
        simp [genericEqualPhaseState, hy, a, mul_right_comm, pow_ne_zero _ hq]
      · rw [codeFourierCharacterSum_of_not_mem_dualCode C χ hχ hy]
        simp [genericEqualPhaseState, hy]

end RelativeConicArcs.AMELU
