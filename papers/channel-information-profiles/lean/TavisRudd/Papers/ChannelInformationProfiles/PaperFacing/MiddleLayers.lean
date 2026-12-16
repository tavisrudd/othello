import TavisRudd.Papers.ChannelInformationProfiles.Combinatorics.Layers
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
# Copying tails of the two weight distributions

The initial A and B marginals come from two experiments, one starting
at each middle weight. The added measures have identical marginals at
the two receivers because the noise is switched off. The proof works
word by word. Realizing the supplied initial laws by the channel and
obtaining the logarithmic lower bound are separate questions.
-/

open Finset

namespace TavisRudd.Papers.ChannelInformationProfiles.MiddleLayers

variable {W : Type*} [Fintype W]

/-- A nonnegative finite word law of total mass one. -/
def law (p : W → ℝ) : Prop := (∀ x, 0 ≤ p x) ∧ ∑ x, p x = 1

/-- The two middle layers of the rising and falling experiments agree
pointwise if the marginal is uniform within each layer and its four
central masses are the stated binomial probabilities. -/
theorem middle (w : W → ℕ) (l : ℕ) (d : ℝ) (rate : d = 1 / ((l : ℝ) + 2))
    (f g : W → ℝ)
    (symm : ∀ x y, w x = w y → f x = f y ∧ g x = g y)
    (f0 : ∑ x ∈ univ.filter (fun x => w x = l), f x = (1-d)^(l+1))
    (f1 : ∑ x ∈ univ.filter (fun x => w x = l+1), f x = ((l : ℝ)+1)*d*(1-d)^l)
    (g0 : ∑ x ∈ univ.filter (fun x => w x = l+1), g x = (1-d)^(l+1))
    (g1 : ∑ x ∈ univ.filter (fun x => w x = l), g x = ((l : ℝ)+1)*d*(1-d)^l) :
    ∀ x, w x = l ∨ w x = l+1 → f x = g x := by
  have eq := Layers.zero_one l d rate
  have all (k : ℕ) (mass : ∑ x ∈ univ.filter (fun x => w x = k), f x =
      ∑ x ∈ univ.filter (fun x => w x = k), g x) (x : W) (hx : w x = k) : f x = g x := by
    apply Layers.word (univ.filter (fun x => w x = k)) f g _ _ mass x
      (mem_filter.mpr ⟨mem_univ _,hx⟩)
    · exact fun a ha b hb => (symm a b ((mem_filter.mp ha).2.trans (mem_filter.mp hb).2.symm)).1
    · exact fun a ha b hb => (symm a b ((mem_filter.mp ha).2.trans (mem_filter.mp hb).2.symm)).2
  intro x h
  rcases h with h | h
  · exact all l (by rw [f0,g1,eq]) x h
  · exact all (l+1) (by rw [f1,g0,eq]) x h

private theorem scale (p t : W → ℝ) (hp : law p) (ht : ∀ x, 0 ≤ t x)
    (c : ℝ) (hc : c = 1 + ∑ x, t x) (pos : 0 < c) :
    law (fun x => (p x + t x) / c) := by
  refine ⟨fun x => div_nonneg (add_nonneg (hp.1 x) (ht x)) pos.le, ?_⟩
  simp only [div_eq_mul_inv]
  rw [← sum_mul, sum_add_distrib, hp.2, ← hc, mul_inv_cancel₀ pos.ne']

/-- Add the opposite outer tail to each experiment at both receivers.
A single positive divisor normalizes all four marginals. The two A
supports are disjoint and the two normalized B laws are equal. -/
theorem copy_tails (w : W → ℕ) (l : ℕ) (a b f g : W → ℝ)
    (ha : law a) (hb : law b) (hf : law f) (hg : law g)
    (low : ∀ x, l < w x → a x = 0) (high : ∀ x, w x ≤ l → b x = 0)
    (up : ∀ x, w x < l → f x = 0) (down : ∀ x, l+1 < w x → g x = 0)
    (agree : ∀ x, w x = l ∨ w x = l+1 → f x = g x) :
    ∃ (u v : W → ℝ) (c : ℝ), 0 < c ∧ (∀ x, 0 ≤ u x ∧ 0 ≤ v x) ∧
      law (fun x => (a x + u x) / c) ∧ law (fun x => (b x + v x) / c) ∧
      law (fun x => (f x + u x) / c) ∧ law (fun x => (g x + v x) / c) ∧
      (∀ x, (a x + u x) / c = 0 ∨ (b x + v x) / c = 0) ∧
      (∀ x, (f x + u x) / c = (g x + v x) / c) := by
  let u := fun x => if w x < l then g x else 0
  let v := fun x => if l+1 < w x then f x else 0
  have hu (x) : 0 ≤ u x := by unfold u; split; exact hg.1 x; exact le_rfl
  have hv (x) : 0 ≤ v x := by unfold v; split; exact hf.1 x; exact le_rfl
  have eq (x) : f x + u x = g x + v x := by
    by_cases left : w x < l
    · simp [u,v,left,up x left,show ¬l+1 < w x by omega]
    by_cases right : l+1 < w x
    · simp [u,v,left,right,down x right]
    simp [u,v,left,right,agree x (by omega)]
  let c := 1 + ∑ x, u x
  have pos : 0 < c := add_pos_of_pos_of_nonneg one_pos (sum_nonneg fun x _ => hu x)
  have other : c = 1 + ∑ x, v x := by
    have e := sum_congr (show (univ : Finset W) = univ from rfl) (fun x _ => eq x)
    rw [sum_add_distrib, sum_add_distrib, hf.2, hg.2] at e
    exact e
  refine ⟨u,v,c,pos,fun x => ⟨hu x,hv x⟩, scale a u ha hu c rfl pos,
    scale b v hb hv c other pos, scale f u hf hu c rfl pos, scale g v hg hv c other pos,
    ?_, fun x => congrArg (fun t => t / c) (eq x)⟩
  intro x
  by_cases h : w x ≤ l
  · exact .inr (by simp [high x h,v,show ¬l+1 < w x by omega])
  · exact .inl (by simp [low x (by omega),u,show ¬w x < l by omega])

end TavisRudd.Papers.ChannelInformationProfiles.MiddleLayers
