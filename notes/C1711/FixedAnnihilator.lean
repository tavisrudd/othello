import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.LinearAlgebra.Span.Defs

/-!
# A uniform annihilator from a presentation of the augmentation ideal

A square relation matrix on ideal generators gives a determinant
annihilating the ideal, even in a ring with zero divisors. Its image
under an augmentation is controlled by the lengths on the diagonal.
The arithmetic input is a bound on the sum of these lengths.
-/

namespace FixedAnnihilator

open Matrix

variable {ι A O : Type*} [Fintype ι] [DecidableEq ι] [CommRing A] [CommRing O]

/-- The determinant kills the span of the entries of a null vector. -/
theorem det_kills_span (B : Matrix ι ι A) (y : ι → A)
    (h : B *ᵥ y = 0) {z : A} (hz : z ∈ Submodule.span A (Set.range y)) :
    B.det * z = 0 := by
  have hv : B.det • y = 0 := by
    simpa [mulVec_mulVec, adjugate_mul, smul_mulVec] using
      congrArg (fun v => B.adjugate *ᵥ v) h
  induction hz using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨i, rfl⟩ := hx
    exact congrFun hv i
  | zero => exact mul_zero _
  | add x y _ _ hx hy => rw [mul_add, hx, hy, add_zero]
  | smul a x _ hx => rw [smul_eq_mul, mul_left_comm, hx, mul_zero]

/-- A bound on the total length suffices, with no bound on the number
of generators. The scalar in the conclusion has exactly the prescribed
image, including when the presentation is empty. -/
theorem fixed_value (θ : A →+* O) (π : A) (a : ι → ℕ) (bound : ℕ)
    (y : ι → A) (B : Matrix ι ι A)
    (hgen : ∀ z, θ z = 0 → z ∈ Submodule.span A (Set.range y))
    (hrel : B *ᵥ y = 0)
    (hdiag : θ.mapMatrix B = diagonal (fun i => θ π ^ a i))
    (hlen : ∑ i, a i ≤ bound) :
    ∃ u : A, θ u = θ π ^ bound ∧ ∀ z, θ z = 0 → u * z = 0 := by
  refine ⟨π ^ (bound - ∑ i, a i) * B.det, ?_, ?_⟩
  · rw [map_mul, map_pow, θ.map_det, hdiag, det_diagonal,
      Finset.prod_pow_eq_pow_sum, ← pow_add, Nat.sub_add_cancel hlen]
  · intro z hz
    rw [mul_assoc, det_kills_span B y hrel (hgen z hz), mul_zero]

end FixedAnnihilator

#print axioms FixedAnnihilator.det_kills_span
#print axioms FixedAnnihilator.fixed_value
