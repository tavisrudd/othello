import Mathlib.Algebra.GroupWithZero.Action.Basic
import Mathlib.Algebra.Module.Basic
import Mathlib.Tactic.Abel

/-!
# Detecting a singular coordinate in a quotient

The coefficient module before the inertia quotient has no generalized
zero vectors for an operator beyond its kernel. Multiplying the inertia
image by that operator gives zero. These two facts control the possible
intersection of image and kernel after passage to coinvariants.
-/

namespace SingularCoordinate

variable {A U : Type*} [CommRing A] [AddCommGroup U] [Module A U]

/-- The image of the operator has trivial intersection with its kernel
modulo the image of inertia. The hypothesis on the third power can be
checked on the ambient rational eigenspaces. -/
theorem separate (Z x : A) (hx : Z * x = 0)
    (hsep : ∀ v : U, Z • (Z • (Z • v)) = 0 → Z • v = 0)
    (v u : U) (h : Z • (Z • v) = x • u) : Z • v = 0 := by
  apply hsep
  rw [h, ← mul_smul, hx, zero_smul]

/-- Suppose an annihilator sends the augmentation contribution into the
inertia image. If a fixed vector dies after also dividing out the image
of the operator, its product by the annihilator already dies modulo inertia. -/
theorem detect (Z x s : A) (hx : Z * x = 0)
    (hsep : ∀ v : U, Z • (Z • (Z • v)) = 0 → Z • v = 0)
    {d j v u a : U} (hfixed : Z • d = x • a) (hquot : d = j + Z • v)
    (hann : s • j = x • u) :
    s • d = x • u := by
  have hd : s • d = x • u + Z • (s • v) := by
    rw [hquot, smul_add, hann, smul_comm s Z]
  have h : Z • (Z • (s • v)) = x • (s • a) := by
    have e : Z • (s • d) = x • (s • a) := by
      rw [smul_comm Z s, hfixed, smul_comm s x]
    rwa [hd, smul_add, ← mul_smul Z x, hx, zero_smul, zero_add] at e
  rw [hd, separate Z x hx hsep _ _ h, add_zero]

end SingularCoordinate

#print axioms SingularCoordinate.separate
#print axioms SingularCoordinate.detect
