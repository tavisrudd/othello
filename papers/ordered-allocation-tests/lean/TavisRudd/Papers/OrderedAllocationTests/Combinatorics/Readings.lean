import Mathlib.Data.Real.Basic
import Mathlib.Order.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic.Linarith

/-!
# Reading a binary table in load coordinates

Write F(l) for V(B−l). An admissible table is decreasing in the weak
sense and vanishes at full load. At a query the outside reward is the
maximum achievable under the load constraint. A reading is specified by
an upper bound on all terms and an attaining load, allowing ties.
-/

namespace TavisRudd.Papers.OrderedAllocationTests.Readings

variable {L : Type*}

/-- Admissible Boolean entries in load coordinates, with B the full load. -/
def admissible [PartialOrder L] (B : L) (F : L → Prop) : Prop :=
  ¬ F B ∧ ∀ x y, x ≤ y → F y → F x

/-- The score at a load, including the binary contribution. -/
noncomputable def term (F : L → Prop) (g : L → ℝ) (x : L) : ℝ := by
  classical
  exact (if F x then 1 else 0) + g x

/-- Exact optimum, including the case when several loads tie. -/
def reads (F : L → Prop) (g : L → ℝ) (v : ℝ) : Prop :=
  (∀ x, term F g x ≤ v) ∧ ∃ x, term F g x = v

/-- Delete the single entry at l. -/
def erase (F : L → Prop) (l x : L) : Prop := F x ∧ x ≠ l

/-- A distinguishing reading forces the changed entry to beat every
unchanged entry strictly. In particular, a tie cannot distinguish. -/
theorem strict {F : L → Prop} {l : L} {g : L → ℝ} {v w : ℝ}
    (hv : reads F g v) (hw : reads (erase F l) g w) (diff : v ≠ w)
    (x : L) (ne : x ≠ l) : term F g x < term F g l := by
  classical
  have same (z : L) (h : z ≠ l) : term F g z = term (erase F l) g z := by
    simp [term, erase, h]
  obtain ⟨y,hy⟩ := hw.2
  have le : w ≤ v := by
    rw [← hy]
    apply le_trans _ (hv.1 y)
    by_cases e : y = l
    · subst y
      by_cases a : F l <;> simp [term, erase, a]
    · exact (same y e).ge
  have lt := lt_of_le_of_ne le (Ne.symm diff)
  obtain ⟨z,hz⟩ := hv.2
  have eq : z = l := by
    by_contra h
    rw [same z h] at hz
    exact lt.not_ge (hz.ge.trans (hw.1 z))
  rw [← eq, hz, same x ne]
  exact (hw.1 x).trans_lt lt

variable [PartialOrder L]

/-- The free empty observation has identically zero outside reward.
A fixed witness here would require l to be a least load. -/
theorem empty_prefix {B l : L} (_h : l < B) {v w : ℝ}
    (hv : reads (fun z => ¬l < z) (fun _ => 0) v)
    (hw : reads (erase (fun z => ¬l < z) l) (fun _ => 0) w) (diff : v ≠ w) :
    ∀ z, l ≤ z := by
  intro z
  by_contra hz
  have ne : z ≠ l := fun e => hz e.ge
  have a : ¬l < z := fun b => hz b.le
  simpa [term,a] using strict hv hw diff z ne

/-- The fixed pair has the strict upper set of l as its zero set before
deletion. The second table also vanishes at l. -/
theorem fixed_tables {B l : L} (h : l < B) :
    admissible B (fun z => ¬l < z) ∧ admissible B (erase (fun z => ¬l < z) l) := by
  refine ⟨⟨fun a => a h, fun x y xy a b => a (b.trans_le xy)⟩,
    fun a => a.1 h, ?_⟩
  intro x y xy hy
  refine ⟨fun b => hy.1 (b.trans_le xy), ?_⟩
  rintro rfl
  exact hy.1 (lt_of_le_of_ne xy (Ne.symm hy.2))

/-- For a fixed witness the bonus beats full load and the outside
optimum at l beats every reward at a load not above l. -/
theorem fixed_gap {B l : L} (h : l < B) {g : L → ℝ} {v w : ℝ}
    (hv : reads (fun z => ¬l < z) g v)
    (hw : reads (erase (fun z => ¬l < z) l) g w) (diff : v ≠ w) :
    g B < 1 + g l ∧ ∀ z, ¬l ≤ z → g z < g l := by
  constructor
  · simpa [term,h] using strict hv hw diff B h.ne.symm
  · intro z hz
    have ne : z ≠ l := fun e => hz e.ge
    have a : ¬l < z := fun b => hz b.le
    simpa [term,a] using strict hv hw diff z ne

/-- A maximizing selection with actual load z can also be used within z.
The strict witness inequalities therefore force exact load. -/
theorem exact_load {l z : L} {g : L → ℝ}
    (gap : ∀ x, ¬l ≤ x → g x < g l) (fits : z ≤ l) (reuse : g l ≤ g z) :
    z = l := by
  apply le_antisymm fits
  by_contra h
  exact (gap z h).not_ge reuse

end TavisRudd.Papers.OrderedAllocationTests.Readings
