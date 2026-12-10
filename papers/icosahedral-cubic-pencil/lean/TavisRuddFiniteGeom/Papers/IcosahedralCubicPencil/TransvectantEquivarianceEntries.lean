import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.PfaffianPresentationFormula

/-!
# Entries of `g · Q₁ = (det g)⁷ Q₁`

For every `2 × 2` matrix `g` over a commutative ring and every entry `(k, a, b)`
with `a < b`, the entry of `g · Q₁` (`presentationAction`) is `(det g)⁷` times the
entry of the integral transvectant tensor `Q₁`.  Each of the seventy-five
entries is a polynomial identity of degree fourteen in the entries of `g`,
checked by `ring` after expanding the substitution matrices.
-/

namespace TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil

open Finset Matrix

set_option maxHeartbeats 0 in
/-- The upper-triangular entries of `g · Q₁ = (det g)⁷ Q₁`. -/
theorem presentationAction_transvectantOne_upper {R : Type*} [CommRing R]
    (g : Matrix (Fin 2) (Fin 2) R) (k : Fin 5) (a b : Fin 6) (hab : a < b) :
    presentationAction g (ringTensor R transvectantTensorOne) k a b =
      (g 0 0 * g 1 1 - g 0 1 * g 1 0) ^ 7 * ringTensor R transvectantTensorOne k a b := by
  rw [presentationAction_apply]
  revert hab
  fin_cases k <;> fin_cases a <;> fin_cases b <;> intro hab <;>
    (try exact absurd hab (by decide)) <;>
    simp only [Fin.sum_univ_five, Fin.sum_univ_six, ringTensor, transvectantTensorOne,
      map_apply] <;>
    norm_num [binarySubstitution, quarticCoordinateAction, sum_range_succ, Nat.choose] <;>
    ring

end TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil
