import RelativeConicArcs.AMELU.EqualPhaseFourierDuality
import RelativeConicArcs.AMELU.EqualPhasePermutationAction
import RelativeConicArcs.AMELU.FieldTwistDualCode
import RelativeConicArcs.AMELU.MarkedAssociationFrobeniusOrbit
import RelativeConicArcs.AMELU.ProductUnitaryAutomorphismGroup

/-!
# Fixed-party local unitaries from marked code equivalences

Coordinate multipliers and a common field automorphism act by basis
permutations. For a half-dimensional code, tensor Fourier transform
implements Euclidean duality. All three actions preserve the specified
phase of the target vector.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Fintype K] [DecidableEq K]

/-- Exact vector equality under a product of local unitaries, keeping
the given labels of all tensor factors. -/
def FixedPartyUnitaryTransport (ψ φ : GenericState m K) : Prop :=
  ∃ U : GenericParty m → LocalMatrix K,
    (∀ i, IsUnitaryMatrix (U i)) ∧ genericLocalAction U ψ = φ

theorem FixedPartyUnitaryTransport.trans {ψ φ ξ : GenericState m K}
    (h₁ : FixedPartyUnitaryTransport ψ φ) (h₂ : FixedPartyUnitaryTransport φ ξ) :
    FixedPartyUnitaryTransport ψ ξ := by
  obtain ⟨U, hU, he⟩ := h₁
  obtain ⟨V, hV, hf⟩ := h₂
  exact ⟨fun i => V i * U i, fun i => (hV i).mul (hU i), by
    rw [genericLocalAction_mul, he, hf]⟩

theorem FixedPartyUnitaryTransport.locallyUnitaryEquivalent {ψ φ : GenericState m K}
    (h : FixedPartyUnitaryTransport ψ φ) : GenericLocallyUnitaryEquivalent ψ φ := by
  obtain ⟨U, hU, he⟩ := h
  have hp : genericPermuteState (1 : Equiv.Perm (GenericParty m)) ψ = ψ := rfl
  exact ⟨1, U, 1, hU, by simp, by simpa only [hp, one_smul] using he⟩

variable [Field K]

private theorem transport_fieldTwist (τ : K ≃+* K) (C : Submodule K (GenericBasisLabel m K)) :
    FixedPartyUnitaryTransport (genericEqualPhaseState C) (genericEqualPhaseState (fieldTwistCode τ C)) :=
  ⟨_, fun _ => localPermutationMatrix_isUnitary _, genericLocalAction_equalPhaseState_fieldTwist τ C⟩

private theorem transport_diagonal {C D : Submodule K (GenericBasisLabel m K)}
    (h : MarkedDiagonallyEquivalent C D) :
    FixedPartyUnitaryTransport (genericEqualPhaseState C) (genericEqualPhaseState D) := by
  obtain ⟨s, hs, rfl⟩ := h
  exact ⟨_, fun _ => localPermutationMatrix_isUnitary _, genericLocalAction_equalPhaseState_diagonalScale s hs C⟩

/-- A marked, diagonally scaled field twist of a half-dimensional linear
code or its dual is realized exactly on equal-phase states by local
unitaries. This implication applies to every such code over a finite field. -/
theorem fixedPartyUnitaryTransport_of_markedTwistEquivalentOrDual (τ : K ≃+* K)
    (C D : Submodule K (GenericBasisLabel m K)) (hC : Module.finrank K C = m)
    (h : MarkedTwistEquivalentOrDual τ C D) :
    FixedPartyUnitaryTransport (genericEqualPhaseState C) (genericEqualPhaseState D) := by
  rcases h with hd | hd
  · exact (transport_fieldTwist τ C).trans (transport_diagonal hd)
  · rw [← fieldTwistCode_dualCode τ C] at hd
    let χ := finiteFieldAdditiveCharacter K
    have hχ : χ ≠ 1 := finiteFieldAdditiveCharacter_ne_one K
    have hf : FixedPartyUnitaryTransport (genericEqualPhaseState C)
        (genericEqualPhaseState (FiniteGeom.dualCode C)) :=
      ⟨_, fun _ => finiteFieldFourierMatrix_isUnitary χ hχ,
        genericLocalAction_fourier_equalPhaseState_dual χ hχ C hC⟩
    exact (hf.trans (transport_fieldTwist τ (FiniteGeom.dualCode C))).trans (transport_diagonal hd)

/-- On a common systematic chart, the Galois-orbit test on signed
association coordinates supplies a fixed-party product unitary, assuming
no-cut principal-minor reconstruction and the MDS parameters of the source. -/
theorem fixedPartyUnitaryTransport_of_systematicAssociation_galoisOrbit
    (p : ℕ) [Fact p.Prime] [Algebra (ZMod p) K]
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e))
    (hα : ∃ τ : K ≃ₐ[ZMod p] K, ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ)) :
    FixedPartyUnitaryTransport (genericEqualPhaseState (systematicRowCode A e))
      (genericEqualPhaseState (systematicRowCode B e)) := by
  obtain ⟨τ, hτ⟩ := (systematicAssociation_galoisOrbit_iff_markedTwistEquivalentOrDual
    p hrec hm A B e hC).mp hα
  exact fixedPartyUnitaryTransport_of_markedTwistEquivalentOrDual τ.toRingEquiv _ _ hC.1 hτ

end RelativeConicArcs.AMELU
