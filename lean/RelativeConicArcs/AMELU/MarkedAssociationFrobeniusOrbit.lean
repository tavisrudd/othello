import RelativeConicArcs.AMELU.MarkedAssociationClassification
import RelativeConicArcs.AMELU.PrimeFieldFrobeniusPowers
import RelativeConicArcs.AMELU.SystematicAssociationFieldMap
import RelativeConicArcs.AMELU.SystematicFieldTwistMDS

/-!
# Common Frobenius orbits of marked association tensors and row codes

Fix a systematic half and its labelling. Over any field, twisting every
entry by a single automorphism transports each signed association
coordinate and the entire marked row code. For a half-rate MDS source
of length at least four, no-cut principal-minor reconstruction gives the
classification for each specified automorphism. Over a finite field a
single bounded Frobenius exponent then suffices for the whole tensor or
code. The statements concern classical code equivalence.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- After applying one automorphism to every letter, an invertible
coordinate scaling sends the twisted code or its Euclidean dual onto
the comparison code. Both codes have the same ordered coordinates. -/
def MarkedTwistEquivalentOrDual (τ : K ≃+* K)
    (C D : Submodule K (GenericBasisLabel m K)) : Prop :=
  MarkedDiagonallyEquivalent (fieldTwistCode τ C) D ∨
    MarkedDiagonallyEquivalent (FiniteGeom.dualCode (fieldTwistCode τ C)) D

private theorem exists_nonzero_scale_symm {I : Type*} (f g : I → K) :
    (∃ c : K, c ≠ 0 ∧ ∀ i, f i = c * g i) ↔
    ∃ c : K, c ≠ 0 ∧ ∀ i, g i = c * f i := by
  constructor <;> rintro ⟨c, hc, h⟩ <;>
    exact ⟨c⁻¹, inv_ne_zero hc, fun i => by rw [h i, ← mul_assoc, inv_mul_cancel₀ hc, one_mul]⟩

/-- Dividing by the base coordinate removes the common projective factor.
If the source base is nonzero, equality of the normalized families on every
ordering also forces the comparison base to be nonzero. -/
theorem systematicAssociation_twist_proportional_iff_normalized
    (τ : K ≃+* K) (A B : Matrix (Fin m) (Fin m) K) (hA : A.det ≠ 0) :
    (∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ)) ↔
    ∀ σ, systematicAssociationCoordinate B σ / B.det =
      τ (systematicAssociationCoordinate A σ / A.det) := by
  have ht : τ A.det ≠ 0 := (map_ne_zero τ).mpr hA
  constructor
  · rintro ⟨c, hc, he⟩ σ
    have hb := he 1
    simp only [systematicAssociationCoordinate_one] at hb
    rw [he σ, hb, map_div₀, mul_div_mul_left _ _ hc]
  · intro he
    have hbase := he 1
    simp only [systematicAssociationCoordinate_one, div_self hA, map_one] at hbase
    have hB : B.det ≠ 0 := by
      intro hz
      simpa [hz] using hbase
    refine ⟨B.det / τ A.det, div_ne_zero hB ht, fun σ => ?_⟩
    have hx := he σ
    rw [map_div₀] at hx
    field_simp [hB, ht] at hx ⊢
    linear_combination hx

/-- For any specified field automorphism, marked equivalence after its
coordinatewise action, possibly followed by duality, makes the target
signed vector proportional to its action on the source signed vector. -/
theorem systematicAssociation_proportional_of_markedTwistEquivalentOrDual
    (τ : K ≃+* K) (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : MarkedTwistEquivalentOrDual τ (systematicRowCode A e) (systematicRowCode B e)) :
    ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ) := by
  rw [MarkedTwistEquivalentOrDual, fieldTwistCode_systematicRowCode] at h
  apply (exists_nonzero_scale_symm _ _).mp
  obtain ⟨c, hc, he⟩ := h.elim (systematicAssociation_proportional_of_markedEquivalent _ B e)
    (systematicAssociation_proportional_of_markedDualEquivalent _ B e)
  exact ⟨c, hc, fun σ => (systematicAssociationCoordinate_map τ.toRingHom A σ).symm.trans (he σ)⟩

/-- For an MDS source, the same specified automorphism witnesses the
tensor comparison and the comparison of marked row codes up to duality.
No-cut principal-minor reconstruction is supplied for the tensor-to-code
direction. Only the first row code is assumed MDS. -/
theorem systematicAssociation_proportional_iff_markedTwistEquivalentOrDual [DecidableEq K]
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (τ : K ≃+* K) (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) :
    (∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ)) ↔
    MarkedTwistEquivalentOrDual τ (systematicRowCode A e) (systematicRowCode B e) := by
  constructor
  · intro h
    obtain ⟨c, hc, he⟩ := (exists_nonzero_scale_symm _ _).mp h
    rw [MarkedTwistEquivalentOrDual, fieldTwistCode_systematicRowCode]
    apply systematicRowCode_equivalent_or_dual_of_proportional hrec hm _ B e
      (isMDSCode2m_systematicRowCode_map τ A e (by omega) hC)
    exact ⟨c, hc, fun σ => (systematicAssociationCoordinate_map τ.toRingHom A σ).trans (he σ)⟩
  · exact systematicAssociation_proportional_of_markedTwistEquivalentOrDual τ A B e

section FiniteField

variable (p : ℕ) [Fact p.Prime] [Finite K] [Algebra (ZMod p) K] [DecidableEq K]

/-- The orbit of the projective association under the prime-field Galois
group classifies marked systematic MDS row codes up to diagonal scaling
and Euclidean duality, assuming no-cut principal-minor reconstruction. -/
theorem systematicAssociation_galoisOrbit_iff_markedTwistEquivalentOrDual
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) :
    (∃ τ : K ≃ₐ[ZMod p] K, ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ)) ↔
    ∃ τ : K ≃ₐ[ZMod p] K, MarkedTwistEquivalentOrDual τ.toRingEquiv
      (systematicRowCode A e) (systematicRowCode B e) := by
  exact exists_congr fun τ =>
    systematicAssociation_proportional_iff_markedTwistEquivalentOrDual hrec hm τ.toRingEquiv A B e hC

/-- For each individual exponent below the field degree, the same power
of Frobenius passes the signed-tensor test and the marked-code test. -/
theorem systematicAssociation_frobeniusPower_iff_markedTwistEquivalentOrDual
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) (j : Fin (Module.finrank (ZMod p) K)) :
    (∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m), systematicAssociationCoordinate B σ =
      c * systematicAssociationCoordinate A σ ^ (p ^ (j : ℕ))) ↔
    MarkedTwistEquivalentOrDual (primeFieldFrobeniusPower p K j).toRingEquiv
      (systematicRowCode A e) (systematicRowCode B e) := by
  simp_rw [← primeFieldFrobeniusPower_apply p K j]
  exact systematicAssociation_proportional_iff_markedTwistEquivalentOrDual hrec hm
      (primeFieldFrobeniusPower p K j).toRingEquiv A B e hC

/-- The normalized test compares signed coordinates using one bounded
exponent and no projective scalar. The comparison code retains all its
marks and the first code alone is assumed MDS. -/
theorem systematicAssociation_normalizedFrobenius_iff_markedTwistEquivalentOrDual
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) (j : Fin (Module.finrank (ZMod p) K)) :
    (∀ σ, systematicAssociationCoordinate B σ / B.det =
      (systematicAssociationCoordinate A σ / A.det) ^ (p ^ (j : ℕ))) ↔
    MarkedTwistEquivalentOrDual (primeFieldFrobeniusPower p K j).toRingEquiv
      (systematicRowCode A e) (systematicRowCode B e) := by
  let τ := (primeFieldFrobeniusPower p K j).toRingEquiv
  have hA : A.det ≠ 0 := systematicGenerator_minor_ne_zero_of_isMDSCode2m A e hC Function.Embedding.inr
  have h := (systematicAssociation_twist_proportional_iff_normalized τ A B hA).symm.trans
    (systematicAssociation_proportional_iff_markedTwistEquivalentOrDual hrec hm τ A B e hC)
  simp_rw [← primeFieldFrobeniusPower_apply p K j]
  exact h

/-- A finite-field orbit comparison can be written using the ordinary
power x ↦ x^(p^j) for a single exponent smaller than the field degree.
The marked code comparison ranges over the full prime-field Galois group. -/
theorem systematicAssociation_boundedFrobenius_iff_markedGaloisEquivalentOrDual
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) :
    (∃ j : Fin (Module.finrank (ZMod p) K), ∃ c : K, c ≠ 0 ∧
      ∀ σ : Equiv.Perm (Fin m ⊕ Fin m), systematicAssociationCoordinate B σ =
        c * systematicAssociationCoordinate A σ ^ (p ^ (j : ℕ))) ↔
    ∃ τ : K ≃ₐ[ZMod p] K, MarkedTwistEquivalentOrDual τ.toRingEquiv
      (systematicRowCode A e) (systematicRowCode B e) := by
  rw [← systematicAssociation_galoisOrbit_iff_markedTwistEquivalentOrDual p hrec hm A B e hC]
  constructor
  · rintro ⟨j, c, hc, h⟩
    exact ⟨primeFieldFrobeniusPower p K j, c, hc, fun σ => by
      rw [primeFieldFrobeniusPower_apply]; exact h σ⟩
  · rintro ⟨τ, c, hc, h⟩
    obtain ⟨j, rfl⟩ := (primeFieldFrobeniusPower_bijective p K).surjective τ
    exact ⟨j, c, hc, fun σ => by simpa only [primeFieldFrobeniusPower_apply] using h σ⟩

end FiniteField

/-- Over the prime field itself every prime-field automorphism fixes
every signed coordinate, so its projective orbit test reduces to ordinary
proportionality. This holds even for raw vectors with zero entries. -/
theorem systematicAssociation_primeFieldOrbit_iff_proportional (p : ℕ) [Fact p.Prime]
    (A B : Matrix (Fin m) (Fin m) (ZMod p)) :
    (∃ τ : ZMod p ≃ₐ[ZMod p] ZMod p, ∃ c : ZMod p, c ≠ 0 ∧
      ∀ σ, systematicAssociationCoordinate B σ = c * τ (systematicAssociationCoordinate A σ)) ↔
    ∃ c : ZMod p, c ≠ 0 ∧ ∀ σ,
      systematicAssociationCoordinate B σ = c * systematicAssociationCoordinate A σ := by
  constructor
  · rintro ⟨τ, c, hc, h⟩
    have ht (x : ZMod p) : τ x = x := τ.commutes x
    exact ⟨c, hc, fun σ => (h σ).trans (congrArg (c * ·) (ht _))⟩
  · rintro ⟨c, hc, h⟩
    exact ⟨AlgEquiv.refl, c, hc, h⟩

end RelativeConicArcs.AMELU
