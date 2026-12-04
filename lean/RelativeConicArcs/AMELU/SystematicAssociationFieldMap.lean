import RelativeConicArcs.AMELU.AssociationPrincipalMinor

/-!
# Ring maps on systematic association coordinates

A homomorphism of commutative rings takes each signed complementary-minor
coordinate of the systematic generator `[I | A]` to the corresponding
coordinate for the generator with the entrywise image of `A`.
-/

namespace RelativeConicArcs.AMELU

variable {ι R S : Type*} [Fintype ι] [DecidableEq ι] [CommRing R] [CommRing S]

/-- A ring homomorphism commutes with each signed product of complementary
maximal minors of a systematic generator, with the column order fixed. -/
theorem systematicAssociationCoordinate_map (τ : R →+* S) (A : Matrix ι ι R)
    (σ : Equiv.Perm (ι ⊕ ι)) :
    systematicAssociationCoordinate (A.map τ) σ =
      τ (systematicAssociationCoordinate A σ) := by
  have hminor (c : ι → ι ⊕ ι) :
      ((systematicGeneratorMatrix (A.map τ)).submatrix id c).det =
        τ (((systematicGeneratorMatrix A).submatrix id c).det) := by
    rw [τ.map_det]
    apply congrArg Matrix.det
    ext i j
    change systematicGeneratorMatrix (A.map τ) i (c j) =
      τ (systematicGeneratorMatrix A i (c j))
    cases h : c j with
    | inl k =>
      change (1 : Matrix ι ι S) i k = τ ((1 : Matrix ι ι R) i k)
      simp only [Matrix.one_apply]
      split <;> simp
    | inr k => rfl
  simp only [systematicAssociationCoordinate, hminor, map_mul, map_intCast]

end RelativeConicArcs.AMELU
