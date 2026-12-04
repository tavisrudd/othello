import RelativeConicArcs.AMELU.SystematicGaleRowCode

/-!
# Field automorphisms and systematic codes

A field automorphism acts coordinatewise on a linear code. Its image is
again a linear code, and twisting the systematic code of `[I | A]` is the
systematic code of `[I | τ(A)]` in the same labelled coordinates.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- The coordinatewise image of a linear code under a field automorphism. -/
def fieldTwistCode (τ : K ≃+* K) (C : Submodule K (GenericBasisLabel m K)) :
    Submodule K (GenericBasisLabel m K) where
  carrier := {x | (fun p => τ.symm (x p)) ∈ C}
  zero_mem' := by
    change (fun p => τ.symm ((0 : GenericBasisLabel m K) p)) ∈ C
    convert C.zero_mem using 1 <;> ext p <;> simp
  add_mem' := by
    intro x y hx hy
    change (fun p => τ.symm ((x + y) p)) ∈ C
    simpa only [Pi.add_apply, map_add, ← Pi.add_def] using C.add_mem hx hy
  smul_mem' := by
    intro a x hx
    change (fun p => τ.symm ((a • x) p)) ∈ C
    have h := C.smul_mem (τ.symm a) hx
    convert h using 1 <;> ext p <;> simp

/-- Membership in a twisted code is membership of the inverse-twisted word
in the original code. -/
theorem mem_fieldTwistCode_iff (τ : K ≃+* K)
    (C : Submodule K (GenericBasisLabel m K)) (x : GenericBasisLabel m K) :
    x ∈ fieldTwistCode τ C ↔ (fun p => τ.symm (x p)) ∈ C := Iff.rfl

/-- Twisting a systematic row code maps every entry of its right block by
the same field automorphism while preserving the coordinate labelling. -/
theorem fieldTwistCode_systematicRowCode (τ : K ≃+* K)
    (A : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m) :
    fieldTwistCode τ (systematicRowCode A e) = systematicRowCode (A.map τ) e := by
  classical
  ext x
  rw [mem_fieldTwistCode_iff, mem_systematicRowCode_iff, mem_systematicRowCode_iff]
  constructor
  · intro h
    funext j
    have hj := congrFun h j
    simp only [Matrix.vecMul_apply_eq_sum] at hj ⊢
    have hh := congrArg τ hj
    simpa [map_sum, map_mul] using hh
  · intro h
    funext j
    have hj := congrFun h j
    simp only [Matrix.vecMul_apply_eq_sum] at hj ⊢
    have hh := congrArg τ.symm hj
    simpa [map_sum, map_mul] using hh

end RelativeConicArcs.AMELU
