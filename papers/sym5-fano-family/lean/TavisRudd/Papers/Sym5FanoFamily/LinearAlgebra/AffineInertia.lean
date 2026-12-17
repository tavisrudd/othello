import Mathlib.Algebra.CharP.Algebra
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.Field.ZMod
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.LinearAlgebra.Prod
import Mathlib.SetTheory.Cardinal.Finite

/-!
# Affine lifts of unipotent operators

For a linear part whose difference from the identity has sixth
power zero, one extra homogeneous coordinate gives a difference
whose seventh power is zero. The translation is unrestricted.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.AffineInertia

variable {p : ℕ} [Fact p.Prime] {V : Type*} [AddCommGroup V] [Module (ZMod p) V]

/-- On a vector space over the prime field of order p ≥ 7, every
affine map with nonidentity linear part L satisfying (L − 1)⁶ = 0
has order p under composition. -/
theorem order (hp : 7 ≤ p) (L : Module.End (ZMod p) V) (b : V)
    (hz : (L - 1) ^ (6 : ℕ) = 0) (hne : L ≠ 1) :
    orderOf (show Function.End V from fun x => L x + b) = p := by
  let f : Function.End V := fun x => L x + b
  let N := L - 1
  let D : Module.End (ZMod p) (V × ZMod p) :=
    { toFun := fun v => (N v.1 + v.2 • b, 0)
      map_add' := by intros; simp [add_smul, add_add_add_comm]
      map_smul' := by intros; simp [smul_add, mul_smul] }
  have step (n : ℕ) (v : V) :
      (D ^ n) (v, 0) = ((N ^ n) v, 0) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ', pow_succ' N, Module.End.mul_apply, ih]
      simp [D, Module.End.mul_apply]
  have kill : D ^ (7 : ℕ) = 0 := by
    apply LinearMap.ext
    intro v
    rw [show (7 : ℕ) = 6 + 1 from rfl, pow_succ, Module.End.mul_apply]
    change (D ^ 6) (N v.1 + v.2 • b, 0) = 0
    rw [step, show N ^ (6 : ℕ) = 0 from hz]
    rfl
  have top : D ^ p = 0 := pow_eq_zero_of_le hp kill
  haveI : CharP (Module.End (ZMod p) (V × ZMod p)) p :=
    charP_of_injective_algebraMap (algebraMap (ZMod p) _).injective p
  have pow : (D + 1) ^ p = 1 := by
    rw [add_pow_char_of_commute p (Commute.one_right D), top, zero_add, one_pow]
  have lift (n : ℕ) (x : V) :
      ((D + 1) ^ n) (x, 1) = (f^[n] x, 1) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ', Module.End.mul_apply, ih, Function.iterate_succ_apply']
      simp [D, N, f, sub_add_eq_add_sub]
  apply orderOf_eq_prime
  · funext x
    have h := lift p x
    rw [pow] at h
    exact congrArg Prod.fst h.symm
  · intro h
    have eq (x : V) : L x + b = x := congrFun h x
    have hb : b = 0 := by simpa using eq 0
    exact hne (LinearMap.ext fun x => by simpa [hb] using eq x)

/-- For a linear part L over the prime field of order p, the fixed
points of x ↦ Lx + b are empty or form a translate of ker(L − 1).
In particular a kernel of size p gives exactly zero or p points. -/
theorem fixed (L : Module.End (ZMod p) V) (b : V)
    (hk : Nat.card (LinearMap.ker (L - 1)) = p) :
    Nat.card {x : V // L x + b = x} = 0 ∨
    Nat.card {x : V // L x + b = x} = p := by
  by_cases h : ∃ y, L y + b = y
  · obtain ⟨y, hy⟩ := h
    have hb : L y = y - b := eq_sub_of_add_eq hy
    let e : {x : V // L x + b = x} ≃ LinearMap.ker (L - 1) :=
      { toFun := fun x => ⟨x.val - y, by
          rw [LinearMap.mem_ker, LinearMap.sub_apply, Module.End.one_apply,
            sub_eq_zero, map_sub, hb, eq_sub_of_add_eq x.property, sub_sub_sub_cancel_right]⟩
        invFun := fun z => ⟨z.val + y, by
          have hz := z.property
          rw [LinearMap.mem_ker, LinearMap.sub_apply, Module.End.one_apply, sub_eq_zero] at hz
          rw [map_add, hz, add_assoc, hy]⟩
        left_inv := fun x => Subtype.ext (sub_add_cancel _ _)
        right_inv := fun z => Subtype.ext (add_sub_cancel_right _ _) }
    exact Or.inr ((Nat.card_congr e).trans hk)
  · letI : IsEmpty {x : V // L x + b = x} := ⟨fun x => h ⟨x.val, x.property⟩⟩
    exact Or.inl (by simp)

end TavisRudd.Papers.Sym5FanoFamily.AffineInertia
