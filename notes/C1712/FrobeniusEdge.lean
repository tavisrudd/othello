import Mathlib.Tactic.Ring

/-! Deleting the shared root and reversing Frobenius in a cyclic block. -/
namespace FrobeniusEdge

variable {R : Type*} [CommRing R]

def cofactor (a b : R) : R :=
  a^5 + a^4*b + a^3*b^2 + a^2*b^3 + a*b^4 + b^5

theorem remove_root (a b : R) :
    (a - b) * cofactor a b = a^6 - b^6 := by
  unfold cofactor
  ring

theorem specialize (x : R) : cofactor 0 (x-1) = (x-1)^5 := by
  unfold cofactor
  ring

theorem coinvariants (n a b : R) (h : n^6 = 0) :
    n^5 * (a + n*b) = n^5*a ∧ n * (n^5*a) = 0 := by
  constructor
  · calc
      _ = n^5*a + n^6*b := by ring
      _ = _ := by rw [h, zero_mul, add_zero]
  · rw [← mul_assoc, ← pow_succ', h, zero_mul]

theorem inverse_value (x y a : R) (hxy : x*y = 1) (h : (x-1)^6 = 0) :
    (y-1)^5 * (-y*a) = (x-1)^5*a := by
  have hstep : y - 1 = -(x-1)*y := by
    calc
      _ = y - x*y := by rw [hxy]
      _ = _ := by ring
  have hkill : (x-1)^5 * (y-1) = 0 := by
    calc
      _ = -((x-1)^6)*y := by rw [hstep]; ring
      _ = _ := by rw [h, neg_zero, zero_mul]
  calc
    _ = (x-1)^5*y^6*a := by rw [hstep]; ring
    _ = (x-1)^5*a + ((x-1)^5*(y-1))*cofactor y 1*a := by
      unfold cofactor
      ring
    _ = _ := by rw [hkill, zero_mul, zero_mul, add_zero]

theorem signed_edge (x y a b u : R) (hxy : x*y = 1) (h : (x-1)^6 = 0) :
    u*((x-1)^5*a) - u*((y-1)^5*(-y*b)) = u*((x-1)^5*(a-b)) := by
  rw [inverse_value x y b hxy h, mul_sub, mul_sub]

end FrobeniusEdge

#print axioms FrobeniusEdge.remove_root
#print axioms FrobeniusEdge.specialize
#print axioms FrobeniusEdge.coinvariants
#print axioms FrobeniusEdge.inverse_value
#print axioms FrobeniusEdge.signed_edge
