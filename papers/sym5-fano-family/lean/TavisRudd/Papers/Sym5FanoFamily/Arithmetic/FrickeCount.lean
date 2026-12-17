import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.GroupWithZero.Units.Basic

/-!
# Counting oriented inputs under the Fricke involution

The initial parameter map need only be injective on the sampled
domain. The sample need not contain the reverse orientation.
-/

namespace TavisRudd.Papers.Sym5FanoFamily.FrickeCount

/-- The reverse endpoint on the rational parameter line. -/
def reverse (z : ℚ) : ℚ := 729 / z

/-- Reversing twice recovers the original endpoint. -/
theorem twice (z : ℚ) : reverse (reverse z) = z := by
  exact div_div_cancel₀ (by decide : (729 : ℚ) ≠ 0)

/-- The possible original endpoints over one selected output. -/
def pair (z : ℚ) : Finset ℚ := {z, reverse z}

/-- The fixed-point case contributes one possible endpoint. -/
theorem pair_bound (z : ℚ) : (pair z).card ≤ 2 := by
  exact (Finset.card_insert_le _ _).trans (by simp)

variable {I : Type*}

/-- Any rule choosing one of the two endpoints has fibers of size at
most two on an injectively parametrized sample, even in a tie. -/
theorem fiber (s : Finset I) (f select : I → ℚ) (inj : Set.InjOn f s)
    (pick : ∀ i ∈ s, select i ∈ pair (f i)) (z : ℚ) :
    (s.filter fun i => select i = z).card ≤ 2 := by
  apply le_trans _ (pair_bound z)
  apply Finset.card_le_card_of_injOn f
  · intro i hi
    obtain ⟨mem, eq⟩ := Finset.mem_filter.mp hi
    change f i ∈ pair z
    rw [← eq]
    have h := pick i mem
    simp only [pair, Finset.mem_insert, Finset.mem_singleton] at h ⊢
    rcases h with h | h
    · exact Or.inl h.symm
    · exact Or.inr (by rw [h, twice])
  · exact inj.mono (Finset.filter_subset _ _)

/-- A bad endpoint can remove at most two inputs. Each surviving
input supplies a successful endpoint, with at most the same loss. -/
theorem count (s : Finset I) (f : I → ℚ) (inj : Set.InjOn f s)
    (bad : Finset ℚ) (good : ℚ → Prop)
    (hit : ∀ i ∈ s, f i ∉ bad → reverse (f i) ∉ bad →
      good (f i) ∨ good (reverse (f i))) :
    ∃ out : Finset ℚ, (∀ z ∈ out, good z) ∧
      s.card ≤ 2 * bad.card + 2 * out.card := by
  classical
  let pick := fun i => if good (f i) then f i else reverse (f i)
  let out := (s.image pick).filter good
  let both := bad ∪ out
  refine ⟨out, fun z hz => (Finset.mem_filter.mp hz).2, ?_⟩
  have cover : Set.MapsTo f s (↑(both ∪ both.image reverse) : Set ℚ) := by
    intro i hi
    have left (h : f i ∈ both) := Finset.mem_union_left (both.image reverse) h
    have right (h : reverse (f i) ∈ both) : f i ∈ both ∪ both.image reverse :=
      Finset.mem_union_right _ (Finset.mem_image.mpr ⟨_, h, twice _⟩)
    by_cases h : f i ∈ bad
    · exact left (Finset.mem_union_left _ h)
    by_cases k : reverse (f i) ∈ bad
    · exact right (Finset.mem_union_left _ k)
    have mem : pick i ∈ s.image pick := Finset.mem_image_of_mem pick hi
    by_cases g : good (f i)
    · rw [show pick i = f i from if_pos g] at mem
      exact left (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨mem,g⟩))
    · rw [show pick i = reverse (f i) from if_neg g] at mem
      exact right (Finset.mem_union_right _ (Finset.mem_filter.mpr
        ⟨mem,(hit i hi h k).resolve_left g⟩))
  have a := Finset.card_le_card_of_injOn f cover inj
  have b := Finset.card_union_le both (both.image reverse)
  have c : (both.image reverse).card ≤ both.card := Finset.card_image_le
  have d : both.card ≤ bad.card + out.card := Finset.card_union_le _ _
  omega

end TavisRudd.Papers.Sym5FanoFamily.FrickeCount
