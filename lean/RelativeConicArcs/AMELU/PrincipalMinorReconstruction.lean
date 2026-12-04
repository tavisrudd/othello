import RelativeConicArcs.AMELU.ProjectiveAssociationCoordinates
import RelativeConicArcs.AMELU.SystematicAssociationCutRank

/-!
# Principal-minor reconstruction for systematic association matrices

The reconstruction principle used here is Raphael Loewy's Theorem 1 in
“Principal minors and diagonal similarity of matrices” (1986),
DOI 10.1016/0024-3795(86)90015-7. Its hypotheses on one matrix are
irreducibility and a rank condition on proper cuts with at least two
indices on each side. Its conclusion allows diagonal similarity to the
matrix or its transpose. We state this principle as a proposition and
take its proof as an explicit argument. For systematic MDS association
matrices the cut conditions follow from the parameters of the row code.
-/

namespace RelativeConicArcs.AMELU

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [Field K]

/-- Conjugation by an invertible diagonal matrix in the given order of
indices. The witness gives its diagonal entries in the ground field. -/
def IsMarkedDiagonalSimilarity (X Y : Matrix ι ι K) : Prop :=
  ∃ d : ι → K, (∀ i, d i ≠ 0) ∧
    Y = Matrix.diagonal d * X * Matrix.diagonal (fun i => (d i)⁻¹)

/-- The no-cut principal-minor reconstruction principle for matrices on
a fixed finite index set over a field. Irreducibility means that every
proper nonempty subset has a nonzero entry directed to its complement.
For a partition with parts of size at least two, either crossing block
may witness the rank bound. Equality of all principal minors then gives
diagonal similarity, possibly after transposing the first matrix. -/
def NoCutPrincipalMinorReconstruction (ι K : Type*) [Fintype ι] [DecidableEq ι]
    [Field K] : Prop :=
  ∀ X Y : Matrix ι ι K, 4 ≤ Fintype.card ι →
    (∀ T : Finset ι, T.Nonempty → Tᶜ.Nonempty →
      ∃ i : T, ∃ j : ↥(Tᶜ : Finset ι), X i.val j.val ≠ 0) →
    (∀ T : Finset ι, 2 ≤ T.card → 2 ≤ Tᶜ.card →
      2 ≤ (X.submatrix (Subtype.val : T → ι) (Subtype.val : ↥(Tᶜ : Finset ι) → ι)).rank ∨
      2 ≤ (X.submatrix (Subtype.val : ↥(Tᶜ : Finset ι) → ι) (Subtype.val : T → ι)).rank) →
    (∀ T : Finset ι, (X.submatrix (Subtype.val : T → ι) Subtype.val).det =
      (Y.submatrix (Subtype.val : T → ι) Subtype.val).det) →
    IsMarkedDiagonalSimilarity X Y ∨ IsMarkedDiagonalSimilarity X.transpose Y

/-- In the no-cut reconstruction principle, only the first systematic row
code must have the MDS parameters. The base coordinate forces the
comparison block to be invertible.
Proportional signed complementary coordinates then give diagonal similarity
of the associated matrices up to transposition, in the original labels. -/
theorem systematicAssociation_similar_or_transpose_of_reconstruction {m : ℕ} [DecidableEq K]
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e))
    (hα : ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate B σ) :
    IsMarkedDiagonalSimilarity (Matrix.fromBlocks 0 A A⁻¹ 0) (Matrix.fromBlocks 0 B B⁻¹ 0) ∨
    IsMarkedDiagonalSimilarity (Matrix.fromBlocks 0 A A⁻¹ 0).transpose
      (Matrix.fromBlocks 0 B B⁻¹ 0) := by
  have hM : HasNonzeroMaximalMinors (systematicGeneratorMatrix A) :=
    systematicGenerator_minor_ne_zero_of_isMDSCode2m A e hC
  have hA : A.det ≠ 0 := hM Function.Embedding.inr
  have hB : B.det ≠ 0 := by
    obtain ⟨c, _, hc⟩ := hα
    intro hz
    exact hA (by simpa only [systematicAssociationCoordinate_one, hz, mul_zero] using hc 1)
  apply hrec
  · simp only [Fintype.card_sum, Fintype.card_fin]
    omega
  · exact systematicAssociation_exists_ne_zero_across_cut hM
  · intro T hT hTc
    exact Or.inl (systematicAssociation_no_rankOne_cut hM T hT hTc)
  · exact (systematicAssociation_proportional_iff_principalMinors_eq A B hA hB).mp hα

end RelativeConicArcs.AMELU
