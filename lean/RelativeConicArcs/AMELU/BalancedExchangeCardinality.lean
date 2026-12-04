import RelativeConicArcs.AMELU.BalancedColumnShuffle

/-!
# Cardinalities of exchanges between column blocks

A permutation carries the first block of columns onto a set of the same
size. Its image consists of the left destinations that stay in the same
block and the right destinations reached from the left block. Counting
those two parts shows that block exchanges are balanced.
-/

namespace RelativeConicArcs.AMELU

/-- A permutation of two equal-sized blocks sends equally many columns
from left to right and from right to left. -/
theorem associationExchangeIndices_balanced {ι : Type*} [Fintype ι]
    (σ : Equiv.Perm (ι ⊕ ι)) :
    (associationExchangeIndices σ).toLeft.card =
      (associationExchangeIndices σ).toRight.card := by
  classical
  let T := associationExchangeIndices σ
  let e : ι ↪ ι ⊕ ι :=
    ⟨fun i => σ (Sum.inl i), fun _ _ h => Sum.inl_injective (σ.injective h)⟩
  have hmem (j : ι ⊕ ι) : j ∈ Finset.univ.map e ↔ (σ.symm j).isLeft = true := by
    simp only [Finset.mem_map, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨i, hi⟩
      have hs : σ.symm j = Sum.inl i := σ.symm_apply_eq.mpr hi.symm
      rw [hs]
      rfl
    · intro h
      rcases hj : σ.symm j with i | i
      · exact ⟨i, (σ.symm_apply_eq.mp hj).symm⟩
      · simp [hj] at h
  have hselected : Finset.univ.map e = T.toLeftᶜ.disjSum T.toRight := by
    ext (i | i)
    · rw [hmem, Finset.inl_mem_disjSum, Finset.mem_compl, Finset.mem_toLeft]
      cases h : (σ.symm (Sum.inl i)).isLeft <;> simp [T, associationExchangeIndices, h]
    · rw [hmem, Finset.inr_mem_disjSum, Finset.mem_toRight]
      simp [T, associationExchangeIndices]
  have hcard := congrArg Finset.card hselected
  rw [Finset.card_map, Finset.card_univ, Finset.card_disjSum, Finset.card_compl] at hcard
  exact Nat.add_left_cancel ((Nat.sub_add_cancel (Finset.card_le_univ T.toLeft)).trans hcard)

/-- The exchange sets of permutations of two equal-sized blocks are exactly
the subsets with the same number of left and right destination indices. -/
theorem exists_associationExchangeIndices_eq_iff_balanced {ι : Type*} [Fintype ι]
    (T : Finset (ι ⊕ ι)) :
    (∃ σ, associationExchangeIndices σ = T) ↔ T.toLeft.card = T.toRight.card := by
  constructor
  · rintro ⟨σ, rfl⟩
    exact associationExchangeIndices_balanced σ
  · exact exists_associationExchangeIndices_eq_of_balanced T

end RelativeConicArcs.AMELU
