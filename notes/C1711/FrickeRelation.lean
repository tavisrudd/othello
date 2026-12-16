import Mathlib.Tactic.Ring
import Mathlib.Data.ZMod.Basic

/-!
# Four parameter transformations and a local change of sign

The two binary forms are the numerator and denominator of a
parameter on the modular curve. All identities use homogeneous
coordinates. The final calculation works at the exceptional prime
nineteen on the rational double cover. It concerns prime support,
without multiplicities.
-/

namespace FrickeRelation

variable {R : Type*} [CommRing R]

/-- The numerator of the parameter on the quadratic slice. -/
def numerator (D : R) (v : R × R) : R := 729 * v.2^2 - 5 * D * v.1^2

/-- The denominator of the parameter on the quadratic slice. -/
def denominator (D : R) (v : R × R) : R := 5 * v.2^2 - D * v.1^2

/-- A homogeneous representative of the Fricke involution. -/
def fricke (D : R) (v : R × R) : R × R := (27 * v.2, D * v.1)

/-- A similitude of the denominator form. -/
def torus (D u : R) (v : R × R) : R × R :=
  (u * v.1 + 5 * v.2, D * v.1 + u * v.2)

/-- One application of the involution followed by a similitude. -/
def step (D u : R) (v : R × R) := torus D u (fricke D v)

/-- The reciprocal parameter has product 729 with the original one. -/
theorem reciprocal (D : R) (v : R × R) :
    numerator D (fricke D v) * numerator D v =
      729 * denominator D (fricke D v) * denominator D v := by
  unfold numerator denominator fricke
  dsimp
  ring

/-- The quadratic companion has square class D on this line. -/
theorem companion (D : R) (v : R × R) :
    (5 * numerator D v - 729 * denominator D v) * v.2^2 =
      D * v.1^2 * (numerator D v - 5 * denominator D v) := by
  unfold numerator denominator
  ring

/-- Away from the fixed determinants the two cusp tests are exchanged. -/
theorem exchange (D u : R) (v : R × R) :
    denominator D (step D u v) = -(D * (u^2 - 5 * D)) * numerator D v := by
  unfold denominator step torus fricke numerator
  dsimp
  ring

/-- The trace condition makes the two-step square a scalar. -/
theorem four_steps (D u w : R) (v : R × R) (h : 27 * u * w + 377 * D = 0) :
    step D w (step D u (step D w (step D u v))) =
      (-((27 * D)^2 * (u^2 - 5 * D) * (w^2 - 5 * D))) • v := by
  let m := step D w (step D u v)
  let d := (27 * D)^2 * (u^2 - 5 * D) * (w^2 - 5 * D)
  have cayley : step D w (step D u m) =
      (2 * D * (27 * u * w + 377 * D)) • m + (-d) • v := by
    ext <;> simp only [m, d, step, torus, fricke, Prod.fst_add, Prod.snd_add,
      Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;> ring
  have hz : (0 : R) • m = 0 := by ext <;> simp [smul_eq_mul]
  rw [h, mul_zero, hz, zero_add] at cayley
  exact cayley

/-- At a primitive local pair, each cusp in the support contributes a minus sign. -/
def support (v : ZMod 19 × ZMod 19) : ℤ :=
  (if denominator 1 v = 0 then -1 else 1) *
  (if numerator 1 v = 0 then -1 else 1)

/-- The third iterate is represented using the adjugate of the second step.
This avoids reducing the singular first step twice. -/
def frames (v : ZMod 19 × ZMod 19) : List (ZMod 19 × ZMod 19) :=
  [v, step 1 9 v, step 1 4 (step 1 9 v), (27 * v.1 - 108 * v.2, 5 * v.2 - 4 * v.1)]

/-- Two primitive input directions give opposite four-fold support signs.
All displayed representatives are nonzero modulo nineteen. -/
theorem local_change :
    (0,0) ∉ frames (0,1) ∧ (0,0) ∉ frames (12,1) ∧
    ((frames (0,1)).map support).prod = 1 ∧
    ((frames (12,1)).map support).prod = -1 := by
  decide

end FrickeRelation

#print axioms FrickeRelation.reciprocal
#print axioms FrickeRelation.companion
#print axioms FrickeRelation.exchange
#print axioms FrickeRelation.four_steps
#print axioms FrickeRelation.local_change
