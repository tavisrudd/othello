import TavisRudd.Papers.EditRobustSummaries.Combinatorics.Visibility

/-!
# Distinguishing scores after common edits

A batch records the distinct updated cells and their last assigned
scores. A sequence yields such a batch, and writing one value per
cell realizes a batch. Queries are represented by their answers at
every positive threshold.
-/

open Finset

namespace TavisRudd.Papers.EditRobustSummaries.States

open Visibility

variable {A : Type*} [DecidableEq A]

/-- A threshold query after overwriting the cells in D by common scores u. -/
def hit [PartialOrder A] (s : A → ℕ) (D : Finset A) (u : A → ℕ) (b : A) (t : ℕ) : Prop :=
  ∃ x, x ≤ b ∧ t ≤ (if x ∈ D then u x else s x)

/-- Equality on all common batches of at most k distinct cells.
Testing every positive threshold determines the maximum including zero. -/
def equivalent [PartialOrder A] (k : ℕ) (s q : A → ℕ) : Prop :=
  ∀ D : Finset A, D.card ≤ k → ∀ u b t, 0 < t → (hit s D u b t ↔ hit q D u b t)

/-- Apply a sequence of assignments, listed most recent first.
The first matching assignment is the final score at that cell. -/
def replay (s : A → ℕ) : List (A × ℕ) → A → ℕ
  | [], x => s x
  | (a,v) :: rest, x => if x = a then v else replay s rest x

private theorem compress (L : List (A × ℕ)) :
    ∃ (D : Finset A) (u : A → ℕ), D.card ≤ L.length ∧
      ∀ (s : A → ℕ) x, replay s L x = if x ∈ D then u x else s x := by
  induction L with
  | nil => exact ⟨∅,fun _ => 0,by simp,by simp [replay]⟩
  | cons p rest ih =>
    obtain ⟨a,v⟩ := p
    obtain ⟨D,u,small,h⟩ := ih
    refine ⟨insert a D,fun x => if x = a then v else u x, ?_, ?_⟩
    · exact (card_insert_le a D).trans (Nat.succ_le_succ small)
    · intro s x
      by_cases e : x = a <;> simp [replay,e,h]

private theorem expand (L : List A) (u s : A → ℕ) (x : A) :
    replay s (L.map (fun a => (a,u a))) x = if x ∈ L then u x else s x := by
  induction L with
  | nil => simp [replay]
  | cons a rest ih =>
    by_cases h : x = a <;> simp [replay,h,ih]

/-- A budget of k sequential assignments gives exactly the common-batch
test, even when a cell is written several times. -/
theorem sequences [PartialOrder A] (k : ℕ) (s q : A → ℕ) :
    equivalent k s q ↔ ∀ L : List (A × ℕ), L.length ≤ k →
      ∀ b t, 0 < t → ((∃ x ≤ b, t ≤ replay s L x) ↔ (∃ x ≤ b, t ≤ replay q L x)) := by
  constructor
  · intro e L hl b t pos
    obtain ⟨D,u,d,h⟩ := compress L
    simp only [h]
    exact e D (d.trans hl) u b t pos
  · intro e D d u b t pos
    have h := e (D.toList.map (fun a => (a,u a))) (by simpa using d) b t pos
    simpa only [expand, mem_toList, hit] using h

variable [Fintype A] [PartialOrder A] [DecidableLE A]

private theorem batch (s : A → ℕ) (D : Finset A) (u : A → ℕ) (b : A) (t : ℕ) :
    hit s D u b t ↔ (∃ x ∈ D, x ≤ b ∧ t ≤ u x) ∨ ¬cone s t b ⊆ D := by
  constructor
  · rintro ⟨x,xb,h⟩
    split at h
    · exact .inl ⟨x,by assumption,xb,h⟩
    · rename_i hx
      exact .inr (fun sub => hx (sub (mem_filter.mpr ⟨mem_univ _,xb,h⟩)))
  · rintro (⟨x,hx,xb,h⟩ | h)
    · exact ⟨x,xb,by simpa [hx]⟩
    · obtain ⟨x,hx,nd⟩ := not_subset.mp h
      obtain ⟨_,xb,le⟩ := mem_filter.mp hx
      exact ⟨x,xb,by simpa [nd]⟩

/-- Restricting writes to scores at most S gives the same test.
Deletion alone suffices for necessity. The input scores may be
specialized to any fixed bound. -/
theorem legal_sequences (S k : ℕ) (s q : A → ℕ) :
    equivalent k s q ↔ ∀ L : List (A × ℕ), L.length ≤ k →
      (∀ p ∈ L, p.2 ≤ S) → ∀ b t, 0 < t →
      ((∃ x ≤ b, t ≤ replay s L x) ↔ (∃ x ≤ b, t ≤ replay q L x)) := by
  constructor
  · intro e L h _
    exact (sequences k s q).mp e L h
  intro h D d u b t pos
  let L := D.toList.map (fun a => (a,(fun _ : A => (0 : ℕ)) a))
  have legal : ∀ p ∈ L, p.2 ≤ S := by
    intro p hp
    obtain ⟨a,_,rfl⟩ := List.mem_map.mp hp
    exact Nat.zero_le _
  have zero : hit s D (fun _ => 0) b t ↔ hit q D (fun _ => 0) b t := by
    have e := h L (by simpa [L] using d) legal b t pos
    simpa only [L, expand, mem_toList, hit] using e
  have absent : ¬(∃ x ∈ D, x ≤ b ∧ t ≤ 0) := by
    rintro ⟨_,_,_,le⟩
    exact pos.not_ge le
  rw [batch,batch,or_iff_right absent,or_iff_right absent] at zero
  rw [batch,batch,zero]

variable [DecidableLT A]

/-- Suppressing hidden scores preserves every threshold answer after
a common batch, including when a written cell supplies the answer. -/
theorem after_edits (k : ℕ) (s : A → ℕ) (D : Finset A) (hD : D.card ≤ k)
    (u : A → ℕ) (b : A) (t : ℕ) :
    hit s D u b t ↔ hit (visible k s) D u b t := by
  rw [batch,batch]
  rcases reserve k t s b with eq | big
  · rw [eq]
  · have h : ¬cone (visible k s) t b ⊆ D :=
      fun sub => big.not_ge ((card_le_card sub).trans hD)
    have g : ¬cone s t b ⊆ D := by
      intro sub
      apply h
      intro x hx
      obtain ⟨u,xb,le⟩ := mem_filter.mp hx
      exact sub (mem_filter.mpr ⟨u,xb,le.trans (decrease k s x)⟩)
    exact iff_of_true (.inr g) (.inr h)

private theorem distinguish (k : ℕ) (s q : A → ℕ) (a : A)
    (small : visible k q a < visible k s a)
    (same : ∀ x < a, visible k s x = visible k q x) :
    top k s ≠ top k q ∧ ¬equivalent k s q := by
  let t := visible k s a
  let D := cone (visible k q) t a
  have pos : 0 < t := Nat.zero_lt_of_lt small
  have ha : a ∉ D := fun h => small.not_ge (mem_filter.mp h).2.2
  have hD : D.card ≤ k := by
    apply le_trans _ ((thin k (visible k s)).mp ⟨s,rfl⟩ a pos)
    apply card_le_card
    intro x hx
    obtain ⟨u,le,high⟩ := mem_filter.mp hx
    have lt : x < a := lt_of_le_of_ne le (fun e => ha (e ▸ hx))
    exact mem_filter.mpr ⟨u,lt,by rw [same x lt]; exact high⟩
  have eq : cone (visible k s) t a = insert a D := by
    ext x
    by_cases e : x = a
    · subst x
      simp [cone,t]
    rw [mem_insert, or_iff_right e]
    simp only [D, cone, mem_filter, mem_univ, true_and]
    exact and_congr_right fun le => by rw [same x (lt_of_le_of_ne le e)]
  constructor
  · intro h
    rw [top_visible k s,top_visible k q] at h
    have he := congrFun (congrFun h a) t
    change min (k+1) (cone (visible k s) t a).card = min (k+1) D.card at he
    rw [eq, card_insert_of_notMem ha] at he
    omega
  · intro h
    have he := h D hD (fun _ => 0) a t pos
    rw [after_edits k s D hD,after_edits k q D hD] at he
    have hitA : hit (visible k s) D (fun _ => 0) a t :=
      ⟨a,le_rfl,by simp [ha,t]⟩
    obtain ⟨x,xb,high⟩ := he.mp hitA
    split at high
    · exact pos.not_ge high
    · rename_i hx
      exact hx (mem_filter.mpr ⟨mem_univ _,xb,high⟩)

/-- Equal visible parts, equal capped top tables and agreement after
every permitted batch are equivalent for every finite partial order. -/
theorem states (k : ℕ) (s q : A → ℕ) :
    (equivalent k s q ↔ visible k s = visible k q) ∧
    (top k s = top k q ↔ visible k s = visible k q) := by
  have sep (ne : visible k s ≠ visible k q) : top k s ≠ top k q ∧ ¬equivalent k s q := by
    let D := univ.filter fun x => visible k s x ≠ visible k q x
    have hn : D.Nonempty := by
      by_contra h
      apply ne
      funext x
      exact Classical.byContradiction (fun diff => h ⟨x,mem_filter.mpr ⟨mem_univ _,diff⟩⟩)
    obtain ⟨a,ha,minimal⟩ := minimal_cell D hn
    have same (x) (lt : x < a) : visible k s x = visible k q x :=
      Classical.byContradiction (fun diff => minimal x lt (mem_filter.mpr ⟨mem_univ _,diff⟩))
    rcases lt_or_gt_of_ne (mem_filter.mp ha).2 with lt | gt
    · obtain ⟨nt,ne'⟩ := distinguish k q s a lt (fun x h => (same x h).symm)
      exact ⟨Ne.symm nt, fun h => ne' (fun D d u b t p => (h D d u b t p).symm)⟩
    · exact distinguish k s q a gt same
  refine ⟨⟨fun h => Classical.byContradiction (fun ne => (sep ne).2 h), ?_⟩,
    ⟨fun h => Classical.byContradiction (fun ne => (sep ne).1 h), ?_⟩⟩
  · intro eq D d u b t _
    rw [after_edits k s D d,after_edits k q D d,eq]
  · intro eq
    rw [top_visible k s,top_visible k q,eq]

end TavisRudd.Papers.EditRobustSummaries.States
