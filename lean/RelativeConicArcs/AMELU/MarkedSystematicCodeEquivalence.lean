import RelativeConicArcs.AMELU.PrincipalMinorReconstruction
import RelativeConicArcs.AMELU.SystematicGaleRowCode
import RelativeConicArcs.AMELU.SystematicRowScaling

/-!
# Marked code equivalence from diagonal similarity

Conjugating an association matrix by an invertible diagonal matrix rescales
the rows and columns of its upper-right block. These scalings give an
invertible coordinatewise map of the corresponding systematic row codes.
Transposition replaces the upper-right block by the transpose of its
inverse. A sign on one coordinate half identifies the resulting code
with the Euclidean dual in the original coordinate order.
-/

namespace RelativeConicArcs.AMELU

variable {m : ℕ} {K : Type*} [Field K]

/-- Two codes on the same marked coordinates are diagonally equivalent
when multiplication by a nonzero ground-field element at each coordinate
maps the first code onto the second. -/
def MarkedDiagonallyEquivalent (C D : Submodule K (GenericBasisLabel m K)) : Prop :=
  ∃ s : GenericBasisLabel m K, (∀ i, s i ≠ 0) ∧ C.map (diagonalScaleLinearMap s) = D

private theorem markedEquivalent_of_row_column_scaling
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (l r : Fin m → K) (hl : ∀ i, l i ≠ 0) (hr : ∀ j, r j ≠ 0)
    (h : ∀ i j, B i j = l i * A i j * r j) :
    MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e) :=
  ⟨systematicRowScaling e l r, systematicRowScaling_ne_zero e l r hl hr,
    systematicRowCode_map_diagonalScale A B e l r hl h⟩

private theorem upperRight_scaling_of_diagonalSimilarity
    (X : Matrix (Fin m ⊕ Fin m) (Fin m ⊕ Fin m) K) (B : Matrix (Fin m) (Fin m) K)
    (h : IsMarkedDiagonalSimilarity X (Matrix.fromBlocks 0 B B⁻¹ 0)) :
    ∃ l r : Fin m → K, (∀ i, l i ≠ 0) ∧ (∀ j, r j ≠ 0) ∧
      ∀ i j, B i j = l i * X (Sum.inl i) (Sum.inr j) * r j := by
  obtain ⟨d, hd, hXY⟩ := h
  refine ⟨fun i => d (.inl i), fun j => (d (.inr j))⁻¹, fun i => hd _, fun j => inv_ne_zero (hd _), ?_⟩
  intro i j
  simpa using congrArg (fun M : Matrix (Fin m ⊕ Fin m) (Fin m ⊕ Fin m) K =>
    M (Sum.inl i) (Sum.inr j)) hXY

/-- Diagonal similarity of two systematic association matrices gives an
invertible coordinatewise scaling between their row codes. -/
theorem systematicRowCode_equivalent_of_diagonalSimilarity
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (h : IsMarkedDiagonalSimilarity (Matrix.fromBlocks 0 A A⁻¹ 0)
      (Matrix.fromBlocks 0 B B⁻¹ 0)) :
    MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e) := by
  obtain ⟨l, r, hl, hr, he⟩ := upperRight_scaling_of_diagonalSimilarity _ B h
  exact markedEquivalent_of_row_column_scaling A B e l r hl hr he

/-- Similarity to the transposed association matrix gives an invertible
coordinatewise scaling from the Euclidean dual of the first row code to
the second row code, in the same marked coordinates. -/
theorem systematicDualCode_equivalent_of_transposeDiagonalSimilarity
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hA : A.det ≠ 0)
    (h : IsMarkedDiagonalSimilarity (Matrix.fromBlocks 0 A A⁻¹ 0).transpose
      (Matrix.fromBlocks 0 B B⁻¹ 0)) :
    MarkedDiagonallyEquivalent (FiniteGeom.dualCode (systematicRowCode A e))
      (systematicRowCode B e) := by
  rw [← systematicRowCode_neg_inv_transpose_eq_dualCode A e hA]
  obtain ⟨l, r, hl, hr, he⟩ := upperRight_scaling_of_diagonalSimilarity _ B h
  apply markedEquivalent_of_row_column_scaling _ B e (fun i => -l i) r (fun i => neg_ne_zero.mpr (hl i)) hr
  intro i j
  simpa using he i j

/-- With no-cut principal-minor reconstruction supplied, proportional
signed association coordinates identify the systematic row code up to
coordinatewise scaling and Euclidean duality. Only the first generator
is assumed to have MDS parameters. -/
theorem systematicRowCode_equivalent_or_dual_of_proportional {m : ℕ} [DecidableEq K]
    (hrec : NoCutPrincipalMinorReconstruction (Fin m ⊕ Fin m) K) (hm : 2 ≤ m)
    (A B : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e))
    (hα : ∃ c : K, c ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin m ⊕ Fin m),
      systematicAssociationCoordinate A σ = c * systematicAssociationCoordinate B σ) :
    MarkedDiagonallyEquivalent (systematicRowCode A e) (systematicRowCode B e) ∨
      MarkedDiagonallyEquivalent (FiniteGeom.dualCode (systematicRowCode A e))
        (systematicRowCode B e) := by
  obtain h | h := systematicAssociation_similar_or_transpose_of_reconstruction hrec hm A B e hC hα
  · exact Or.inl (systematicRowCode_equivalent_of_diagonalSimilarity A B e h)
  · have hA : A.det ≠ 0 := systematicGenerator_minor_ne_zero_of_isMDSCode2m A e hC Function.Embedding.inr
    exact Or.inr (systematicDualCode_equivalent_of_transposeDiagonalSimilarity A B e hA h)

end RelativeConicArcs.AMELU
