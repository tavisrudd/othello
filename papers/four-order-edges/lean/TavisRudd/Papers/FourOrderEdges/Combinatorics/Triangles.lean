import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Tauto

/-!
# Intersecting pairs without a common point

A pair and two witnesses missing its respective endpoints force
a triangle. Repetitions in the indexed family are allowed.
-/

open Finset

namespace TavisRudd.Papers.FourOrderEdges.Triangles

variable {α ι : Type*} [DecidableEq α]

private theorem identify {s : Finset α} (size : s.card = 2) {a b : α}
    (ne : a ≠ b) (ha : a ∈ s) (hb : b ∈ s) : s = {a,b} := by
  symm
  apply eq_of_subset_of_card_le
  · exact insert_subset ha (singleton_subset_iff.mpr hb)
  · simp [size, ne]

private theorem meet {s : Finset α} {a b : α}
    (h : ∃ x, x ∈ s ∧ x ∈ ({a,b} : Finset α)) : a ∈ s ∨ b ∈ s := by
  obtain ⟨x, hx, h⟩ := h
  simp only [mem_insert, mem_singleton] at h
  rcases h with rfl | rfl
  · exact Or.inl hx
  · exact Or.inr hx

/-- Pairwise meeting pairs avoiding every point are precisely the three
edges on a three-element support. The index type may repeat edges. -/
theorem classify [Nonempty ι] (F : ι → Finset α) (size : ∀ i, (F i).card = 2)
    (hit : ∀ i j, ∃ a, a ∈ F i ∧ a ∈ F j) (miss : ∀ a, ∃ i, a ∉ F i) :
    ∃ T : Finset α, T.card = 3 ∧ ∀ s : Finset α,
      (∃ i, F i = s) ↔ s.card = 2 ∧ s ⊆ T := by
  obtain ⟨i⟩ := ‹Nonempty ι›
  obtain ⟨a,b,ab,hi⟩ := card_eq_two.mp (size i)
  obtain ⟨j,aj⟩ := miss a
  obtain ⟨k,bk⟩ := miss b
  have ends (l : ι) : a ∈ F l ∨ b ∈ F l := by
    have h := hit l i
    rw [hi] at h
    exact meet h
  have bj := (ends j).resolve_left aj
  have ak := (ends k).resolve_right bk
  obtain ⟨c,cj,ck⟩ := hit j k
  have ac : a ≠ c := fun h => aj (h.symm ▸ cj)
  have bc : b ≠ c := fun h => bk (h.symm ▸ ck)
  have hj := identify (size j) bc bj cj
  have hk := identify (size k) ac ak ck
  refine ⟨{a,b,c}, card_eq_three.mpr ⟨a,b,c,ab,ac,bc,rfl⟩, ?_⟩
  intro s
  have cases' (hs : s.card = 2) (e : a ∈ s ∨ b ∈ s)
      (f : b ∈ s ∨ c ∈ s) (g : a ∈ s ∨ c ∈ s) :
      s = {a,b} ∨ s = {b,c} ∨ s = {a,c} := by
    by_cases ha : a ∈ s
    · rcases f with hb | hc
      · exact .inl (identify hs ab ha hb)
      · exact .inr (.inr (identify hs ac ha hc))
    · exact .inr (.inl (identify hs bc (e.resolve_left ha) (g.resolve_left ha)))
  constructor
  · rintro ⟨l,rfl⟩
    refine ⟨size l, ?_⟩
    have f := hit l j
    have g := hit l k
    rw [hj] at f
    rw [hk] at g
    rcases cases' (size l) (ends l) (meet f) (meet g) with h | h | h <;>
      rw [h] <;> simp [insert_subset_iff]
  · rintro ⟨hs,sub⟩
    have two : (a ∈ s ∨ b ∈ s) ∧ (b ∈ s ∨ c ∈ s) ∧ (a ∈ s ∨ c ∈ s) := by
      obtain ⟨u,v,uv,rfl⟩ := card_eq_two.mp hs
      have hu := sub (mem_insert_self u {v})
      have hv := sub (mem_insert_of_mem (mem_singleton_self v) : v ∈ ({u,v} : Finset α))
      simp only [mem_insert, mem_singleton] at hu hv ⊢
      rcases hu with rfl | rfl | rfl <;> rcases hv with rfl | rfl | rfl <;> simp_all
    rcases cases' hs two.1 two.2.1 two.2.2 with h | h | h
    · exact ⟨i, hi.trans h.symm⟩
    · exact ⟨j, hj.trans h.symm⟩
    · exact ⟨k, hk.trans h.symm⟩

/-- The three distinct spokes of a star meet pairwise but have support
of size four. They all contain zero. -/
theorem star :
    (∀ i : Fin 3, ({0, i.succ} : Finset (Fin 4)).card = 2) ∧
    (∀ i : Fin 3, 0 ∈ ({0, i.succ} : Finset (Fin 4))) ∧
    (∀ a : Fin 4, ∃ i : Fin 3, a ∈ ({0, i.succ} : Finset (Fin 4))) := by
  decide

end TavisRudd.Papers.FourOrderEdges.Triangles
