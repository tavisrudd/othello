import TavisRudd.Papers.Sym5FanoSelmer.PaperFacing.Reciprocity
import TavisRudd.Papers.Sym5FanoSelmer.PaperFacing.RationalFactor
import TavisRudd.Papers.Sym5FanoSelmer.Analysis.CentralOrder

/-!
# From the one-place obstruction to analytic order two

A nonzero base-change value would give a nonzero automorphic value
by the comparison of local factors. The period and local duality
hypothesis then supplies incompatible tests. The remaining inputs
describe the Artin factorization, numerical enclosures and analytic
properties of the untwisted L-function and its completion. No rank
hypothesis enters this deduction.
-/

open Filter Topology

namespace TavisRudd.Papers.Sym5FanoSelmer.AnalyticOrder

/-- Let B and C denote the base-change and automorphic central values.
Assume that C ≠ 0 produces a period of exact valuation a and fixed losses
h and b satisfying the one-place tests in a coefficient domain O.
Here π is a nonzero nonunit and 29 is π^e times a unit, with e positive.
The place type V is arbitrary. Given the displayed comparisons and
enclosures, the rational factor L has a double zero at 3. Both L and g
are analytic at 3. Reflection applies to the germ of gL, with g a
unit there. The arithmetic inputs and interval computations are assumed. -/
theorem order_two {O V : Type*} [CommRing O] [IsDomain O] {π : O} {e : ℕ}
    (hπ : π ≠ 0) (hn : ¬ IsUnit π) (he : 0 < e)
    (hp : ∃ u : Oˣ, (29 : O) = π ^ e * ↑u)
    {B C : ℂ} (compare : B ≠ 0 → C ≠ 0)
    (produce : C ≠ 0 → ∃ (P : O) (a h b : ℕ),
      (∃ u : Oˣ, P = π ^ a * ↑u) ∧ Reciprocity.tests V π P e a h b)
    {L g : ℂ → ℂ} {t₃ t₁₁ t₃₃ : ℂ}
    (factor : B = L 3 * t₃ * t₁₁ * t₃₃)
    (h₃ : t₃.re ∈ Set.Ioo 0.945 0.947)
    (h₁₁ : t₁₁.re ∈ Set.Ioo 5.389 5.392)
    (h₃₃ : t₃₃.re ∈ Set.Ioo 0.383 0.386)
    (hL : AnalyticAt ℂ L 3) (hg : AnalyticAt ℂ g 3) (hg0 : g 3 ≠ 0)
    (heven : ∀ᶠ s in 𝓝 (3 : ℂ), g (6 - s) * L (6 - s) = g s * L s)
    (second : (iteratedDeriv 2 L 3).re ∈ Set.Ioo 40.146611 40.146971) :
    L 3 = 0 ∧ analyticOrderAt L 3 = 2 := by
  have base : B = 0 := by
    by_contra hB
    obtain ⟨P, a, h, b, hP, tests⟩ := produce (compare hB)
    exact Reciprocity.exclude hπ hn he hp hP tests
  have zero := RationalFactor.isolate factor base h₃ h₁₁ h₃₃
  exact ⟨zero, CentralOrder.order_two hL hg hg0 heven zero
    (RationalFactor.nonzero (by norm_num) second)⟩

end TavisRudd.Papers.Sym5FanoSelmer.AnalyticOrder
