import TavisRudd.Papers.Sym5FanoFamily.Arithmetic.MinusPower
import Mathlib.LinearAlgebra.Multilinear.Basic
import Mathlib.LinearAlgebra.Span.Basic

/-!
# Signs on the determinant-twisted fifth power

Use products of five possibly different vectors. Only the spanning
property and the comparison on products are needed.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FifthAction

variable {R W : Type*} [CommRing R] [AddCommGroup W] [Module R W]

/-- The action on products after clearing the inverse determinant square. -/
def Compatible (v : MultilinearMap R (fun _ : Fin 5 => Fin 2 → R) W)
    (D : Matrix (Fin 2) (Fin 2) R) (L : W →ₗ[R] W) : Prop :=
  ∀ x, D.det ^ 2 • L (v x) = v (fun i => D.mulVec (x i))

/-- The identity acts trivially on the spanning products. -/
theorem trivial {v : MultilinearMap R (fun _ : Fin 5 => Fin 2 → R) W}
    (hv : Submodule.span R (Set.range v) = ⊤) {L : W →ₗ[R] W}
    (h : Compatible v 1 L) (w : W) : L w = w := by
  have e : L = LinearMap.id := by
    apply LinearMap.ext_on_range hv
    intro x
    simpa using h x
  rw [e]
  rfl

/-- In dimension two the determinant twist of −I is trivial.
The five inputs together contribute one minus sign. -/
theorem minus {v : MultilinearMap R (fun _ : Fin 5 => Fin 2 → R) W}
    (hv : Submodule.span R (Set.range v) = ⊤) {L : W →ₗ[R] W}
    (h : Compatible v (-1) L) (w : W) : L w = -w := by
  have e : L = -LinearMap.id := by
    apply LinearMap.ext_on_range hv
    intro x
    have sign := v.map_smul_univ (fun _ => (-1 : R)) x
    simp [show (-1 : R) ^ 5 = -1 by ring] at sign
    simpa [Matrix.det_neg, Matrix.neg_mulVec, sign] using h x
  rw [e]
  rfl

end TavisRudd.Papers.Sym5FanoFamily.FifthAction
