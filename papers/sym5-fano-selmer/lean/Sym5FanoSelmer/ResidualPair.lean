import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-!
# Detecting a pair of classes by linear forms

Two scalar-valued linear forms on a vector space over a field give a
two-row matrix on an ordered pair of vectors. A nonzero determinant
certifies independence even when the ambient space has infinite dimension.
The evaluations of the linear forms are hypotheses.
-/

namespace Sym5FanoSelmer.ResidualPair

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- If the two rows of evaluations on an ordered pair have nonzero
determinant, the pair is linearly independent over the ground field. -/
theorem independent_of_minor (v : Fin 2 → V) (f g : V →ₗ[K] K)
    (h : f (v 0) * g (v 1) - f (v 1) * g (v 0) ≠ 0) :
    LinearIndependent K v := by
  rw [linearIndependent_fin2]
  constructor
  · intro hv
    exact h (by simp [hv])
  · intro a ha
    apply h
    rw [← ha, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
    ring

end Sym5FanoSelmer.ResidualPair
