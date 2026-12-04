import RelativeConicArcs.AMELU.SystematicCodeFieldTwist

/-!
# Field automorphisms preserve the MDS parameters

A coordinatewise field automorphism induces bijections on the code and
on its projections. Hence a length-`2m` code of positive dimension `m`
and distance `m+1` retains these parameters after twisting.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K] [DecidableEq K]

/-- A code with the exact MDS parameters `[2m,m,m+1]`, with positive `m`,
has the same parameters after applying a field automorphism coordinatewise. -/
theorem isMDSCode2m_fieldTwistCode (τ : K ≃+* K) (hm : 0 < m)
    {C : Submodule K (GenericBasisLabel m K)} (hC : IsMDSCode2m C) :
    IsMDSCode2m (fieldTwistCode τ C) := by
  classical
  let pull : fieldTwistCode τ C ≃ C :=
    { toFun := fun x => ⟨fun p => τ.symm (x.1 p), (mem_fieldTwistCode_iff τ C _).mp x.2⟩
      invFun := fun x =>
        ⟨fun p => τ (x.1 p), (mem_fieldTwistCode_iff τ C _).mpr (by simp [x.2])⟩
      left_inv := fun x => Subtype.ext (funext fun p => τ.apply_symm_apply (x.1 p))
      right_inv := fun x => Subtype.ext (funext fun p => τ.symm_apply_apply (x.1 p)) }
  apply (isMDSCode2m_iff_projection_bijective hm _).mpr
  intro S hS
  let push : (S → K) ≃ (S → K) := Equiv.piCongrRight (fun _ => τ.toEquiv)
  have hproj :
      (genericCodeProjection (fieldTwistCode τ C) S :
        fieldTwistCode τ C → S → K) =
          push ∘ (genericCodeProjection C S : C → S → K) ∘ pull := by
    funext x i
    exact (τ.apply_symm_apply (x.1 i)).symm
  rw [hproj]
  exact push.bijective.comp ((genericCodeProjection_bijective hC hS).comp pull.bijective)

/-- Entrywise application of a field automorphism to the square block of a
systematic generator preserves exact MDS parameters with fixed labels. -/
theorem isMDSCode2m_systematicRowCode_map (τ : K ≃+* K)
    (A : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hm : 0 < m) (hC : IsMDSCode2m (systematicRowCode A e)) :
    IsMDSCode2m (systematicRowCode (A.map τ) e) := by
  rw [← fieldTwistCode_systematicRowCode τ A e]
  exact isMDSCode2m_fieldTwistCode τ hm hC

end RelativeConicArcs.AMELU
