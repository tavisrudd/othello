import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.FifthAction
import TavisRudd.Papers.Sym5FanoFamily.LinearAlgebra.ProductDifference
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases

/-!
# Opposite ends of the quintic chain

In the standard basis the upper transvection translates the
affine parameter. The Weyl element exchanges the two coordinate
lines and squares to minus identity.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.Quintic

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- The upper elementary matrix. -/
def upper (K : Type*) [Field K] : Matrix (Fin 2) (Fin 2) K := !![1, 1; 0, 1]

/-- The determinant-one Weyl representative. -/
def weyl (K : Type*) [Field K] : Matrix (Fin 2) (Fin 2) K := !![0, -1; 1, 0]

/-- A residual Weyl element already supplies the required scalar. -/
theorem square : weyl K * weyl K = -1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [weyl, Matrix.mul_apply, Fin.sum_univ_two]

variable (a : MultilinearMap K (fun _ : Fin 5 => Fin 2 → K) V)

/-- Translation on the affine chart. -/
theorem translate (L : Module.End K V) (h : FifthAction.Compatible a (upper K) L)
    (t : K) : L (a (fun _ => ![t, 1])) = a (fun _ => ![t + 1, 1]) := by
  have e : (upper K).mulVec ![t, 1] = ![t + 1, 1] := by
    ext i
    fin_cases i <;> simp [upper, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  simpa [e, show (upper K).det = 1 by simp [upper, Matrix.det_fin_two]] using
    h (fun _ => ![t, 1])

/-- The fifth difference is 5! times the product on the fixed axis. -/
theorem difference (L : Module.End K V) (h : FifthAction.Compatible a (upper K) L)
    (t : K) : ((L - 1) ^ (5 : ℕ)) (a (fun _ => ![t, 1])) =
      (Nat.factorial 5 : K) • a (fun _ => ![1, 0]) := by
  have e (r : K) : r • (![1, 0] : Fin 2 → K) + ![0, 1] = ![r, 1] := by
    ext i
    fin_cases i <;> simp
  rw [ProductDifference.orbit L (fun r => a (fun _ => ![r, 1])) (translate a L h)]
  simpa only [e] using ProductDifference.top a ![0, 1] ![1, 0] t

/-- One more difference annihilates the starting product. -/
theorem sixth (L : Module.End K V) (h : FifthAction.Compatible a (upper K) L) :
    ((L - 1) ^ (6 : ℕ)) (a (fun _ => ![0, 1])) = 0 := by
  rw [show (6 : ℕ) = 5 + 1 from rfl, pow_succ, Module.End.mul_apply, LinearMap.sub_apply,
    Module.End.one_apply, translate a L h, map_sub, difference a L h, difference a L h, sub_self]

/-- The Weyl representative takes the fixed product back to the starting one. -/
theorem exchange (L : Module.End K V) (h : FifthAction.Compatible a (weyl K) L) :
    L (a (fun _ => ![1, 0])) = a (fun _ => ![0, 1]) := by
  have e : (weyl K).mulVec ![1, 0] = ![0, 1] := by
    ext i
    fin_cases i <;> simp [weyl, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  simpa [e, show (weyl K).det = 1 by simp [weyl, Matrix.det_fin_two]] using
    h (fun _ => ![1, 0])

end TavisRudd.Papers.Sym5FanoFamily.Quintic
