import RelativeConicArcs.AMELU.OffDiagonalCutRank
import RelativeConicArcs.AMELU.SystematicGeneratorMinors
import RelativeConicArcs.AMELU.SystematicMDSRank

/-!
# Cut ranks of the systematic MDS association matrix

Suppose every maximal minor of the generator `[I | A]` is nonzero over
a field. For any subset of the two blocks of indices, the rank from that
subset to its complement in the matrix with off-diagonal blocks `A` and
`A⁻¹` is the smaller of the two sizes. In particular a proper nonempty
cut always has a nonzero entry across it, and a cut with at least two
indices on either side has crossing rank at least two.
-/

namespace RelativeConicArcs.AMELU

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [Field K]

/-- Nonvanishing of all generator minors is preserved on replacing the
systematic block by its inverse. The second block itself supplies
invertibility of `A`. -/
theorem systematicMDS_inverse {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A)) :
    HasNonzeroMaximalMinors (systematicGeneratorMatrix A⁻¹) := by
  have hd : A.det ≠ 0 := hA (Function.Embedding.inr)
  intro c
  rw [systematicGenerator_inv_minor A hd c]
  exact mul_ne_zero (A.isUnit_nonsing_inv_det (isUnit_iff_ne_zero.mpr hd)).ne_zero
    (hA (c.trans (Equiv.sumComm ι ι).toEmbedding))

/-- The rank on any chosen row set and column set is the sum of the two
maximal rectangular ranks in the opposite halves of the association matrix. -/
theorem systematicAssociation_restriction_rank {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A))
    (T U : Finset (ι ⊕ ι)) :
    ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
      (Subtype.val : T → ι ⊕ ι) (Subtype.val : U → ι ⊕ ι)).rank =
      min T.toLeft.card U.toRight.card + min T.toRight.card U.toLeft.card := by
  rw [rank_offDiagonal_restriction]
  have hr (D : Matrix ι ι K) (hD : TotallyNonsingular D) (X Y : Finset ι) :
      (D.submatrix (Subtype.val : X → ι) (Subtype.val : Y → ι)).rank =
        min X.card Y.card := by
    have h := rank_submatrix_eq_min_of_totallyNonsingular hD (r := X) (c := Y)
      ⟨Subtype.val, Subtype.val_injective⟩ ⟨Subtype.val, Subtype.val_injective⟩
    change (D.submatrix (Subtype.val : X → ι) (Subtype.val : Y → ι)).rank =
      min (Fintype.card X) (Fintype.card Y) at h
    exact h.trans (congrArg₂ min (Fintype.card_coe _) (Fintype.card_coe _))
  rw [hr A (totallyNonsingular_of_systematicMDS hA),
      hr A⁻¹ (totallyNonsingular_of_systematicMDS (systematicMDS_inverse hA))]

/-- For a cut of the systematic association matrix of an MDS generator,
the actual crossing submatrix has rank equal to the smaller side of the cut. -/
theorem systematicAssociation_cutRank {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A))
    (T : Finset (ι ⊕ ι)) :
    ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
      (Subtype.val : T → ι ⊕ ι) (Subtype.val : ↥(Tᶜ : Finset _) → ι ⊕ ι)).rank =
      min T.card Tᶜ.card := by
  rw [systematicAssociation_restriction_rank hA]
  have hl : Tᶜ.toLeft = T.toLeftᶜ := by ext i; simp
  have hr : Tᶜ.toRight = T.toRightᶜ := by ext i; simp
  rw [hl, hr, Finset.card_compl, Finset.card_compl, Finset.card_compl, Fintype.card_sum]
  have ht := T.card_toLeft_add_card_toRight
  have ha := Finset.card_le_univ T.toLeft
  have hb := Finset.card_le_univ T.toRight
  omega

/-- The cut-rank formula follows from the dimension and minimum-distance
definition of an MDS code for the systematic row generator, with any
bijection relabelling the code coordinates. -/
theorem systematicAssociation_cutRank_of_isMDSCode2m {m : ℕ} [DecidableEq K]
    (A : Matrix (Fin m) (Fin m) K) (e : Fin m ⊕ Fin m ≃ GenericParty m)
    (hC : IsMDSCode2m (systematicRowCode A e)) (T : Finset (Fin m ⊕ Fin m)) :
    ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
      (Subtype.val : T → Fin m ⊕ Fin m) (Subtype.val : ↥(Tᶜ : Finset _) → Fin m ⊕ Fin m)).rank =
      min T.card Tᶜ.card :=
  systematicAssociation_cutRank (systematicGenerator_minor_ne_zero_of_isMDSCode2m A e hC) T

/-- If each side has at least two indices, the rank from the first side
to the second is at least two. The same statement applies to the reverse
crossing block by taking the complementary subset. -/
theorem systematicAssociation_no_rankOne_cut {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A))
    (T : Finset (ι ⊕ ι)) (hT : 2 ≤ T.card) (hTc : 2 ≤ Tᶜ.card) :
    2 ≤ ((Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
      (Subtype.val : T → ι ⊕ ι) (Subtype.val : ↥(Tᶜ : Finset _) → ι ⊕ ι)).rank := by
  rw [systematicAssociation_cutRank hA]
  exact le_min hT hTc

/-- Every nonempty proper subset has a nonzero entry directed across its
cut. Equivalently, no permutation makes the matrix block triangular with
two nonempty diagonal blocks. This is irreducibility over an arbitrary
field in the coordinate sense. -/
theorem systematicAssociation_exists_ne_zero_across_cut {A : Matrix ι ι K}
    (hA : HasNonzeroMaximalMinors (systematicGeneratorMatrix A))
    (T : Finset (ι ⊕ ι)) (hT : T.Nonempty) (hTc : Tᶜ.Nonempty) :
    ∃ i : T, ∃ j : ↥(Tᶜ : Finset _), (Matrix.fromBlocks 0 A A⁻¹ 0) i.val j.val ≠ 0 := by
  by_contra! hall
  have hz : (Matrix.fromBlocks 0 A A⁻¹ 0).submatrix
      (Subtype.val : T → ι ⊕ ι) (Subtype.val : ↥(Tᶜ : Finset _) → ι ⊕ ι) = 0 := by
    ext i j
    exact hall i j
  have hr := systematicAssociation_cutRank hA T
  rw [hz, Matrix.rank_zero] at hr
  exact (ne_of_gt (lt_min (Finset.card_pos.mpr hT) (Finset.card_pos.mpr hTc))) hr.symm

end RelativeConicArcs.AMELU
