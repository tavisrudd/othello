import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/-!
# Freedom of a mixed moment with prescribed marginals

A table on a finite commutative ring records masses at pairs of labels.
A four-point perturbation preserves both marginals and simultaneous
negation. Its pairing with a quadratic polynomial in any affine combination
of the labels is computed by a mixed difference. These are statements
about finite tables and impose no automorphic realization condition.
-/

namespace QuadraticMoment

variable {R : Type*} [CommRing R] [Fintype R] [DecidableEq R]

/-- Sum of a test function weighted by the masses of a table. -/
def pair (A f : R → R → R) : R := ∑ x, ∑ y, A x y * f x y

private def diff (x : R) : R :=
  (if x = 1 then 1 else 0) - (if x = -1 then 1 else 0)

private theorem test (f : R → R) :
    ∑ x, diff x * f x = f 1 - f (-1) := by
  simp [diff, sub_mul, ite_mul, Finset.sum_sub_distrib]

omit [Fintype R] in
private theorem oddDiff (x : R) : diff (-x) = -diff x := by
  simp [diff, neg_eq_iff_eq_neg]

/-- The alternating rectangle supported on the two labels 1 and −1
in each variable, scaled by a coefficient c. -/
def box (c x y : R) : R := diff x * diff y * c

/-- Every row and column sums to zero. Simultaneous negation and
interchange of labels preserve the rectangle. -/
theorem symmetries (c : R) :
    (∀ x, ∑ y, box c x y = 0) ∧ (∀ y, ∑ x, box c x y = 0) ∧
    (∀ x y, box c (-x) (-y) = box c x y) ∧
    (∀ x y, box c y x = box c x y) := by
  have h : ∑ x : R, diff x = 0 := by
    simpa using test (R := R) (fun _ => 1)
  refine ⟨fun x => ?_, fun y => ?_, fun x y => ?_, fun x y => ?_⟩
  · simp [box, ← Finset.sum_mul, ← Finset.mul_sum, h]
  · simp [box, ← Finset.sum_mul, h]
  · simp [box, oddDiff]
  · simp [box, mul_comm (diff y) (diff x)]

/-- Pairing a rectangle with any function gives its four-corner
difference multiplied by the rectangle coefficient. -/
theorem rectangle (c : R) (f : R → R → R) :
    pair (box c) f = c * (f 1 1 - f 1 (-1) - (f (-1) 1 - f (-1) (-1))) := by
  have row (x : R) : ∑ y, box c x y * f x y =
      diff x * (c * (f x 1 - f x (-1))) := by
    rw [← test (f x), Finset.mul_sum, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro y _
    unfold box
    ring
  unfold pair
  simp_rw [row]
  rw [test (fun x => c * (f x 1 - f x (-1)))]
  ring

/-- The quadratic binomial polynomial applied to an affine label,
with h representing the inverse of two. -/
def weight (h r s a x y : R) : R :=
  h * (a + r*x + s*y) * (a + r*x + s*y - 1)

/-- When h is a half, the rectangle of scale h²t adds exactly rst
to the quadratic moment, independently of the label origin a. -/
theorem shift (h : R) (hh : 2*h = 1) (t r s a : R) :
    pair (box (h^2*t)) (weight h r s a) = r*s*t := by
  rw [rectangle]
  unfold weight
  calc
    _ = (2*h)^3 * (r*s*t) := by ring
    _ = _ := by rw [hh]; ring

/-- For two arbitrary sign tables P and N, one can preserve their
pointwise sum and each table's row and column sums while changing
the signed quadratic moment by rst for every origin a and weights
r and s. The perturbation itself respects simultaneous inversion
and interchange of coordinates. -/
theorem redistribute (h : R) (hh : 2*h = 1) (P N : R → R → R) (t : R) :
    ∃ B : R → R → R,
      (∀ x y, (P x y + B x y) + (N x y - B x y) = P x y + N x y) ∧
      (∀ x, ∑ y, B x y = 0) ∧ (∀ y, ∑ x, B x y = 0) ∧
      (∀ x y, B (-x) (-y) = B x y) ∧ (∀ x y, B y x = B x y) ∧
      ∀ r s a, pair (fun x y => (P x y + B x y) - (N x y - B x y))
          (weight h r s a) =
        pair (fun x y => P x y - N x y) (weight h r s a) + r*s*t := by
  let B := box (h^2*(h*t))
  obtain ⟨rows, cols, inv, swap⟩ := symmetries (h^2*(h*t))
  refine ⟨B, fun x y => by ring, rows, cols, inv, swap, ?_⟩
  intro r s a
  have eq (x y : R) : P x y + B x y - (N x y - B x y) =
      (P x y - N x y) + 2 * B x y := by ring
  have ds : pair B (weight h r s a) = r*s*(h*t) := shift h hh (h*t) r s a
  calc
    _ = pair (fun x y => P x y - N x y) (weight h r s a) +
        2 * pair B (weight h r s a) := by
      unfold pair
      simp_rw [eq, add_mul, mul_assoc, Finset.sum_add_distrib, Finset.mul_sum]
    _ = pair (fun x y => P x y - N x y) (weight h r s a) +
        2*h*(r*s*t) := by rw [ds]; ring
    _ = _ := by rw [hh, one_mul]

end QuadraticMoment

#print axioms QuadraticMoment.symmetries
#print axioms QuadraticMoment.rectangle
#print axioms QuadraticMoment.shift
#print axioms QuadraticMoment.redistribute
