import TavisRudd.Papers.OrderedAllocationTests.Combinatorics.Readings
import Mathlib.Order.Fin.Basic
import Mathlib.Tactic.ByContra

/-!
# A witness on the actual run

Queries range over legal prefixes. A state may record several immutable
lists, the selected list, and all previous answers. Termination is encoded
by a finite trace with an explicit stop decision. In load coordinates the
reference table is positive at weights at most m.
-/

namespace TavisRudd.Papers.OrderedAllocationTests.Adaptive

open Readings

variable {H Q D : Type*}

/-- A deterministic run takes a query or returns an output at each state.
The transition may use the chosen prefix and its exact reading. -/
def follows (step : H → Q ⊕ D) (nextState : H → Q → ℝ → H) (answer : Q → ℝ)
    (output : D) : List Q → H → Prop
  | [], h => step h = .inr output
  | q :: qs, h => step h = .inl q ∧
      follows step nextState answer output qs (nextState h q (answer q))

/-- Agreement only on the first trace forces identical choices, stopping
time and output. Nothing is assumed about answers off that trace. -/
theorem agreement {step : H → Q ⊕ D} {nextState : H → Q → ℝ → H}
    {a b : Q → ℝ} {x y : D} {path other : List Q} {h : H}
    (run : follows step nextState a x path h)
    (rival : follows step nextState b y other h)
    (same : ∀ q ∈ path, a q = b q) : path = other ∧ x = y := by
  induction path generalizing h other with
  | nil =>
    cases other with
    | nil =>
      simp only [follows] at run rival
      exact ⟨rfl, Sum.inr.inj (run.symm.trans rival)⟩
    | cons q qs =>
      simp only [follows] at run rival
      cases (run.symm.trans rival.1)
  | cons q qs ih =>
    simp only [follows] at run
    cases other with
    | nil =>
      simp only [follows] at rival
      cases (run.1.symm.trans rival)
    | cons p ps =>
      simp only [follows] at rival
      have e : q = p := Sum.inl.inj (run.1.symm.trans rival.1)
      subst p
      have t := run.2
      rw [same q (by simp)] at t
      obtain ⟨u,v⟩ := ih t rival.2 (fun z hz => same z (List.mem_cons_of_mem _ hz))
      exact ⟨congrArg (List.cons q) u,v⟩

variable {s r : ℕ}

/-- The box of integer loads from zero to (s,r), with componentwise order. -/
abbrev Box (s r : ℕ) := Fin (s + 1) × Fin (r + 1)

/-- Weight of a load in the rectangular box. -/
def weight (z : Box s r) : ℕ := z.1.val + z.2.val

/-- The table A(B−z) in load coordinates. -/
def layer (m : ℕ) (z : Box s r) : Prop := weight z ≤ m

/-- Both layer tables are legal. They agree at zero load, the supplier's
full budget, hence in the free initial observation. -/
theorem layer_tables (m : ℕ) (l : Box s r) (hm : 0 < m) (hb : m < s + r)
    (hl : weight l = m) :
    admissible (Fin.last s, Fin.last r) (layer m) ∧
    admissible (Fin.last s, Fin.last r) (erase (layer m) l) ∧
    (layer m (0 : Box s r) ↔ erase (layer m) l 0) := by
  have legal : admissible (Fin.last s, Fin.last r) (layer m) := by
    refine ⟨?_, ?_⟩
    · simpa [layer, weight, not_le] using hb
    · intro x y h hy
      exact le_trans (Nat.add_le_add (Fin.le_def.mp h.1) (Fin.le_def.mp h.2)) hy
  refine ⟨legal, ⟨fun h => legal.1 h.1, ?_⟩, ?_⟩
  · intro x y h hy
    refine ⟨legal.2 x y h hy.1, ?_⟩
    intro e
    subst x
    have h1 := Fin.le_def.mp h.1
    have h2 := Fin.le_def.mp h.2
    have le : weight y ≤ m := hy.1
    unfold weight at hl le
    exact hy.2 (Prod.ext (Fin.ext (by omega)) (Fin.ext (by omega)))
  · have ne : (0 : Box s r) ≠ l := by
      intro e
      rw [← e] at hl
      simp [weight] at hl
      omega
    simp [erase, ne]

/-- Every boundary load has a strict gap at a prefix of the same reference
run. The rival path may vary with the deleted load. The answers must be
exact readings, and both runs must correctly identify their input tables. -/
theorem run_gap (m : ℕ) (hm : 0 < m) (hb : m < s + r)
    (step : H → Q ⊕ (Box s r → Prop)) (nextState : H → Q → ℝ → H) (start : H)
    (g : Q → Box s r → ℝ) (answer : (Box s r → Prop) → Q → ℝ)
    (exactRead : ∀ F, admissible (Fin.last s, Fin.last r) F →
      ∀ q, reads F (g q) (answer F q))
    (path : List Q)
    (run : follows step nextState (answer (layer m)) (layer m) path start)
    (rivals : ∀ l : Box s r, weight l = m → ∃ other,
      follows step nextState (answer (erase (layer m) l)) (erase (layer m) l) other start) :
    ∀ l : Box s r, weight l = m → ∃ q ∈ path,
      g q (Fin.last s, Fin.last r) < 1 + g q l ∧
      ∀ u, weight u = m → u ≠ l → g q u < g q l := by
  classical
  intro l hl
  obtain ⟨other, rival⟩ := rivals l hl
  have diff : ∃ q ∈ path, answer (layer m) q ≠ answer (erase (layer m) l) q := by
    by_contra! same
    have e := (agreement run rival same).2
    have a : layer m l := hl.le
    rw [e] at a
    exact a.2 rfl
  obtain ⟨q,hq,ne⟩ := diff
  obtain ⟨ha,hd,_⟩ := layer_tables m l hm hb hl
  have better := strict (exactRead _ ha q) (exactRead _ hd q) ne
  have full : (Fin.last s, Fin.last r) ≠ l := fun e => ha.1 (e.symm ▸ (show layer m l from hl.le))
  refine ⟨q,hq,?_,?_⟩
  · simpa [term, ha.1, show layer m l from hl.le] using better _ full
  · intro u hu ul
    simpa [term, show layer m l from hl.le, show layer m u from hu.le] using better u ul

/-- Two ordered prefixes of one list cannot serve opposite unit axes.
The menu input says that either the second option was already available
or the two options can be combined for a bonus of at least one. -/
theorem axis_obstruction (early late : Box s r → ℝ) (a b B : Box s r)
    (first : early b < early a) (second : late a < late b)
    (gap : late B < 1 + late b) (persist : early a ≤ late a)
    (options : late b ≤ early b ∨ 1 + late b ≤ late B) : False := by
  rcases options with h | h
  · exact second.not_ge (h.trans (first.le.trans persist))
  · exact gap.not_ge h

end TavisRudd.Papers.OrderedAllocationTests.Adaptive
