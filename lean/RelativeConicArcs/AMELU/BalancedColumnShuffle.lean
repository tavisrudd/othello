import Mathlib.Data.Finset.Sum
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Sum
import Mathlib.Logic.Equiv.Set

/-!
# Balanced exchanges between two column blocks

Consider two copies of a finite index type as left and right column blocks.
A permutation changes the block of every column whose destination and source
lie on opposite sides. Every subset with equal numbers of left and right
columns occurs as a set of such destinations.
-/

namespace RelativeConicArcs.AMELU

/-- The destination indices whose preimages under the permutation come
from the opposite column block. -/
def associationExchangeIndices {ι : Type*} [Fintype ι]
    (σ : Equiv.Perm (ι ⊕ ι)) : Finset (ι ⊕ ι) :=
  Finset.univ.filter (fun j => j.isLeft ≠ (σ.symm j).isLeft)

/-- If a subset of destinations contains equally many indices from the two
column blocks, it is the exchange set of some permutation of the columns. -/
theorem exists_associationExchangeIndices_eq_of_balanced {ι : Type*} [Fintype ι]
    (T : Finset (ι ⊕ ι)) (h : T.toLeft.card = T.toRight.card) :
    ∃ σ, associationExchangeIndices σ = T := by
  classical
  let S : Finset (ι ⊕ ι) := T.toLeftᶜ.disjSum T.toRight
  let selected : Set (ι ⊕ ι) := S
  have hS : S.card = Fintype.card ι := by
    rw [show S = T.toLeftᶜ.disjSum T.toRight from rfl, Finset.card_disjSum,
      Finset.card_compl, ← h, Nat.sub_add_cancel (Finset.card_le_univ _)]
  have hLeft : Fintype.card selected = Fintype.card ι :=
    (Fintype.card_coe S).trans hS
  have hRight : Fintype.card (selectedᶜ : Set (ι ⊕ ι)) = Fintype.card ι := by
    change Fintype.card {j // j ∉ selected} = Fintype.card ι
    rw [Fintype.card_subtype_compl, show Fintype.card {j // j ∈ selected} =
      Fintype.card ι from hLeft, Fintype.card_sum, Nat.add_sub_cancel]
  let left : ι ≃ selected := Fintype.equivOfCardEq hLeft.symm
  let right : ι ≃ (selectedᶜ : Set (ι ⊕ ι)) := Fintype.equivOfCardEq hRight.symm
  let σ := (Equiv.sumCongr left right).trans (Equiv.Set.sumCompl selected)
  have hsource (j : ι ⊕ ι) : (σ.symm j).isLeft = decide (j ∈ selected) := by
    change ((Equiv.sumCongr left right).symm ((Equiv.Set.sumCompl selected).symm j)).isLeft =
      decide (j ∈ selected)
    by_cases hj : j ∈ selected
    · rw [Equiv.Set.sumCompl_symm_apply_of_mem hj]
      simp [hj, Sum.isLeft]
    · rw [Equiv.Set.sumCompl_symm_apply_of_notMem hj]
      simp [hj, Sum.isLeft]
  refine ⟨σ, ?_⟩
  ext j
  simp only [associationExchangeIndices, Finset.mem_filter, Finset.mem_univ, true_and, hsource]
  rcases j with j | j
  · change true ≠ decide (Sum.inl j ∈ selected) ↔ _
    simp [selected, S]
  · change false ≠ decide (Sum.inr j ∈ selected) ↔ _
    simp [selected, S]

end RelativeConicArcs.AMELU
