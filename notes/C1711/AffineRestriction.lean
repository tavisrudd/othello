import Mathlib.Algebra.Group.Subgroup.Defs
import Mathlib.Algebra.GroupWithZero.Action.Basic
import Mathlib.Tactic.Abel

/-!
# Restriction and translation of a Galois cocycle

Vanishing of invariants gives injectivity on restriction without
an index condition. A scalar acting by minus one rules out an
inflated nontrivial class when doubling is invertible. On a fixed
quotient row the square of a translated lift doubles the translation.
-/

namespace AffineRestriction

variable {G V : Type*} [Group G] [AddCommGroup V] [DistribMulAction G V]

/-- The inhomogeneous left cocycle equation. -/
def IsCocycle (z : G → V) : Prop :=
  ∀ g h, z (g * h) = z g + g • z h

/-- A primitive for a restricted cocycle already works on the whole group
when the normal subgroup has no fixed vectors. -/
theorem primitive_extends (H : Subgroup G) (hn : H.Normal)
    (hf : ∀ x : V, (∀ h ∈ H, h • x = x) → x = 0)
    {z : G → V} (hz : IsCocycle z) (m : V)
    (hm : ∀ h ∈ H, z h = h • m - m) (g : G) :
    z g = g • m - m := by
  let d (a : G) := z a - (a • m - m)
  have hd : IsCocycle d := by
    intro a b
    unfold d
    rw [hz, mul_smul, smul_sub, smul_sub]
    abel
  have hzero (a : G) (ha : a ∈ H) : d a = 0 := sub_eq_zero.mpr (hm a ha)
  apply sub_eq_zero.mp
  apply hf (d g)
  intro h hh
  have e := hd h g
  rw [hzero h hh, zero_add] at e
  have e' := hd g (g⁻¹ * h * g)
  rw [hzero _ (hn.conj_mem' h hh g), smul_zero, add_zero] at e'
  rw [← mul_assoc, ← mul_assoc, mul_inv_cancel, one_mul] at e'
  exact e.symm.trans e'

/-- If a minus scalar commutes with the group up to the kernel of a
cocycle then a half of its negative value is a global primitive. -/
theorem scalar_primitive {z : G → V} (hz : IsCocycle z)
    (s : G) (hs : ∀ v : V, s • v = -v)
    (hcomm : ∀ g, z (s * g) = z (g * s))
    (hd : Function.Injective (fun v : V => v + v))
    (m : V) (hm : m + m = -z s) (g : G) :
    z g = g • m - m := by
  have e := hcomm g
  rw [hz, hz, hs] at e
  apply hd
  change z g + z g = (g • m - m) + (g • m - m)
  calc
    _ = z s - (z s + -z g) + z g := by abel
    _ = g • (m + m) - (m + m) := by rw [e, hm, smul_neg]; abel
    _ = _ := by rw [smul_add]; abel

/-- A row fixed by the chosen lift detects twice the added translation. -/
theorem square_translation {W : Type*} [AddCommGroup W]
    {z : G → V} (hz : IsCocycle z) (row : V →+ W)
    (s k : G) (hs : ∀ v, row (s • v) = row v)
    (hk : ∀ v : V, k • v = v) :
    row (z ((k * s)^2)) = row (z (s^2)) + (row (z k) + row (z k)) := by
  unfold IsCocycle at hz
  simp only [pow_two, hz, mul_smul, map_add, hk, hs]
  abel

end AffineRestriction

#print axioms AffineRestriction.primitive_extends
#print axioms AffineRestriction.scalar_primitive
#print axioms AffineRestriction.square_translation
