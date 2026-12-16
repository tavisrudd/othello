import Mathlib.GroupTheory.Index

/-!
# Counting translations with an arbitrary field subgroup

The normal subgroup is the translation kernel C of the linear
representation. The subgroup H corresponding to a field need not
be normal. We use only a bijection of coset spaces.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.RelativeIndex

variable {G : Type*} [Group G]

/-- The cosets of the intersection in C correspond to the cosets
of H in the product CH. Normality is required only of C. -/
theorem relIndex_join (C H : Subgroup G) [C.Normal] :
    H.relIndex C = H.relIndex (C ⊔ H) := by
  let i := Subgroup.quotientSubgroupOfEmbeddingOfLE H
    (show C ≤ C ⊔ H from le_sup_left)
  refine Nat.card_congr (Equiv.ofBijective i ⟨i.injective, ?_⟩)
  intro x
  obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective x
  obtain ⟨c, hc, h, hh, he⟩ := Subgroup.mem_sup_of_normal_left.mp g.property
  refine ⟨QuotientGroup.mk (⟨c, hc⟩ : C), ?_⟩
  dsimp only [i]
  rw [Subgroup.quotientSubgroupOfEmbeddingOfLE_apply_mk, QuotientGroup.eq]
  change c⁻¹ * g.val ∈ H
  rw [← he, inv_mul_cancel_left]
  exact hh

/-- The index of the intersection in a normal subgroup divides the
index in the whole group, including the case of infinite index. -/
theorem relIndex_dvd (C H : Subgroup G) [C.Normal] :
    H.relIndex C ∣ H.index := by
  rw [relIndex_join C H]
  exact Subgroup.relIndex_dvd_index_of_le le_sup_right

/-- The size of a translation quotient divides the field subgroup's
index if every element of the intersection has trivial translation. -/
theorem card_dvd_index {W : Type*} [Group W] (C H : Subgroup G) [C.Normal]
    (f : C →* W) (hf : Function.Surjective f)
    (hz : ∀ c : C, c.val ∈ H → f c = 1) :
    Nat.card W ∣ H.index := by
  have hle : H.subgroupOf C ≤ f.ker := fun c hc => hz c hc
  have hcard : f.ker.index = Nat.card W :=
    Nat.card_congr (QuotientGroup.quotientKerEquivOfSurjective f hf).toEquiv
  rw [← hcard]
  exact (Subgroup.index_dvd_of_le hle).trans (relIndex_dvd C H)

end TavisRudd.Papers.Sym5FanoFamily.RelativeIndex
