import RelativeConicArcs.AMELU.SystematicCodeFieldTwist

/-!
# Field automorphisms and dual codes

Coordinatewise application of a field automorphism commutes with taking the
orthogonal complement for the standard coordinate dot product.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- Twisting a linear code and taking its coordinate-dot-product dual commute. -/
theorem fieldTwistCode_dualCode (τ : K ≃+* K)
    (C : Submodule K (GenericBasisLabel m K)) :
    fieldTwistCode τ (FiniteGeom.dualCode C) = FiniteGeom.dualCode (fieldTwistCode τ C) := by
  classical
  ext y
  rw [mem_fieldTwistCode_iff, FiniteGeom.mem_dualCode, FiniteGeom.mem_dualCode]
  constructor
  · intro h x hx
    have hx' : (fun p => τ.symm (x p)) ∈ C := hx
    have hh := h _ hx'
    apply τ.symm.injective
    simpa [dotProduct, map_sum, map_mul] using hh
  · intro h x hx
    have hx' : (fun p => τ (x p)) ∈ fieldTwistCode τ C := by
      change (fun p => τ.symm (τ (x p))) ∈ C
      simpa using hx
    have hh := h _ hx'
    apply τ.injective
    simpa [dotProduct, map_sum, map_mul] using hh

end RelativeConicArcs.AMELU
