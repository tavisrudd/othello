import TavisRudd.Papers.FourOrderEdges.Combinatorics.Triangles
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Choose
import Mathlib.Tactic.ByContra
import Mathlib.Tactic.Push

/-!
# Four orders and the complement degree

Choose a clique by keeping a representative for each of the four maxima.
Repeated representatives cost nothing in the objective. Each common
neighbor determines a triangle. Two vertices with the same triangle would
give a two-coloring of its vertices in which every edge uses both colors.
-/

open Finset

namespace TavisRudd.Papers.FourOrderEdges.Clique

variable {V : Type*} (r : Fin 4 → V → ℕ)

/-- Axes on which x ranks strictly higher than y. -/
def wins (x y : V) : Finset (Fin 4) := univ.filter fun i => r i y < r i x

/-- Good balanced pairs. Every outsider beats both endpoints on one axis
and each endpoint wins on exactly two axes. -/
def edge (x y : V) : Prop :=
  x ≠ y ∧ (wins r x y).card = 2 ∧ (wins r y x).card = 2 ∧
    ∀ z, z ≠ x → z ≠ y → ∃ a, a ∈ wins r z x ∧ a ∈ wins r z y

private theorem reverseEdge {x y : V} (h : edge r x y) : edge r y x := by
  refine ⟨h.1.symm, h.2.2.1, h.2.1, ?_⟩
  intro z hz hy
  obtain ⟨a, hx, hy⟩ := h.2.2.2 z hy hz
  exact ⟨a,hy,hx⟩

/-- Four clique representatives attain coordinate maxima against every
vertex that can join the clique, including the representatives themselves. -/
theorem representatives [Fintype V] [Nonempty V] :
    ∃ k : Fin 4 → V, (∀ i j, k i = k j ∨ edge r (k i) (k j)) ∧
      ∀ x, (∀ j, x = k j ∨ edge r x (k j)) → ∀ i, r i x ≤ r i (k i) := by
  classical
  let S : Finset (Fin 4 → V) := univ.filter fun k =>
    ∀ i j, k i = k j ∨ edge r (k i) (k j)
  obtain ⟨v⟩ := ‹Nonempty V›
  have hn : S.Nonempty := ⟨fun _ => v, mem_filter.mpr ⟨mem_univ _, fun _ _ => .inl rfl⟩⟩
  obtain ⟨k,hk,maximal⟩ := exists_max_image S (fun k => ∑ i, r i (k i)) hn
  have pair := (mem_filter.mp hk).2
  refine ⟨k, pair, ?_⟩
  intro x hx i
  by_contra! lt
  let l := fun j => if j = i then x else k j
  have good : l ∈ S := by
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    intro a b
    dsimp [l]
    split <;> split
    · exact .inl rfl
    · exact hx b
    · exact (hx a).imp Eq.symm (reverseEdge r)
    · exact pair a b
  apply (maximal l good).not_gt
  apply sum_lt_sum
  · intro j _
    by_cases e : j = i
    · subst j
      simpa [l] using lt.le
    · simp [l, e]
  · exact ⟨i, mem_univ _, by simpa [l] using lt⟩

private theorem commonTriangle (k : Fin 4 → V)
    (pair : ∀ i j, k i = k j ∨ edge r (k i) (k j))
    (bound : ∀ x, (∀ j, x = k j ∨ edge r x (k j)) → ∀ i, r i x ≤ r i (k i))
    (x : V) (hx : ∀ i, edge r x (k i)) :
    ∃ T : Finset (Fin 4), T.card = 3 ∧ ∀ s : Finset (Fin 4),
      (∃ i, wins r x (k i) = s) ↔ s.card = 2 ∧ s ⊆ T := by
  apply Triangles.classify (fun i => wins r x (k i)) (fun i => (hx i).2.1)
  · intro i j
    rcases pair i j with e | h
    · rw [e]
      obtain ⟨a,ha⟩ := card_pos.mp (show 0 < (wins r x (k j)).card by rw [(hx j).2.1]; decide)
      exact ⟨a,ha,ha⟩
    · exact h.2.2.2 x (hx i).1 (hx j).1
  · intro a
    exact ⟨a, fun h => (bound x (fun j => .inr (hx j)) a).not_gt (mem_filter.mp h).2⟩

private theorem colors (k : Fin 4 → V) {x y : V} (ne : x ≠ y)
    (hy : ∀ i, edge r y (k i)) (hx : ∀ i, edge r x (k i))
    {a b : Fin 4} (h : ∃ i, wins r x (k i) = {a,b}) :
    r a y < r a x ∨ r b y < r b x := by
  obtain ⟨i,e⟩ := h
  obtain ⟨t,ht,ht'⟩ := (hy i).2.2.2 x ne (hx i).1
  rw [e, mem_insert, mem_singleton] at ht'
  rcases ht' with rfl | rfl
  · exact .inl (mem_filter.mp ht).2
  · exact .inr (mem_filter.mp ht).2

/-- The complement degree bound for the graph of good balanced pairs.
An upper bound Δ suffices. No adjacency between common neighbors is assumed.
Strict ranks from four linear orders satisfy the stated rank convention. -/
theorem complement_bound [Fintype V] [Nonempty V] (Δ : ℕ)
    (degree : ∀ u, ∀ S : Finset V, (∀ x ∈ S, x ≠ u ∧ ¬edge r x u) → S.card ≤ Δ) :
    Fintype.card V ≤ 4 * Δ + 8 := by
  classical
  obtain ⟨k,pair,bound⟩ := representatives r
  let C := univ.filter fun x => ∀ i, edge r x (k i)
  have adj (x : V) (hx : x ∈ C) : ∀ i, edge r x (k i) := (mem_filter.mp hx).2
  choose T size tri using fun x : C => commonTriangle r k pair bound x (adj x x.property)
  have inj : Function.Injective T := by
    intro x y eq
    by_contra ne
    have diff : x.val ≠ y.val := fun h => ne (Subtype.ext h)
    obtain ⟨a,b,c,ab,ac,bc,ht⟩ := card_eq_three.mp (size x)
    have toggle (i j : Fin 4) (ij : i ≠ j) (hi : i ∈ T x) (hj : j ∈ T x) :
        (r i y < r i x ↔ ¬ r j y < r j x) := by
      have good : ({i,j} : Finset (Fin 4)).card = 2 ∧ ({i,j} : Finset (Fin 4)) ⊆ T x :=
        ⟨card_eq_two.mpr ⟨i,j,ij,rfl⟩, insert_subset hi (singleton_subset_iff.mpr hj)⟩
      have h := colors r k diff (adj y y.property) (adj x x.property) ((tri x _).mpr good)
      rw [eq] at good
      have g := colors r k diff.symm (adj x x.property) (adj y y.property) ((tri y _).mpr good)
      omega
    have ha : a ∈ T x := by simp [ht]
    have hb : b ∈ T x := by simp [ht]
    have hc : c ∈ T x := by simp [ht]
    have u := toggle a b ab ha hb
    have v := toggle a c ac ha hc
    have w := toggle b c bc hb hc
    tauto
  have small : C.card ≤ 4 := by
    let f : C → ↥((univ : Finset (Fin 4)).powersetCard 3) :=
      fun x => ⟨T x, mem_powersetCard.mpr ⟨subset_univ _, size x⟩⟩
    have h := Fintype.card_le_of_injective f (fun _ _ e => inj (congrArg Subtype.val e))
    simpa [card_powersetCard, show Nat.choose 4 3 = 4 by decide] using h
  let M := fun i => univ.filter fun x => x ≠ k i ∧ ¬edge r x (k i)
  have cover : (univ : Finset V) ⊆ C ∪ univ.image k ∪ univ.biUnion M := by
    intro x _
    by_cases h : ∀ i, edge r x (k i)
    · exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨mem_univ _,h⟩))
    push Not at h
    obtain ⟨i,hi⟩ := h
    by_cases e : x = k i
    · exact mem_union_left _ (mem_union_right _ (mem_image.mpr ⟨i,mem_univ _,e.symm⟩))
    · exact mem_union_right _ (mem_biUnion.mpr ⟨i,mem_univ _,mem_filter.mpr ⟨mem_univ _,e,hi⟩⟩)
  have misses : (univ.biUnion M).card ≤ 4 * Δ := by
    apply card_biUnion_le.trans
    calc
      _ ≤ ∑ _i : Fin 4, Δ := sum_le_sum fun i _ => degree (k i) (M i) (fun _ h => (mem_filter.mp h).2)
      _ = _ := by simp
  have reps : (univ.image k).card ≤ 4 := card_image_le.trans (by simp)
  have h := (card_le_card cover).trans (card_union_le _ _)
  rw [card_univ] at h
  have g := card_union_le C (univ.image k)
  omega

end TavisRudd.Papers.FourOrderEdges.Clique
