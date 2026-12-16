import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.ByContra

/-!
# Visible scores on a finite partially ordered set

Use positive thresholds. The number of scores reaching each threshold,
capped at k+1, encodes the top list including multiplicities. Zero
padding is implicit. All predecessor comparisons are strict in the
cell order and weak in the score order.
-/

open Finset

namespace TavisRudd.Papers.EditRobustSummaries.Visibility

variable {A : Type*} [Fintype A] [PartialOrder A] [DecidableLT A]

/-- Cells at or below b with score at least t. -/
def cone [DecidableLE A] (s : A → ℕ) (t : ℕ) (b : A) : Finset A :=
  univ.filter fun x => x ≤ b ∧ t ≤ s x

/-- Strict predecessors at threshold t. -/
def pred (s : A → ℕ) (t : ℕ) (b : A) : Finset A :=
  univ.filter fun x => x < b ∧ t ≤ s x

/-- Keep the score if at most k predecessors reach it. Zero remains zero. -/
def visible (k : ℕ) (s : A → ℕ) (x : A) : ℕ :=
  if (pred s (s x) x).card ≤ k then s x else 0

/-- Capped threshold counts encode the top k+1 scores with multiplicity. -/
def top [DecidableLE A] (k : ℕ) (s : A → ℕ) (b : A) (t : ℕ) : ℕ :=
  min (k+1) (cone s t b).card

/-- In any ordering that assigns smaller places to strict predecessors
at threshold t, a cell in the first k+1 places has at most k such
predecessors. Places start at zero. -/
theorem first (k t : ℕ) (s : A → ℕ) (x : A) (place : A → ℕ)
    (inj : Function.Injective place)
    (before : ∀ y < x, t ≤ s y → place y < place x) (early : place x ≤ k) :
    (pred s t x).card ≤ k := by
  have h : (pred s t x).card ≤ (range (place x)).card := by
    apply card_le_card_of_injOn place _ inj.injOn
    intro y hy
    obtain ⟨_,lt,le⟩ := mem_filter.mp hy
    exact mem_range.mpr (before y lt le)
  rw [card_range] at h
  exact h.trans early

/-- A positive threshold retained with at most k predecessors cannot
exceed the visible score. At the cell's own score this recovers it. -/
theorem retained (k t : ℕ) (s : A → ℕ) (x : A) (h : t ≤ s x)
    (small : (pred s t x).card ≤ k) : visible k s x = s x := by
  apply if_pos
  apply le_trans _ small
  apply card_le_card
  intro y hy
  obtain ⟨u,lt,le⟩ := mem_filter.mp hy
  exact mem_filter.mpr ⟨u,lt,h.trans le⟩

/-- Taking the visible part only decreases scores. -/
theorem decrease (k : ℕ) (s : A → ℕ) (x : A) : visible k s x ≤ s x := by
  unfold visible
  split <;> simp

/-- A nonempty set has an element with no strictly smaller member. -/
theorem minimal_cell (D : Finset A) (h : D.Nonempty) :
    ∃ a ∈ D, ∀ x < a, x ∉ D := by
  let lower := fun a : A => univ.filter fun x => x < a
  obtain ⟨a,ha,least⟩ := exists_min_image D (fun x => (lower x).card) h
  refine ⟨a,ha,?_⟩
  intro x hx mem
  apply (least x mem).not_gt
  apply card_lt_card
  constructor
  · intro y hy
    exact mem_filter.mpr ⟨mem_univ _, ((mem_filter.mp hy).2).trans hx⟩
  · intro sub
    exact lt_irrefl x (mem_filter.mp (sub (mem_filter.mpr ⟨mem_univ _,hx⟩))).2

/-- If any threshold witness is lost, more than k retained witnesses
remain. Choose a minimal lost witness and count all its predecessors. -/
theorem reserve [DecidableLE A] (k t : ℕ) (s : A → ℕ) (b : A) :
    cone s t b = cone (visible k s) t b ∨ k < (cone (visible k s) t b).card := by
  let D := (cone s t b).filter fun x => visible k s x < t
  by_cases h : D.Nonempty
  · right
    obtain ⟨a,ha,minimal⟩ := minimal_cell D h
    obtain ⟨mem,lt⟩ := mem_filter.mp ha
    obtain ⟨_,ab,sa⟩ := mem_filter.mp mem
    have big : k < (pred s t a).card := by
      by_contra! small
      rw [retained k t s a sa small] at lt
      exact lt.not_ge sa
    apply big.trans_le
    apply card_le_card
    intro y hy
    obtain ⟨u,ya,sy⟩ := mem_filter.mp hy
    have yb := ya.le.trans ab
    refine mem_filter.mpr ⟨u,yb,?_⟩
    by_contra! lost
    exact minimal y ya (mem_filter.mpr ⟨mem_filter.mpr ⟨u,yb,sy⟩,lost⟩)
  · left
    ext y
    constructor
    · intro hy
      obtain ⟨u,yb,_⟩ := mem_filter.mp hy
      exact mem_filter.mpr ⟨u,yb,le_of_not_gt (fun lt => h ⟨y,mem_filter.mpr ⟨hy,lt⟩⟩)⟩
    · intro hy
      obtain ⟨u,yb,le⟩ := mem_filter.mp hy
      exact mem_filter.mpr ⟨u,yb,le.trans (decrease k s y)⟩

/-- Erasing hidden scores preserves the full capped threshold table. -/
theorem top_visible [DecidableLE A] (k : ℕ) (s : A → ℕ) : top k s = top k (visible k s) := by
  funext b t
  unfold top
  rcases reserve k t s b with e | big
  · rw [e]
  · have sub : cone (visible k s) t b ⊆ cone s t b := by
      intro y hy
      obtain ⟨u,yb,le⟩ := mem_filter.mp hy
      exact mem_filter.mpr ⟨u,yb,le.trans (decrease k s y)⟩
    have le := card_le_card sub
    omega

/-- The positive cells of the visible part are themselves visible.
This implies idempotence and characterizes the image. -/
theorem thin (k : ℕ) (s : A → ℕ) :
    (∃ f, visible k f = s) ↔ ∀ a, 0 < s a → (pred s (s a) a).card ≤ k := by
  constructor
  · rintro ⟨f,rfl⟩ a pos
    have small : (pred f (f a) a).card ≤ k := by
      by_contra h
      simp [visible,h] at pos
    rw [retained k (f a) f a le_rfl small]
    apply le_trans _ small
    apply card_le_card
    intro y hy
    obtain ⟨u,lt,le⟩ := mem_filter.mp hy
    exact mem_filter.mpr ⟨u,lt,le.trans (decrease k f y)⟩
  · intro h
    refine ⟨s,?_⟩
    funext a
    by_cases pos : 0 < s a
    · exact retained k (s a) s a le_rfl (h a pos)
    · exact le_antisymm (decrease k s a) (by omega)

end TavisRudd.Papers.EditRobustSummaries.Visibility
